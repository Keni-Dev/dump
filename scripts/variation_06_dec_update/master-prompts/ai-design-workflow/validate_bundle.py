#!/usr/bin/env python3
"""Check saved artifact structure and provenance links, not claim truth."""

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent


def load(name):
    return json.loads((BASE / name).read_text(encoding="utf-8"))


def source_refs(value):
    if isinstance(value, dict):
        for key, item in value.items():
            if key == "source_ids" and isinstance(item, list):
                yield from item
            else:
                yield from source_refs(item)
    elif isinstance(value, list):
        for item in value:
            yield from source_refs(item)


def main():
    reports = sorted((BASE / "results").glob("*.json"))
    assert len(reports) == 3, f"Expected three reports; found {len(reports)}"
    index = load("source-index.json")
    all_ids = [entry["id"] for entry in index["sources"]]
    assert len(all_ids) == len(set(all_ids)), "Duplicate source IDs"
    for file in reports:
        report = json.loads(file.read_text(encoding="utf-8"))
        own_ids = {source["id"] for source in report["sources"]}
        assert own_ids <= set(all_ids), f"Report sources missing from index: {file.name}"
        # Template schemas may deliberately use illustrative IDs such as REF-01.
        # They are not source-backed findings. Check the remaining report fields.
        evidence_content = {key: value for key, value in report.items() if key != "deliverables_and_templates"}
        missing = set(source_refs(evidence_content)) - own_ids
        assert not missing, f"Unresolved source references in {file.name}: {missing}"
        assert set(report["uncertain"]) <= set(report), f"Unknown uncertain fields: {file.name}"
        for source in report["sources"]:
            for field in ("id","title","url","publisher","accessed_on","evidence_class","limitations"):
                assert source.get(field), f"Empty source {field}: {file.name}"
    guide = load("guide-content.json")
    chapter_ids = [chapter["id"] for chapter in guide["chapters"]]
    assert len(chapter_ids) == len(set(chapter_ids)) == 11, "Chapter ID/count mismatch"
    prompts = load("kit-prompts.json")["prompts"]
    assert len(prompts) == 9 and all(prompt["text"].strip() for prompt in prompts), "Prompt content missing"
    assert len({prompt["id"] for prompt in prompts}) == 9, "Duplicate prompt ID"
    template = load("project.template.json")
    assert template["template"] is True and template["status"] == "not_started", "Template status misleading"
    assert all(value == "not_tested" or value == "not_reviewed" for value in template["gates"].values()), "Template contains a fabricated pass"
    tokens = load("tokens.example.json")
    for token in tokens["color"].values():
        if not isinstance(token, dict) or "$value" not in token:
            continue
        value = token["$value"]
        assert value["colorSpace"] == "srgb" and len(value["components"]) == 3
        assert all(0 <= number <= 1 for number in value["components"])
    reference_template = load("artifact-records.json")["record_shapes"]
    for record in ("reference_board", "screen_study", "design_system_version", "preference_reference", "asset_brief"):
        assert record in reference_template, f"Missing new workflow record: {record}"
    profile = load("examples/quakeresq-03-preference.json")
    assert profile["status"] == "human_selected_visual_direction"
    assert profile["example"]["selected_tokens_copy"] == "quakeresq-03-tokens.json"
    import hashlib
    selected_tokens = BASE / "examples/quakeresq-03-tokens.json"
    assert hashlib.sha256(selected_tokens.read_bytes()).hexdigest() == profile["example"]["selected_tokens_sha256"], "Selected example token hash differs"
    prompt_manifest = load("references/research-prompts/source-manifest.json")
    assert len(prompt_manifest["files"]) == 6, "Expected the six selected research prompts"
    for prompt in prompt_manifest["files"]:
        copied = BASE / "references/research-prompts" / prompt["file"]
        assert hashlib.sha256(copied.read_bytes()).hexdigest() == prompt["sha256"], f"Research prompt copy changed: {prompt['file']}"
    import re
    skill = (BASE / "SKILL.md").read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)]+)\)", skill):
        if "://" not in target:
            assert (BASE / target).is_file(), f"Missing skill reference: {target}"
    supplement = load("references/refresh-sources-2026-11.json")
    indexed = {entry["id"]: entry for entry in index["sources"]}
    for entry in supplement["sources"]:
        assert entry["id"] in indexed, f"Missing refresh source: {entry['id']}"
        assert indexed[entry["id"]]["url"] == entry["url"], "Refresh source URL drift"
        assert entry["limitations"] and entry["accessed_on"], "Unbounded refresh source"
    for record in ("reference_transfer", "composition_review", "regression_case"):
        assert record in reference_template, f"Missing review record: {record}"
    print(f"PASS: three reports, linked sources, 11 chapters, nine prompts and deliberately unfilled templates")
    print("Scope: structure/provenance consistency only; not factual or user-validation acceptance")


if __name__ == "__main__":
    main()
