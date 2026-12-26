import asyncio
import html
import re
import time
from typing import Any

import httpx

from app.config import BILWIN_PLAY_APPS, settings

_CACHE_TTL = 6 * 3600  # 6 saat önbellek
_CACHE: dict[str, tuple[float, list[dict[str, str]]]] = {}
_INFLIGHT: set[str] = set()

PROMO_COPY: dict[str, dict[str, str]] = {
    "tr": {
        "eyebrow": "BilWin • Resmi Android Uygulamaları",
        "title": "Günlük Hayatını Kolaylaştıran Ücretsiz Uygulamalarımızı Keşfet!",
        "cta": "Ücretsiz İndir",
        "all_cta": "Tüm BilWin Uygulamaları →",
    },
    "en": {
        "eyebrow": "BilWin • Official Android Apps",
        "title": "Discover Our Free Smart Android Apps Built by Bilwin Inc.",
        "cta": "Get Free App",
        "all_cta": "All BilWin Apps →",
    },
    "es": {
        "eyebrow": "BilWin • Apps Oficiales de Android",
        "title": "Descubre Nuestras Apps Gratuitas en Google Play",
        "cta": "Descargar Gratis",
        "all_cta": "Ver Todas las Apps →",
    },
    "pt": {
        "eyebrow": "BilWin • Apps Oficiais Android",
        "title": "Descubra Nossos Apps Gratuitos no Google Play",
        "cta": "Baixar Grátis",
        "all_cta": "Todos os Apps →",
    },
    "id": {
        "eyebrow": "BilWin • Aplikasi Android Resmi",
        "title": "Coba Aplikasi Android Gratis Karya Bilwin Inc.",
        "cta": "Unduh Gratis",
        "all_cta": "Semua Aplikasi →",
    },
    "de": {
        "eyebrow": "BilWin • Offizielle Android-Apps",
        "title": "Entdecke unsere kostenlosen Android-Apps im Play Store",
        "cta": "Kostenlos Laden",
        "all_cta": "Alle Apps →",
    },
    "fr": {
        "eyebrow": "BilWin • Apps Android Officielles",
        "title": "Découvrez nos applications Android gratuites sur Google Play",
        "cta": "Télécharger",
        "all_cta": "Toutes les Apps →",
    },
    "ru": {
        "eyebrow": "BilWin • Официальные Приложения Android",
        "title": "Откройте для себя наши бесплатные приложения в Google Play",
        "cta": "Скачать Бесплатно",
        "all_cta": "Все Приложения →",
    },
    "ar": {
        "eyebrow": "BilWin • تطبيقات أندرويد الرسمية",
        "title": "اكتشف تطبيقاتنا المجانية الذكية على Google Play",
        "cta": "تحميل مجاني",
        "all_cta": "جميع التطبيقات ←",
    },
    "it": {
        "eyebrow": "BilWin • App Android Ufficiali",
        "title": "Scopri le Nostre App Android Gratuite su Google Play",
        "cta": "Scarica Gratis",
        "all_cta": "Tutte le App →",
    },
    "ja": {
        "eyebrow": "BilWin • 公式Androidアプリ",
        "title": "Google Playで公開中の無料アプリをチェック！",
        "cta": "無料ダウンロード",
        "all_cta": "すべてのアプリ →",
    },
    "ko": {
        "eyebrow": "BilWin • 공식 Android 앱",
        "title": "Google Play에서 무료 스마트 앱을 만나보세요!",
        "cta": "무료 다운로드",
        "all_cta": "모든 앱 보기 →",
    },
    "th": {
        "eyebrow": "BilWin • แอป Android อย่างเป็นทางการ",
        "title": "ลองใช้แอป Android ฟรีจาก Bilwin Inc. บน Google Play",
        "cta": "ดาวน์โหลดฟรี",
        "all_cta": "ดูแอปทั้งหมด →",
    },
    "vi": {
        "eyebrow": "BilWin • Ứng Dụng Android Chính Thức",
        "title": "Khám Phá Các Ứng Dụng Android Miễn Phí Của Chúng Tôi",
        "cta": "Tải Miễn Phí",
        "all_cta": "Tất Cả Ứng Dụng →",
    },
    "pl": {
        "eyebrow": "BilWin • Oficjalne Aplikacje Android",
        "title": "Odkryj nasze darmowe aplikacje w Google Play",
        "cta": "Pobierz Za Darmo",
        "all_cta": "Wszystkie Aplikacje →",
    },
}


