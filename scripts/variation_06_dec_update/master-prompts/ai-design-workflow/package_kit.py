#!/usr/bin/env python3
"""Create a portable bundle from an explicit allowlist of authored artifacts."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

BASE = Path(__file__).resolve().parent
FILES = [
    "index.html", "README.txt", "kit-prompts.json", "guide-content.json",
    "project.template.json", "artifact-records.json", "tokens.example.json",
    "source-index.json", "claim-audit.json", "verification.json", "context.json",
    "outline.yaml", "fields.yaml", "build_kit.py", "viewer.template.html",
    "assemble_sources.py", "validate_bundle.py", "package_kit.py", "DESIGN.md",
    "PRODUCT.md", "SKILL.md",
    "references/reference-led-workflow.md", "references/visual-craft.md",
    "references/product-types.md", "references/verification.md",
    "references/hris-lessons.md", "references/research-notes-2026-11.md",
    "references/refresh-sources-2026-11.json", ".impeccable/design.json", "examples/quakeresq-03-preference.json",
    "examples/quakeresq-03-tokens.json",
]


def main():
    archive = BASE / "ui-ux-design-kit.zip"
    paths = [BASE / file for file in FILES]
    paths.extend(sorted((BASE / "results").glob("*.json")))
    paths.extend(sorted(path for path in (BASE / "references/research-prompts").glob("*") if path.is_file()))
    missing = [path.name for path in paths if not path.exists()]
    if missing:
        raise FileNotFoundError(f"Missing package files: {missing}")
    with ZipFile(archive, "w", compression=ZIP_DEFLATED) as output:
        for path in paths:
            output.write(path, "ui-ux-design-kit/" + str(path.relative_to(BASE)))
    with ZipFile(archive) as output:
        if output.testzip() is not None:
            raise ValueError("Archive integrity check failed")
        print(f"Packaged {len(output.namelist())} files: {archive.name}")
    print("Direction-decision metadata, browser screenshots and local preview server are excluded.")


if __name__ == "__main__":
    main()
