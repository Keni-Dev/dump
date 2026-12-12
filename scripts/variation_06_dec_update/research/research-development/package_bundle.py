#!/usr/bin/env python3
"""Package the self-contained skill; optionally install a new copy without overwriting."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parents[1] / "master-prompts" / "research-development"


def manifest(folder: Path) -> dict[str, dict]:
    result = {}
    for path in sorted(folder.rglob("*")):
        if not path.is_file() or path.name == ".DS_Store" or "__pycache__" in path.parts:
            continue
        raw = path.read_bytes()
        result[path.relative_to(folder).as_posix()] = {
            "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
        }
    if "SKILL.md" not in result or "00_INDEX.md" not in result:
        raise ValueError("The source must contain the completed skill and human index")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install-to", type=Path, help="Create this skill directory if absent; never replace an existing different copy")
    args = parser.parse_args()
    files = manifest(SOURCE)
    distribution = ROOT / "dist"
    distribution.mkdir(exist_ok=True)
    archive = distribution / "research-development.zip"
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as bundle:
        for relative in files:
            info = zipfile.ZipInfo(f"research-development/{relative}", date_time=(2026, 10, 17, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            bundle.writestr(info, (SOURCE / relative).read_bytes())
    with zipfile.ZipFile(archive) as bundle:
        assert bundle.testzip() is None, "Archive CRC check failed"
        assert set(bundle.namelist()) == {f"research-development/{p}" for p in files}
        for relative, record in files.items():
            assert hashlib.sha256(bundle.read(f"research-development/{relative}")).hexdigest() == record["sha256"]
    record = {
        "created_on": "2026-10-17", "skill": "research-development",
        "source": str(SOURCE), "archive": str(archive), "files": files,
        "verification": "Archive file list, CRC, and every content hash matched the source",
    }
    if args.install_to:
        destination = args.install_to.expanduser().absolute()
        if destination.is_symlink():
            raise SystemExit(f"Preserved existing symlink; installation not performed: {destination}")
        if destination.exists():
            if not destination.is_dir() or manifest(destination) != files:
                raise SystemExit(f"Preserved existing different content; installation not performed: {destination}")
            installation_status = "Existing identical copy verified; no changes"
        else:
            shutil.copytree(SOURCE, destination, ignore=shutil.ignore_patterns(".DS_Store", "__pycache__"))
            installation_status = "Created a new skill copy"
        assert manifest(destination) == files, "Installed file hashes do not match the source"
        record["installation"] = {"path": str(destination), "status": installation_status, "all_hashes_match": True}
    (ROOT / "package-manifest.json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({k: v for k, v in record.items() if k != "files"}, indent=2))
    print(f"Files verified: {len(files)}")


if __name__ == "__main__":
    main()
