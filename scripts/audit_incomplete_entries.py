#!/usr/bin/env python3
"""Regenerate the repository's content-gap inventory from current entry files."""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
MANIFESTS = sorted((ROOT / "entries").rglob("entry.yaml"))
VALID_TYPES = {"power", "ground", "digital", "analog", "bus", "clock", "nc", "other"}
VALID_DIRECTIONS = {"input", "output", "bidirectional", "passive", "power-in", "power-out"}


def pinout_gaps(path: Path) -> set[str]:
    try:
        data = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError):
        return {"unreadable pinout"}
    pins = data.get("pins")
    layout = data.get("layout", {})
    sides = layout.get("sides")
    if not isinstance(pins, list) or not pins or not isinstance(sides, dict):
        return {"invalid pinout structure"}
    gaps = set()
    if any("id" not in pin for pin in pins):
        gaps.add("invalid pinout structure")
    if layout.get("package") not in {"ic", "module"}:
        gaps.add("invalid pinout structure")
    if any(re.fullmatch(r"Pin\s*\d+", str(pin.get("name", ""))) and re.fullmatch(r"Generic Pin\s*\d+|Terminal\s*\d+|Pin\s*\d+", str(pin.get("description", ""))) for pin in pins):
        gaps.add("generic pin labels")
    if any(pin.get("description") == f"Pin {pin.get('name')}" for pin in pins):
        gaps.add("placeholder pin descriptions")
    if any(pin.get("type") not in VALID_TYPES or pin.get("direction") not in VALID_DIRECTIONS | {None} for pin in pins):
        gaps.add("invalid pin roles")
    return gaps


rows = []
for manifest in MANIFESTS:
    data = yaml.safe_load(manifest.read_text()) or {}
    base = manifest.parent
    body_path = base / data.get("body", "index.md")
    body = body_path.read_text() if body_path.is_file() else ""
    gaps: set[str] = set()
    status = data.get("status")
    if status == "draft" and not data.get("fields") and not data.get("assets") and re.search(r"^-\s*$", body, re.M):
        gaps.add("empty draft template")
    if status in {"published", "deprecated"}:
        for pinout in data.get("pinouts") or []:
            gaps |= pinout_gaps(base / pinout.get("path", ""))
        if any(key not in (data.get("fields") or {}) for key in data.get("highlights") or []):
            gaps.add("broken highlight")
        if "file://" in body:
            gaps.add("local file link")
    if gaps:
        rows.append((data, manifest, gaps))


def links_for(label: str) -> list[str]:
    matches = [(data, path) for data, path, gaps in rows if label in gaps]
    return [f'- [{data.get("title", path.parent.name)}]({path.relative_to(ROOT)})' for data, path in sorted(matches, key=lambda item: str(item[1]))]


counts = {label: sum(label in gaps for _, _, gaps in rows) for label in (
    "empty draft template", "generic pin labels", "placeholder pin descriptions",
    "invalid pinout structure", "invalid pin roles", "broken highlight", "local file link",
)}
lines = [
    "# Entries with missing or incomplete information", "",
    f"Audit of {len(MANIFESTS)} entry manifests, including historical revisions. This checks content placeholders and local pinout structure; electrical values and external URLs still require manufacturer verification.", "",
    f'- **{counts["empty draft template"]} draft templates** have empty specifications, sources, and body sections.',
    f'- **{counts["generic pin labels"]} published or deprecated manifests** have numbered placeholder pin names and descriptions.',
    f'- **{counts["placeholder pin descriptions"]} published or deprecated manifests** have descriptions such as `Pin SW`.',
    f'- **{counts["invalid pinout structure"]} published or deprecated manifests** have missing or malformed pinout structure.',
    f'- **{counts["invalid pin roles"]} published or deprecated manifests** have unsupported pin types or directions.',
    "", f"**Unique entries flagged: {len(rows)}.**", "",
]
groups = defaultdict(list)
for data, manifest, gaps in rows:
    if "empty draft template" in gaps:
        groups[data.get("category", "uncategorized")].append((data, manifest))
lines += ["## Empty draft templates", ""]
for category, items in sorted(groups.items()):
    lines += [f"### {category} ({len(items)})", ""]
    for data, path in sorted(items, key=lambda item: item[0].get("title", "").lower()):
        lines.append(f'- [{data.get("title", path.parent.name)}]({path.relative_to(ROOT)})')
    lines.append("")
for label, heading, explanation in (
    ("generic pin labels", "Numbered placeholder pinouts", "These files still need actual signal names, descriptions, and package verification."),
    ("placeholder pin descriptions", "Pinouts with placeholder descriptions", "These pin names have no useful descriptions; their electrical roles and limits need checking against primary sources."),
    ("invalid pinout structure", "Malformed pinout files", "These files do not conform to PINOUT.md."),
    ("invalid pin roles", "Unsupported pin roles", "These files use values outside the pinout specification."),
    ("broken highlight", "Broken highlight references", "Highlighted fields are absent from their manifests."),
    ("local file link", "Local file links", "These bodies contain file:// links that cannot work for readers."),
):
    if counts[label]:
        lines += [f"## {heading}", "", explanation, "", *links_for(label), ""]
lines += ["## Audit criteria", "", "- Draft templates require empty `fields` and `assets` plus an empty body bullet.", "- Pinout checks read each published or deprecated manifest's declared JSON files and apply the repository's PINOUT.md value sets.", "- Historical revisions under `revisions/` are included so their reader-facing pinouts are checked too.", ""]
(ROOT / "INCOMPLETE_ENTRIES.md").write_text("\n".join(lines))
print(f"entries {len(MANIFESTS)} flagged {len(rows)}", counts)
