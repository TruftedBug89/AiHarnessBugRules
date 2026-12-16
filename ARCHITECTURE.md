# Local checks

The optional preflight tool uses only the Python standard library.

## Local preflight

```powershell
.\.venv\Scripts\python.exe -IB tools/preflight.py inspect .
.\.venv\Scripts\python.exe -IB tools/preflight.py scan src/ai_harness_rules/cli.py
```

Use inspect for immediate child counts only (5,000 entries max). Scan accepts 1 to 32 explicitly selected ordinary UTF-8 source or Markdown files, up to 1 MiB each. It rejects known sensitive paths, links, reparse points, unsupported types and binary data. Only use trusted, stable local paths. Names cannot identify every sensitive file. Never supply credential files, personal records, chat data or unknown material.

Each JSON line identifies the input by position starting at 1. Hits contain a line number and category only. Check for likely credential assignments, common token formats, URL credentials, emails and home paths. No snippets, filenames, telemetry or saved report. Exit 0 means complete with no matches, 1 means findings and 2 means incomplete or refused. Stop at 20 hits per file. Patterns miss some private data and can flag examples. Keep flagged content out of context.

## Verification

Run from the repository root with Python, pytest, PyYAML, and jsonschema available.

```powershell
python -B -m pytest -q -p no:cacheprovider
```

The tests check the instruction file layout, the JSON/YAML validator for external inputs, and the preflight tool.
