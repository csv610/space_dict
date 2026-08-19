#!/usr/bin/env python3
"""Validate and optionally normalize the Air and Space Dictionary sources."""

from __future__ import annotations

import argparse
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CHAPTERS = sorted((ROOT / "chapters").glob("*.tex"))
ENTRY_RE = re.compile(r"^\\dictentry\{([^{}]*)\}\{.*\}\{([^{}]*)\}\s*$")

REMOVE_DUPLICATES = {
    ("chapter4_drones.tex", "Autonomous Flight"),
    ("chapter4_drones.tex", "Battery"),
    ("chapter2_aerospace.tex", "Composite Material"),
    ("chapter4_drones.tex", "GNSS"),
    ("chapter4_drones.tex", "GPS"),
    ("chapter4_drones.tex", "ADS-B"),
    ("chapter2_aerospace.tex", "Pitot Tube"),
    ("chapter2_aerospace.tex", "Ramjet"),
    ("chapter2_aerospace.tex", "Static Port"),
    ("chapter3_rocket_missile.tex", "Thrust-to-Weight Ratio"),
    ("chapter4_drones.tex", "Accelerometer"),
    ("chapter4_drones.tex", "Propeller"),
    ("chapter4_drones.tex", "Telemetry"),
    ("chapter2_aerospace.tex", "Turbojet"),
    ("chapter2_aerospace.tex", "Turbofan"),
}

RENAME_ENTRIES = {
    ("chapter2_aerospace.tex", "Combustion Chamber"): "Gas-Turbine Combustion Chamber",
    ("chapter3_rocket_missile.tex", "Combustion Chamber"): "Rocket Combustion Chamber",
    ("chapter5_spacescience.tex", "Transponder"): "Satellite Transponder",
}


def entry_lines(path: Path):
    return [line.rstrip("\n") for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def sort_key(line: str):
    match = ENTRY_RE.match(line)
    term = match.group(1) if match else line
    return re.sub(r"[^a-z0-9]+", "", term.casefold())


def normalize(path: Path, deduplicate: bool = False):
    raw_lines = path.read_text(encoding="utf-8").splitlines()
    comments = [line for line in raw_lines if line.strip().startswith("%")]
    lines = [line.rstrip("\n") for line in raw_lines if line.strip() and not line.strip().startswith("%")]
    if deduplicate:
        kept = []
        for line in lines:
            match = ENTRY_RE.match(line)
            term = match.group(1) if match else ""
            if (path.name, term) in REMOVE_DUPLICATES:
                continue
            replacement = RENAME_ENTRIES.get((path.name, term))
            if replacement:
                line = line.replace(f"\\dictentry{{{term}}}", f"\\dictentry{{{replacement}}}", 1)
            kept.append(line)
        lines = kept
    if not all(ENTRY_RE.match(line) for line in lines):
        raise SystemExit(f"Unrecognized non-entry line in {path}")
    prefix = "\n".join(comments)
    body = "\n\n".join(sorted(lines, key=sort_key))
    path.write_text((prefix + "\n\n" if prefix else "") + body + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--fix-order", action="store_true", help="sort entries alphabetically in each chapter")
    parser.add_argument("--fix-duplicates", action="store_true", help="remove or rename known duplicate terms")
    args = parser.parse_args()

    if args.fix_order:
        for chapter in CHAPTERS:
            normalize(chapter, deduplicate=args.fix_duplicates)
    elif args.fix_duplicates:
        for chapter in CHAPTERS:
            normalize(chapter, deduplicate=True)

    locations = defaultdict(list)
    errors = []
    ordering_errors = []
    total = 0
    for chapter in CHAPTERS:
        previous = ""
        for line_number, raw in enumerate(chapter.read_text(encoding="utf-8").splitlines(), 1):
            if not raw.strip() or raw.strip().startswith("%"):
                continue
            match = ENTRY_RE.match(raw)
            if not match:
                errors.append(f"{chapter}:{line_number}: malformed entry")
                continue
            current = sort_key(raw)
            if previous and current < previous:
                ordering_errors.append(f"{chapter}:{line_number}: out-of-order entry")
            previous = current
            locations[match.group(1)].append((chapter.name, line_number))
            total += 1

    duplicate_terms = {term: locs for term, locs in locations.items() if len(locs) > 1}
    print(f"entries: {total}")
    print(f"unique terms: {len(locations)}")
    print(f"duplicate terms: {len(duplicate_terms)}")
    for error in errors:
        print(error)
    for error in ordering_errors:
        print(error)
    if errors or ordering_errors or duplicate_terms:
        for term, locs in sorted(duplicate_terms.items()):
            print(f"duplicate: {term}: {locs}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
