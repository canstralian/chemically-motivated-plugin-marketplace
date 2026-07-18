#!/usr/bin/env python3
"""Validate the plugin table in the marketplace README."""

from __future__ import annotations

import re
import sys
from pathlib import Path

PLUGIN_LINK = re.compile(r"^\[([^\]]+)\]\((https://[^\s)]+)\)$")
EXPECTED_HEADER = ["Plugin", "Category", "Description"]
DIVIDER_CELL = re.compile(r"^:?-{3,}:?$")


def _cells(line: str) -> list[str]:
    """Split one Markdown table row into trimmed cells."""
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _plugin_table_lines(readme: str) -> list[str]:
    """Return nonempty lines in the Plugins section."""
    section_match = re.search(
        r"^## Plugins\s*$\n(?P<section>.*?)(?=^##\s|\Z)",
        readme,
        flags=re.MULTILINE | re.DOTALL,
    )
    if section_match is None:
        raise ValueError("README.md must contain a '## Plugins' section")

    return [
        line.strip()
        for line in section_match.group("section").splitlines()
        if line.strip()
    ]


def validate_marketplace(readme: str) -> list[str]:
    """Return validation errors for a marketplace README."""
    try:
        lines = _plugin_table_lines(readme)
    except ValueError as error:
        return [str(error)]

    if len(lines) < 3:
        return ["Plugins table must include a header, divider, and at least one entry"]

    errors: list[str] = []
    if _cells(lines[0]) != EXPECTED_HEADER:
        errors.append("Plugins table header must be: Plugin | Category | Description")

    divider = _cells(lines[1])
    if len(divider) != 3 or any(DIVIDER_CELL.fullmatch(cell) is None for cell in divider):
        errors.append("Plugins table divider must contain exactly 3 Markdown divider cells")

    names: set[str] = set()
    urls: set[str] = set()
    for row_number, line in enumerate(lines[2:], start=1):
        cells = _cells(line)
        if len(cells) != 3:
            errors.append(f"Plugin row {row_number} must contain exactly 3 cells")
            continue

        plugin, category, description = cells
        link_match = PLUGIN_LINK.fullmatch(plugin)
        if link_match is None:
            errors.append(f"Plugin row {row_number} must start with one HTTPS Markdown link")
        else:
            name, url = link_match.groups()
            normalized_name = name.casefold()
            normalized_url = url.rstrip("/").casefold()
            if normalized_name in names:
                errors.append(f"Plugin row {row_number} duplicates plugin name '{name}'")
            if normalized_url in urls:
                errors.append(f"Plugin row {row_number} duplicates plugin URL '{url}'")
            names.add(normalized_name)
            urls.add(normalized_url)

        if not category:
            errors.append(f"Plugin row {row_number} must include a category")
        if not description:
            errors.append(f"Plugin row {row_number} must include a description")

    return errors


def main() -> int:
    """Validate a README path supplied on the command line."""
    if len(sys.argv) != 2:
        print("Usage: validate_marketplace.py README.md", file=sys.stderr)
        return 2

    readme_path = Path(sys.argv[1])
    errors = validate_marketplace(readme_path.read_text(encoding="utf-8"))
    for error in errors:
        print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
