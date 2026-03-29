#!/usr/bin/env python3

from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path


STRICT_HEADING_RE = re.compile(r"^(#{1,6})[ \t]+(.+?)\s*$")
LOOSE_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")


def fail(message: str) -> None:
    raise SystemExit(message)


def normalize_spaces(text: str) -> str:
    return " ".join(text.split())


def strip_accents(text: str) -> str:
    return "".join(char for char in unicodedata.normalize("NFKD", text) if not unicodedata.combining(char))


def parse_headings(text: str) -> list[tuple[int, str]]:
    headings: list[tuple[int, str]] = []
    for lineno, raw_line in enumerate(text.splitlines(), start=1):
        match = STRICT_HEADING_RE.match(raw_line)
        if not match:
            continue
        level, title = match.groups()
        headings.append((lineno, f"{level} {normalize_spaces(title)}"))
    return headings


def parse_loose_headings(text: str) -> list[tuple[int, str]]:
    headings: list[tuple[int, str]] = []
    for lineno, raw_line in enumerate(text.splitlines(), start=1):
        normalized_line = unicodedata.normalize("NFKC", raw_line)
        match = LOOSE_HEADING_RE.match(normalized_line)
        if not match:
            continue
        level, title = match.groups()
        headings.append((lineno, f"{level} {normalize_spaces(title)}"))
    return headings


def normalize_for_comparison(text: str) -> str:
    return strip_accents(normalize_spaces(unicodedata.normalize("NFKC", text))).casefold()


def main() -> None:
    if len(sys.argv) < 3:
        fail("usage: check_markdown_sections.py <path> <expected-heading> [<expected-heading> ...]")

    path = Path(sys.argv[1])
    expected_headings = sys.argv[2:]

    if not path.exists():
        fail(f"missing markdown file: {path}")

    text = path.read_text()
    strict_headings = parse_headings(text)
    strict_lookup = {heading: lineno for lineno, heading in strict_headings}

    loose_headings = parse_loose_headings(text)
    loose_lookup = {normalize_for_comparison(heading): (lineno, heading) for lineno, heading in loose_headings}

    for expected_heading in expected_headings:
        if expected_heading in strict_lookup:
            continue

        normalized_expected = normalize_for_comparison(expected_heading)
        similar = loose_lookup.get(normalized_expected)
        if similar is not None:
            lineno, found_heading = similar
            fail(
                f"missing required heading {expected_heading!r} in {path}; "
                f"closest heading at line {lineno}: {found_heading!r}. "
                "Review accents and heading spacing after '#'."
            )

        fail(f"missing required heading {expected_heading!r} in {path}")


if __name__ == "__main__":
    main()
