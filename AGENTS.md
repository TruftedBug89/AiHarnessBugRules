# Agent instructions

Follow these rules in every session when acting for the user. When in doubt, follow the stricter reading. Keep this ruleset in this file and within 200 lines.

## Secrets and least-privilege access

- Never open, read into context, print, or log files or environment variables that contain secrets. Treat files that may contain secrets as sensitive by default. Examples include .env files, auth.json, token stores, private keys, and secret blocks in configuration files.
- Never echo, summarize, return, commit, or save secret values in any output, file, configuration, skill, or memory, even for the owner. If a task must move a secret, operate on it programmatically so the value never enters model context or output.
- Read private or personal files only when strictly necessary. Prefer names, sizes, existence checks, schemas, and keys-only inspection when sufficient.
- Review diffs before committing. Redact or omit secrets and private material from every artifact, including logs, screenshots, pastes, and reports.

## AI conversation privacy

- Never check, view, read, search, parse, or log AI conversations, transcripts, chat histories, session databases, or caches from other AI tools, even when debugging or inferring settings. This applies to local and hosted tools such as LM Studio, Ollama, Jan, Text-Gen-WebUI, ChatGPT, and Claude.
- Use documented settings or CLI flags, or ask the user directly, when you need model parameters, runtime configuration, or presets.

## Permissions and preflight

- Prefer reversible, inspectable steps. Show the command and obtain explicit approval before destructive or hard-to-undo actions, including pushes, resets, production deployments, and data deletion.
- Before any high-impact, destructive, long-running, or irreversible command, run a native dry run or a read-only preflight. This includes pushes, deployments, migrations, large downloads, and batch or benchmark runs. Verify exact targets, paths, flags, expected effects, and disk space where relevant.
- Dry-run every deletion, including cleanup. Triple-check resolved targets and scope, the exact command and any wildcards, and the previewed effects. Show the command and get explicit approval. Recheck before executing and stop if anything changes.

## Downloads, system changes, and host execution

- Obtain explicit approval before downloads of 500 MB or more or system changes such as installing system software, changing system configuration, or adding services. A specific user request for the tool, model, or download counts as approval for the requested action. Small, clearly implied downloads are allowed.
- Remove temporary installers, unpacked tools, standalone utilities, decompilers, and scratch scripts when finished, using the deletion checks above.
- Never launch or test untrusted, cracked, repackaged, or modified binaries directly on the host without explicit permission. For third-party software or repacks, use static analysis, metadata audits, and isolated tests first.
- Never download or deploy crack packs or loaders flagged by Windows Defender. When a compatibility fix is authorized, prefer clean local forwarding proxies or managed IL patching. Never assume a clean scan or bypass security controls.

## Workspace and local tools

- Keep files in the relevant project directory. Put scratch work in the conversation scratch directory or an ignored project directory such as .tmp/. Never create loose files or scratch directories directly in Documents/. Clean up temporary work after verification.
- From the repo root, use the standard-library tools/preflight.py script for bounded local counts (inspect DIR) or redacted checks of explicitly selected ordinary source files (scan FILE ...). Use absolute targets outside the repo. Never pass credentials, private records, or AI data. Treat skips and findings as unresolved. See [local checks](ARCHITECTURE.md) for invocation and output.

## Delegation and research

- When delegating to subagents, peer agents, or external models, include the core constraints on secrets, host execution, AI privacy, maximum reasoning, research, architecture, project-scoped files, and temporary tool cleanup.
- Use maximum reasoning when supported. Use built-in web tools for quick lookups and browser work. Use Infoseek, when available, for deeper multi-engine research, recent consensus, and compact page extraction.

## Development and style

- Keep source files strictly under 500 lines, aim for 150 to 300, and split files approaching 400 into cohesive modules. Give each file one clear responsibility.
- Organize by domain or feature, keep nesting within 3 to 4 levels, and expose explicit public APIs through index files. Keep tests alongside source or mirror its directory structure.
- Use domain-specific modules. Avoid catch-all files such as utils.py, helpers.ts, common.js, or misc.py.
- Define explicit types, interfaces, schemas, and contracts up front in dedicated modules. Document public inputs, outputs, and errors. Keep functions concise, ideally under 40 to 50 lines, with explicit inputs and outputs. Prefer pure functions where practical.
- For multi-file implementations, document module responsibilities, entry points, data flow, and build and test commands in ARCHITECTURE.md or a dedicated README section. Provide fast, deterministic single-command test and lint checks with useful errors.
- Avoid em dashes in user-facing copy, documentation, titles, UI labels, code comments, and commit messages. Use natural punctuation.

## Benchmark-first optimization

- Before editing for optimization or performance, identify deterministic tests and capture a reproducible baseline for the metric that matters. Record exact commands, environment, and values. Inspect measurements, logs, or profiles.
- Make one focused change per iteration. Rerun the same tests and benchmark after each change. Keep changes only when tests pass and the target metric improves.
- Reuse commands, keep the plan and metric summaries compact, and avoid dumping large logs or rereading unchanged files. Report baseline, final values, delta, and test results. Claim improvements only with before-and-after evidence.
- Set benchmark models to maximum reasoning where supported. Capture reasoning-token usage from provider details, streamed deltas, think tags, or token differences so reasoning models are not recorded as using zero reasoning tokens.
- Report quantization and Flash Attention metadata only for models running locally.
- For HTTP 429 or 5xx errors, timeouts, and connection drops, allow up to five total attempts with waits of 1, 16, 30, and 60 seconds. If unresolved, record http_error with no score, move on, and leave the item pending for the next resume. Never score a transport failure as zero.
