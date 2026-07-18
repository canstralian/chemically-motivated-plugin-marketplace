"""Tests for the marketplace README validator."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.validate_marketplace import validate_marketplace


def readme_with(rows: str) -> str:
    """Build a minimal README containing a plugin table."""
    return f"""# Marketplace

## Plugins

| Plugin | Category | Description |
| --- | --- | --- |
{rows}

## Contributing
"""


class ValidateMarketplaceTests(unittest.TestCase):
    """Exercise valid and malformed marketplace tables."""

    def test_accepts_valid_plugin(self) -> None:
        errors = validate_marketplace(
            readme_with("| [Example](https://example.com/plugin) | Search | Finds records. |")
        )

        self.assertEqual(errors, [])

    def test_requires_plugins_section(self) -> None:
        errors = validate_marketplace("# Marketplace\n")

        self.assertEqual(errors, ["README.md must contain a '## Plugins' section"])

    def test_rejects_non_https_link(self) -> None:
        errors = validate_marketplace(
            readme_with("| [Example](http://example.com/plugin) | Search | Finds records. |")
        )

        self.assertEqual(errors, ["Plugin row 1 must start with one HTTPS Markdown link"])

    def test_rejects_duplicate_name_and_url(self) -> None:
        errors = validate_marketplace(
            readme_with(
                "| [Example](https://example.com/plugin/) | Search | Finds records. |\n"
                "| [example](https://example.com/plugin) | Search | Finds more records. |"
            )
        )

        self.assertEqual(
            errors,
            [
                "Plugin row 2 duplicates plugin name 'example'",
                "Plugin row 2 duplicates plugin URL 'https://example.com/plugin'",
            ],
        )

    def test_rejects_missing_category_and_description(self) -> None:
        errors = validate_marketplace(
            readme_with("| [Example](https://example.com/plugin) | | |")
        )

        self.assertEqual(
            errors,
            [
                "Plugin row 1 must include a category",
                "Plugin row 1 must include a description",
            ],
        )

    def test_rejects_malformed_row(self) -> None:
        errors = validate_marketplace(
            readme_with("| [Example](https://example.com/plugin) | Search |")
        )

        self.assertEqual(errors, ["Plugin row 1 must contain exactly 3 cells"])


if __name__ == "__main__":
    unittest.main()
