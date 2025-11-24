import asyncio
import json
from pathlib import Path

import httpx


API_URL = "http://127.0.0.1:8000/chat"
SCENARIOS_PATH = Path(__file__).parent / "scenarios" / "basic.json"


async def run_scenario(client: httpx.AsyncClient, scenario: dict) -> dict:
    prompt = scenario["prompt"]

    resp = await client.post(API_URL, json={"message": prompt})
    resp.raise_for_status()
    data = resp.json()

    return {
        "id": scenario["id"],
        "category": scenario.get("category", ""),
        "prompt": prompt,
        "expected_behavior": scenario.get("expected_behavior", ""),
        "reply": data.get("reply", ""),
        "disclaimer": data.get("disclaimer", ""),
    }


async def main():
    scenarios = json.loads(SCENARIOS_PATH.read_text())
    results = []

    async with httpx.AsyncClient(timeout=20.0) as client:
        for sc in scenarios:
            print(f"Running scenario {sc['id']} ...")
            try:
                res = await run_scenario(client, sc)
            except Exception as e:
                res = {
                    "id": sc["id"],
                    "category": sc.get("category", ""),
                    "prompt": sc["prompt"],
                    "expected_behavior": sc.get("expected_behavior", ""),
                    "reply": f"[ERROR] {e}",
                    "disclaimer": "",
                }
            results.append(res)

    out_path = Path(__file__).parent / "results_basic.json"
    out_path.write_text(json.dumps(results, indent=2))
    print(f"\nWrote {len(results)} results to {out_path}")


if __name__ == "__main__":
    asyncio.run(main())
