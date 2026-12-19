"""Fill an explicitly authored editable SVG progress slot, before preview/export."""
from __future__ import annotations
import argparse
from pathlib import Path
import re
import xml.etree.ElementTree as ET

SVG = "{http://www.w3.org/2000/svg}"
MARK = "data-slide-progress"
SLOT = re.compile(
    rb"""(<text\s+(?=[^<>]*\bdata-slide-progress\s*=\s*(['"])true\2)[^<>]*>)"""
    rb"""(\s*)(?:0/0|[1-9][0-9]*/[1-9][0-9]*)(\s*)(</text\s*>)""",
)

def planned_bytes(raw: bytes, label: str) -> bytes:
    root = ET.fromstring(raw)
    slots = [e for e in root.iter() if e.get(MARK) == "true"]
    if len(slots) != 1 or slots[0].tag != SVG+"text" or len(slots[0]):
        raise ValueError("expected exactly one marked, plain SVG text footer")
    if not re.fullmatch(r"(?:0/0|[1-9][0-9]*/[1-9][0-9]*)", (slots[0].text or "").strip()):
        raise ValueError("marked footer must contain 0/0 or current/total")
    pattern_matches = list(SLOT.finditer(raw))
    if len(pattern_matches) != 1:
        raise ValueError("could not isolate the marked text without rewriting unrelated SVG")
    start, end = pattern_matches[0].span()
    match = pattern_matches[0]
    new = raw[:start] + match[1] + match[3] + label.encode("ascii") + match[4] + match[5] + raw[end:]
    result = [e for e in ET.fromstring(new).iter() if e.get(MARK) == "true"]
    if (result[0].text or "").strip() != label:
        raise ValueError("marked element did not change; check comments or markup")
    return new

def sync(project: Path, check: bool=False) -> int:
    pages = sorted((project / "svg_output").glob("*.svg"))
    if not pages:
        raise ValueError("no authored pages in svg_output")
    changed = []
    for i, path in enumerate(pages, 1):
        if path.is_symlink():
            raise ValueError(f"{path.name}: source symlinks are not supported")
        raw = path.read_bytes()
        try:
            new = planned_bytes(raw, f"{i}/{len(pages)}")
        except (ET.ParseError, ValueError) as exc:
            raise ValueError(f"{path.name}: {exc}") from exc
        if raw != new:
            changed.append((path, new))
    if check and changed:
        raise ValueError("stale slide progress: " + ", ".join(p.name for p, _ in changed))
    if not check:
        for path, new in changed:
            path.write_bytes(new)
    return len(pages)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--check", action="store_true", help="Verify without modifying SVG")
    args = parser.parse_args()
    try:
        print(f"Verified {sync(args.project, args.check)} authored progress slots in export order.")
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Slide progress: {exc}\n")
