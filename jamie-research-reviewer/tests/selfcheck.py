#!/usr/bin/env python3
"""Small static self-check for the jamie-research-reviewer skill."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parent

AGENTS = [
    "handling-editor",
    "novelty-reviewer",
    "domain-reviewer",
    "methodology-reviewer",
    "reproducibility-reviewer",
    "integrity-reviewer",
    "critical-reviewer",
    "statistical-reviewer",
    "evidence-auditor",
    "editorial-synthesizer",
]

REFERENCES = [
    "review-protocol",
    "claim-audit",
    "statistical-review",
    "reproducibility-checklist",
    "decision-criteria",
    "re-review-protocol",
]

TEMPLATES = [
    "reviewer-report",
    "editorial-decision",
    "revision-matrix",
    "review-state",
]

CSV_HEADER = (
    "finding_id,seat,severity,location,issue,required_action,"
    "author_response,evidence,status,reviewer_check"
)


def fail(message):
    print(f"FAIL: {message}")
    return 1


def main():
    errors = []

    required = [ROOT / "SKILL.md", ROOT / "README.md"]
    required += [ROOT / "agents" / f"{name}.md" for name in AGENTS]
    required += [ROOT / "references" / f"{name}.md" for name in REFERENCES]
    required += [
        ROOT / "templates" / f"{name}.md"
        for name in TEMPLATES
        if name != "revision-matrix"
    ]
    required += [ROOT / "templates" / "revision-matrix.csv"]

    for path in required:
        if not path.is_file() or path.stat().st_size == 0:
            errors.append(f"missing or empty: {path.relative_to(ROOT)}")

    skill = (ROOT / "SKILL.md").read_text() if (ROOT / "SKILL.md").is_file() else ""
    if not skill.startswith("---\n") or "name: jamie-research-reviewer" not in skill:
        errors.append("SKILL.md frontmatter name missing")

    for name in AGENTS:
        if f"agents/{name}.md" not in skill:
            errors.append(f"SKILL.md does not list agents/{name}.md")
    for name in REFERENCES:
        if f"references/{name}.md" not in skill:
            errors.append(f"SKILL.md does not list references/{name}.md")
    for name in TEMPLATES:
        suffix = ".csv" if name == "revision-matrix" else ".md"
        if f"templates/{name}{suffix}" not in skill:
            errors.append(f"SKILL.md does not list templates/{name}{suffix}")

    report = (ROOT / "templates" / "reviewer-report.md").read_text()
    for field in ("Severity:", "Location:", "Evidence:", "Required action:"):
        if field not in report:
            errors.append(f"reviewer-report template missing {field}")

    decision = (ROOT / "templates" / "editorial-decision.md").read_text()
    for field in ("ACCEPT | MINOR REVISION | MAJOR REVISION | REJECT", "Human expert review:"):
        if field not in decision:
            errors.append(f"editorial-decision template missing {field}")

    matrix = (ROOT / "templates" / "revision-matrix.csv").read_text().strip()
    if matrix != CSV_HEADER:
        errors.append("revision-matrix.csv header does not match expected columns")

    # The root skill must route to the reviewer before final export.
    root_skill = (REPO / "SKILL.md").read_text()
    if "jamie-research-reviewer" not in root_skill:
        errors.append("root SKILL.md does not integrate jamie-research-reviewer")
    if "jamie-research-reviewer" not in (REPO / "README.md").read_text():
        errors.append("root README.md does not document jamie-research-reviewer")

    # Guard against stale name/version copies in the modes table.
    if "v0.1.0" not in skill and "0.1.0" not in skill:
        errors.append("SKILL.md version metadata missing")

    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1

    print(f"OK: {len(required)} files checked, {len(AGENTS)} seats, {len(REFERENCES)} references")
    return 0


if __name__ == "__main__":
    sys.exit(main())
