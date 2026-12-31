import asyncio
import html
import ipaddress
import re
import secrets
import socket
import time
from dataclasses import dataclass
from typing import Any
from urllib.parse import urlparse

import httpx
import yt_dlp


class MediaNoticeError(Exception):
    """User-facing policy or cloud-IP / authentication explanation."""

    def __init__(self, en_msg: str, tr_msg: str):
        super().__init__(en_msg)
        self.en_msg = en_msg
        self.tr_msg = tr_msg

    def message_for(self, lang: str) -> str:
        return self.tr_msg if lang == "tr" else self.en_msg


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


def _format_count(num: Any) -> str:
    if num is None:
        return ""
    try:
        n = int(num)
    except (ValueError, TypeError):
        return ""
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n / 1_000:.1f}K"
    return str(n)


def _extract_hashtags(description: str, tags: list[str] | None = None) -> list[str]:
    found = re.findall(r"#[\w\u00C0-\u024F\u0400-\u04FF\u0600-\u06FF]+", description or "")
    seen: set[str] = set()
    result: list[str] = []
    for tag in found:
        low = tag.lower()
        if low not in seen:
            seen.add(low)
            result.append(tag)
    for t in tags or []:
        clean = str(t).strip().lstrip("#")
        if clean and f"#{clean}".lower() not in seen:
            seen.add(f"#{clean}".lower())
            result.append(f"#{clean}")
    return result[:20]


def _vtt_to_plain_and_srt(raw_vtt: str) -> tuple[str, str]:
    lines = raw_vtt.replace("\r\n", "\n").split("\n")
    plain_lines: list[str] = []
    srt_blocks: list[str] = []
    block_idx = 1
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if "-->" in line:
            ts_parts = line.split("-->")
            start = ts_parts[0].strip().split(" ")[0].replace(".", ",")
            end = ts_parts[1].strip().split(" ")[0].replace(".", ",")
            if start.count(":") == 1:
                start = "00:" + start
            if end.count(":") == 1:
                end = "00:" + end
            i += 1
            cue_lines: list[str] = []
            while i < len(lines) and lines[i].strip():
                cleaned = re.sub(r"<[^>]+>", "", lines[i].strip())
                cleaned = html.unescape(cleaned).strip()
                if cleaned:
                    cue_lines.append(cleaned)
                i += 1
            if cue_lines:
                cue_text = " ".join(cue_lines)
                if not plain_lines or plain_lines[-1] != cue_text:
                    plain_lines.append(cue_text)
                srt_blocks.append(f"{block_idx}\n{start} --> {end}\n{cue_text}\n")
                block_idx += 1
        else:
            i += 1

    plain_text = " ".join(plain_lines)
    plain_text = re.sub(r"\s+", " ", plain_text).strip()
    return plain_text, "\n".join(srt_blocks)


def _extract_youtube_id(url: str) -> str:
    m = re.search(
        r"(?:youtube\.com/(?:watch\?.*?v=|shorts/|embed/|live/)|youtu\.be/)([A-Za-z0-9_-]{11})",
        url,
    )
    return m.group(1) if m else ""


