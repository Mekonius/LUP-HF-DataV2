#!/usr/bin/env python3
"""Emit proposed Markdown rewrites for assessment-basis bullet hierarchy.

The script only reads the subject files and prints JSON. Codex applies the
returned changes with apply_patch so authoring remains reviewable.
"""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WEIGHT = re.compile(r"(?:\b\d{1,3}\s*%|\(\s*0[.,]\d+\s*\)|\bvaegt(?:er|ning)?\b)", re.I)
EXPLANATION_START = re.compile(
    r"^(?:laerlingen|laerlingens|eleven|elevens|dette|det |der |demonstrere|"
    r"opnaa|laere|diskussion|traening|haandtering|anvende|implementere|her |"
    r"inkluderer|formaalet|vurdering|bedommer)",
    re.I,
)


def ascii_probe(value: str) -> str:
    return (
        value.lower()
        .replace("æ", "ae")
        .replace("ø", "oe")
        .replace("å", "aa")
    )


def is_parent(text: str) -> bool:
    probe = ascii_probe(text)
    return bool(WEIGHT.search(probe)) or (text.rstrip().endswith(":") and len(text) < 140)


def has_real_content(lines: list[str]) -> bool:
    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("<!--") or stripped.endswith("-->"):
            continue
        return True
    return False


def restructure(lines: list[str]) -> list[str]:
    if not has_real_content(lines):
        comments = [line for line in lines if line.strip().startswith("<!--")]
        result = [
            "",
            '::: {.missing-bedoemmelsesgrundlag custom-style="Heading 1"}',
            "DER MANGLER BEDØMMELSESGRUNDLAG",
            ":::",
            "",
        ]
        result.extend(comments or ["<!-- REDAKTION: Indsæt bedømmelsesgrundlaget for faget. -->"])
        result.append("")
        return result

    bullet_entries: list[tuple[int, str]] = []
    for index, line in enumerate(lines):
        match = re.match(r"^(\s*)-\s+(.*)$", line)
        if match:
            bullet_entries.append((index, match.group(2).strip()))
    if not bullet_entries:
        return lines

    parents = {index for index, text in bullet_entries if is_parent(text)}
    if not parents:
        return lines

    output: list[str] = []
    active_parent = False
    in_bullets = False
    for index, line in enumerate(lines):
        match = re.match(r"^(\s*)-\s+(.*)$", line)
        if match:
            text = match.group(2).strip()
            parent = index in parents
            if parent:
                active_parent = True
                output.append(f"- {text}")
            elif active_parent and EXPLANATION_START.search(ascii_probe(text)):
                output.append(f"  - {text}")
            elif active_parent:
                # Between two weighted/category parents, an unweighted line is
                # normally an elaboration of the active assessment element.
                output.append(f"  - {text}")
            else:
                output.append(f"- {text}")
            in_bullets = True
            continue
        if not line.strip() and in_bullets:
            # Compact adjacent list items so CommonMark keeps their hierarchy.
            continue
        output.append(line.rstrip())
        if line.strip():
            in_bullets = False
    while output and not output[-1].strip():
        output.pop()
    return [""] + output + [""]


def main() -> None:
    changes = []
    for path in sorted(ROOT.glob("H[1-6]/*.md")):
        source = path.read_text(encoding="utf-8")
        lines = source.splitlines()
        start = next((i for i, line in enumerate(lines) if line.startswith("##### Bedømmelsesgrundlag")), None)
        end = next((i for i, line in enumerate(lines) if line.startswith("##### Bedømmelseskriterier")), None)
        if start is None or end is None or end <= start:
            continue
        replacement = restructure(lines[start + 1 : end])
        updated_lines = lines[: start + 1] + replacement + lines[end:]
        updated = "\n".join(updated_lines).rstrip() + "\n"
        if updated != source:
            changes.append(
                {
                    "path": str(path.relative_to(ROOT)),
                    "original": source,
                    "content": updated,
                }
            )
    print(json.dumps(changes, ensure_ascii=False))


if __name__ == "__main__":
    main()
