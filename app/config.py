import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    site_name: str = os.getenv("SITE_NAME", "Bilwin Apps")
    company_name: str = os.getenv("COMPANY_NAME", "Bilwin Inc.")
    company_handle: str = os.getenv("COMPANY_HANDLE", "bilwin.inc")
    brand_suite: str = os.getenv("BRAND_SUITE", "Bilwin Apps")
    base_url: str = os.getenv("BASE_URL", "https://bilwinapps.com").rstrip("/")
    contact_email: str = os.getenv("CONTACT_EMAIL", "contact@bilwinapps.com")
    whatsapp_phone: str = os.getenv("WHATSAPP_PHONE", "905335823201")
    social_tiktok: str = os.getenv("SOCIAL_TIKTOK", "https://www.tiktok.com/@bilwin_inc")
    google_play_dev: str = os.getenv(
        "GOOGLE_PLAY_DEV", "https://play.google.com/store/apps/developer?id=BilWin"
    )
    adsense_client_id: str = os.getenv("ADSENSE_CLIENT_ID", "")
    adsense_slot_hero: str = os.getenv("ADSENSE_SLOT_HERO", "")
    adsense_slot_incontent: str = os.getenv("ADSENSE_SLOT_INCONTENT", "")
    adsense_slot_footer: str = os.getenv("ADSENSE_SLOT_FOOTER", "")
    adsense_safe_mode: bool = os.getenv("ADSENSE_SAFE_MODE", "true").lower() not in ("0", "false", "no")
    ga4_id: str = os.getenv("GA4_ID", "G-0RNXJ8XW4T")
    gtm_id: str = os.getenv("GTM_ID", "")
    clarity_id: str = os.getenv("CLARITY_ID", "")
    stats_key: str = os.getenv("STATS_KEY", "bilwin2026")
    indexnow_key: str = os.getenv("INDEXNOW_KEY", "b1lw1n2026a7f9c4e2d8b3019564e7a2")
    default_lang: str = "en"


settings = Settings()

BILWIN_PLAY_APPS: list[dict[str, str]] = [
    {
        "name": "AI Spor Analiz",
        "en_name": "AI Sport Analysis: Pro Stats",
        "icon": "⚽",
        "tr_desc": "Yapay zeka destekli futbol & basketbol veri ve istatistik analiz uygulaması.",
        "en_desc": "AI-powered football & basketball statistics and data exploration app.",
        "url": "https://play.google.com/store/apps/details?id=com.aisporanaliz.app",
    },
    {
        "name": "ChartNova",
        "en_name": "ChartNova",
        "icon": "📈",
        "tr_desc": "Gelişmiş grafik ve piyasa takip terminali.",
        "en_desc": "Modern chart and market analysis terminal for Android.",
        "url": "https://play.google.com/store/apps/details?id=app.chartnova.terminal",
    },
    {
        "name": "Mesailerim: Fazla Mesai Takip",
        "en_name": "Mesailerim: Overtime Tracker",
        "icon": "⏱️",
        "tr_desc": "Çalışanlar için pratik fazla mesai, vardiya ve kazanç hesaplama aracı.",
        "en_desc": "Smart overtime, shift, and salary calculation tracker.",
        "url": "https://play.google.com/store/apps/details?id=app.mesailerim.android",
    },
    {
        "name": "EvimCep: Satılık & Kiralık Ev",
        "en_name": "EvimCep: Real Estate & Rentals",
        "icon": "🏠",
        "tr_desc": "Hızlı ve modern satılık & kiralık konut ilan platformu.",
        "en_desc": "Fast mobile real estate platform for homes for sale and rent.",
        "url": "https://play.google.com/store/apps/details?id=app.evimcep.android",
    },
    {
        "name": "İş İlanları - İşBuldum",
        "en_name": "İşBuldum: Job Listings",
        "icon": "💼",
        "tr_desc": "Güncel iş ilanlarına hızlı erişim sağlayan mobil kariyer uygulaması.",
        "en_desc": "Mobile career and job listings app for quick job discovery.",
        "url": "https://play.google.com/store/apps/details?id=app.lanm.android",
    },
    {
        "name": "TrancheX",
        "en_name": "TrancheX",
        "icon": "🛡️",
        "tr_desc": "Akıllı finansal takip ve kademeli yönetim yardımcısı.",
        "en_desc": "Smart financial tracking and structured guard utility.",
        "url": "https://play.google.com/store/apps/details?id=app.tranchex.smartguard",
    },
    {
        "name": "Dead Bridge 3D: Zombi Savaşı",
        "en_name": "Dead Bridge 3D: Zombie Squad",
        "icon": "🧟",
        "tr_desc": "Kapıları vur, SWAT ordunu büyüt, dev zombi bossları yok et! İnternetsiz 3D aksiyon.",
        "en_desc": "Shoot math gates, multiply your SWAT squad up to 250 soldiers & crush giant zombie bosses offline at 60 FPS!",
        "url": "https://play.google.com/store/apps/details?id=com.bilwin.deadbridge3d",
    },
    {
        "name": "Boltiva 3D: Vida Bulmaca",
        "en_name": "Boltiva 3D: Screw Pin Puzzle",
        "icon": "🔩",
        "tr_desc": "Vidaları sök, ahşap ve cam plakaları düşür! 1000+ seviyeli internetsiz 3D zeka oyunu.",
        "en_desc": "Unscrew wood nuts & bolts in 3D! Solve 1000+ relaxing offline screw jam puzzle levels.",
        "url": "https://play.google.com/store/apps/details?id=com.bilwin.boltiva3d",
    },
    {
        "name": "Routiva 3D: Otobüs Trafiği",
        "en_name": "Routiva 3D: Bus Traffic Jam",
        "icon": "🚌",
        "tr_desc": "Otobüs trafiğini aç, yolcuları renge göre bindir ve 1.000+ internetsiz 3D bölümü geç!",
        "en_desc": "Clear the bus jam, match passengers by color, and master 1,000+ offline 3D puzzles!",
        "url": "https://play.google.com/store/apps/details?id=com.bilwin.routiva3d",
    },
    {
        "name": "Krystora: Blok Patlatma",
        "en_name": "Krystora: Block Blast Puzzle",
        "icon": "💎",
        "tr_desc": "Blokları patlat, Ateş Modu 2X aç! Klasik Mod, 500 Macera bölümü ve 5 lüks tema!",
        "en_desc": "Blast blocks, trigger Fever 2X combos, master Classic & 500 offline Adventure levels!",
        "url": "https://play.google.com/store/apps/details?id=com.bilwin.krystora",
    },
]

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
    "ja": "日本語",
    "ko": "한국어",
    "th": "ไทย",
    "vi": "Tiếng Việt",
    "pl": "Polski",
}

