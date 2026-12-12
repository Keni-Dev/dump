#!/usr/bin/env python3
"""Build the portable design guide using only Python's standard library."""
from __future__ import annotations

import html
import json
import re
from pathlib import Path
from urllib.parse import urlparse

BASE = Path(__file__).resolve().parent


def read_json(name, default=None):
    path = BASE / name
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def escape(value):
    return html.escape(str(value), quote=True)


def slug(value):
    return re.sub(r"[^a-z0-9_-]+", "-", str(value).lower()).strip("-") or "record"


def safe_url(value):
    value = str(value)
    return value if urlparse(value).scheme in {"http", "https"} else ""


def json_script(value):
    return json.dumps(value, ensure_ascii=False).replace("&", "\\u0026").replace("<", "\\u003c").replace(">", "\\u003e").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


def source_records(index, reports):
    if isinstance(index, list):
        records = list(index)
    elif isinstance(index, dict):
        records = list(index.get("sources", index.get("records", [])))
    else:
        records = []
    seen = {str(r.get("id")) for r in records if isinstance(r, dict)}
    for report in reports:
        for item in report["data"].get("sources", []):
            if isinstance(item, dict) and str(item.get("id")) not in seen:
                records.append(item)
                seen.add(str(item.get("id")))
    return sorted([r for r in records if isinstance(r, dict)], key=lambda r: str(r.get("id", "")))


