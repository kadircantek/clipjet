"""
Weekly Automated LLM API Pricing Updater (Zero-API-Key, 100% Free).

Fetches OpenRouter's public /api/v1/models directory, matches tracked models in
static/data/ai_pricing.json, sanity-checks per-1M token USD rates, and updates
the JSON file automatically for GitHub Actions -> Render auto-deploy.
"""
import datetime
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRICING_FILE = ROOT / "static" / "data" / "ai_pricing.json"
OPENROUTER_URL = "https://openrouter.ai/api/v1/models"


def fetch_openrouter_models() -> dict[str, tuple[float, float]]:
    req = urllib.request.Request(
        OPENROUTER_URL,
        headers={"User-Agent": "BilwinApps-PricingSync/1.0 (+https://bilwinapps.com)"},
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        payload = json.loads(resp.read().decode("utf-8"))

    rates: dict[str, tuple[float, float]] = {}
    for item in payload.get("data", []):
        mid = item.get("id")
        pricing = item.get("pricing") or {}
        try:
            inp = float(pricing.get("prompt", 0)) * 1_000_000
            out = float(pricing.get("completion", 0)) * 1_000_000
        except (TypeError, ValueError):
            continue
        if mid and 0.01 <= inp <= 250.0 and 0.02 <= out <= 500.0:
            rates[mid] = (round(inp, 3), round(out, 3))
    return rates


def main() -> None:
    data = json.loads(PRICING_FILE.read_text(encoding="utf-8"))
    live_rates = fetch_openrouter_models()
    updated_count = 0

    for model in data.get("models", []):
        for cand_id in model.get("openrouter_ids", []):
            if cand_id in live_rates:
                new_in, new_out = live_rates[cand_id]
                if (model["input_per_1m"], model["output_per_1m"]) != (new_in, new_out):
                    print(
                        f"[UPDATE] {model['name']} ({cand_id}): "
                        f"${model['input_per_1m']}/${model['output_per_1m']} -> ${new_in}/${new_out}"
                    )
                    model["input_per_1m"] = new_in
                    model["output_per_1m"] = new_out
                    updated_count += 1
                break

    today = datetime.date.today().isoformat()
    if updated_count > 0 or data.get("last_updated") != today:
        data["last_updated"] = today
        PRICING_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"[DONE] Synced {updated_count} price change(s); last_updated={today}")
    else:
        print("[NO-OP] All tracked LLM rates are already up to date.")


if __name__ == "__main__":
    main()
