from __future__ import annotations

import hashlib
import json
import os
import tempfile
import time
from collections import Counter, OrderedDict, deque
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

_SESSION_TTL = 1800  # 30 dakika standart web oturumu (GA4 standardı)
_ACTIVE_WINDOW = 300  # Son 5 dakika = "Şu an sitede aktif"
_MAX_SESSIONS = 5000
_MAX_VISITORS = 10000
_STATE_FILE = Path(tempfile.gettempdir()) / "bilwin_live_analytics_v2.json"
_SALT = os.getenv("STATS_KEY", "bilwin2026") + "_anon_v2"

COUNTRY_NAMES_TR: dict[str, str] = {
    "US": "ABD",
    "TR": "Türkiye",
    "GB": "İngiltere",
    "DE": "Almanya",
    "CA": "Kanada",
    "FR": "Fransa",
    "NL": "Hollanda",
    "AU": "Avustralya",
    "IT": "İtalya",
    "ES": "İspanya",
    "PL": "Polonya",
    "BR": "Brezilya",
    "IN": "Hindistan",
    "JP": "Japonya",
    "KR": "Güney Kore",
    "RU": "Rusya",
    "SE": "İsveç",
    "CH": "İsviçre",
    "IE": "İrlanda",
    "TW": "Tayvan",
    "SG": "Singapur",
    "TH": "Tayland",
    "VN": "Vietnam",
    "ID": "Endonezya",
    "MX": "Meksika",
    "AR": "Arjantin",
    "SA": "Suudi Arabistan",
    "AE": "BAE",
    "AZ": "Azerbaycan",
    "BE": "Belçika",
    "AT": "Avusturya",
    "NO": "Norveç",
    "DK": "Danimarka",
    "FI": "Finlandiya",
    "PT": "Portekiz",
    "RO": "Romanya",
    "UA": "Ukrayna",
    "CN": "Çin",
    "PK": "Pakistan",
    "PH": "Filipinler",
    "MY": "Malezya",
}


def country_flag(code: str) -> str:
    c = (code or "").upper().strip()
    if len(c) != 2 or not c.isalpha() or c == "XX":
        return "🌐"
    return chr(0x1F1E6 + ord(c[0]) - ord("A")) + chr(0x1F1E6 + ord(c[1]) - ord("A"))


def country_label(code: str) -> str:
    c = (code or "XX").upper().strip()
    if c in ("", "XX", "T1"):
        return "🌐 Bilinmeyen"
    name = COUNTRY_NAMES_TR.get(c, c)
    return f"{country_flag(c)} {name} ({c})"


def extract_country_from_headers(headers: Any) -> str:
    for h in ("cf-ipcountry", "x-country-code", "x-vercel-ip-country", "cloudfront-viewer-country"):
        val = (headers.get(h) or "").upper().strip()
        if len(val) == 2 and val.isalpha() and val not in ("XX", "T1"):
            return val
    return "XX"


def extract_client_ip(headers: Any, fallback_host: str = "") -> str:
    cf_ip = (headers.get("cf-connecting-ip") or "").strip()
    if cf_ip:
        return cf_ip
    xff = (headers.get("x-forwarded-for") or "").strip()
    if xff:
        return xff.split(",")[0].strip()
    return fallback_host or "0.0.0.0"


def anonymize_visitor(ip: str, ua: str) -> str:
    raw = f"{_SALT}|{ip}|{(ua or '')[:120]}".encode("utf-8", "ignore")
    return hashlib.sha256(raw).hexdigest()[:14]


