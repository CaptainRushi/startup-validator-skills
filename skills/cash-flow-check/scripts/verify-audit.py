"""Verify a Startup Validator report's structure, audit citations, and score."""

import argparse
import json
import re
from datetime import datetime
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

STAGES = {
    "idea-validator": ("01-idea-validation.md", "idea-validator"),
    "ideal-customer-finder": ("02-icp.md", "icp"),
    "competitor-spy": ("03-competitors.md", "competitor-spy"),
    "offer-builder": ("04-offer.md", "offer-builder"),
    "pricing-strategist": ("05-pricing.md", "pricing"),
    "cash-flow-check": ("06-cash-flow.md", "cash-flow"),
    "launch-plan-90d": ("07-launch-plan-90d.md", "launch-plan"),
    "content-engine": ("08-content-engine.md", "content-engine"),
    "cold-outreach-writer": ("09-cold-outreach.md", "cold-outreach"),
    "decision-maker": ("10-final-verdict.md", "decision-maker"),
}

SCORE_WEIGHTS = {
    "idea-validator": {
        "Pain and urgency": 20, "Differentiation": 20, "Willingness to pay": 20,
        "Reachability": 20, "Feasibility": 20,
    },
    "decision-maker": {
        "Urgency and demand": 25, "Differentiation": 20,
        "Buyer clarity and distribution": 20, "Pricing and unit economics": 20, "Execution": 15,
    },
}

SOURCE_ID = r"(?:%s)-\d{2,}" % "|".join(sorted(STAGES))
CITATION = re.compile(
    r"\[[^\]\n]+\]\((<[^>\n]+>|(?:[^\s()]|\([^\s()]*\))+)\)"
    r"[ \t]+\(([a-z][a-z0-9]*(?:-[a-z0-9]+)*-\d{2,})\)"
)
ID_TOKEN = re.compile(r"(?<![\w-])" + SOURCE_ID + r"(?![\w-])")
HEADING = re.compile(r"^## (.+)$", re.M)


def read_json(path):
    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"{path.name}: duplicate JSON key {key}")
            result[key] = value
        return result

    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_object)


def bundle_file(name, folder):
    root = Path(__file__).resolve().parents[1]
    installed = root / "references" / name
    return installed if installed.is_file() else root / folder / name


def source_lookup(audit, stage, validator, require_current):
    if not isinstance(audit, dict):
        raise ValueError(f"Audit for {stage} must be a JSON object.")
    if audit.get("skill") != stage:
        raise ValueError(f"Audit names the wrong skill: {stage}")
    if require_current or audit.get("schema_version") is not None:
        error = next(validator.iter_errors(audit), None)
        if error:
            location = "/".join(map(str, error.absolute_path)) or "<root>"
            if error.context:
                details = [item for item in error.context if item.schema_path and item.schema_path[0] == 0]
                if details:
                    best = max(details, key=lambda item: len(item.absolute_path))
                    location = "/".join(map(str, best.absolute_path)) or location
                    error = best
            raise ValueError(f"{stage} audit schema at {location}: {error.message}")
    runs = audit["runs"]
    if require_current and runs[-1].get("legacy"):
        raise ValueError("The latest audit run must use schema version 2.")
    sources = {}
    for run in runs:
        record = run["record"] if run.get("legacy") else run
        if audit.get("schema_version") == 2 and not run.get("legacy"):
            timestamp = record["retrieved_at"]
            if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?Z", timestamp):
                raise ValueError(f"{stage} needs a UTC ISO audit timestamp.")
            datetime.fromisoformat(timestamp[:-1] + "+00:00")
        for source in record["sources"]:
            source_id = source["id"]
            if source_id in sources or not re.fullmatch(re.escape(stage) + r"-\d{2,}", source_id):
                raise ValueError(f"Duplicate or wrong-stage evidence ID: {source_id}")
            sources[source_id] = source["url"]
    return sources


