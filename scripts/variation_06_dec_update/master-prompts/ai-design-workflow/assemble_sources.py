#!/usr/bin/env python3
"""Collect source records without losing report-specific IDs or limitations."""

import json
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

BASE = Path(__file__).resolve().parent


def canonical_url(value):
    parsed = urlsplit(value)
    if parsed.scheme not in ("http", "https"):
        return value
    path = parsed.path.rstrip("/")
    if parsed.netloc.lower() == "www.designtokens.org":
        path = path.replace("/TR/", "/tr/")
    return urlunsplit((parsed.scheme.lower(), parsed.netloc.lower(), path, parsed.query, ""))


def main():
    sources = []
    reports = []
    for file in sorted((BASE / "results").glob("*.json")):
        report = json.loads(file.read_text(encoding="utf-8"))
        reports.append(file.name)
        for entry in report["sources"]:
            source = dict(entry)
            source["report_file"] = file.name
            source["scope"] = "Researcher's inspected source; see its evidence class and limitations."
            sources.append(source)
    sources.extend([
        {"id":"R01","title":"MFA Measurement and Optimization","url":"https://integralads.com/insider/campaign-success-mfa-measurement-optimization/","publisher":"Integral Ad Science","published_or_updated":"2024-06-07","accessed_on":"2026-10-14","evidence_class":"Original vendor observational advertising study","supported_claims":["conversion_91_audit"],"note":"Reports 91 percent higher conversion for quality ad inventory versus ad-clutter inventory. The topic and comparison differ from the supplied UI-design claim.","limitations":"Does not isolate typography, component libraries or generic versus distinctive UI. A possible attribution-drift explanation is an inference."},
        {"id":"R02","title":"Check answers","url":"https://design-system.service.gov.uk/patterns/check-answers/","publisher":"GOV.UK Design System","published_or_updated":"Current guidance; page date not established","accessed_on":"2026-10-14","evidence_class":"Official service-design pattern guidance","supported_claims":["reference_example_review"],"note":"Guidance and an example let people inspect and change answers before committing a submission.","limitations":"A service pattern, not evidence that every task benefits from an extra review step. No users of a new product were tested."},
        {"id":"R03","title":"Data table guidelines","url":"https://www.carbondesignsystem.com/building-blocks/core/components/data-table/guidelines","publisher":"IBM Carbon Design System","published_or_updated":"Current guidance; page date not established","accessed_on":"2026-10-14","evidence_class":"Official design-system guidance","supported_claims":["reference_example_table"],"note":"Explains table anatomy and actions for repeated structured records and comparison.","limitations":"Useful for relevant operations contexts; do not transplant a table into image-first browsing without a task reason."},
        {"id":"R04","title":"Sign in with ChatGPT quickstart","url":"https://developers.openai.com/siwc/quickstart","publisher":"OpenAI","published_or_updated":"Current official documentation; page date not established","accessed_on":"2026-10-14","evidence_class":"Official integration documentation","supported_claims":["participating_plan_usage"],"note":"Explains sign-in and optional eligible ChatGPT-plan usage for participating integrations.","limitations":"Does not establish that an arbitrary model/API integration uses this user's plan. No account or end-to-end Open Design run was tested."}
    ])
    supplemental = BASE / "references/refresh-sources-2026-11.json"
    if supplemental.exists():
        sources.extend(json.loads(supplemental.read_text(encoding="utf-8"))["sources"])
    ids = [source["id"] for source in sources]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate source IDs")
    groups = {}
    for source in sources:
        key = canonical_url(source["url"])
        groups.setdefault(key, []).append(source["id"])
    for source in sources:
        source["related_source_ids"] = [value for value in groups[canonical_url(source["url"])] if value != source["id"]]
    web_urls = {canonical_url(source["url"]) for source in sources if urlsplit(source["url"]).scheme in ("http", "https")}
    result = {
        "generated_on":max(source["accessed_on"] for source in sources),
        "reports":reports,
        "record_count":len(sources),
        "unique_primary_web_urls":len(web_urls),
        "count_note":"URL count does not imply independent studies; repeated report IDs and supplementary links are preserved separately.",
        "collection":"Browsed/source-inspected guidance and research, summarized with provenance. No scraping stack was installed and no bulk crawl was run.",
        "sources":sources
    }
    (BASE / "source-index.json").write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(f"Source index: {len(reports)} reports, {len(sources)} records, {len(web_urls)} distinct web URLs")


if __name__ == "__main__":
    main()
