from collections import Counter, deque
from datetime import datetime, timezone
from typing import Any
from urllib.parse import urlparse


class LiveAnalytics:
    def __init__(self) -> None:
        self.started_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        self.total_pageviews = 0
        self.total_fetches = 0
        self.total_downloads = 0
        self.pages: Counter[str] = Counter()
        self.referrers: Counter[str] = Counter()
        self.modes: Counter[str] = Counter()
        self.recent: deque[dict[str, str]] = deque(maxlen=40)

    def record_pageview(self, path: str, referer: str, ua: str) -> None:
        ua_low = (ua or "").lower()
        # Sağlık kontrollerini ve bilinen botları ayır
        if any(b in ua_low for b in ("bot", "crawler", "spider", "curl", "cron-job", "uptimerobot")):
            return
        self.total_pageviews += 1
        self.pages[path] += 1
        ref_host = "Direct"
        if referer:
            parsed = urlparse(referer)
            if parsed.netloc:
                ref_host = parsed.netloc
        self.referrers[ref_host] += 1
        self.recent.appendleft(
            {
                "time": datetime.now(timezone.utc).strftime("%H:%M:%S UTC"),
                "path": path,
                "referer": ref_host,
                "device": "Mobile" if any(m in ua_low for m in ("mobile", "android", "iphone")) else "Desktop",
            }
        )

    def record_fetch(self, mode: str) -> None:
        self.total_fetches += 1
        self.modes[mode] += 1

    def record_download(self) -> None:
        self.total_downloads += 1

    def snapshot(self) -> dict[str, Any]:
        return {
            "started_at": self.started_at,
            "total_pageviews": self.total_pageviews,
            "total_fetches": self.total_fetches,
            "total_downloads": self.total_downloads,
            "top_pages": self.pages.most_common(15),
            "top_referrers": self.referrers.most_common(10),
            "top_modes": self.modes.most_common(10),
            "recent": list(self.recent),
        }


analytics = LiveAnalytics()
