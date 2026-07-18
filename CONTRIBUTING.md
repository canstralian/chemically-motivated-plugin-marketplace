# Contributing

Add each plugin to the table under `## Plugins` in `README.md`.

Each entry must include:

- A unique plugin name linked to its canonical HTTPS repository or documentation.
- A concise category.
- A factual description that includes required configuration.

Run the marketplace validation before opening a pull request:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_marketplace.py README.md
```
