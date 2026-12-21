import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    site_name: str = os.getenv("SITE_NAME", "ClipJet")
    base_url: str = os.getenv("BASE_URL", "http://localhost:8000").rstrip("/")
    contact_email: str = os.getenv("CONTACT_EMAIL", "contact@clipjet.example")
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
    "video": {"slug": ""},
    "tiktok": {"slug": "tiktok-downloader"},
    "instagram": {"slug": "instagram-downloader"},
    "twitter": {"slug": "twitter-downloader"},
    "mp3": {"slug": "mp3"},
    "thumbnail": {"slug": "thumbnail"},
}
