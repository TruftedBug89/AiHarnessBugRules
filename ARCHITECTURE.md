# Local checks

Documents/AGENTS.md points directly to the repository AGENTS.md. The optional preflight tool uses only the Python standard library.

## Local preflight

```powershell
.\.venv\Scripts\python.exe -IB tools/preflight.py inspect .
.\.venv\Scripts\python.exe -IB tools/preflight.py scan src/ai_harness_rules/cli.py
```

Use inspect for immediate child counts only (5,000 entries max). Scan accepts 1 to 32 explicitly selected ordinary UTF-8 source or Markdown files, up to 1 MiB each. It rejects known sensitive paths, links, reparse points, unsupported types and binary data. Only use trusted, stable local paths. Names cannot identify every sensitive file. Never supply credential files, personal records, chat data or unknown material.

Each JSON line identifies the input by position starting at 1. Hits contain a line number and category only. Check for likely credential assignments, common token formats, URL credentials, emails and home paths. No snippets, filenames, telemetry or saved report. Exit 0 means complete with no matches, 1 means findings and 2 means incomplete or refused. Stop at 20 hits per file. Patterns miss some private data and can flag examples. Keep flagged content out of context.

## Verification

Run from the root with Python containing pytest, PyYAML and jsonschema. On this workstation use the existing Python 3.12 installation.

```powershell
& "$HOME/AppData/Local/Programs/Python/Python312/python.exe" -B -m pytest -q -p no:cacheprovider
```

Tests validate the four JSON/YAML copies against the schema and each other and exercise redaction. Maintain AGENTS.md first, then mirror rule changes in the domain files, harness summaries and machine-readable copies.
