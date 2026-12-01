#!/usr/bin/env python3
"""Validate target YAML/JSON and the five output files, entirely offline.

Usage: python scripts/validate_artifacts.py --target target.yaml --outputs results/
Either option may also be used alone. This checks format, not scientific truth.
"""
import argparse
import json
from pathlib import Path
import re
import sys

import yaml
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

SCHEMAS = Path(__file__).resolve().parents[1] / "skill" / "schemas"
REGISTRY = Registry().with_resources(
    (path.as_uri(), Resource.from_contents(json.loads(path.read_text(encoding="utf-8"))))
    for path in SCHEMAS.glob("*.schema.json")
)
OUTPUTS = (
    "target_profile.json", "evidence_table.json", "ranked_templates.json",
    "modeling_constraints.md", "final_report.md",
)


def load_document(path):
    path = Path(path)
    text = path.read_text(encoding="utf-8")
    return json.loads(text) if path.suffix.lower() == ".json" else yaml.safe_load(text)


def schema_errors(data, schema_name, label):
    validator = Draft202012Validator(
        {"$ref": (SCHEMAS / schema_name).as_uri()}, registry=REGISTRY
    )
    return [
        f"{label}{''.join('[' + str(p) + ']' for p in error.path)}: {error.message}"
        for error in validator.iter_errors(data)
    ]


def validate_target(target):
    errors = schema_errors(target, "target_profile.schema.json", "target_profile")
    if not isinstance(target, dict):
        return errors
    for field in ("target_id", "raw_name", "raw_organism", "method"):
        if isinstance(target.get(field), str) and not target[field].strip():
            errors.append(f"target_profile[{field}]: must not be blank; use unknown if unavailable")
    sequence = target.get("sequence")
    if isinstance(sequence, str):
        sequence = re.sub(r"\s+", "", sequence).upper()
        alphabet = "ACGUTRYSWKMBDHVN" if target.get("sequence_type") in ("RNA", "DNA", "hybrid") else "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        invalid = sorted(set(sequence) - set(alphabet))
        if invalid or not sequence:
            errors.append(f"target_profile[sequence]: empty or invalid residue symbols {invalid}")
        if len(sequence) != target.get("sequence_length"):
            errors.append(f"target_profile[sequence_length]: declared {target.get('sequence_length')}, observed {len(sequence)}")
    return errors


def validate_outputs(directory):
    directory = Path(directory)
    errors, documents = [], {}
    for name in OUTPUTS:
        path = directory / name
        try:
            text = path.read_text(encoding="utf-8")
            if not text.strip():
                errors.append(f"{name}: empty file")
            elif path.suffix == ".json":
                documents[name] = json.loads(text)
        except (OSError, ValueError) as exc:
            errors.append(f"{name}: {exc}")
    if "target_profile.json" in documents:
        errors.extend(validate_target(documents["target_profile.json"]))
    for name, schema in (("evidence_table.json", "evidence_table.schema.json"), ("ranked_templates.json", "ranked_templates.schema.json")):
        if name in documents:
            errors.extend(schema_errors(documents[name], schema, name))
    profile = documents.get("target_profile.json")
    if isinstance(profile, dict):
        expected = profile.get("target_id")
        ranking = documents.get("ranked_templates.json")
        if isinstance(ranking, dict) and ranking.get("target_id") != expected:
            errors.append("ranked_templates.json[target_id]: differs from target_profile")
        evidence = documents.get("evidence_table.json")
        if isinstance(evidence, list):
            for i, item in enumerate(evidence):
                if isinstance(item, dict) and item.get("target_id") != expected:
                    errors.append(f"evidence_table.json[{i}][target_id]: differs from target_profile")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, help="Input YAML or JSON profile (sequence field without FASTA headers)")
    parser.add_argument("--outputs", type=Path, help="Directory containing the five deliverables")
    args = parser.parse_args()
    if args.target is None and args.outputs is None:
        parser.error("provide --target and/or --outputs")
    errors = []
    if args.target is not None:
        try:
            errors.extend(validate_target(load_document(args.target)))
        except (OSError, ValueError, yaml.YAMLError) as exc:
            errors.append(f"{args.target}: {exc}")
    if args.outputs is not None:
        errors.extend(validate_outputs(args.outputs))
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("PASS: format, sequence length and requested file checks (scientific claims not verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