def build():
    guide = read_json("guide-content.json")
    if guide is None:
        print("guide-content.json is not present yet; the existing index.html was left unchanged.")
        return
    chapters = guide.get("chapters", [])
    if not chapters:
        raise ValueError("guide-content.json must contain a nonempty chapters array")
    prompts_file = read_json("kit-prompts.json", {"prompts": []})
    prompts = prompts_file.get("prompts", []) if isinstance(prompts_file, dict) else prompts_file
    reports = [{"filename": p.name, "data": json.loads(p.read_text(encoding="utf-8"))} for p in sorted((BASE / "results").glob("*.json"))]
    sources = source_records(read_json("source-index.json"), reports)
    source_ids = {str(r.get("id")) for r in sources if r.get("id")}
    source_pattern = re.compile(r"\b(" + "|".join(re.escape(x) for x in sorted(source_ids, key=len, reverse=True)) + r")\b") if source_ids else None
    chapter_ids = {str(c["id"]) for c in chapters}
    if len(chapter_ids) != len(chapters):
        raise ValueError("Each chapter must have a unique id")

    def text(value):
        """Escape text, allowing only explicit safe Markdown links and known source IDs."""
        raw = str(value)
        def plain(part):
            escaped = escape(part)
            if source_pattern:
                escaped = source_pattern.sub(lambda m: f'<a class="source-ref" href="#source-{slug(m.group(1))}">{m.group(1)}</a>', escaped)
            return escaped
        pieces, position = [], 0
        for match in re.finditer(r"\[([^\]\n]+)\]\((https?://[^\s)]+)\)", raw):
            pieces.append(plain(raw[position:match.start()]))
            pieces.append(f'<a href="{escape(safe_url(match.group(2)))}" target="_blank" rel="noopener noreferrer">{escape(match.group(1))}</a>')
            position = match.end()
        pieces.append(plain(raw[position:]))
        return "".join(pieces).replace("\n", "<br>")

    def human_label(key):
        return str(key).replace("_", " ").strip().capitalize()

    def value_html(value, depth=0):
        if value is None:
            return '<span class="unfilled">Unfilled template value</span>'
        if isinstance(value, bool):
            return "Yes" if value else "No"
        if isinstance(value, dict):
            return '<dl class="record">' + "".join(f'<div><dt>{escape(human_label(k))}</dt><dd>{value_html(v, depth + 1)}</dd></div>' for k, v in value.items()) + '</dl>'
        if isinstance(value, list):
            if not value:
                return '<span class="muted">None recorded</span>'
            if all(not isinstance(v, (dict, list)) for v in value):
                return '<ul class="compact-list">' + "".join(f'<li>{value_html(v, depth + 1)}</li>' for v in value) + '</ul>'
            return '<div class="record-list">' + "".join(f'<div class="record-item">{value_html(v, depth + 1)}</div>' for v in value) + '</div>'
        url = safe_url(value)
        if url and str(value) == url:
            return f'<a href="{escape(url)}" target="_blank" rel="noopener noreferrer">{escape(url)}</a>'
        return text(value)

    def render_block(block):
        kind = block.get("type", "paragraph")
        title = f'<h3>{text(block["title"])}</h3>' if block.get("title") else ""
        if kind == "paragraph":
            links = "".join(f'<a href="{escape(safe_url(l.get("url", "")))}" target="_blank" rel="noopener noreferrer">{escape(l.get("label", "Source"))}</a>' for l in block.get("links", []) if safe_url(l.get("url", "")))
            return title + f'<p class="prose">{text(block.get("text", ""))}</p>' + (f'<p class="block-links">{links}</p>' if links else "")
        if kind == "bullets":
            return title + '<ul class="prose">' + "".join(f'<li>{value_html(i)}</li>' for i in block.get("items", [])) + '</ul>'
        if kind == "table":
            headers = block.get("headers", [])
            rows = block.get("rows", [])
            rendered = '<div class="table-wrap" tabindex="0" role="region" aria-label="' + escape(block.get("title", "Comparison table")) + '"><table><thead><tr>'
            rendered += "".join(f'<th scope="col">{text(h)}</th>' for h in headers) + '</tr></thead><tbody>'
            for row in rows:
                cells = list(row.values()) if isinstance(row, dict) else row
                rendered += '<tr>' + "".join(f'<td>{value_html(c)}</td>' for c in cells) + '</tr>'
            return title + rendered + '</tbody></table></div>'
        if kind == "callout":
            return '<aside class="annotation">' + (f'<h3>{text(block["title"])}</h3>' if block.get("title") else "") + f'<p>{text(block.get("text", ""))}</p></aside>'
        if kind == "steps":
            return title + '<ol class="method-steps">' + "".join('<li><h3>' + text(re.sub(r"^\s*\d+[.)]\s+", "", item.get("title", "Stage"))) + '</h3><dl class="step-details">' + "".join(f'<div><dt>{label}</dt><dd>{text(item[key])}</dd></div>' for key, label in [("owner", "Owner"), ("input", "Input"), ("action", "Action"), ("output", "Output"), ("checkpoint", "Human checkpoint")] if item.get(key)) + '</dl></li>' for item in block.get("items", [])) + '</ol>'
        if kind == "example":
            body = f'<p>{text(block.get("text", ""))}</p>' if block.get("text") else ""
            body += '<ul>' + "".join(f'<li>{value_html(v)}</li>' for v in block.get("items", block.get("points", []))) + '</ul>' if block.get("items", block.get("points")) else ""
            return '<section class="teaching-note">' + title + body + '</section>'
        # An unknown block is displayed as escaped structured data; arbitrary HTML is never executed.
        return title + value_html({k: v for k, v in block.items() if k not in {"type", "title"}})

    def prompt_content():
        out = '<div class="section-actions"><button type="button" data-copy-all>Copy all prompts</button><button type="button" class="secondary" data-select-all>Select all prompt text</button><button type="button" class="secondary" data-download="prompts">Download all as text</button></div>'
        out += '<p class="prose">Use the starter prompt with your PRD. Use a stage prompt when its inputs are available. Copy buttons copy the full prompt; they do not contact an AI service.</p>'
        for i, prompt in enumerate(prompts):
            out += f'<section class="prompt-entry" id="prompt-{slug(prompt.get("id", i))}"><div class="entry-heading"><h3>{escape(prompt.get("title", "Prompt"))}</h3><div class="entry-actions"><button type="button" data-copy-prompt="{i}">Copy prompt</button><button type="button" class="secondary" data-select-prompt="{i}">Select text</button><button type="button" class="secondary" data-download-prompt="{i}">Download .txt</button></div></div>'
            out += '<dl class="prompt-meta">' + "".join(f'<div><dt>{label}</dt><dd>{text(prompt.get(key, ""))}</dd></div>' for key, label in [("owner", "Owner"), ("input", "Input"), ("output", "Output")]) + '</dl>'
            out += '<details><summary>Read the full prompt</summary><pre class="prompt-text">' + escape(prompt.get("text", "")) + '</pre></details></section>'
        return out

    template_names = [
        ("project", "project.template.json", "Project record", "Start with this file. Fill in the brief, roles and decisions as the workflow progresses."),
        ("records", "artifact-records.json", "Record shapes", "Copy a shape into the matching project array when you need an evidence, state, reference or evaluation record."),
        ("tokens", "tokens.example.json", "Illustrative design tokens", "A starting specimen for semantic roles. Replace its values after choosing a direction and measure the resulting combinations."),
        ("preference-03", "examples/quakeresq-03-preference.json", "Personal preference example: direction 03", "The user selected this QuakeResQ direction as a preferred starting point. Future projects still present researched references; this does not fix one style for every product."),
        ("tokens-03", "examples/quakeresq-03-tokens.json", "Selected example tokens: direction 03", "Values extracted from the chosen QuakeResQ screens. These filled example tokens are separate from the neutral token template."),
    ]
    downloads = {key: {"filename": Path(filename).name, "data": read_json(filename)} for key, filename, _, _ in template_names if (BASE / filename).exists()}
    downloads["prompts-json"] = {"filename": "kit-prompts.json", "data": prompts_file}
    downloads["guide-json"] = {"filename": "guide-content.json", "data": guide}
    downloads["sources-json"] = {"filename": "source-index.json", "data": {"sources": sources}}

    def template_content():
        out = '<aside class="annotation"><h3>Templates and selected examples</h3><p>Nulls and empty arrays in the project template preserve questions you still need to answer. The QuakeResQ examples are filled records of one selected design; they are not a universal brand kit. Downloading saves a file through your browser; this guide does not update your project files.</p></aside>'
        for key, filename, title, explanation in template_names:
            if key in downloads:
                out += f'<section class="download-row"><div><h3>{escape(title)}</h3><p>{escape(explanation)}</p><code>{escape(filename)}</code></div><button type="button" data-download="{key}">Download JSON</button></section>'
                if key == "records":
                    shapes = downloads[key]["data"].get("record_shapes", {})
                    out += '<details><summary>Inspect the record shapes</summary>' + value_html(shapes) + '</details>'
        tokens = downloads.get("tokens", {}).get("data", {}).get("color", {})
        pairs = {}
        for role in ["text", "surface", "action", "annotation"]:
            value = tokens.get(role, {}).get("$value", {})
            components = value.get("components", [])
            if value.get("colorSpace") == "srgb" and len(components) == 3 and value.get("alpha", 1) == 1:
                pairs[role] = [max(0, min(1, float(component))) for component in components]
        if all(role in pairs for role in ["text", "surface", "action"]):
            def luminance(channels):
                linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in channels]
                return sum(v * weight for v, weight in zip(linear, [0.2126, 0.7152, 0.0722]))
            def contrast(foreground, background):
                values = [luminance(pairs[foreground]), luminance(pairs[background])]
                return (max(values) + 0.05) / (min(values) + 0.05)
            out += '<section class="token-specimen"><h3>Measure color combinations</h3><p class="prose">This specimen reads its colors from <code>tokens.example.json</code>. The ratios use those tokens’ sRGB components. They do not establish accessibility of a product or every interaction state.</p><div class="swatches">'
            for role, channels in pairs.items():
                color = "#" + "".join(f"{round(component * 255):02X}" for component in channels)
                out += f'<div><span class="swatch" style="background-color:{color}"></span><strong>{escape(role.capitalize())}</strong><code>{color}</code></div>'
            out += '</div><dl class="contrast-results">'
            for foreground, background, label in [("text", "surface", "Text on surface"), ("surface", "action", "Surface on action")]:
                ratio = contrast(foreground, background)
                outcome = "meets" if ratio >= 4.5 else "below"
                out += f'<div><dt>{label}</dt><dd>{ratio:.2f}:1 · {outcome} 4.5:1 text threshold</dd></div>'
            out += '</dl></section>'
        return out

    def research_content():
        out = '<p class="prose">Open a report, then a field. Source identifiers connect findings to the source register. These are desk-research reports; they are not observations of your team or your product users.</p>'
        for index, report in enumerate(reports):
            data = report["data"]
            identity = data.get("item_name", report["filename"])
            name = identity.get("name", report["filename"]) if isinstance(identity, dict) else identity
            key = f"report-{index}"
            downloads[key] = {"filename": report["filename"], "data": data}
            out += f'<section class="research-report" id="{key}"><div class="entry-heading"><h3>{escape(name)}</h3><button type="button" class="secondary" data-download="{key}">Download report JSON</button></div>'
            uncertain = data.get("uncertain", [])
            out += f'<p class="report-note">{escape(report["filename"])} · {len(uncertain)} field(s) explicitly marked uncertain</p>'
            for field, value in data.items():
                if field in {"item_name", "sources", "source_url"}:
                    continue
                out += f'<details class="research-field"><summary>{escape(human_label(field))}</summary><div class="field-content">{value_html(value)}</div></details>'
            out += '<p><a href="#sources">Read the source register</a></p></section>'
        return out

    def sources_content():
        out = '<div class="source-filter"><label for="source-search">Find a source by title, publisher, topic or ID</label><input id="source-search" type="search" placeholder="For example: accessibility, UI01 or W3C" autocomplete="off"><p id="source-count" aria-live="polite">' + str(len(sources)) + ' source records</p></div><p id="source-empty" hidden>No matching sources. Clear or change the search terms.</p><div class="source-register">'
        for source in sources:
            sid = str(source.get("id", ""))
            url = safe_url(source.get("url", ""))
            title = str(source.get("title", "Source"))
            search = " ".join(str(source.get(k, "")) for k in ["id", "title", "publisher", "evidence_class", "evidence", "supported_claims", "note", "limitations"])
            out += f'<article class="source-entry" id="source-{slug(sid)}" data-search="{escape(search.lower())}"><h3><span class="source-id">{escape(sid)}</span> ' + (f'<a href="{escape(url)}" target="_blank" rel="noopener noreferrer">{escape(title)}</a>' if url else escape(title)) + '</h3>'
            out += '<dl class="source-meta">' + "".join(f'<div><dt>{label}</dt><dd>{value_html(source[key])}</dd></div>' for key, label in [("publisher", "Publisher"), ("evidence_class", "Evidence"), ("evidence", "Evidence"), ("published_or_updated", "Published / updated"), ("accessed_on", "Accessed"), ("supported_claims", "Supports"), ("note", "What was read"), ("limitations", "Limitations")] if source.get(key)) + '</dl></article>'
        return out + '</div><button type="button" class="secondary" data-download="sources-json">Download source register JSON</button>'

    process = [('intake', 'Frame the task', 'workflow'), ('references', 'Study references', 'references'), ('ux', 'Map the flow', 'workflow'), ('directions', 'Choose a direction', 'quality'), ('system', 'Define the system', 'formats'), ('prototype', 'Build the flow', 'tools'), ('evaluate', 'Evaluate & revise', 'quality'), ('handoff', 'Review the build', 'workflow')]
    process_html = '<section class="process-overview"><h3>From one task to an evaluated design</h3><ol class="process-map">' + "".join(f'<li><a href="#{target if target in chapter_ids else "workflow"}"><span>{i + 1}</span>{label}</a></li>' for i, (_, label, target) in enumerate(process)) + '</ol><p class="small">Return to an earlier step when evidence changes a decision. AI proposes; a person chooses and reviews.</p></section>'
    teaching_html = '''<section class="teaching-example" aria-labelledby="example-heading"><div class="example-heading"><h3 id="example-heading">A design choice you can inspect</h3><span class="example-label">Synthetic teaching example</span></div><div class="example-layout"><form class="sample-form" id="teaching-form"><h4>Book a studio visit</h4><p>Choose an available visit time.</p><label for="visit-time">Visit time</label><select id="visit-time"><option value="friday">Friday, 2:00 pm</option><option value="saturday">Saturday, 10:00 am</option></select><p id="visit-error" class="sample-error" hidden>Friday, 2:00 pm is no longer available. Choose another time.</p><button type="submit" id="visit-button">Book visit</button><p id="visit-result" class="sample-result" role="status" hidden></p></form><div class="example-annotation"><h4>Why this choice?</h4><p>The action names the outcome. The field has a persistent label. An unavailable time gets a specific explanation and a recovery route.</p><div class="example-controls"><span id="example-mode">Showing the main state</span><button type="button" class="secondary" id="toggle-example" aria-pressed="false">Show unavailable time</button></div><p class="small">Try the control and recover by choosing Saturday. This is simulated; no visit is booked.</p></div></div></section>'''
    sections = []
    for chapter in chapters:
        cid = str(chapter["id"])
        body = f'<p class="chapter-intro prose">{text(chapter.get("intro", ""))}</p>' if chapter.get("intro") else ""
        if cid == "start":
            body += '<div class="starter-actions"><button type="button" data-copy-prompt="0">Copy starter prompt</button><button type="button" class="secondary" data-select-prompt="0">Select starter text</button><a class="text-action" href="#prompt-start">Read the prompt first</a></div>' + process_html + teaching_html
        body += "".join(render_block(b) for b in chapter.get("blocks", []))
        if cid == "prompts":
            body += prompt_content()
        elif cid == "templates":
            body += template_content()
        elif cid == "research":
            body += research_content()
        elif cid == "sources":
            body += sources_content()
        sections.append(f'<section class="chapter" id="{escape(cid)}" aria-labelledby="heading-{escape(cid)}"><h2 id="heading-{escape(cid)}" tabindex="-1">{text(chapter.get("title", cid))}</h2>{body}</section>')
    navigation = '<ol class="chapter-links">' + "".join(f'<li><a href="#{escape(c["id"])}" data-chapter="{escape(c["id"])}">{escape(c.get("title", c["id"]))}</a></li>' for c in chapters) + '</ol>'
    bundle = {"guide": guide, "prompts": prompts, "downloads": downloads, "sources": sources, "reportFiles": [r["filename"] for r in reports]}
    template = (BASE / "viewer.template.html").read_text(encoding="utf-8")
    output = template.replace("@@NAVIGATION@@", navigation).replace("@@CHAPTERS@@", "\n".join(sections)).replace("@@BUNDLE@@", json_script(bundle)).replace("@@DATE@@", escape(guide.get("date", "2026-10-14")))
    if "@@" in output:
        raise ValueError("An unreplaced build marker remains")
    (BASE / "index.html").write_text(output, encoding="utf-8")
    print(f"Built index.html: {len(chapters)} chapters, {len(prompts)} prompts, {len(reports)} reports, {len(sources)} sources.")


if __name__ == "__main__":
    build()