def classify_bot_ua(ua: str) -> str | None:
    u = (ua or "").lower()
    if not u:
        return "Other Bot"
    if any(k in u for k in ("chatgpt-user", "oai-searchbot", "gptbot", "openai")):
        return "ChatGPT / OpenAI"
    if any(k in u for k in ("google-extended", "googleother", "googlebot", "adsbot-google", "apis-google", "mediapartners-google")):
        return "Google / Gemini"
    if any(k in u for k in ("bingbot", "bingpreview", "adidxbot", "msnbot")):
        return "Bing / Copilot"
    if "perplexity" in u:
        return "Perplexity AI"
    if any(k in u for k in ("claudebot", "claude-web", "anthropic")):
        return "Claude AI"
    if "applebot" in u:
        return "AppleBot"
    if any(k in u for k in ("redditbot",)):
        return "Reddit Bot"
    if any(k in u for k in ("facebookexternalhit", "meta-externalagent", "facebot")):
        return "Meta / Facebook Bot"
    if any(k in u for k in ("twitterbot", "telegrambot", "whatsapp", "discordbot", "slackbot", "linkedinbot")):
        return "Social Link Preview"
    if any(
        k in u
        for k in (
            "bot",
            "crawler",
            "spider",
            "curl",
            "wget",
            "python-httpx",
            "python-requests",
            "aiohttp",
            "go-http-client",
            "axios",
            "node-fetch",
            "headlesschrome",
            "phantomjs",
            "playwright",
            "puppeteer",
            "uptimerobot",
            "cron-job",
            "render/",
            "semrush",
            "ahrefs",
            "mj12bot",
            "dotbot",
            "bytespider",
            "petalbot",
            "yandex",
            "baiduspider",
            "duckassist",
        )
    ):
        return "Scraper / Health Bot"
    return None


def normalize_source(referer: str, query_str: str = "") -> str:
    if query_str:
        qs = parse_qs(query_str.lstrip("?"))
        utm = (qs.get("utm_source") or [""])[0].strip().lower()
        if utm:
            if "chatgpt" in utm or "openai" in utm:
                return "chatgpt.com"
            if "reddit" in utm:
                return "reddit.com"
            if "meta" in utm or "fb" in utm or "ig" in utm or "instagram" in utm:
                return f"meta ({utm})"
            return utm[:40]
        if "fbclid" in qs:
            return "facebook / instagram"
        if "gclid" in qs:
            return "google ads"

    if not referer:
        return "Direct"
    try:
        host = (urlparse(referer).netloc or "").lower().strip()
    except Exception:
        return "Direct"
    if not host or "bilwinapps.com" in host:
        return "Direct"
    if host.startswith("www."):
        host = host[4:]
    if "reddit.com" in host or host == "redd.it":
        return "reddit.com"
    if "chatgpt.com" in host or "openai.com" in host:
        return "chatgpt.com"
    if "gemini.google.com" in host:
        return "gemini.google.com"
    if "perplexity.ai" in host:
        return "perplexity.ai"
    if "google." in host:
        return "google (organik)"
    if "bing.com" in host:
        return "bing.com"
    if host in ("t.co", "x.com", "twitter.com"):
        return "x.com (twitter)"
    if "tiktok.com" in host:
        return "tiktok.com"
    if "facebook.com" in host or "fb.com" in host:
        return "facebook.com"
    if "instagram.com" in host:
        return "instagram.com"
    if "youtube.com" in host or "youtu.be" in host:
        return "youtube.com"
    return host[:48]


def _fmt_duration(seconds: int) -> str:
    s = max(0, int(seconds))
    if s < 60:
        return f"{s} sn"
    m, rem = divmod(s, 60)
    if m < 60:
        return f"{m} dk {rem} sn" if rem else f"{m} dk"
    h, rem_m = divmod(m, 60)
    return f"{h} sa {rem_m} dk"


