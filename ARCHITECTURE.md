# Live rules and local checks

Start with AGENTS.md. The Documents entry point tells participating agents to check the trusted origin once per task, then read the live file. Local edits take effect on the next read. An agent must load the parent instructions and be able to run commands. There is no scheduled service. For a harness that ignores parent files, configure it to read the same entry point.

## Startup

From this checkout in PowerShell, use the existing virtual environment or another trusted Python 3.11+ interpreter. The tools use only the standard library.

```powershell
.\.venv\Scripts\python.exe -IB tools/refresh.py
.\.venv\Scripts\python.exe -IB tools/refresh.py --apply
```

The first command compares HEAD with origin/main without fetching. The second checks again, previews a fetch, fetches main and checks ancestry, file modes, the proposed checkout and local state before a fast-forward. Only use this with a trusted origin and checkout. Upstream changes can include executable Python source and agent instructions. Git may transfer objects even when the checkout stays unchanged. Use check-only if a large transfer is possible.

Exit 0 means current or updated. Other results require review. Local commits must reach origin/main before later remote commits can fast-forward them. No automatic push, stash, reset, deletion, rename or conflict resolution. If offline, use the local rules and disclose the failed check.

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

Tests validate the four JSON/YAML copies against the schema and each other, exercise redaction and use temporary local Git repositories for updates. Maintain AGENTS.md first, then mirror rule changes in the domain files, harness summaries and machine-readable copies.
