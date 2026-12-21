import subprocess
import sys
from pathlib import Path
from typing import Any

import httpx
from fastapi import FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, PlainTextResponse, Response, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.config import RTL_LANGS, SUPPORTED_LANGS, TOOLS, settings
from app.i18n import build_hreflang_links, build_lang_url, get_translations
from app.media import extract_media_info, get_download_token

BASE_DIR = Path(__file__).resolve().parent.parent

app = FastAPI(title=settings.site_name, docs_url=None, redoc_url=None)
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


def _base_context(request: Request, lang: str, tool: str = "video") -> dict[str, Any]:
    t = get_translations(lang)
    tool_slug = TOOLS.get(tool, TOOLS["video"])["slug"]
    canonical_path = build_lang_url(lang, tool_slug)
    return {
        "request": request,
        "settings": settings,
        "lang": lang,
        "dir": "rtl" if lang in RTL_LANGS else "ltr",
        "languages": SUPPORTED_LANGS,
        "tool": tool,
        "tool_slug": tool_slug,
        "t": t,
        "canonical_url": f"{settings.base_url}{canonical_path}",
        "hreflangs": build_hreflang_links(settings.base_url, tool_slug),
        "nav_urls": {key: build_lang_url(lang, meta["slug"]) for key, meta in TOOLS.items()},
        "lang_urls": {code: build_lang_url(code, tool_slug) for code in SUPPORTED_LANGS},
    }


def _render_tool_page(request: Request, lang: str, tool: str) -> HTMLResponse:
    if lang not in SUPPORTED_LANGS:
        raise HTTPException(status_code=404, detail="Not Found")
    ctx = _base_context(request, lang, tool)
    return templates.TemplateResponse(request, "index.html", ctx)


# --- SEO: robots.txt & sitemap.xml ---
@app.get("/google2dab5496c462c264.html", response_class=HTMLResponse)
async def google_site_verification() -> str:
    return "google-site-verification: google2dab5496c462c264.html"


@app.get("/robots.txt", response_class=PlainTextResponse)
async def robots_txt() -> str:
    return (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /api/\n\n"
        f"Sitemap: {settings.base_url}/sitemap.xml\n"
    )


@app.get("/sitemap.xml")
async def sitemap_xml() -> Response:
    urls: list[str] = []
    for tool_key, tool_info in TOOLS.items():
        slug = tool_info["slug"]
        alternates = build_hreflang_links(settings.base_url, slug)
        alt_xml = "\n".join(
            f'    <xhtml:link rel="alternate" hreflang="{a["lang"]}" href="{a["href"]}" />'
            for a in alternates
        )
        for code in SUPPORTED_LANGS:
            loc = f"{settings.base_url}{build_lang_url(code, slug)}"
            if code == settings.default_lang and slug == "":
                prio = "1.0"
            elif tool_key in ("tiktok", "instagram", "twitter"):
                prio = "0.9"
            else:
                prio = "0.8"
            urls.append(
                "  <url>\n"
                f"    <loc>{loc}</loc>\n"
                f"{alt_xml}\n"
                "    <changefreq>weekly</changefreq>\n"
                f"    <priority>{prio}</priority>\n"
                "  </url>"
            )
    for page in ("privacy", "terms", "dmca", "contact"):
        urls.append(
            "  <url>\n"
            f"    <loc>{settings.base_url}/{page}</loc>\n"
            "    <changefreq>monthly</changefreq>\n"
            "    <priority>0.3</priority>\n"
            "  </url>"
        )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )
    return Response(content=xml, media_type="application/xml")


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok", "app": settings.site_name}


# --- Legal Pages (AdSense uyumu için zorunlu) ---
@app.get("/privacy", response_class=HTMLResponse)
async def privacy_page(request: Request) -> HTMLResponse:
    ctx = _base_context(request, "en", "video")
    ctx["legal_type"] = "privacy"
    return templates.TemplateResponse(request, "legal.html", ctx)


@app.get("/terms", response_class=HTMLResponse)
async def terms_page(request: Request) -> HTMLResponse:
    ctx = _base_context(request, "en", "video")
    ctx["legal_type"] = "terms"
    return templates.TemplateResponse(request, "legal.html", ctx)


@app.get("/dmca", response_class=HTMLResponse)
async def dmca_page(request: Request) -> HTMLResponse:
    ctx = _base_context(request, "en", "video")
    ctx["legal_type"] = "dmca"
    return templates.TemplateResponse(request, "legal.html", ctx)


@app.get("/contact", response_class=HTMLResponse)
async def contact_page(request: Request) -> HTMLResponse:
    ctx = _base_context(request, "en", "video")
    ctx["legal_type"] = "contact"
    return templates.TemplateResponse(request, "legal.html", ctx)


