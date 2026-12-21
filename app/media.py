import asyncio
import ipaddress
import re
import secrets
import socket
import time
from dataclasses import dataclass
from typing import Any
from urllib.parse import urlparse

import yt_dlp


@dataclass
class DownloadToken:
    url: str
    filename: str
    content_type: str
    headers: dict[str, str]
    expires_at: float
    source_url: str = ""
    format_id: str = ""


# Kısa ömürlü bellek içi indirme token deposu (diske dosya yazmaz, SSRF engeller)
_TOKEN_STORE: dict[str, DownloadToken] = {}
_TOKEN_TTL_SECONDS = 900  # 15 dakika
_MAX_TOKENS = 500


def _cleanup_tokens() -> None:
    now = time.time()
    expired = [k for k, v in _TOKEN_STORE.items() if v.expires_at < now]
    for k in expired:
        _TOKEN_STORE.pop(k, None)
    if len(_TOKEN_STORE) > _MAX_TOKENS:
        oldest = sorted(_TOKEN_STORE.items(), key=lambda kv: kv[1].expires_at)
        for k, _ in oldest[: len(_TOKEN_STORE) - _MAX_TOKENS]:
            _TOKEN_STORE.pop(k, None)


def register_download_token(
    url: str,
    filename: str,
    content_type: str = "application/octet-stream",
    headers: dict[str, str] | None = None,
    source_url: str = "",
    format_id: str = "",
) -> str:
    _cleanup_tokens()
    token = secrets.token_urlsafe(16)
    _TOKEN_STORE[token] = DownloadToken(
        url=url,
        filename=filename,
        content_type=content_type,
        headers=headers or {},
        expires_at=time.time() + _TOKEN_TTL_SECONDS,
        source_url=source_url,
        format_id=format_id,
    )
    return token


def get_download_token(token: str) -> DownloadToken | None:
    _cleanup_tokens()
    item = _TOKEN_STORE.get(token)
    if item and item.expires_at >= time.time():
        return item
    return None


def _sanitize_filename(name: str, ext: str) -> str:
    # Türkçe karakterleri ASCII'ye çevir (HTTP header latin-1 uyumu için)
    tr_map = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
    ascii_name = name.translate(tr_map)
    clean = re.sub(r"[^a-zA-Z0-9\s_-]", "", ascii_name).strip()
    clean = re.sub(r"[-\s]+", "_", clean)[:60] or "clipjet_media"
    ext_clean = re.sub(r"[^a-zA-Z0-9]", "", ext)[:6] or "mp4"
    return f"{clean}.{ext_clean}"


def _format_duration(seconds: Any) -> str:
    if not seconds:
        return ""
    try:
        total = int(float(seconds))
    except (ValueError, TypeError):
        return ""
    mins, secs = divmod(total, 60)
    hours, mins = divmod(mins, 60)
    if hours:
        return f"{hours}:{mins:02d}:{secs:02d}"
    return f"{mins}:{secs:02d}"


def _format_size(num_bytes: Any) -> str:
    if not num_bytes:
        return ""
    try:
        size = float(num_bytes)
    except (ValueError, TypeError):
        return ""
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} TB"


def validate_public_url(raw_url: str) -> str:
    url = raw_url.strip()
    if not url:
        raise ValueError("empty_url")
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError("invalid_url")
    host = parsed.hostname or ""
    if host in ("localhost", "127.0.0.1", "0.0.0.0", "::1"):
        raise ValueError("invalid_url")
    try:
        ip = ipaddress.ip_address(host)
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved:
            raise ValueError("invalid_url")
    except ValueError:
        try:
            resolved = socket.gethostbyname(host)
            ip = ipaddress.ip_address(resolved)
            if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved:
                raise ValueError("invalid_url")
        except OSError:
            pass
    return url


