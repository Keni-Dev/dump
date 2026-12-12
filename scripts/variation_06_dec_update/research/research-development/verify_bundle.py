#!/usr/bin/env python3
"""Check bundle structure and provenance links, not factual truth or usefulness."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parent
LIBRARY = ROOT.parents[1] / "master-prompts" / "research-development"
REQUIRED_SOURCE_KEYS = {
    "id", "title", "url", "publisher", "published_or_updated", "accessed_on",
    "evidence_class", "supported_claim_ids", "limitations", "note",
}
REQUIRED_CLAIM_KEYS = {
    "claim_id", "statement", "source_ids", "evidence_class", "applicability", "limitations",
}
PROMPTS = {
    "02_exploratory_research.md": "exploratory",
    "03_feature_and_market_analysis.md": "feature_analysis",
    "04_feature_planning.md": "feature_planning",
    "05_paywall_and_pricing.md": "monetization",
    "06_data_analysis.md": "data_analysis",
    "07_problem_solving_and_feasibility.md": "feasibility",
    "08_prototyping_and_experiments.md": "experimentation",
    "09_testing_and_validation.md": "validation",
    "10_invention_and_documentation.md": "invention_documentation",
    "11_technology_transfer.md": "technology_transfer",
}


def slug(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9_]", "", name.replace(" ", "_"))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Save source index and verification record after success")
    args = parser.parse_args()
    errors: list[str] = []
    outline = yaml.safe_load((ROOT / "outline.yaml").read_text())
    fields = yaml.safe_load((ROOT / "fields.yaml").read_text())
    required = {f["name"] for group in fields["fields"].values() for f in group}
    reports: dict[str, dict] = {}
    sources: dict[str, dict] = {}
    findings: dict[str, dict] = {}
    expected_files: set[Path] = set()
    for item in outline["items"]:
        path = ROOT / "results" / f"{slug(item['name'])}.json"
        expected_files.add(path)
        if not path.is_file():
            errors.append(f"Missing expected report: {path.name}")
            continue
        try:
            data = json.loads(path.read_text())
        except (ValueError, OSError) as exc:
            errors.append(f"Unreadable report {path.name}: {exc}")
            continue
        reports[item["id"]] = data
        missing = required - set(data)
        if missing:
            errors.append(f"{path.name}: missing fields {sorted(missing)}")
        if not isinstance(data.get("uncertain"), list):
            errors.append(f"{path.name}: uncertain must be a list")
        elif set(data["uncertain"]) - required:
            errors.append(f"{path.name}: uncertain names must refer to defined fields")
        if not isinstance(data.get("sources"), list) or not data["sources"]:
            errors.append(f"{path.name}: needs inspected source records")
            continue
        if not isinstance(data.get("evidence_findings"), list) or not data["evidence_findings"]:
            errors.append(f"{path.name}: needs traceable findings")
            continue
        local_sources = {s.get("id") for s in data["sources"]}
        local_claims = {c.get("claim_id") for c in data["evidence_findings"]}
        for source in data["sources"]:
            missing_source = REQUIRED_SOURCE_KEYS - set(source)
            sid = source.get("id")
            if missing_source:
                errors.append(f"{path.name}/{sid}: missing source keys {sorted(missing_source)}")
            if not sid or sid in sources:
                errors.append(f"Missing or duplicate source ID: {sid}")
            else:
                sources[sid] = {**source, "research_item": item["id"], "report": str(path.relative_to(ROOT))}
            url = urlsplit(str(source.get("url", "")))
            if url.scheme not in {"http", "https"} or not url.netloc:
                errors.append(f"{sid}: unusable source URL")
            if not set(source.get("supported_claim_ids", [])) <= local_claims:
                errors.append(f"{sid}: unresolved supported claim ID")
        for claim in data["evidence_findings"]:
            cid = claim.get("claim_id")
            if REQUIRED_CLAIM_KEYS - set(claim):
                errors.append(f"{path.name}/{cid}: incomplete claim record")
            if not cid or cid in findings:
                errors.append(f"Missing or duplicate claim ID: {cid}")
            else:
                findings[cid] = {**claim, "research_item": item["id"]}
            if not claim.get("source_ids") or not set(claim["source_ids"]) <= local_sources:
                errors.append(f"{cid}: missing or unresolved source reference")
        if data.get("source_url") not in {s.get("url") for s in data["sources"]}:
            errors.append(f"{path.name}: source_url is not a source record URL")
    actual_files = set((ROOT / "results").glob("*.json"))
    if actual_files - expected_files:
        errors.append("Unexpected report files: " + ", ".join(p.name for p in actual_files - expected_files))
    prompt_files = sorted(p for p in LIBRARY.glob("[0-9][0-9]_*.md") if not p.name.startswith("00_"))
    expected_prompts = set(PROMPTS) | {"01_research_director.md", "12_evidence_review_and_decision.md"}
    if {p.name for p in prompt_files} != expected_prompts:
        errors.append("Prompt catalog does not contain exactly the twelve planned modules")
    broken_links: list[str] = []
    for path in LIBRARY.rglob("*.md"):
        content = path.read_text()
        for raw in re.findall(r"\[[^\]]*\]\(([^)]+)\)", content):
            target = raw.strip().strip("<>")
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
                continue
            target = unquote(target.split("#")[0])
            resolved = (path.parent / target).resolve()
            if not resolved.is_relative_to(LIBRARY.resolve()) or not resolved.exists():
                broken_links.append(f"{path.relative_to(LIBRARY)} -> {target}")
    errors.extend(f"Unresolved or nonportable local link: {link}" for link in broken_links)
    for path in prompt_files:
        text = path.read_text()
        if "\n---\n" not in text:
            errors.append(f"{path.name}: no copy boundary")
        if path.name not in (LIBRARY / "SKILL.md").read_text():
            errors.append(f"{path.name}: missing from skill routing")
        if path.name not in (LIBRARY / "00_INDEX.md").read_text():
            errors.append(f"{path.name}: missing from human index")
    traceability = []
    for prompt, item_id in PROMPTS.items():
        if item_id in reports and (LIBRARY / prompt).exists():
            content = (LIBRARY / prompt).read_text()
            direct_sources = [s["id"] for s in reports[item_id]["sources"] if s["url"] in content]
            if not direct_sources:
                errors.append(f"{prompt}: no direct source link from its research report")
            traceability.append({
                "prompt": prompt,
                "research_item": item_id,
                "claim_ids": [c["claim_id"] for c in reports[item_id]["evidence_findings"]],
                "directly_linked_source_ids": direct_sources,
                "scope": "Topic-level research provenance; not sentence-by-sentence factual validation or user-effectiveness evidence",
            })
    for prompt in ("01_research_director.md", "12_evidence_review_and_decision.md"):
        if (LIBRARY / prompt).exists():
            content = (LIBRARY / prompt).read_text()
            linked_sources = [s for s in sources.values() if s["url"] in content]
            if not linked_sources:
                errors.append(f"{prompt}: no directly linked research sources")
            traceability.append({
                "prompt": prompt,
                "research_items": sorted({s["research_item"] for s in linked_sources}),
                "source_ids": [s["id"] for s in linked_sources],
                "claim_ids": sorted({cid for s in linked_sources for cid in s["supported_claim_ids"]}),
                "scope": "Cross-topic kit synthesis and design judgment; not empirical proof of prompt effectiveness",
            })
    summary = {
        "checked_on": "2026-10-17",
        "status": "pass" if not errors else "fail",
        "reports_present": len(reports),
        "reports_expected": len(outline["items"]),
        "required_fields_per_report": len(required),
        "source_records": len(sources),
        "unique_source_urls": len({s["url"] for s in sources.values()}),
        "traceable_findings": len(findings),
        "master_prompts": len(prompt_files),
        "broken_local_links": broken_links,
        "errors": errors,
        "evidence_scope": "Structure, field coverage, source/claim references, route completeness, and portable local links only. Not factual truth, legal review, real-user testing, scientific replication, or operational acceptance.",
    }
    print(json.dumps(summary, indent=2))
    if errors:
        raise SystemExit(1)
    if args.write:
        (ROOT / "source-index.json").write_text(json.dumps({"sources": list(sources.values()), "findings": list(findings.values())}, indent=2) + "\n")
        (ROOT / "traceability.json").write_text(json.dumps({"modules": traceability}, indent=2) + "\n")
        (ROOT / "verification.json").write_text(json.dumps(summary, indent=2) + "\n")


if __name__ == "__main__":
    main()
