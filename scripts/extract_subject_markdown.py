#!/usr/bin/env python3
"""Read the printed LUP PDF and emit structured subject data as JSON.

The script is deliberately read-only. Codex uses its JSON output to author the
Markdown files through apply_patch, while the original PDF remains unchanged.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import unicodedata
from collections import Counter
from pathlib import Path


PDFTOTEXT = Path(
    "/Users/mr.leafstick/.cache/codex-runtimes/codex-primary-runtime/"
    "dependencies/native/poppler/poppler/bin/pdftotext"
)


def compact(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def slugify(value: str) -> str:
    value = (
        value.replace("æ", "ae")
        .replace("Æ", "Ae")
        .replace("ø", "oe")
        .replace("Ø", "Oe")
        .replace("å", "aa")
        .replace("Å", "Aa")
    )
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    value = re.sub(r"[^a-zA-Z0-9]+", "-", value).strip("-").lower()
    return value


def clean_title(raw: str) -> str:
    title = re.split(r"\s+-\s+specialeretning(?:er)?\s*:", raw, flags=re.I)[0]
    title = re.sub(r"\s+obs\s*$", "", title, flags=re.I)
    title = re.sub(r"\s+", " ", title).strip()
    return title


def scope_from(context: str, heading: str) -> str:
    explicit = re.search(r"specialeretning(?:er)?\s*:\s*(.*)$", heading, re.I)
    if explicit:
        scope = re.sub(r"\s+obs\s*$", "", explicit.group(1), flags=re.I)
        return compact(scope)
    title_scopes = [code for code in ("ITS", "DTI", "DTP") if f"({code})" in heading.upper()]
    if title_scopes:
        return " og ".join(title_scopes)
    lowered = context.lower()
    scopes = []
    if "it-supporter" in lowered or re.search(r"\bits\b", lowered):
        scopes.append("ITS")
    if "infrastruktur" in lowered or re.search(r"\bdti\b", lowered):
        scopes.append("DTI")
    if "programmering" in lowered or re.search(r"\bdtp\b", lowered):
        scopes.append("DTP")
    return " og ".join(scopes) if scopes else "Afventer faglig kontrol"


def is_noise(line: str) -> bool:
    stripped = line.strip("\f ")
    return (
        not stripped
        or stripped.startswith("https://aarhustech.itslearning.com/plans/")
        or stripped.startswith("25.04.2025, 09.37")
        or stripped == "itslearning - Itslearning"
    )


def chunks(lines: list[str]) -> list[str]:
    result: list[str] = []
    current: list[str] = []
    for raw in lines:
        if is_noise(raw):
            if current:
                result.append(compact(" ".join(current)))
                current = []
            continue
        line = compact(raw.strip("\f"))
        if not line:
            if current:
                result.append(compact(" ".join(current)))
                current = []
        else:
            current.append(line)
    if current:
        result.append(compact(" ".join(current)))
    return [item for item in result if item]


def split_sections(lines: list[str]) -> dict[str, list[str]]:
    sections = {"feedback": [], "assessment": [], "basis": [], "criteria": [], "deficiencies": []}
    current = None
    for raw in lines:
        text = compact(raw.strip("\f"))
        low = text.lower().rstrip(":")
        if not text or is_noise(raw):
            if current:
                sections[current].append("")
            continue
        if low == "beskrivelse":
            continue
        if "løbende evaluering og feedback" in low:
            current = "feedback"
            continue
        if low.startswith("afsluttende bedømmelse"):
            current = "assessment"
            continue
        if low == "bedømmelsesgrundlag":
            current = "basis"
            continue
        if low == "bedømmelseskriterier":
            current = "criteria"
            continue
        if "væsentlige og uvæsentlige mangler" in low:
            current = "deficiencies"
            continue
        if current:
            sections[current].append(raw)
    return {name: chunks(value) for name, value in sections.items()}


def paragraphs(items: list[str], empty_note: str) -> str:
    if not items:
        return f"<!-- REDAKTION: {empty_note} -->"
    output = []
    for item in items:
        item = item.replace("–", "-")
        if item.lower().startswith("følgende") or item.lower().startswith("underviseren giver"):
            output.append(item)
        else:
            output.append(f"- {item}")
    return "\n\n".join(output)


def deficiencies_markdown(items: list[str]) -> str:
    twelve: list[str] = []
    two: list[str] = []
    target = twelve
    for item in items:
        lowered = item.lower()
        if "tilstrækkelige præstation" in lowered or re.search(r"\b02\b", lowered):
            target = two
            continue
        if "fremragende præstation" in lowered or re.search(r"\b12\b", lowered):
            target = twelve
            continue
        target.append(item)
    return (
        "{{< var karakter-12-standard >}}\n\n"
        + paragraphs(twelve, "Indsæt de fagspecifikke kendetegn for karakteren 12.")
        + "\n\n{{< var karakter-02-standard >}}\n\n"
        + paragraphs(two, "Indsæt de fagspecifikke kendetegn for karakteren 02.")
    )


def assessment_form(lines: list[str]) -> str:
    for raw in lines:
        text = compact(raw)
        match = re.search(r"Afsluttende bedømmelse\s*\(([^)]+)\)", text, re.I)
        if match:
            return compact(match.group(1)).replace("ikkebestået", "ikke bestået")
    return "Afventer faglig kontrol"


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Brug: extract_subject_markdown.py /sti/til/lup.pdf")
    pdf = Path(sys.argv[1]).resolve()
    raw = subprocess.run(
        [str(PDFTOTEXT), "-layout", str(pdf), "-"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    lines = raw.splitlines()
    subject_re = re.compile(r"^\s{8,}(\d{4,5}(?:/\d{4,5})?)\s+([^0-9].*?)\s*$")
    context = ""
    current = None
    found = []

    def finish() -> None:
        nonlocal current
        if current:
            source_lines = current.pop("lines")
            current["assessment_form"] = assessment_form(source_lines)
            current["sections"] = split_sections(source_lines)
            found.append(current)
            current = None

    for line in lines:
        if "Emne:" in line:
            finish()
            context = compact(line)
            continue
        hmatch = re.search(r"Emne:\s*H([1-6])\b", context, re.I)
        match = subject_re.match(line)
        if hmatch and match:
            finish()
            number, raw_name = match.groups()
            current = {
                "level": f"H{hmatch.group(1)}",
                "number": number,
                "raw_name": compact(raw_name),
                "name": clean_title(compact(raw_name)),
                "scope": scope_from(context, compact(raw_name)),
                "context": context,
                "lines": [],
            }
            continue
        if current:
            current["lines"].append(line)
    finish()

    duplicate_keys = Counter((item["level"], item["number"]) for item in found)
    for item in found:
        title_without_number = re.sub(rf"^{item['number']}\s+", "", item["name"])
        base_slug = slugify(title_without_number)
        if duplicate_keys[(item["level"], item["number"])] > 1:
            base_slug += "-" + slugify(item["scope"])
        item["slug"] = base_slug
        number_slug = item["number"].replace("/", "-")
        item["path"] = f"{item['level']}/{number_slug}-{base_slug}.md"
        item["anchor"] = f"{item['level'].lower()}-{number_slug}-{base_slug}"

    json.dump(found, sys.stdout, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