def verify_score(stage, report, scorecard, resolve):
    weights = SCORE_WEIGHTS.get(stage)
    if not weights:
        if scorecard is not None:
            raise ValueError(f"{stage} does not use the weighted scorecard.")
        return {}
    if not scorecard or len(scorecard) != len(weights):
        raise ValueError("The current audit needs the complete scorecard.")
    if {row["dimension"]: row["weight"] for row in scorecard} != weights:
        raise ValueError("Scorecard dimension names or weights differ from the skill rubric.")

    table = {}
    for line in report.splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if cells[0] in weights or cells[0] == "Total":
            if cells[0] in table:
                raise ValueError(f"Duplicate scorecard row: {cells[0]}")
            table[cells[0]] = cells

    low = high = covered_points = 0
    for row in scorecard:
        name, weight = row["dimension"], row["weight"]
        lower, upper, grade = row["low"], row["high"], row["coverage"]
        if not 0 <= lower <= upper <= weight:
            raise ValueError(f"Invalid score range: {name}")
        if grade == "unverified":
            if (lower, upper) != (0, weight):
                raise ValueError(f"An unverified dimension must use 0–{weight}: {name}")
        elif not row["evidence_ids"]:
            raise ValueError(f"{name} needs evidence IDs for {grade} coverage.")
        for source_id in row["evidence_ids"]:
            resolve(source_id)
        expected = [str(weight), f"{lower}–{upper}", grade]
        actual = table.get(name, [])[1:4]
        if [cell.lower() for cell in actual] != expected:
            raise ValueError(f"Report scorecard does not match the audit: {name}")
        low += lower
        high += upper
        covered_points += weight * {"strong": 2, "limited": 1, "unverified": 0}[grade]

    coverage = covered_points / 2
    if table.get("Total", [])[1:3] != ["100", f"{low}–{high}"]:
        raise ValueError("Report total does not match the scorecard.")
    match = re.search(r"^\*\*Evidence coverage:\*\*[ \t]*(\d+(?:\.\d+)?)%", report, re.M)
    if not match or float(match[1]) != coverage:
        raise ValueError(f"Report evidence coverage must be {coverage:g}%.")
    return {"score_low": low, "score_high": high, "evidence_coverage_pct": coverage}


def verify(report_path, template_path=None):
    stage = next((name for name, (filename, _) in STAGES.items() if filename == report_path.name), None)
    if stage is None:
        raise ValueError(f"Unknown report filename: {report_path.name}")
    report = report_path.read_text(encoding="utf-8-sig")
    template_path = template_path or bundle_file("report-template.md", f"skills/{stage}/references")
    if HEADING.findall(report) != HEADING.findall(template_path.read_text(encoding="utf-8-sig")):
        raise ValueError("Report section headings differ from the template.")

    schema = read_json(bundle_file("audit.schema.json", "_shared"))
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    audit_dir = report_path.parent / "evidence"
    records = {}

    def load_audit(name):
        if name not in records:
            prefix = STAGES[name][1]
            audit = read_json(audit_dir / f"{prefix}-raw.json")
            records[name] = (audit, source_lookup(audit, name, validator, name == stage))
        return records[name]

    def resolve(source_id):
        name, _, _ = source_id.rpartition("-")
        if name not in STAGES or source_id not in load_audit(name)[1]:
            raise ValueError(f"Evidence ID is missing: {source_id}")
        return load_audit(name)[1][source_id]

    audit, _ = load_audit(stage)
    if f"](evidence/{STAGES[stage][1]}-raw.json)" not in report:
        raise ValueError("Report is missing its relative audit link.")
    citations = list(CITATION.finditer(report))
    for match in citations:
        if match[1].removeprefix("<").removesuffix(">") != resolve(match[2]):
            raise ValueError(f"Citation URL differs from audit: {match[2]}")
    if unresolved := ID_TOKEN.search(CITATION.sub("", report)):
        raise ValueError(f"Evidence ID needs its Markdown source link: {unresolved[0]}")
    score = verify_score(stage, report, audit["runs"][-1].get("scorecard"), resolve)
    return {"skill": stage, "citations_checked": len(citations), **score}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--template", type=Path)
    args = parser.parse_args()
    try:
        result = verify(args.report, args.template)
    except (ValueError, OSError, KeyError, TypeError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
