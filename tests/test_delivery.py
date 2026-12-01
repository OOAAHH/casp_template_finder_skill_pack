"""Offline regression checks for the small delivery helpers."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import query_generator


class QueryTests(unittest.TestCase):
    def test_example_signals_are_strings(self):
        target = query_generator.load_target(ROOT / "examples/R2350_C7_2/R2350_target.yaml")
        self.assertTrue(all(isinstance(s, str) for s in target["weak_signals"]))

    def test_paired_target_is_searched(self):
        queries = query_generator.generate_queries({"target_id": "R2336", "paired_targets": ["R2337s0"]})
        self.assertIn("R2337s0", queries)
        self.assertIn("R2336 R2337s0", queries)

    def test_protein_sequence_is_not_truncated(self):
        queries = query_generator.generate_queries({"sequence_type": "protein", "sequence": "MKWVTFISLL FLFSSAYS"})
        self.assertIn("MKWVTFISLLFLFSSAYS", queries)

    def test_display_keeps_supplied_tier(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "ranking.json"
            path.write_text(json.dumps({"target_id": "demo", "ranked_templates": [{"template_id": "analog", "confidence": 0.99, "tier": 3, "template_role": "remote_mechanistic_analog"}]}))
            result = subprocess.run([sys.executable, str(ROOT / "scripts/template_scorer.py"), str(path)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("| Tier 3 |", result.stdout)


class ValidationTests(unittest.TestCase):
    def setUp(self):
        spec = importlib.util.find_spec("validate_artifacts")
        self.assertIsNotNone(spec, "scripts/validate_artifacts.py is required")
        import validate_artifacts
        self.validator = validate_artifacts
        self.target = {"target_id": "demo", "sequence_type": "RNA", "sequence_length": 4, "raw_name": "demo", "raw_organism": "unknown", "method": "unknown", "sequence": "AC GU", "weak_signals": []}

    def bundle(self, path):
        (path / "target_profile.json").write_text(json.dumps(self.target))
        (path / "evidence_table.json").write_text(json.dumps([{"evidence_id": "E1", "target_id": "demo", "type": "negative_finding", "source": "offline fixture", "claim": "No verified template in supplied evidence", "evidence_strength": "negative_finding"}]))
        (path / "ranked_templates.json").write_text(json.dumps({"target_id": "demo", "ranked_templates": [], "uncertainties": ["No direct template"]}))
        for name in ("modeling_constraints.md", "final_report.md"):
            (path / name).write_text("# demo\nOffline fixture; no verified template.\n")

    def test_input_lengths_and_schema(self):
        self.assertEqual(self.validator.validate_target(self.target), [])
        for update in ({"sequence_length": 5}, {"weak_signals": [{"method": "EM"}]}, {"sequence": "AC?U"}, {"sequence_type": "invalid"}):
            with self.subTest(update=update):
                self.assertTrue(self.validator.validate_target({**self.target, **update}))

    def test_empty_ranking_is_valid(self):
        with tempfile.TemporaryDirectory() as d:
            self.bundle(Path(d))
            self.assertEqual(self.validator.validate_outputs(Path(d)), [])

    def test_missing_and_empty_deliverables(self):
        for name in ("target_profile.json", "evidence_table.json", "ranked_templates.json", "modeling_constraints.md", "final_report.md"):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as d:
                path = Path(d)
                self.bundle(path)
                (path / name).write_text("")
                self.assertTrue(self.validator.validate_outputs(path))
                (path / name).unlink()
                self.assertTrue(self.validator.validate_outputs(path))

    def test_evidence_and_candidate_schemas_and_target_ids(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)
            self.bundle(path)
            evidence = json.loads((path / "evidence_table.json").read_text())
            evidence[0]["target_id"] = "other"
            evidence[0]["evidence_strength"] = "certain"
            (path / "evidence_table.json").write_text(json.dumps(evidence))
            (path / "ranked_templates.json").write_text(json.dumps({"target_id": "other", "ranked_templates": [{"template_id": "x", "source": "fixture", "tier": 3, "confidence": 1.5, "template_role": "invented", "recommended_use": "none"}]}))
            errors = "\n".join(self.validator.validate_outputs(path))
            for marker in ("evidence_strength", "target_id", "confidence", "template_role"):
                self.assertIn(marker, errors)

    def test_malformed_input_exits_cleanly(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "bad.yaml"
            path.write_text("sequence: [")
            result = subprocess.run([sys.executable, str(ROOT / "scripts/validate_artifacts.py"), "--target", str(path)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertNotIn("Traceback", result.stderr)

    def test_r2350_scaffold_keeps_local_remodeling_boundary(self):
        path = ROOT / "examples/R2350_C7_2/outputs"
        self.assertEqual(self.validator.validate_outputs(path), [])
        ranking = json.loads((path / "ranked_templates.json").read_text())
        scaffold = next(c for c in ranking["ranked_templates"] if c["template_id"] == "7EZ0")
        self.assertEqual(scaffold["template_role"], "global_scaffold_template")
        self.assertIn("C7.2 local receptor must be remodeled", scaffold["caveats"])

    def test_r2345_hypothesis_does_not_create_template(self):
        path = ROOT / "examples/R2345_R10C03/outputs"
        self.assertEqual(self.validator.validate_outputs(path), [])
        ranking = json.loads((path / "ranked_templates.json").read_text())
        evidence = json.loads((path / "evidence_table.json").read_text())
        self.assertEqual(ranking["ranked_templates"], [])
        self.assertTrue(ranking["uncertainties"])
        self.assertTrue(any(e["evidence_strength"] == "negative_finding" for e in evidence))
        function = next(e for e in evidence if "Self-triphosphorylation" in e["claim"])
        self.assertEqual(function["evidence_strength"], "hypothesis")


if __name__ == "__main__":
    unittest.main()
