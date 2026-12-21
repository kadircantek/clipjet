import json
from functools import lru_cache
from pathlib import Path
from typing import Any

from app.config import SUPPORTED_LANGS, settings

LOCALES_DIR = Path(__file__).resolve().parent / "locales"


@lru_cache(maxsize=32)
def get_translations(lang: str) -> dict[str, Any]:
    if lang not in SUPPORTED_LANGS:
        lang = settings.default_lang
    locale_file = LOCALES_DIR / f"{lang}.json"
    if not locale_file.exists():
        locale_file = LOCALES_DIR / f"{settings.default_lang}.json"
    with locale_file.open("r", encoding="utf-8") as f:
        return json.load(f)


def build_lang_url(lang: str, tool_slug: str = "") -> str:
    prefix = "" if lang == settings.default_lang else f"/{lang}"
    suffix = f"/{tool_slug}" if tool_slug else ""
    path = f"{prefix}{suffix}"
    return path or "/"


def build_hreflang_links(base_url: str, tool_slug: str = "") -> list[dict[str, str]]:
    links = []
    for code in SUPPORTED_LANGS:
        path = build_lang_url(code, tool_slug)
        links.append({"lang": code, "href": f"{base_url}{path}"})
    default_path = build_lang_url(settings.default_lang, tool_slug)
    links.append({"lang": "x-default", "href": f"{base_url}{default_path}"})
    return links