RTL_LANGS: set[str] = {"ar"}

# Languages with 100% full-body native editorial localization (zero language mismatch)
INDEXED_LANGS: dict[str, str] = {
    "en": "English",
    "tr": "Türkçe",
}

# 100% client-side, zero-upload, copyright-safe production & engineering tools
ADSENSE_SAFE_TOOLS: tuple[str, ...] = (
    "studio_3d",
    "rigger_3d",
    "pdf_to_excel",
    "pdf_tools",
    "fee_calc",
    "ai_cost_calc",
    "loan_calc",
    "overtime_calc",
    "crypto_dca",
    "quick_calc",
    "safe_zone",
    "image_resizer",
    "srt_fixer",
    "char_counter",
    "wa_qr",
    "fonts",
)

# Server-side media extraction routes kept HTTP 200 for existing YouTube/external links,
# but isolated via noindex,nofollow + zero AdSense scripts + excluded from sitemap/nav/footer.
ISOLATED_MEDIA_TOOLS: set[str] = {
    "video",
    "tiktok",
    "bluesky",
    "threads",
    "rednote",
    "kick",
    "instagram",
    "twitter",
    "reddit",
    "pinterest",
    "mp3",
    "thumbnail",
    "transcript",
}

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
    "transcript": {"slug": "transcript", "icon": "📝", "badge": "TXT & SRT"},
    "safe_zone": {"slug": "safe-zone", "icon": "📱", "badge": "TikTok/Reels"},
    "fonts": {"slug": "fonts", "icon": "✨", "badge": "Bio & Text"},
    "char_counter": {"slug": "char-counter", "icon": "🔢", "badge": "Limits"},
    "image_resizer": {"slug": "image-resizer", "icon": "🖼️", "badge": "<2MB / HD"},
    "wa_qr": {"slug": "wa-qr", "icon": "📲", "badge": "wa.me & QR"},
    "srt_fixer": {"slug": "srt-fixer", "icon": "⏱️", "badge": "Sync .SRT"},
    "studio_3d": {"slug": "3d-studio", "icon": "🧊", "badge": ".MESHY / 3MF / GLB"},
    "rigger_3d": {"slug": "3d-rigger", "icon": "🦴", "badge": "Auto-Rig / Mixamo"},
    "pdf_to_excel": {"slug": "pdf-to-excel", "icon": "📊", "badge": "PDF → Excel/CSV"},
    "fee_calc": {"slug": "fee-calculator", "icon": "💳", "badge": "Stripe / Etsy"},
    "ai_cost_calc": {"slug": "ai-cost-calculator", "icon": "🤖", "badge": "LLM & VRAM"},
    "pdf_tools": {"slug": "pdf-tools", "icon": "📄", "badge": "Merge & JPG→PDF"},
    "overtime_calc": {"slug": "overtime-calculator", "icon": "💼", "badge": "Mesai / Pay"},
    "loan_calc": {"slug": "loan-calculator", "icon": "🏠", "badge": "Loan & Rent"},
    "crypto_dca": {"slug": "crypto-dca", "icon": "📈", "badge": "DCA & ROI"},
    "quick_calc": {"slug": "quick-calc", "icon": "🧮", "badge": "% / KDV / Pass"},
}

SLUG_TO_TOOL: dict[str, str] = {meta["slug"]: key for key, meta in TOOLS.items() if meta["slug"]}
