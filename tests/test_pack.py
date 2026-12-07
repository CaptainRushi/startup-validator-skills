import copy
import json
import re
import runpy
import shutil
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
AUDIT = runpy.run_path(str(ROOT / "scripts/verify-audit.py"))
CASH = runpy.run_path(str(ROOT / "skills/cash-flow-check/scripts/cashflow.py"))
EXAMPLE = ROOT / "examples/brooklyn-bike-repair"


class PackTests(unittest.TestCase):
    def test_manifests_templates_and_schema(self):
        Draft202012Validator.check_schema(json.loads((ROOT / "_shared/audit.schema.json").read_text(encoding="utf-8")))
        skills = ROOT / "skills"
        self.assertEqual({path.parent.name for path in skills.glob("*/SKILL.md")}, AUDIT["STAGES"].keys())
        for name, (report, audit) in AUDIT["STAGES"].items():
            with self.subTest(skill=name):
                folder = skills / name
                prefix, frontmatter, body = (folder / "SKILL.md").read_text(encoding="utf-8").split("---\n", 2)
                self.assertEqual(prefix, "")
                data = yaml.safe_load(frontmatter)
                self.assertEqual(data["name"], name)
                self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertLessEqual(len(name), 64)
                self.assertTrue(0 < len(data["description"]) <= 1024)
                self.assertIn("Do not use", data["description"])
                self.assertTrue(0 < len(data["compatibility"]) <= 500)
                self.assertTrue(all(isinstance(value, str) for value in data["metadata"].values()))
                self.assertIn(report, body)
                self.assertIn(f"evidence/{audit}-raw.json", body)
                for link in re.findall(r"\]\((references/[^)]+)\)", body):
                    self.assertTrue((folder / link).is_file(), link)
                template = (folder / "references/report-template.md").read_text(encoding="utf-8")
                sections = ["Decision brief", "Scope and method", "Evidence and gaps", "Next test"]
                self.assertEqual([line for line in AUDIT["HEADING"].findall(template) if line in sections], sections)

    def test_example_reports(self):
        self.assertEqual(
            AUDIT["verify"](EXAMPLE / "01-idea-validation.md")["evidence_coverage_pct"], 20,
        )
        for _, (report, _) in AUDIT["STAGES"].items():
            path = EXAMPLE / report
            with self.subTest(report=report):
                AUDIT["verify"](path)

    def test_example_cash_results_are_reproducible(self):
        inputs = json.loads((EXAMPLE / "cash-flow-input.json").read_text(encoding="utf-8"), parse_float=Decimal)
        computed = json.loads(json.dumps(CASH["calculate"](inputs), default=str))
        expected = json.loads((EXAMPLE / "cash-flow-results.json").read_text(encoding="utf-8"))
        self.assertEqual(computed, expected)

    def test_report_rejects_citations_headings_and_bad_coverage(self):
        changes = (
            ("(idea-validator-04)", "(idea-validator-99)", "Evidence ID is missing"),
            ("(idea-validator-04)", "(imaginary-stage-04)", "Evidence ID is missing"),
            ("https://www.bikeplant.net/", "https://example.com/", "Citation URL differs"),
            ("**Evidence coverage:** 20%", "**Evidence coverage:** 80%", "must be 20%"),
            ("## Next test", "## Next steps", "section headings differ"),
        )
        with tempfile.TemporaryDirectory() as temp:
            sample = Path(temp) / "sample"
            shutil.copytree(EXAMPLE, sample)
            report = sample / "01-idea-validation.md"
            original = report.read_text(encoding="utf-8")
            for old, new, error in changes:
                with self.subTest(error=error):
                    report.write_text(original.replace(old, new, 1), encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, error):
                        AUDIT["verify"](report)

    def test_audit_rejects_schema_drift(self):
        with tempfile.TemporaryDirectory() as temp:
            sample = Path(temp) / "sample"
            shutil.copytree(EXAMPLE, sample)
            audit_path = sample / "evidence/idea-validator-raw.json"
            audit = json.loads(audit_path.read_text(encoding="utf-8"))
            del audit["runs"][-1]["sources"][0]["backend"]
            audit_path.write_text(json.dumps(audit), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "audit schema.*backend"):
                AUDIT["verify"](sample / "01-idea-validation.md")


class CashTests(unittest.TestCase):
    def make_input(self):
        scenario = {
            "starting_cash": 100,
            "defaults": {
                "units": 10, "new_customers": 5, "unit_price": 20, "unit_cost": 8, "refunds": 0,
                "collections": "same-month", "fulfillment_cash": "same-month", "fixed_cash": 200,
                "acquisition_cash": 10, "capex_cash": 0, "other_cash": 0, "capacity": 15,
            },
            "months": [{} for _ in range(12)],
        }
        return {
            "currency": "USD", "unit_model": "volume",
            "scenarios": {name: copy.deepcopy(scenario) for name in CASH["SCENARIOS"]},
        }

    def test_volume_reconciles_twelve_months(self):
        output = CASH["calculate"](self.make_input())["scenarios"]["base"]
        first, *_, last = output["months"]
        self.assertEqual(first["break_even_units"], 17)
        self.assertTrue(first["break_even_exceeds_capacity"])
        self.assertEqual(first["net_cash_flow"], -90)
        self.assertEqual(last["ending_cash"], -980)
        self.assertEqual(output["summary"]["first_observed_shortfall_month"], 2)
        self.assertEqual(output["summary"]["minimum_opening_cash"], 1080)

    def test_collections_and_inventory_cash_use_explicit_timing(self):
        inputs = self.make_input()
        inputs["scenarios"]["base"]["months"][0] = {"collections": 0, "fulfillment_cash": 300}
        output = CASH["calculate"](inputs)["scenarios"]["base"]["months"][0]
        self.assertEqual(output["revenue"], 200)
        self.assertEqual(output["variable_cost"], 80)
        self.assertEqual(output["cash_out"], 510)
        self.assertEqual(output["ending_cash"], -410)

    def test_unknown_starting_cash_and_incomplete_months(self):
        inputs = self.make_input()
        base = inputs["scenarios"]["base"]
        base["starting_cash"] = None
        known = CASH["calculate"](inputs)["scenarios"]["base"]["summary"]
        self.assertIsNone(known["peak_funding_gap"])
        self.assertEqual(known["minimum_opening_cash"], 1080)
        base["months"][4] = {"fixed_cash": None}
        missing = CASH["calculate"](inputs)["scenarios"]["base"]["summary"]
        self.assertIsNone(missing["minimum_opening_cash"])
        self.assertFalse(missing["full_cash_projection_available"])

    def test_subscription_compounds_churn_and_handles_invalid_rates(self):
        inputs = self.make_input()
        inputs["unit_model"] = "subscription"
        for scenario in inputs["scenarios"].values():
            scenario["opening_customers"] = 100
            del scenario["defaults"]["units"]
            del scenario["defaults"]["new_customers"]
            scenario["defaults"].update(adds=0, churn_rate="0.2")
        rows = CASH["calculate"](inputs)["scenarios"]["base"]["months"]
        self.assertEqual([row["units"] for row in rows[:3]], [80, 64, 51])
        self.assertEqual(rows[0]["contribution_pct"], Decimal("60.00"))
        self.assertIsNone(rows[0]["ltv_to_cac"])
        inputs["scenarios"]["base"]["months"][11] = {"churn_rate": "1.1"}
        with self.assertRaisesRegex(ValueError, "Month 12.*between 0 and 1"):
            CASH["calculate"](inputs)


if __name__ == "__main__":
    unittest.main()
