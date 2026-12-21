import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    site_name: str = os.getenv("SITE_NAME", "ClipJet")
    company_name: str = os.getenv("COMPANY_NAME", "Bilwin Inc.")
    company_handle: str = os.getenv("COMPANY_HANDLE", "bilwin.inc")
    brand_suite: str = os.getenv("BRAND_SUITE", "Bilwin Apps")
    base_url: str = os.getenv("BASE_URL", "http://localhost:8000").rstrip("/")
    contact_email: str = os.getenv("CONTACT_EMAIL", "contact@bilwin.inc")
    social_tiktok: str = os.getenv("SOCIAL_TIKTOK", "https://www.tiktok.com/@bilwin_inc")
    social_github: str = os.getenv("SOCIAL_GITHUB", "https://github.com/kadircantek")
    adsense_client_id: str = os.getenv("ADSENSE_CLIENT_ID", "")
    adsense_slot_hero: str = os.getenv("ADSENSE_SLOT_HERO", "")
    adsense_slot_incontent: str = os.getenv("ADSENSE_SLOT_INCONTENT", "")
    adsense_slot_footer: str = os.getenv("ADSENSE_SLOT_FOOTER", "")
    ga4_id: str = os.getenv("GA4_ID", "")
    gtm_id: str = os.getenv("GTM_ID", "")
    default_lang: str = "en"


settings = Settings()

SUPPORTED_LANGS: dict[str, str] = {
    "en": "English",
    "tr": "Türkçe",
    "es": "Español",
    "pt": "Português",
    "id": "Bahasa Indonesia",
    "de": "Deutsch",
    "fr": "Français",
    "ru": "Русский",
    "ar": "العربية",
    "it": "Italiano",
}

RTL_LANGS: set[str] = {"ar"}

TOOLS: dict[str, dict[str, str]] = {
    "video": {"slug": "", "icon": "🎬", "badge": "All"},
    "tiktok": {"slug": "tiktok-downloader", "icon": "🎵", "badge": "No Watermark"},
    "bluesky": {"slug": "bluesky-downloader", "icon": "🦋", "badge": "New"},
    "threads": {"slug": "threads-downloader", "icon": "🧵", "badge": "New"},
    "rednote": {"slug": "rednote-downloader", "icon": "📕", "badge": "No Watermark"},
    "kick": {"slug": "kick-downloader", "icon": "🎮", "badge": "Clips & VOD"},
    "instagram": {"slug": "instagram-downloader", "icon": "📸", "badge": "Reels HD"},
    "twitter": {"slug": "twitter-downloader", "icon": "𝕏", "badge": "HD MP4"},
    "reddit": {"slug": "reddit-downloader", "icon": "🤖", "badge": "With Audio"},
    "pinterest": {"slug": "pinterest-downloader", "icon": "📌", "badge": "HD Pin"},
    "mp3": {"slug": "mp3", "icon": "🎧", "badge": "Audio"},
    "thumbnail": {"slug": "thumbnail", "icon": "🖼️", "badge": "HD JPG"},
}

SLUG_TO_TOOL: dict[str, str] = {meta["slug"]: key for key, meta in TOOLS.items() if meta["slug"]}
