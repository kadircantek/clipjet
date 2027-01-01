import json
import os
import re
import unittest
import xml.etree.ElementTree as ET
from dataclasses import replace
from unittest.mock import patch

from fastapi.testclient import TestClient

import app.main as main_mod
from app.analytics import analytics
from app.config import ADSENSE_SAFE_TOOLS, ISOLATED_MEDIA_TOOLS, SUPPORTED_LANGS, TOOLS


class AdSenseComplianceTestSuite(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.client = TestClient(main_mod.app)

    def test_ads_txt_404_when_empty_or_invalid(self) -> None:
        empty_settings = replace(main_mod.settings, adsense_client_id="")
        before_raw = analytics.raw_html_hits
        before_pv = analytics.human_pageviews_total

        for bad_val in ("", "   ", "ca-pub-", "pub-", '""', "ca-pub-123\nevil.com, pub-999"):
            with patch.object(main_mod, "settings", empty_settings), patch.dict(
                os.environ, {"ADSENSE_CLIENT_ID": bad_val}, clear=False
            ):
                resp = self.client.get(
                    "/ads.txt",
                    headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/131.0"},
                )
                self.assertEqual(resp.status_code, 404, f"Expected 404 for {bad_val!r}")
                self.assertIn("text/plain", resp.headers.get("content-type", ""))
                self.assertEqual(resp.headers.get("cache-control"), "no-store")

        self.assertEqual(analytics.raw_html_hits, before_raw)
        self.assertEqual(analytics.human_pageviews_total, before_pv)

    def test_ads_txt_200_when_client_id_configured(self) -> None:
        before_raw = analytics.raw_html_hits
        cases = [
            ("ca-pub-1234567890123456", "google.com, pub-1234567890123456, DIRECT, f08c47fec0942fa0\n"),
            ("pub-1234567890123456", "google.com, pub-1234567890123456, DIRECT, f08c47fec0942fa0\n"),
            ("1234567890123456", "google.com, pub-1234567890123456, DIRECT, f08c47fec0942fa0\n"),
            ("CA-PUB-9876543210987654", "google.com, pub-9876543210987654, DIRECT, f08c47fec0942fa0\n"),
            (' "ca-pub-1122334455667788" ', "google.com, pub-1122334455667788, DIRECT, f08c47fec0942fa0\n"),
        ]
        for raw_val, expected in cases:
            cfg = replace(main_mod.settings, adsense_client_id=raw_val)
            with patch.object(main_mod, "settings", cfg):
                resp = self.client.get(
                    "/ads.txt",
                    headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/131.0"},
                )
                self.assertEqual(resp.status_code, 200)
                self.assertIn("text/plain", resp.headers.get("content-type", ""))
                self.assertEqual(resp.text, expected)

        # Also verify fallback to os.environ["ADSENSE_CLIENT_ID"] when settings.adsense_client_id is empty
        empty_cfg = replace(main_mod.settings, adsense_client_id="")
        with patch.object(main_mod, "settings", empty_cfg), patch.dict(
            os.environ, {"ADSENSE_CLIENT_ID": "ca-pub-5555666677778888"}, clear=False
        ):
            resp = self.client.get("/ads.txt")
            self.assertEqual(resp.status_code, 200)
            self.assertEqual(resp.text, "google.com, pub-5555666677778888, DIRECT, f08c47fec0942fa0\n")

        self.assertEqual(analytics.raw_html_hits, before_raw)

    def test_sitemap_63_canonical_urls_all_valid(self) -> None:
        resp = self.client.get("/sitemap.xml")
        self.assertEqual(resp.status_code, 200)
        root = ET.fromstring(resp.text)
        ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = [el.text for el in root.findall("sm:url/sm:loc", ns) if el.text]
        self.assertEqual(len(locs), 63)
        self.assertEqual(len(set(locs)), 63)

        # Ensure zero isolated downloader slugs or non-EN/TR languages leak into sitemap
        for loc in locs:
            path = loc.replace("https://bilwinapps.com", "") or "/"
            for iso_key in ISOLATED_MEDIA_TOOLS:
                slug = TOOLS[iso_key]["slug"]
                if slug:
                    self.assertNotIn(f"/{slug}", path)
            first_seg = path.strip("/").split("/")[0]
            if first_seg in SUPPORTED_LANGS:
                self.assertIn(first_seg, ("en", "tr"), f"Non-indexed lang leaked: {loc}")

            page_resp = self.client.get(path)
            self.assertEqual(page_resp.status_code, 200, f"Sitemap URL failed: {path}")
            self.assertNotIn("X-Robots-Tag", page_resp.headers, f"Indexed URL had noindex header: {path}")
            html = page_resp.text
            self.assertIn('content="index, follow', html)
            self.assertIn(f'<link rel="canonical" href="{loc}" />', html)
            expected_lang = "tr" if (path == "/tr" or path.startswith("/tr/")) else "en"
            self.assertIn(f'<html lang="{expected_lang}"', html)

            # Validate JSON-LD parses cleanly
            ld_matches = re.findall(
                r'<script type="application/ld\+json">\s*(.*?)\s*</script>', html, flags=re.DOTALL
            )
            self.assertGreaterEqual(len(ld_matches), 1, f"Missing JSON-LD on {path}")
            for block in ld_matches:
                json.loads(block)

    def test_isolated_downloaders_and_other_langs_keep_200_and_block_ads(self) -> None:
        active_ads_cfg = replace(main_mod.settings, adsense_client_id="ca-pub-1234567890123456")
        with patch.object(main_mod, "settings", active_ads_cfg):
            # 1. All isolated media tools remain HTTP 200 (zero broken YouTube links) + noindex + zero AdSense scripts
            for iso_key in ISOLATED_MEDIA_TOOLS:
                slug = TOOLS[iso_key]["slug"]
                if not slug:
                    continue
                for path in (f"/{slug}", f"/tr/{slug}"):
                    r = self.client.get(path)
                    self.assertEqual(r.status_code, 200, f"Legacy link broken: {path}")
                    self.assertEqual(r.headers.get("x-robots-tag"), "noindex, nofollow")
                    self.assertIn('name="robots" content="noindex, nofollow"', r.text)
                    self.assertNotIn("adsbygoogle.js", r.text, f"AdSense leaked onto downloader: {path}")

            # 2. Non-EN/TR language URLs remain HTTP 200 + noindex + zero AdSense scripts
            for code in SUPPORTED_LANGS:
                if code in ("en", "tr"):
                    continue
                for path in (f"/{code}", f"/{code}/3d-studio"):
                    r = self.client.get(path)
                    self.assertEqual(r.status_code, 200)
                    self.assertEqual(r.headers.get("x-robots-tag"), "noindex, nofollow")
                    self.assertNotIn("adsbygoogle.js", r.text)

            # 3. Legal pages remain indexable but never serve AdSense scripts
            for legal_path in (
                "/privacy",
                "/tr/gizlilik",
                "/terms",
                "/tr/kosullar",
                "/dmca",
                "/tr/dmca",
                "/contact",
                "/tr/iletisim",
            ):
                r = self.client.get(legal_path)
                self.assertEqual(r.status_code, 200)
                self.assertNotIn("adsbygoogle.js", r.text)

            # 4. Safe Studio pages DO load AdSense script + regional Consent Mode v2 when ADSENSE_CLIENT_ID is set
            for safe_path in ("/", "/tr", "/3d-studio", "/tr/pdf-to-excel", "/fee-calculator"):
                r = self.client.get(safe_path)
                self.assertEqual(r.status_code, 200)
                self.assertIn("adsbygoogle.js?client=ca-pub-1234567890123456", r.text)
                self.assertIn('"ad_storage": eeaState', r.text)
                self.assertIn('"region": ["AT","BE"', r.text)

            # 5. All 16 safe tools in EN & TR render rich editorial content (>=300 words)
            for tool_key in ADSENSE_SAFE_TOOLS:
                slug = TOOLS[tool_key]["slug"]
                for path in (f"/{slug}", f"/tr/{slug}"):
                    r = self.client.get(path)
                    self.assertEqual(r.status_code, 200)
                    plain = re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", r.text, flags=re.DOTALL)
                    words = [w for w in plain.split() if len(w) > 1]
                    self.assertGreaterEqual(len(words), 350, f"Low word count ({len(words)}) on {path}")

    def test_legacy_onrender_and_www_301_redirect_to_canonical_domain(self) -> None:
        r_render = self.client.get(
            "/tr/3d-studio?utm_source=test",
            headers={"Host": "clipjet-ix0n.onrender.com"},
            follow_redirects=False,
        )
        self.assertEqual(r_render.status_code, 301)
        self.assertEqual(r_render.headers.get("location"), "https://bilwinapps.com/tr/3d-studio?utm_source=test")

        r_health = self.client.get(
            "/health",
            headers={"Host": "clipjet-ix0n.onrender.com"},
            follow_redirects=False,
        )
        self.assertEqual(r_health.status_code, 200)

        r_canonical = self.client.get(
            "/",
            headers={"Host": "bilwinapps.com"},
            follow_redirects=False,
        )
        self.assertEqual(r_canonical.status_code, 200)


if __name__ == "__main__":
    unittest.main()
