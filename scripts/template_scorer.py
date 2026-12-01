#!/usr/bin/env python3
"""Display a supplied template ranking, sorted by confidence.

Input is a JSON file with candidate entries. This script prints a compact ranking.
Preserves the supplied tier and role; does not score or verify evidence.
"""
import json
import sys
from pathlib import Path


def tier_label(tier) -> str:
    return f"Tier {tier}" if isinstance(tier, int) else str(tier)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: template_scorer.py candidates.json")
        sys.exit(2)
    data = json.loads(Path(sys.argv[1]).read_text())
    candidates = data.get("ranked_templates", [])
    candidates = sorted(candidates, key=lambda x: x.get("confidence", 0), reverse=True)
    print(f"# Template ranking for {data.get('target_id', 'unknown')}\n")
    print("| Rank | Template | Tier | Confidence | Role | Recommended use |")
    print("|---:|---|---|---:|---|---|")
    for i, c in enumerate(candidates, 1):
        conf = float(c.get("confidence", 0))
        print(f"| {i} | {c.get('template_id','')} | {tier_label(c.get('tier', 'unassigned'))} | {conf:.2f} | {c.get('template_role','')} | {c.get('recommended_use','')} |")
