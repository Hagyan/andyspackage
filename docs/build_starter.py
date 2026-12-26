#!/usr/bin/env python3
"""Reproducibly package the approved Overleaf starter files only."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
entries = (
    "main.tex",
    "formatting-playground.tex",
    "andysnotes.sty",
    "andyspackage.sty",
    "andyspics.sty",
    "docs/references.bib",
)
target = root / "downloads" / "AndysPackage-Overleaf-Starter.zip"
target.parent.mkdir(exist_ok=True)
# A stable timestamp avoids unrelated differences each time this is rebuilt.
with ZipFile(target, "w", compression=ZIP_DEFLATED) as bundle:
    for name in entries:
        info = ZipInfo(name, (1980, 1, 1, 0, 0, 0))
        info.compress_type = ZIP_DEFLATED
        info.external_attr = 0o100644 << 16
        bundle.writestr(info, (root / name).read_bytes())
with ZipFile(target) as bundle:
    assert tuple(bundle.namelist()) == entries
    for name in entries:
        assert bundle.read(name) == (root / name).read_bytes()
print(f"{target.relative_to(root)}: {len(entries)} verified files")