def _extract_sync(url: str, mode: str) -> dict[str, Any]:
    ydl_opts = {
        "quiet": True,
        "no_warnings": True,
        "noplaylist": True,
        "skip_download": True,
        "socket_timeout": 15,
        "extract_flat": False,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        jar_cookies = "; ".join(
            f"{c.name}={c.value}" for c in ydl.cookiejar if getattr(c, "name", None) and getattr(c, "value", None)
        )

    if not info:
        raise RuntimeError("no_media_found")

    if "entries" in info and info["entries"]:
        info = info["entries"][0]

    title = info.get("title") or "Media"
    uploader = info.get("uploader") or info.get("channel") or info.get("extractor_key") or ""
    platform = info.get("extractor_key") or "Web"
    thumbnail = info.get("thumbnail") or ""
    duration = _format_duration(info.get("duration"))
    formats = info.get("formats") or []
    default_headers = dict(info.get("http_headers") or {})
    if info.get("cookies"):
        default_headers["Cookie"] = info["cookies"]
    elif jar_cookies:
        default_headers["Cookie"] = jar_cookies
    if "Referer" not in default_headers:
        default_headers["Referer"] = info.get("webpage_url") or url

    def _merge_headers(fmt: dict[str, Any]) -> dict[str, str]:
        h = dict(default_headers)
        h.update(fmt.get("http_headers") or {})
        if fmt.get("cookies"):
            h["Cookie"] = fmt["cookies"]
        return h

    download_options: list[dict[str, str]] = []

    if mode == "thumbnail":
        if thumbnail:
            token = register_download_token(
                url=thumbnail,
                filename=_sanitize_filename(title, "jpg"),
                content_type="image/jpeg",
                headers=default_headers,
            )
            download_options.append(
                {
                    "label": "HD Thumbnail (JPG)",
                    "badge": "HD",
                    "size": "",
                    "href": f"/api/download/{token}",
                    "kind": "primary",
                }
            )
    else:
        # Video + ses birlikte olan doğrudan MP4 akışları (filigransız ve H.264 öncelikli)
        def _is_watermarked(fmt: dict[str, Any]) -> bool:
            meta = f"{fmt.get('format_id', '')} {fmt.get('format_note', '')} {fmt.get('format', '')}".lower()
            return "watermark" in meta and "no watermark" not in meta and "without watermark" not in meta

        def _is_h264(fmt: dict[str, Any]) -> bool:
            vcodec = str(fmt.get("vcodec") or "").lower()
            return "avc" in vcodec or "h264" in vcodec

        video_candidates = [
            f
            for f in formats
            if f.get("url")
            and f.get("vcodec") not in (None, "none")
            and f.get("acodec") not in (None, "none")
            and f.get("protocol") in ("https", "http")
        ]
        video_candidates.sort(
            key=lambda f: (
                0 if _is_watermarked(f) else 1,
                1 if f.get("ext") == "mp4" else 0,
                1 if _is_h264(f) else 0,
                f.get("height") or 0,
                f.get("tbr") or 0,
            ),
            reverse=True,
        )

        # Eğer birleşik format yoksa doğrudan info['url'] kontrol et
        if not video_candidates and info.get("url") and info.get("protocol") in ("https", "http"):
            video_candidates = [info]

        seen_keys: set[tuple[int, bool]] = set()
        is_tiktok = "tiktok" in platform.lower()
        if mode == "video":
            for fmt in video_candidates:
                height = int(fmt.get("height") or 0)
                wm = _is_watermarked(fmt)
                dedup_key = (height, wm)
                if height and dedup_key in seen_keys:
                    continue
                if height:
                    seen_keys.add(dedup_key)
                ext = fmt.get("ext") or "mp4"
                quality = f"{height}p" if height else "HD"
                size = _format_size(fmt.get("filesize") or fmt.get("filesize_approx"))
                token = register_download_token(
                    url=fmt["url"],
                    filename=_sanitize_filename(title, ext),
                    content_type=f"video/{ext}" if ext == "mp4" else "application/octet-stream",
                    headers=_merge_headers(fmt),
                    source_url=url,
                    format_id=str(fmt.get("format_id") or "best[ext=mp4]/best"),
                )
                if is_tiktok:
                    wm_tag = "Watermark" if wm else "No Watermark"
                    label = f"Download {ext.upper()} ({quality} • {wm_tag})"
                else:
                    label = f"Download {ext.upper()} ({quality})"
                download_options.append(
                    {
                        "label": label,
                        "badge": quality,
                        "size": size,
                        "href": f"/api/download/{token}",
                        "kind": "primary" if len(download_options) == 0 else "secondary",
                    }
                )
                if len(download_options) >= 3:
                    break

        # Sadece ses (Audio / MP3-M4A) akışları
        audio_candidates = [
            f
            for f in formats
            if f.get("url")
            and f.get("vcodec") in (None, "none")
            and f.get("acodec") not in (None, "none")
            and f.get("protocol") in ("https", "http")
        ]
        audio_candidates.sort(
            key=lambda f: (1 if f.get("ext") in ("m4a", "mp3") else 0, f.get("abr") or 0),
            reverse=True,
        )
        if audio_candidates:
            best_audio = audio_candidates[0]
            a_ext = best_audio.get("ext") or "m4a"
            a_size = _format_size(best_audio.get("filesize") or best_audio.get("filesize_approx"))
            token = register_download_token(
                url=best_audio["url"],
                filename=_sanitize_filename(title, a_ext),
                content_type="audio/mpeg" if a_ext == "mp3" else "audio/mp4",
                headers=_merge_headers(best_audio),
                source_url=url,
                format_id=str(best_audio.get("format_id") or "bestaudio/best"),
            )
            download_options.append(
                {
                    "label": f"Download Audio ({a_ext.upper()})",
                    "badge": "AUDIO",
                    "size": a_size,
                    "href": f"/api/download/{token}",
                    "kind": "primary" if mode == "mp3" else "audio",
                }
            )
        elif mode == "mp3" and video_candidates:
            # Bazı platformlar sadece birleşik akış verir
            fallback = video_candidates[0]
            ext = fallback.get("ext") or "mp4"
            token = register_download_token(
                url=fallback["url"],
                filename=_sanitize_filename(title, ext),
                content_type="video/mp4",
                headers=_merge_headers(fallback),
                source_url=url,
                format_id=str(fallback.get("format_id") or "best[ext=mp4]/best"),
            )
            download_options.append(
                {
                    "label": f"Download Media ({ext.upper()})",
                    "badge": "MEDIA",
                    "size": _format_size(fallback.get("filesize") or fallback.get("filesize_approx")),
                    "href": f"/api/download/{token}",
                    "kind": "primary",
                }
            )

    if not download_options:
        raise RuntimeError("no_downloadable_format")

    return {
        "title": title,
        "uploader": uploader,
        "platform": platform,
        "thumbnail": thumbnail,
        "duration": duration,
        "options": download_options,
    }


async def extract_media_info(raw_url: str, mode: str = "video") -> dict[str, Any]:
    url = validate_public_url(raw_url)
    return await asyncio.to_thread(_extract_sync, url, mode)
