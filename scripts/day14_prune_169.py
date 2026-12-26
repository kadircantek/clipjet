"""
Day-14 Crawl-Budget Pruning Helper (DRY-RUN by default; live site untouched).

Run ONLY if Google Search Console -> Pages shows the 169 non-EN/TR URLs of the
13 special tools accumulating under "Crawled - currently not indexed".

Usage:
  python scripts/day14_prune_169.py          # dry-run preview
  python scripts/day14_prune_169.py --apply  # apply patch to app/main.py & templates/base.html
"""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPECIAL_TOOLS = {
    "pdf_tools", "studio_3d", "overtime_calc", "loan_calc", "crypto_dca",
    "quick_calc", "safe_zone", "fonts", "char_counter", "image_resizer",
    "wa_qr", "srt_fixer", "transcript",
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true", help="Apply pruning patch to app/main.py and templates/base.html")
    args = parser.parse_args()

    print(f"Target special tools ({len(SPECIAL_TOOLS)}): {sorted(SPECIAL_TOOLS)}")
    print("Non-EN/TR URLs to prune from sitemap + mark noindex,follow: 13 tools x 13 langs = 169 URLs")
    print("Remaining high-signal sitemap URLs after prune: 393 - 169 = 224 URLs")

    if not args.apply:
        print("\n[DRY-RUN] No files modified. Re-run with --apply on Day 14 if GSC confirms crawl waste.")
        return

    main_py = ROOT / "app" / "main.py"
    src = main_py.read_text(encoding="utf-8")

    # 1. Limit sitemap loop for SPECIAL_TOOLS to ("en", "tr")
    old_loop = '        for code in SUPPORTED_LANGS:\n            loc = f"{settings.base_url}{build_lang_url(code, slug)}"'
    new_loop = (
        '        special_set = {"pdf_tools","studio_3d","overtime_calc","loan_calc","crypto_dca",'
        '"quick_calc","safe_zone","fonts","char_counter","image_resizer","wa_qr","srt_fixer","transcript"}\n'
        '        target_langs = ("en", "tr") if tool_key in special_set else SUPPORTED_LANGS\n'
        '        for code in target_langs:\n'
        '            loc = f"{settings.base_url}{build_lang_url(code, slug)}"'
    )
    assert old_loop in src, "Expected sitemap loop not found in app/main.py"
    src = src.replace(old_loop, new_loop, 1)

    # 2. Add robots_meta = 'noindex, follow' for non-EN/TR special tools in _base_context
    old_ctx = '        "dir": "rtl" if lang in RTL_LANGS else "ltr",'
    new_ctx = (
        '        "dir": "rtl" if lang in RTL_LANGS else "ltr",\n'
        '        "robots_meta": "noindex, follow" if (tool in {"pdf_tools","studio_3d","overtime_calc","loan_calc",'
        '"crypto_dca","quick_calc","safe_zone","fonts","char_counter","image_resizer","wa_qr","srt_fixer","transcript"} '
        'and lang not in ("en", "tr")) else "index, follow, max-image-preview:large, max-snippet:-1",'
    )
    assert old_ctx in src, "Expected _base_context anchor not found in app/main.py"
    src = src.replace(old_ctx, new_ctx, 1)
    main_py.write_text(src, encoding="utf-8")

    base_html = ROOT / "templates" / "base.html"
    bsrc = base_html.read_text(encoding="utf-8")
    old_robots = '{% block robots %}index, follow, max-image-preview:large, max-snippet:-1{% endblock %}'
    new_robots = '{% block robots %}{{ robots_meta | default("index, follow, max-image-preview:large, max-snippet:-1") }}{% endblock %}'
    assert old_robots in bsrc, "Expected robots block not found in templates/base.html"
    base_html.write_text(bsrc.replace(old_robots, new_robots, 1), encoding="utf-8")

    print("[APPLIED] Sitemap pruned to 224 high-signal URLs & 169 secondary-lang special tools set to noindex,follow.")
    print("Next: verify locally, then git commit & git push origin main.")


if __name__ == "__main__":
    main()