def get_promo_copy(lang: str) -> dict[str, str]:
    return PROMO_COPY.get(lang, PROMO_COPY["en"])


def _clean_play_title(raw: str) -> str:
    txt = html.unescape(raw or "").strip()
    # "App Name - Apps on Google Play" veya "App Name - Google Play'de Uygulamalar" kısmını kes
    txt = re.split(r"\s[-–—]\s(?:Apps on Google Play|Google Play|Aplicaciones en Google Play|Aplicativos no Google Play|Aplikasi di Google Play|Applications sur Google Play|Приложения в Google Play|تطبيقات|App su Google Play|Aplikacje w Google Play|Ứng dụng trên Google Play|แอปพลิเคชัน)", txt, maxsplit=1)[0]
    return txt.strip()


def _fallback_apps(lang: str) -> list[dict[str, str]]:
    is_tr = lang == "tr"
    out = []
    for a in BILWIN_PLAY_APPS:
        sep = "&" if "?" in a["url"] else "?"
        out.append(
            {
                "id": a["url"].split("id=")[-1],
                "name": a["name"] if is_tr else a["en_name"],
                "desc": a["tr_desc"] if is_tr else a["en_desc"],
                "icon": "",
                "emoji": a["icon"],
                "url": f"{a['url']}{sep}hl={lang}",
            }
        )
    return out


async def _fetch_single_app(client: httpx.AsyncClient, app_id: str, lang: str) -> dict[str, str] | None:
    url = f"https://play.google.com/store/apps/details?id={app_id}&hl={lang}"
    try:
        r = await client.get(url)
        if r.status_code != 200:
            return None
        text = r.text
        t_m = re.search(r'<meta[^>]+property="og:title"[^>]+content="([^"]+)"', text)
        d_m = re.search(r'<meta[^>]+property="og:description"[^>]+content="([^"]+)"', text)
        i_m = re.search(r'<meta[^>]+property="og:image"[^>]+content="([^"]+)"', text)
        title = _clean_play_title(t_m.group(1)) if t_m else app_id
        desc = html.unescape(d_m.group(1)).strip() if d_m else ""
        if len(desc) > 115:
            desc = desc[:112].rstrip() + "..."
        icon_url = html.unescape(i_m.group(1)).strip() if i_m else ""
        return {
            "id": app_id,
            "name": title,
            "desc": desc,
            "icon": icon_url,
            "emoji": "📱",
            "url": url,
        }
    except Exception:
        return None


async def refresh_play_apps(lang: str) -> list[dict[str, str]]:
    if lang in _INFLIGHT:
        cached = _CACHE.get(lang)
        return cached[1] if cached else _fallback_apps(lang)

    _INFLIGHT.add(lang)
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130.0.0.0 Safari/537.36"
        }
        async with httpx.AsyncClient(headers=headers, follow_redirects=True, timeout=10.0) as client:
            dev_url = f"{settings.google_play_dev}&hl={lang}"
            resp = await client.get(dev_url)
            app_ids: list[str] = []
            if resp.status_code == 200:
                app_ids = sorted(set(re.findall(r"/store/apps/details\?id=([A-Za-z0-9._]+)", resp.text)))
            if not app_ids:
                app_ids = [a["url"].split("id=")[-1] for a in BILWIN_PLAY_APPS]

            tasks = [_fetch_single_app(client, aid, lang) for aid in app_ids[:12]]
            results = await asyncio.gather(*tasks)
            apps = [item for item in results if item is not None]
            if apps:
                _CACHE[lang] = (time.time() + _CACHE_TTL, apps)
                return apps
    except Exception:
        pass
    finally:
        _INFLIGHT.discard(lang)

    return _fallback_apps(lang)


def get_cached_play_apps(lang: str) -> list[dict[str, str]]:
    now = time.time()
    cached = _CACHE.get(lang)
    if cached and cached[0] > now:
        return cached[1]

    # Önbellek boş veya süresi dolmuşsa arka planda yenile (sayfa açılışını 0ms yavaşlat!)
    try:
        loop = asyncio.get_running_loop()
        if lang not in _INFLIGHT:
            loop.create_task(refresh_play_apps(lang))
    except RuntimeError:
        pass

    return cached[1] if cached else _fallback_apps(lang)
