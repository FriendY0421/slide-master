#!/usr/bin/env python3
"""Read-only PPTX text-size triage for the actual export, not a render verdict."""
import argparse
import json
import re
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main",
      "p": "http://schemas.openxmlformats.org/presentationml/2006/main"}
SLIDE = re.compile(r"ppt/slides/slide(\d+)\.xml")
SECONDARY = {"ftr", "dt", "sldNum", "hdr"}


def sized(*nodes):
    for node in nodes:
        if node is not None and node.get("sz"):
            try:
                pt = int(node.get("sz")) / 100
                if pt > 0:
                    return pt
            except ValueError:
                pass
    return None


def inspect(path, target=21):
    pages = []
    with ZipFile(path) as pptx:
        slides = [(int(m[1]), name) for name in pptx.namelist()
                  if (m := SLIDE.fullmatch(name))]
        if not slides:
            raise ValueError("No slide parts found")
        for part, name in sorted(slides):
            root = ET.fromstring(pptx.read(name))
            counts = Counter({"below_target": 0, "below_18pt": 0,
                              "unresolved": 0, "autofit_bodies": 0,
                              "secondary_runs": 0, "content_runs": 0})
            sizes = []
            for host in list(root.findall(".//p:sp", NS)) + list(root.findall(".//a:tc", NS)):
                body = host.find("p:txBody", NS)
                if body is None:
                    body = host.find("a:txBody", NS)
                if body is None:
                    continue
                placeholder = host.find("p:nvSpPr/p:nvPr/p:ph", NS)
                secondary = placeholder is not None and placeholder.get("type") in SECONDARY
                if not secondary and body.find("a:bodyPr/a:normAutofit", NS) is not None:
                    counts["autofit_bodies"] += 1
                for paragraph in body.findall("a:p", NS):
                    props = paragraph.find("a:pPr", NS)
                    level = props.get("lvl", "0") if props is not None else "0"
                    style = (body.find(f"a:lstStyle/a:lvl{int(level)+1}pPr/a:defRPr", NS)
                             if level.isdigit() and 0 <= int(level) < 9 else None)
                    for run in list(paragraph.findall("a:r", NS)) + list(paragraph.findall("a:fld", NS)):
                        if not (run.findtext("a:t", default="", namespaces=NS) or "").strip():
                            continue
                        if secondary:
                            counts["secondary_runs"] += 1
                            continue
                        counts["content_runs"] += 1
                        pt = sized(run.find("a:rPr", NS),
                                   paragraph.find("a:pPr/a:defRPr", NS), style,
                                   body.find("a:lstStyle/a:defPPr/a:defRPr", NS))
                        if pt is None:
                            counts["unresolved"] += 1
                            continue
                        sizes.append(pt)
                        counts["below_target"] += pt < target
                        counts["below_18pt"] += pt < 18
            pages.append({"slide_part": part, **counts, "min_resolved_pt": min(sizes, default=None)})
    return {"target_pt": target, "slides": pages,
            "scope": "Estimated declared sizes for slide text and table cells only. Review unresolved inheritance, autofit, custom footnotes, actual slide order, chart labels and rendered output in PowerPoint. Not a pass/fail gate."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pptx", type=Path)
    parser.add_argument("--target", choices=(21, 25, 28, 30), type=int, default=21)
    options = parser.parse_args()
    print(json.dumps(inspect(options.pptx, options.target), indent=2))


if __name__ == "__main__":
    main()