class LiveAnalytics:
    def __init__(self) -> None:
        self.started_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        self.started_ts = time.time()

        # Doğrulanmış gerçek tarayıcı oturumları (/api/pulse JS beacon ile — AdBlock takılmaz, sahte bot giremez)
        self.sessions: OrderedDict[str, dict[str, Any]] = OrderedDict()
        # Tekil ziyaretçiler: vhash -> {"country": str, "first_ts": float, "last_ts": float}
        self.visitors: OrderedDict[str, dict[str, Any]] = OrderedDict()
        self.human_pageviews_total = 0
        self.foreign_pageviews_total = 0
        self.human_pages_all: Counter[str] = Counter()
        self.human_pages_foreign: Counter[str] = Counter()
        self.owner_ignored_hits = 0
        self.webdriver_ignored_hits = 0

        # Sunucu tarafı aksiyon & AI bot sayaçları
        self.raw_html_hits = 0
        self.total_fetches = 0
        self.total_downloads = 0
        self.modes: Counter[str] = Counter()
        self.bot_counts: Counter[str] = Counter()
        self.recent_bots: deque[dict[str, str]] = deque(maxlen=25)

        self._last_save_ts = 0.0
        self._load_checkpoint()

    def _load_checkpoint(self) -> None:
        try:
            if not _STATE_FILE.exists():
                return
            data = json.loads(_STATE_FILE.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                return
            self.started_at = data.get("started_at", self.started_at)
            self.human_pageviews_total = int(data.get("human_pageviews_total", 0))
            self.foreign_pageviews_total = int(data.get("foreign_pageviews_total", 0))
            self.owner_ignored_hits = int(data.get("owner_ignored_hits", 0))
            self.webdriver_ignored_hits = int(data.get("webdriver_ignored_hits", 0))
            self.raw_html_hits = int(data.get("raw_html_hits", 0))
            self.total_fetches = int(data.get("total_fetches", 0))
            self.total_downloads = int(data.get("total_downloads", 0))
            self.human_pages_all.update(data.get("human_pages_all", {}))
            self.human_pages_foreign.update(data.get("human_pages_foreign", {}))
            self.modes.update(data.get("modes", {}))
            self.bot_counts.update(data.get("bot_counts", {}))
            for k, v in data.get("visitors", []):
                self.visitors[k] = v
            for k, v in data.get("sessions", []):
                self.sessions[k] = v
            for row in data.get("recent_bots", []):
                self.recent_bots.append(row)
        except Exception:
            pass

    def _maybe_save_checkpoint(self, force: bool = False) -> None:
        now = time.time()
        if not force and (now - self._last_save_ts) < 20.0:
            return
        self._last_save_ts = now
        try:
            payload = {
                "started_at": self.started_at,
                "human_pageviews_total": self.human_pageviews_total,
                "foreign_pageviews_total": self.foreign_pageviews_total,
                "owner_ignored_hits": self.owner_ignored_hits,
                "webdriver_ignored_hits": self.webdriver_ignored_hits,
                "raw_html_hits": self.raw_html_hits,
                "total_fetches": self.total_fetches,
                "total_downloads": self.total_downloads,
                "human_pages_all": dict(self.human_pages_all.most_common(60)),
                "human_pages_foreign": dict(self.human_pages_foreign.most_common(60)),
                "modes": dict(self.modes),
                "bot_counts": dict(self.bot_counts),
                "visitors": list(self.visitors.items())[-2000:],
                "sessions": list(self.sessions.items())[-1500:],
                "recent_bots": list(self.recent_bots),
            }
            tmp_path = _STATE_FILE.with_suffix(".tmp")
            tmp_path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
            tmp_path.replace(_STATE_FILE)
        except Exception:
            pass

    def record_pageview(self, path: str, referer: str, ua: str, country: str = "XX") -> None:
        bot_kind = classify_bot_ua(ua)
        if bot_kind:
            self.bot_counts[bot_kind] += 1
            if bot_kind != "Scraper / Health Bot":
                self.recent_bots.appendleft(
                    {
                        "time": datetime.now(timezone.utc).strftime("%H:%M:%S UTC"),
                        "bot": bot_kind,
                        "path": path[:80],
                        "country": country,
                    }
                )
            return
        self.raw_html_hits += 1

    def record_pulse(
        self,
        *,
        ip: str,
        ua: str,
        country: str,
        path: str,
        query: str,
        referer: str,
        client_sid: str,
        event: str,
        duration_sec: int,
        is_webdriver: bool,
        is_owner: bool,
        browser_lang: str,
    ) -> None:
        if is_owner:
            self.owner_ignored_hits += 1
            return
        if is_webdriver or classify_bot_ua(ua) is not None:
            self.webdriver_ignored_hits += 1
            return

        clean_path = (path or "/").strip()[:100]
        if clean_path.startswith(("/admin", "/api", "/health", "/ads.txt")):
            return

        now = time.time()
        vhash = anonymize_visitor(ip, ua)
        cc = (country or "XX").upper().strip()
        if len(cc) != 2 or not cc.isalpha():
            cc = "XX"

        # Tekil ziyaretçi kaydı
        if vhash in self.visitors:
            self.visitors[vhash]["last_ts"] = now
            if cc != "XX":
                self.visitors[vhash]["country"] = cc
            self.visitors.move_to_end(vhash)
        else:
            self.visitors[vhash] = {"country": cc, "first_ts": now, "last_ts": now}
            while len(self.visitors) > _MAX_VISITORS:
                self.visitors.popitem(last=False)

        # 30 dakikalık gerçek oturum anahtarı
        safe_sid = "".join(ch for ch in (client_sid or "") if ch.isalnum())[:20] or "s0"
        skey = f"{vhash}:{safe_sid}"
        sess = self.sessions.get(skey)
        if sess and (now - float(sess.get("last_ts", 0))) > _SESSION_TTL:
            # 30 dk hareketsizlikten sonra yeni oturum başlat
            skey = f"{vhash}:{int(now)}"
            sess = None

        ua_low = (ua or "").lower()
        device = "Mobile" if any(m in ua_low for m in ("mobile", "android", "iphone", "ipad")) else "Desktop"
        dur_clamped = max(0, min(int(duration_sec or 0), 7200))

        if sess is None:
            src = normalize_source(referer, query)
            sess = {
                "vhash": vhash,
                "country": cc,
                "device": device,
                "lang": (browser_lang or "")[:12],
                "source": src,
                "entry_path": clean_path,
                "last_path": clean_path,
                "pageviews": 1,
                "engaged": dur_clamped >= 10,
                "duration_sec": dur_clamped,
                "first_ts": now,
                "last_ts": now,
            }
            self.sessions[skey] = sess
            while len(self.sessions) > _MAX_SESSIONS:
                self.sessions.popitem(last=False)
            self.human_pageviews_total += 1
            self.human_pages_all[clean_path] += 1
            if cc != "TR":
                self.foreign_pageviews_total += 1
                self.human_pages_foreign[clean_path] += 1
        else:
            sess["last_ts"] = now
            if cc != "XX":
                sess["country"] = cc
            if event == "pv":
                sess["pageviews"] = int(sess.get("pageviews", 1)) + 1
                sess["last_path"] = clean_path
                if sess["pageviews"] >= 2:
                    sess["engaged"] = True
                if sess.get("source") == "Direct":
                    candidate_src = normalize_source(referer, query)
                    if candidate_src != "Direct":
                        sess["source"] = candidate_src
                self.human_pageviews_total += 1
                self.human_pages_all[clean_path] += 1
                if sess["country"] != "TR":
                    self.foreign_pageviews_total += 1
                    self.human_pages_foreign[clean_path] += 1
            else:
                # Heartbeat / engagement / tool action
                prev_dur = int(sess.get("duration_sec", 0))
                wall_elapsed = int(now - float(sess.get("first_ts", now)))
                sess["duration_sec"] = max(prev_dur, min(dur_clamped, wall_elapsed + 15))
                if sess["duration_sec"] >= 10 or event in ("eng", "act"):
                    sess["engaged"] = True
            self.sessions.move_to_end(skey)

        self._maybe_save_checkpoint()

    def record_fetch(self, mode: str) -> None:
        self.total_fetches += 1
        self.modes[mode] += 1
        self._maybe_save_checkpoint()

    def record_download(self) -> None:
        self.total_downloads += 1
        self._maybe_save_checkpoint()

    def snapshot(self) -> dict[str, Any]:
        now = time.time()

        all_vhashes: set[str] = set()
        foreign_vhashes: set[str] = set()
        tr_vhashes: set[str] = set()

        human_sessions = 0
        human_engaged = 0
        human_active_5m = 0

        foreign_sessions = 0
        foreign_engaged = 0
        foreign_active_5m = 0

        tr_sessions = 0
        tr_engaged = 0

        country_visitors: dict[str, set[str]] = {}
        country_sessions: Counter[str] = Counter()
        country_engaged: Counter[str] = Counter()
        country_pvs: Counter[str] = Counter()

        sources_all: Counter[str] = Counter()
        sources_foreign: Counter[str] = Counter()

        recent_sessions: list[dict[str, Any]] = []

        # Oturumları en yeniden en eskiye tara
        for _skey, s in reversed(list(self.sessions.items())):
            cc = s.get("country", "XX")
            vh = s.get("vhash", "")
            pvs = int(s.get("pageviews", 1))
            eng = bool(s.get("engaged", False))
            last_ts = float(s.get("last_ts", 0))
            first_ts = float(s.get("first_ts", last_ts))
            dur = max(int(s.get("duration_sec", 0)), int(last_ts - first_ts) if pvs > 1 else 0)
            is_active = (now - last_ts) <= _ACTIVE_WINDOW
            src = s.get("source", "Direct")

            human_sessions += 1
            all_vhashes.add(vh)
            if eng:
                human_engaged += 1
            if is_active:
                human_active_5m += 1

            country_visitors.setdefault(cc, set()).add(vh)
            country_sessions[cc] += 1
            if eng:
                country_engaged[cc] += 1
            country_pvs[cc] += pvs
            sources_all[src] += 1

            if cc == "TR":
                tr_sessions += 1
                tr_vhashes.add(vh)
                if eng:
                    tr_engaged += 1
            else:
                foreign_sessions += 1
                foreign_vhashes.add(vh)
                sources_foreign[src] += 1
                if eng:
                    foreign_engaged += 1
                if is_active:
                    foreign_active_5m += 1

            if len(recent_sessions) < 50:
                recent_sessions.append(
                    {
                        "time": datetime.fromtimestamp(last_ts, tz=timezone.utc).strftime("%H:%M:%S UTC"),
                        "country_code": cc,
                        "country": country_label(cc),
                        "is_tr": cc == "TR",
                        "is_active": is_active,
                        "device": s.get("device", "Desktop"),
                        "source": src,
                        "entry_path": s.get("entry_path", "/"),
                        "last_path": s.get("last_path", "/"),
                        "pageviews": pvs,
                        "engaged": eng,
                        "duration": _fmt_duration(dur),
                    }
                )

        countries_table = [
            {
                "code": cc,
                "label": country_label(cc),
                "is_tr": cc == "TR",
                "visitors": len(country_visitors.get(cc, set())),
                "sessions": cnt,
                "engaged": country_engaged[cc],
                "pageviews": country_pvs[cc],
            }
            for cc, cnt in country_sessions.most_common(30)
        ]

        return {
            "started_at": self.started_at,
            # Türkiye Hariç (Yurt Dışı Net Gerçek İnsan)
            "foreign_unique_visitors": len(foreign_vhashes),
            "foreign_sessions": foreign_sessions,
            "foreign_engaged_sessions": foreign_engaged,
            "foreign_pageviews": self.foreign_pageviews_total,
            "foreign_active_5m": foreign_active_5m,
            # Toplam Gerçek İnsan (AdBlock Dahil, Bot & Sahip Cihazı Hariç)
            "human_unique_visitors": len(all_vhashes),
            "human_sessions": human_sessions,
            "human_engaged_sessions": human_engaged,
            "human_pageviews": self.human_pageviews_total,
            "human_active_5m": human_active_5m,
            # Türkiye İçi (Sahip Cihazı Hariç)
            "tr_unique_visitors": len(tr_vhashes),
            "tr_sessions": tr_sessions,
            "tr_engaged_sessions": tr_engaged,
            # Geriye dönük uyumluluk & araç aksiyonları
            "total_pageviews": self.human_pageviews_total,
            "raw_html_hits": self.raw_html_hits,
            "total_fetches": self.total_fetches,
            "total_downloads": self.total_downloads,
            "owner_ignored_hits": self.owner_ignored_hits,
            "webdriver_ignored_hits": self.webdriver_ignored_hits,
            # Tablolar
            "countries": countries_table,
            "sources_foreign": sources_foreign.most_common(15),
            "sources_all": sources_all.most_common(15),
            "top_pages_foreign": self.human_pages_foreign.most_common(15),
            "top_pages": self.human_pages_all.most_common(15),
            "top_modes": self.modes.most_common(10),
            "bot_counts": self.bot_counts.most_common(12),
            "recent_bots": list(self.recent_bots),
            "recent_sessions": recent_sessions,
        }


analytics = LiveAnalytics()