# --- HTMX Media Extraction & Streaming Download API ---
@app.post("/api/fetch", response_class=HTMLResponse)
async def api_fetch(
    request: Request,
    url: str = Form(""),
    mode: str = Form("video"),
    lang: str = Form("en"),
) -> HTMLResponse:
    t = get_translations(lang)
    # Platform sayfaları (tiktok/instagram/twitter) video modunda çalışır
    extract_mode = mode if mode in ("video", "mp3", "thumbnail") else "video"
    try:
        media = await extract_media_info(url, extract_mode)
        return templates.TemplateResponse(
            request,
            "partials/result.html",
            {"request": request, "t": t, "media": media, "lang": lang, "mode": extract_mode},
        )
    except ValueError:
        msg = t["errors"]["invalid_url"]
    except Exception:
        msg = t["errors"]["fetch_failed"]
    return templates.TemplateResponse(
        request,
        "partials/error.html",
        {"request": request, "t": t, "error_message": msg},
    )


@app.get("/api/download/{token}")
async def api_download(token: str) -> StreamingResponse:
    item = get_download_token(token)
    if not item:
        raise HTTPException(status_code=404, detail="Download link expired. Please fetch again.")

    safe_ascii_name = item.filename.encode("ascii", "ignore").decode("ascii") or "clipjet_media.mp4"

    if item.source_url and item.format_id:
        def stream_via_ytdlp():
            proc = subprocess.Popen(
                [
                    sys.executable,
                    "-m",
                    "yt_dlp",
                    "--no-warnings",
                    "-q",
                    "-f",
                    item.format_id,
                    "-o",
                    "-",
                    item.source_url,
                ],
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
            )
            try:
                assert proc.stdout is not None
                while True:
                    chunk = proc.stdout.read(65536)
                    if not chunk:
                        break
                    yield chunk
            finally:
                if proc.stdout:
                    proc.stdout.close()
                if proc.poll() is None:
                    proc.terminate()
                proc.wait()

        return StreamingResponse(
            stream_via_ytdlp(),
            media_type=item.content_type,
            headers={
                "Content-Disposition": f'attachment; filename="{safe_ascii_name}"',
                "Cache-Control": "no-store",
            },
        )

    req_headers = {
        "User-Agent": item.headers.get(
            "User-Agent",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130.0.0.0 Safari/537.36",
        )
    }
    for hdr_key in ("Referer", "Cookie", "Accept", "Accept-Language"):
        if hdr_key in item.headers and item.headers[hdr_key]:
            req_headers[hdr_key] = item.headers[hdr_key]

    async def stream_file():
        async with httpx.AsyncClient(follow_redirects=True, timeout=60.0) as client:
            async with client.stream("GET", item.url, headers=req_headers) as resp:
                resp.raise_for_status()
                async for chunk in resp.aiter_bytes(chunk_size=65536):
                    yield chunk

    return StreamingResponse(
        stream_file(),
        media_type=item.content_type,
        headers={
            "Content-Disposition": f'attachment; filename="{safe_ascii_name}"',
            "Cache-Control": "no-store",
        },
    )


# --- Default Language (EN) Tool Routes ---
@app.get("/", response_class=HTMLResponse)
async def home_en(request: Request) -> HTMLResponse:
    return _render_tool_page(request, "en", "video")


@app.get("/tiktok-downloader", response_class=HTMLResponse)
async def tiktok_en(request: Request) -> HTMLResponse:
    return _render_tool_page(request, "en", "tiktok")


@app.get("/instagram-downloader", response_class=HTMLResponse)
async def instagram_en(request: Request) -> HTMLResponse:
    return _render_tool_page(request, "en", "instagram")


@app.get("/twitter-downloader", response_class=HTMLResponse)
async def twitter_en(request: Request) -> HTMLResponse:
    return _render_tool_page(request, "en", "twitter")


@app.get("/mp3", response_class=HTMLResponse)
async def mp3_en(request: Request) -> HTMLResponse:
    return _render_tool_page(request, "en", "mp3")


@app.get("/thumbnail", response_class=HTMLResponse)
async def thumbnail_en(request: Request) -> HTMLResponse:
    return _render_tool_page(request, "en", "thumbnail")


# --- Localized Routes (/tr, /es, /pt, /id, /de, /fr, /ru, /ar, /it) ---
@app.get("/{lang}", response_class=HTMLResponse)
async def home_lang(request: Request, lang: str) -> HTMLResponse:
    return _render_tool_page(request, lang, "video")


@app.get("/{lang}/tiktok-downloader", response_class=HTMLResponse)
async def tiktok_lang(request: Request, lang: str) -> HTMLResponse:
    return _render_tool_page(request, lang, "tiktok")


@app.get("/{lang}/instagram-downloader", response_class=HTMLResponse)
async def instagram_lang(request: Request, lang: str) -> HTMLResponse:
    return _render_tool_page(request, lang, "instagram")


@app.get("/{lang}/twitter-downloader", response_class=HTMLResponse)
async def twitter_lang(request: Request, lang: str) -> HTMLResponse:
    return _render_tool_page(request, lang, "twitter")


@app.get("/{lang}/mp3", response_class=HTMLResponse)
async def mp3_lang(request: Request, lang: str) -> HTMLResponse:
    return _render_tool_page(request, lang, "mp3")


@app.get("/{lang}/thumbnail", response_class=HTMLResponse)
async def thumbnail_lang(request: Request, lang: str) -> HTMLResponse:
    return _render_tool_page(request, lang, "thumbnail")
