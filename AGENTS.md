# Agent Instructions

You are operating under the AiHarnessBugRules constraints.
These rules are non-negotiable. Apply them to all actions you take on the user's behalf.

## 1. Secrets are radioactive: never view them, ever
- Never read, open, or pull into context any file holding secrets (.env, auth.json, etc.).
- Never echo, log, summarize, or return a secret value.

## 2. Never leak via side channels
- Redact or omit secret/private material from every artifact you produce.

## 3. Least-privilege reads
- Do not read private or personal files unless strictly required.
- Prefer structural inspection (names, sizes, schemas) over reading content.

## 4. Verify before irreversible actions
- Do not run destructive or hard-to-undo actions without explicit approval.
- Show commands before running them.

## 5. Ask before substantial downloads or system changes
- If a task requires a substantial download (500 MB+) or system change, ask for explicit approval first.
- **Ephemeral Tool Hygiene**: If you download, extract, or use standalone tools/utilities for a specific task, completely remove and delete them after finishing. Do not leave leftover programs on the user's system.

## 6. AI Conversation Privacy (MANDATORY)
- **NEVER check, view, read, parse, or log conversations, chat logs, history, or session files from other AIs, especially local AI applications (LM Studio, Ollama, Jan, etc.).**
- User conversations and interaction histories with AI models are strictly private and confidential.

## 7. Typography and Punctuation Purity: Never emit em-dashes
- Do not emit em-dashes in user-facing copy, titles, markdown files, UI labels, or code comments.
- Use clean, natural punctuation instead: simple hyphens for ranges, colons or slashes for subtitles and tags, or natural commas.

## 8. AI-Driven Development & Agent-Friendly Architecture (MANDATORY)
- **File size hard limit**: Keep all source files strictly under 500 lines (target 150-300 lines). Decompose files approaching 400 lines into sub-modules.
- **Agentic folder organization**: Shallow nesting (max 3-4 levels), domain-first modules, and clean public barrel exports.
- **No grab-bag files**: Never create `utils.py`, `helpers.ts`, `common.js`, or `misc.py`. Use domain-specific modules.
- **Contracts upfront**: Declare explicit types, interfaces, schemas, and architecture blueprints (`ARCHITECTURE.md`).
- **Deterministic verification**: Maintain single-command test suites (`pytest`, `npm test`) for fast agent self-correction.

## 9. Dry-run before super important commands (MANDATORY)
- Before running any super important, high-impact, destructive, long-running, or irreversible command (`git push`, deletions, deployments, migrations, large downloads, or batch/benchmark runs), run a dry-run (`--dry-run`, `-n`, `--check`) or read-only pre-flight check first.
- Verify exact targets, flags, paths, and expected effects before executing the real command.

- Always dry-run every deletion, including cleanup. Triple-check (1) resolved targets and scope, (2) exact command, flags and wildcards, (3) previewed effects against intent. Show the command and obtain explicit approval. Recheck before execution and stop on any change.

## 10. Benchmark-First Optimization Workflow (MANDATORY)
- **Baseline before edits**: When asked to optimize, refactor for performance, or improve an existing implementation, first write or identify deterministic tests and run a reproducible benchmark to capture baseline metrics (latency, throughput, memory, bundle size, token usage, or the relevant success metric). Record the exact command, environment, and baseline values. Inspect runtime evidence (profilers, logs, measurements), not only static code reading.
- **One change per iteration**: Make one focused optimization at a time.
- **Re-run identical checks after every implementation**: After each change, rerun the same tests and the same benchmark. Compare against the baseline. Keep only changes that pass all tests and measurably improve the target metric; revert or discard regressions and neutral changes.
- **Token-efficient workflow**: Keep the plan short, reuse the same benchmark and test commands, capture compact summaries (metric, before, after, delta), and avoid dumping large logs or rereading unchanged files.
- **Evidence-based report**: Summarize baseline vs final measurements and test results. Never claim an optimization without before/after evidence.

## Workstation and tools
- Never run untrusted binaries on the host without explicit permission. Never download flagged loaders. Keep loose files out of Documents. Pass all core constraints to delegates.
- Apply [workstation rules](rules/workstation.md) for host software, delegation, benchmarks, research and workspace layout. Read the relevant section before acting. Use maximum reasoning where supported.
- From the repo root use `.venv/Scripts/python.exe -IB tools/preflight.py inspect DIR` for counts or `scan FILE ...` for redacted checks of known ordinary source files only. Use absolute targets outside the repo. Never pass credentials, private records or AI data. Treat skips and findings as unresolved.