def _fmt_srt_time(seconds: float) -> str:
    ms_total = max(0, int(round(seconds * 1000)))
    h, rem = divmod(ms_total, 3_600_000)
    m, rem = divmod(rem, 60_000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def _extract_youtube_transcript_fallback(url: str, preferred_lang: str) -> dict[str, Any]:
    vid = _extract_youtube_id(url)
    if not vid:
        raise RuntimeError("not_youtube")

    # 1. Public oEmbed for title & thumbnail (never bot-blocked on cloud IPs)
    title = "YouTube Video"
    thumbnail = f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"
    try:
        oembed = httpx.get(
            f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={vid}&format=json",
            timeout=10.0,
        )
        if oembed.status_code == 200:
            oj = oembed.json()
            title = oj.get("title") or title
            thumbnail = oj.get("thumbnail_url") or thumbnail
    except Exception:
        pass

    # 2. Fetch captions via youtube-transcript-api (v1.x or v0.6.x compatible)
    from youtube_transcript_api import YouTubeTranscriptApi

    lang_order = [preferred_lang, "tr", "en", "en-US", "es", "de", "fr", "pt", "ru", "ar", "ja", "ko"]
    lang_order = list(dict.fromkeys([x for x in lang_order if x]))

    snippets = None
    caption_lang = preferred_lang
    available_langs: list[str] = []

    if hasattr(YouTubeTranscriptApi, "list"):
        api = YouTubeTranscriptApi()
        tlist = api.list(vid)
        available_langs = [t.language_code for t in tlist][:12]
        picked_t = None
        for code in lang_order:
            try:
                picked_t = tlist.find_transcript([code])
                break
            except Exception:
                continue
        if picked_t is None:
            for t in tlist:
                picked_t = t
                break
        if picked_t is None:
            raise RuntimeError("no_transcript_found")
        caption_lang = picked_t.language_code
        fetched = picked_t.fetch()
        snippets = [
            {
                "text": getattr(s, "text", s["text"] if isinstance(s, dict) else ""),
                "start": float(getattr(s, "start", s["start"] if isinstance(s, dict) else 0.0)),
                "duration": float(getattr(s, "duration", s["duration"] if isinstance(s, dict) else 2.0)),
            }
            for s in fetched
        ]
    else:
        tlist = YouTubeTranscriptApi.list_transcripts(vid)
        available_langs = [t.language_code for t in tlist][:12]
        picked_t = None
        for code in lang_order:
            try:
                picked_t = tlist.find_transcript([code])
                break
            except Exception:
                continue
        if picked_t is None:
            for t in tlist:
                picked_t = t
                break
        if picked_t is None:
            raise RuntimeError("no_transcript_found")
        caption_lang = picked_t.language_code
        snippets = picked_t.fetch()

    plain_parts: list[str] = []
    srt_blocks: list[str] = []
    for idx, seg in enumerate(snippets or [], 1):
        txt = html.unescape(str(seg.get("text", ""))).replace("\n", " ").strip()
        if not txt:
            continue
        start = float(seg.get("start", 0.0))
        dur = float(seg.get("duration", 2.0))
        plain_parts.append(txt)
        srt_blocks.append(f"{idx}\n{_fmt_srt_time(start)} --> {_fmt_srt_time(start + dur)}\n{txt}\n")

    plain_text = re.sub(r"\s+", " ", " ".join(plain_parts)).strip()
    if not plain_text:
        raise RuntimeError("no_transcript_found")

    words = len(plain_text.split())
    est_seconds = max(1, round(words / 2.5))

    return {
        "title": title,
        "platform": "YouTube",
        "thumbnail": thumbnail,
        "duration": "",
        "caption_lang": caption_lang,
        "available_langs": available_langs,
        "plain_text": plain_text,
        "srt_text": "\n".join(srt_blocks),
        "word_count": words,
        "est_seconds": est_seconds,
        "has_subtitles": True,
    }


def _extract_transcript_sync(url: str, preferred_lang: str) -> dict[str, Any]:
    # Fast path for YouTube URLs: try youtube-transcript-api first (bypasses yt-dlp cloud bot-checks)
    is_yt = bool(_extract_youtube_id(url))
    if is_yt:
        try:
            return _extract_youtube_transcript_fallback(url, preferred_lang)
        except Exception:
            pass

    ydl_opts = {
        "quiet": True,
        "no_warnings": True,
        "noplaylist": True,
        "skip_download": True,
        "writesubtitles": True,
        "writeautomaticsub": True,
        "socket_timeout": 15,
        "extractor_args": {"youtube": {"player_client": ["android", "ios", "tv_embedded", "web"]}},
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            jar_cookies = "; ".join(
                f"{c.name}={c.value}" for c in ydl.cookiejar if getattr(c, "name", None) and getattr(c, "value", None)
            )
    except Exception as exc:
        if is_yt:
            raise MediaNoticeError(
                "YouTube restricts automated caption requests from cloud datacenter IPs. Use the 100% Local Subtitle (.SRT / .VTT / 'Show transcript' copy-paste) Cleaner right below to strip timestamps offline!",
                "YouTube, bulut veri merkezi IP adreslerinden otomatik altyazı çekimini sınırlandırmaktadır. Videonun 'Transkripti göster' panelinden kopyaladığınız metni veya .SRT/.VTT dosyanızı hemen aşağıdaki %100 Yerel Altyazı Temizleyici kutusuna yapıştırarak anında temizleyebilirsiniz!",
            ) from exc
        _raise_honest_platform_error(url, exc)

    if not info:
        raise RuntimeError("no_media_found")
    if "entries" in info and info["entries"]:
        info = info["entries"][0]

    title = info.get("title") or "Video"
    platform = info.get("extractor_key") or "Web"
    thumbnail = info.get("thumbnail") or ""
    duration = _format_duration(info.get("duration"))
    description = (info.get("description") or "").strip()

    manual_subs = info.get("subtitles") or {}
    auto_subs = info.get("automatic_captions") or {}

    def _pick_track(sub_dict: dict[str, Any]) -> tuple[str, dict[str, Any]] | None:
        if not sub_dict:
            return None
        candidates = [preferred_lang, f"{preferred_lang}-orig", "en", "en-US", "en-orig", "tr"]
        ordered_keys = [k for k in candidates if k in sub_dict] + [k for k in sub_dict if k not in candidates]
        for lang_key in ordered_keys:
            tracks = sub_dict.get(lang_key) or []
            for ext_pref in ("vtt", "srt"):
                for trk in tracks:
                    if trk.get("ext") == ext_pref and trk.get("url"):
                        return lang_key, trk
        return None

    picked = _pick_track(manual_subs) or _pick_track(auto_subs)
    available_langs = sorted(set(list(manual_subs.keys()) + list(auto_subs.keys())))[:12]

    plain_text = ""
    srt_text = ""
    caption_lang = ""

    if picked:
        caption_lang, track = picked
        req_headers = dict(info.get("http_headers") or {})
        if jar_cookies and "Cookie" not in req_headers:
            req_headers["Cookie"] = jar_cookies
        resp = httpx.get(track["url"], headers=req_headers, follow_redirects=True, timeout=20.0)
        resp.raise_for_status()
        raw_sub = resp.text
        plain_text, srt_text = _vtt_to_plain_and_srt(raw_sub)

    if not plain_text and description:
        plain_text = description

    if not plain_text:
        raise RuntimeError("no_transcript_found")

    words = len(plain_text.split())
    est_seconds = max(1, round(words / 2.5))

    return {
        "title": title,
        "platform": platform,
        "thumbnail": thumbnail,
        "duration": duration,
        "caption_lang": caption_lang or preferred_lang,
        "available_langs": available_langs,
        "plain_text": plain_text,
        "srt_text": srt_text,
        "word_count": words,
        "est_seconds": est_seconds,
        "has_subtitles": bool(picked),
    }


async def extract_transcript(raw_url: str, preferred_lang: str = "en") -> dict[str, Any]:
    url = validate_public_url(raw_url)
    return await asyncio.to_thread(_extract_transcript_sync, url, preferred_lang)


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


def _extract_twitter_id(url: str) -> str:
    m = re.search(
        r"(?:twitter\.com|x\.com|fxtwitter\.com|vxtwitter\.com)/(?:i/web|[A-Za-z0-9_]+)/status/(\d+)",
        url,
    )
    return m.group(1) if m else ""


def _extract_youtube_thumbnail_fast(url: str) -> dict[str, Any]:
    vid = _extract_youtube_id(url)
    if not vid:
        raise RuntimeError("not_youtube")
    title = f"YouTube Cover ({vid})"
    author = "YouTube"
    try:
        oembed = httpx.get(
            f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={vid}&format=json",
            timeout=8.0,
        )
        if oembed.status_code == 200:
            oj = oembed.json()
            title = oj.get("title") or title
            author = oj.get("author_name") or author
    except Exception:
        pass

    options: list[dict[str, str]] = []
    variants = [
        ("maxresdefault.jpg", "Max HD Cover (1280×720 JPG)", "MAX HD"),
        ("sddefault.jpg", "Standard Cover (640×480 JPG)", "SD"),
        ("hqdefault.jpg", "High Quality Cover (480×360 JPG)", "HQ"),
    ]
    best_thumb = f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"
    for fname, label, badge in variants:
        img_url = f"https://i.ytimg.com/vi/{vid}/{fname}"
        try:
            r = httpx.head(img_url, timeout=5.0, follow_redirects=True)
            if r.status_code != 200:
                continue
        except Exception:
            if fname != "hqdefault.jpg":
                continue
        if len(options) == 0:
            best_thumb = img_url
        tok = register_download_token(
            url=img_url,
            filename=_sanitize_filename(f"{title}_{badge}", "jpg"),
            content_type="image/jpeg",
        )
        options.append(
            {
                "label": label,
                "badge": badge,
                "size": "",
                "href": f"/api/download/{tok}",
                "kind": "primary" if len(options) == 0 else "secondary",
            }
        )
    return {
        "title": title,
        "uploader": author,
        "platform": "YouTube Thumbnail",
        "thumbnail": best_thumb,
        "duration": "",
        "options": options,
        "description": "",
        "hashtags": [],
        "hashtags_text": "",
        "stats": {"views": "", "likes": "", "comments": "", "engagement": ""},
    }


def _extract_fxtwitter_fallback(url: str, mode: str) -> dict[str, Any]:
    tid = _extract_twitter_id(url)
    if not tid:
        raise RuntimeError("not_twitter")
    r = httpx.get(
        f"https://api.fxtwitter.com/status/{tid}",
        headers={"User-Agent": "BilwinApps/1.0"},
        timeout=10.0,
        follow_redirects=True,
    )
    if r.status_code != 200:
        raise RuntimeError("fxtwitter_not_found")
    tweet = (r.json() or {}).get("tweet") or {}
    if not tweet:
        raise RuntimeError("fxtwitter_empty")
    text = (tweet.get("text") or "").strip()
    author = (tweet.get("author") or {}).get("screen_name") or "X"
    title = (text[:70] + "...") if len(text) > 70 else (text or f"X Post {tid}")
    media_obj = tweet.get("media") or {}
    videos = media_obj.get("videos") or []
    photos = media_obj.get("photos") or []
    thumb = ""
    options: list[dict[str, str]] = []

    if mode == "thumbnail":
        if videos and videos[0].get("thumbnail_url"):
            thumb = videos[0]["thumbnail_url"]
        elif photos and photos[0].get("url"):
            thumb = photos[0]["url"]
        if thumb:
            tok = register_download_token(
                url=thumb,
                filename=_sanitize_filename(title, "jpg"),
                content_type="image/jpeg",
            )
            options.append({"label": "HD Cover (JPG)", "badge": "HD", "size": "", "href": f"/api/download/{tok}", "kind": "primary"})
    else:
        for idx, v in enumerate(videos[:3]):
            vurl = v.get("url")
            if not vurl:
                continue
            thumb = thumb or v.get("thumbnail_url") or ""
            h = v.get("height") or ""
            qual = f"{h}p" if h else "HD"
            tok = register_download_token(
                url=vurl,
                filename=_sanitize_filename(title, "mp4"),
                content_type="video/mp4",
            )
            options.append(
                {
                    "label": f"Download MP4 ({qual})" if mode != "mp3" else f"Download Media Stream ({qual})",
                    "badge": qual,
                    "size": "",
                    "href": f"/api/download/{tok}",
                    "kind": "primary" if idx == 0 else "secondary",
                }
            )
    if not options:
        raise RuntimeError("fxtwitter_no_video")

    views = tweet.get("views")
    likes = tweet.get("likes")
    replies = tweet.get("replies")
    er = ""
    if views and int(views) > 0 and (likes or replies):
        er = f"{(((likes or 0) + (replies or 0)) / int(views)) * 100.0:.2f}%"
    hashtags = _extract_hashtags(text)
    return {
        "title": title,
        "uploader": author,
        "platform": "X (Twitter)",
        "thumbnail": thumb,
        "duration": _format_duration(videos[0].get("duration")) if videos else "",
        "options": options,
        "description": text[:600],
        "hashtags": hashtags,
        "hashtags_text": " ".join(hashtags),
        "stats": {
            "views": _format_count(views),
            "likes": _format_count(likes),
            "comments": _format_count(replies),
            "engagement": er,
        },
    }


def _raise_honest_platform_error(url: str, exc: Exception) -> None:
    low = url.lower()
    if any(d in low for d in ("instagram.com", "threads.net", "threads.com")):
        raise MediaNoticeError(
            "Meta (Instagram / Threads) currently requires an authenticated browser login cookie and blocks anonymous cloud-server requests. For your security, Bilwin Apps never asks for your social login or cookies — use our 100% local Safe Zone, Image Compressor, or 3D/PDF Studio tools instead.",
            "Meta (Instagram / Threads), anonim bulut sunucu isteklerini oturum çerezi (login) olmadan engellemektedir. Güvenliğiniz için Bilwin Apps asla hesap şifresi veya çerez talep etmez; kurgu dosyalarınız için %100 tarayıcı içi Safe Zone, Görsel Sıkıştırıcı veya 3D/PDF Stüdyo araçlarımızı kullanabilirsiniz.",
        ) from exc
    if any(d in low for d in ("xiaohongshu.com", "xhslink.com", "kick.com", "reddit.com", "redd.it")):
        raise MediaNoticeError(
            "This platform's anti-bot firewall blocked anonymous cloud-datacenter access for this link (or the post contains no public video stream). Try a direct public TikTok, Bluesky, or X video link, or use our 100% browser-local 3D, PDF & Creator Studios.",
            "Bu platformun bot güvenlik duvarı anonim bulut sunucu erişimini sınırlandırdı (veya bağlantıda herkese açık doğrudan video akışı bulunamadı). Herkese açık TikTok, Bluesky veya X video bağlantılarını deneyebilir ya da %100 yerel çalışan 3D, PDF ve Üretim Stüdyolarımızı kullanabilirsiniz.",
        ) from exc
    raise exc


def _extract_sync(url: str, mode: str) -> dict[str, Any]:
    # 1. Explicit YouTube Policy Enforcement: block video/MP3 downloading, allow public oEmbed HD thumbnail
    if _extract_youtube_id(url):
        if mode == "thumbnail":
            return _extract_youtube_thumbnail_fast(url)
        raise MediaNoticeError(
            "YouTube video and audio downloading is disabled in compliance with YouTube Terms of Service and copyright policies. Need local media editing? Use our 100% browser-local SRT Sync, Safe Zone Checker, <2MB Image Compressor, or 3D Studio.",
            "YouTube video ve ses indirme işlemi, YouTube Kullanım Koşulları ve telif hakkı politikaları gereği devre dışıdır. Yerel düzenleme için %100 tarayıcı içi SRT Senkron, Safe Zone Önizleyici, <2MB Kapak Sıkıştırıcı veya 3D Stüdyo araçlarımızı kullanabilirsiniz.",
        )

    ydl_opts = {
        "quiet": True,
        "no_warnings": True,
        "noplaylist": True,
        "skip_download": True,
        "socket_timeout": 15,
        "extract_flat": False,
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            jar_cookies = "; ".join(
                f"{c.name}={c.value}" for c in ydl.cookiejar if getattr(c, "name", None) and getattr(c, "value", None)
            )
    except Exception as exc:
        if _extract_twitter_id(url):
            try:
                return _extract_fxtwitter_fallback(url, mode)
            except Exception:
                pass
        _raise_honest_platform_error(url, exc)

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
            and f.get("protocol") in ("https", "http", "m3u8_native", "m3u8")
        ]
        # Fallback to muxed best video via yt-dlp/ffmpeg if platform serves split HLS/DASH tracks (e.g. Bluesky/Reddit)
        if not video_candidates:
            hls_video = [
                f
                for f in formats
                if f.get("url")
                and f.get("vcodec") not in (None, "none")
                and f.get("protocol") in ("https", "http", "m3u8_native", "m3u8", "http_dash_segments")
            ]
            if hls_video:
                hls_video.sort(key=lambda f: (f.get("height") or 0, f.get("tbr") or 0), reverse=True)
                top_v = dict(hls_video[0])
                top_v["format_id"] = "best[ext=mp4]/bestvideo+bestaudio/best"
                top_v["ext"] = "mp4"
                video_candidates = [top_v]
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

    description = (info.get("description") or "").strip()
    hashtags = _extract_hashtags(description, info.get("tags"))
    views = info.get("view_count")
    likes = info.get("like_count")
    comments = info.get("comment_count")
    engagement_rate = ""
    if views and views > 0 and (likes or comments):
        rate = (((likes or 0) + (comments or 0)) / views) * 100.0
        engagement_rate = f"{rate:.2f}%"

    return {
        "title": title,
        "uploader": uploader,
        "platform": platform,
        "thumbnail": thumbnail,
        "duration": duration,
        "options": download_options,
        "description": description[:600],
        "hashtags": hashtags,
        "hashtags_text": " ".join(hashtags),
        "stats": {
            "views": _format_count(views),
            "likes": _format_count(likes),
            "comments": _format_count(comments),
            "engagement": engagement_rate,
        },
    }


async def extract_media_info(raw_url: str, mode: str = "video") -> dict[str, Any]:
    url = validate_public_url(raw_url)
    return await asyncio.to_thread(_extract_sync, url, mode)
