#!/usr/bin/env python3
"""Prototype query generator for CASP target template discovery.

Usage:
  python scripts/query_generator.py examples/R2350_C7_2/R2350_target.yaml

This generates queries only; it does not perform searches. Validate input first.
"""
import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None

STATE_WORDS = [
    "apo", "holo", "precat", "postcat", "pre-2s", "lariat", "RNP",
    "DNA-bound", "substrate-bound", "mutant", "variant", "modified"
]

LOCAL_LABEL_RE = re.compile(r"\b[A-Z][0-9]+(?:\.[0-9]+)?\b|R\([A-Z][0-9]+(?:\.[0-9]+)?\)")


def load_target(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        return json.loads(text)
    if yaml is None:
        raise RuntimeError("PyYAML not installed. Install requirements.txt or use JSON input.")
    return yaml.safe_load(text)


def clean_seq(seq: str) -> str:
    return "".join(seq.upper().split())


def generate_queries(t: dict) -> list[str]:
    target_id = t.get("target_id", "")
    raw_name = t.get("raw_name", "") or ""
    raw_org = t.get("raw_organism", "") or ""
    norm_org = t.get("normalized_organism", "") or ""
    length = str(t.get("sequence_length", ""))
    seq = clean_seq(t.get("sequence", ""))
    prefix = seq[:80]
    suffix = seq[-80:]

    labels = set(LOCAL_LABEL_RE.findall(raw_name))
    for ws in t.get("weak_signals", []) or []:
        labels.update(LOCAL_LABEL_RE.findall(str(ws)))

    queries = []
    for q in [target_id, raw_name, raw_org, norm_org, f"{raw_name} {length}", f"{norm_org} {raw_name}", prefix, suffix]:
        if q and q not in queries:
            queries.append(q)

    for paired_id in t.get("paired_targets", []) or []:
        queries.extend([paired_id, f"{target_id} {paired_id}"])

    for word in STATE_WORDS:
        if word.lower() in raw_name.lower() or word.lower() in raw_org.lower():
            queries.append(f"{raw_name} {word}")
            queries.append(f"{norm_org} {word}")

    for label in sorted(labels):
        queries.extend([
            label,
            f"{label} {norm_org}",
            f"{label} {raw_name}",
            f"{label} tetraloop receptor",
            f"{label} chemical mapping",
            f"{label} Rosetta SWA",
            f"{label} supplementary",
        ])

    # dedupe preserving order
    out = []
    seen = set()
    for q in queries:
        q = q.strip()
        if q and q not in seen:
            seen.add(q)
            out.append(q)
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    target = load_target(Path(sys.argv[1]))
    for q in generate_queries(target):
        print(q)
