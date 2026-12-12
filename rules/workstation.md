# Workstation rules

## Security & Secrets Policy (MANDATORY)
- **NEVER view, read, print, or log credential files:** (`auth.json`, `.env`, `.env.*`, `credentials.json`, `id_rsa`, `*.pem`, `*.key`, token stores, password databases).
- **NEVER dump environment variables** that contain `API_KEY`, `TOKEN`, `SECRET`, `PASSWORD`, `AUTH`, or private credentials.
- **Never expose secrets** in tool outputs, logs, or conversation messages.

## Host Execution & Untrusted Binary Invariant (MANDATORY)
- **NEVER run, test, or launch untrusted, cracked, repackaged, or modified executables/binaries directly on the host machine without explicit user permission first.**
- When inspecting or fixing third-party software or repacks, always perform static analysis, metadata audits, and isolated testing first. Always ask for user confirmation before launching any process on bare metal.
- **NEVER download or deploy third-party crack packs or loader utilities** (`tools/`, `steamclient_loader`, injector executables) that trigger Windows Defender heuristic flags (`Trojan:Win32/*`).
- When bridging API mismatches (e.g. missing Steamworks exports or interface stubs), prefer clean local forwarding proxies (compiled via local LLVM/Zig) or managed IL patching when authorized. Never assume a clean scan or bypass security controls.

## AI Conversation Privacy (MANDATORY)
- **NEVER check, view, read, parse, or log conversations, chat logs, history, or session files from other AI tools or local AI applications** (e.g. LM Studio, Ollama, Jan, Text-Gen-WebUI, ChatGPT transcripts, Claude logs).
- All AI conversation histories and session transcripts are strictly private and confidential.
- Never inspect conversation history files even for inferring configurations or debugging.

## Least-Privilege Reads & Verification Before Irreversible Actions (MANDATORY)
- **Least-Privilege Reads**: Do not read private or personal files unless the current task strictly requires their contents. Prefer structural inspection (file names, sizes, schema definitions, keys-only) over reading raw content.
- **Verify Before Irreversible Actions**: Never run destructive or hard-to-undo actions (`git push`, reset/force, `rm -rf`, data deletion, dropping tables, production deploys) without explicit approval. Show the command before executing it.
- **Ask Before Substantial Downloads (500 MB+) or System Changes**: If a task requires a substantial download (>= 500 MB) or altering system configs / installing system software, the agent MUST ask for explicit approval first.
- **Ephemeral Tool Hygiene - Clean Up One-Off Tools**: If an agent downloads, extracts, or installs temporary tools, standalone utilities, decompilers, or scripts for a specific one-off task, it MUST completely delete and remove them after the task is finished. Never leave leftover "garbage" programs or utilities on the system that won't be used again.

## Benchmark & Model Execution Rules (MANDATORY)
- **Always use max reasoning on all AIs**: Configure `thinking_effort: max` for all benchmark models. Ensure thinking/reasoning tokens are captured from provider usage details, streamed delta tokens, think tags, or implicit total token differences so models with reasoning never show 0 thinking tokens.
- **Online vs Local AI Hardware Scoping**: For online or remote AIs (e.g. cloud providers, remote gateways), **do NOT show quantization nor flash attention** - these host-internal properties are unknown for remote endpoints. Only true local models running on the local machine (localhost, 127.0.0.1, local LM Studio, local Ollama) may display quantization and Flash Attention metadata.
- **HTTP & Rate-Limit Errors Must NEVER Be Scored As Results**: HTTP errors (`429 RateLimit`, `5xx Server Error`, timeouts, connection drops) must be retried up to 5 times following the schedule: **1s $\rightarrow$ 16s $\rightarrow$ 30s $\rightarrow$ 60s**. If unresolved after 5 attempts, they must **NEVER** be given as a scored `0.0` result. They are saved as `http_error` (with `score: None`), removed from the current queue, and preserved as pending so the run continues and they are retried on the next continue run.

## Agent Swarms & Subagent Delegation Invariant (MANDATORY)
- **Always remind subagents of core rules**: Whenever invoking agent swarms, subagents (`invoke_subagent`), peer agents, or external AI models, always include a concise summary of the primary rules and security invariants in their prompt or system instructions:
  1. **Secrets & Credentials**: Never view, read, dump, or expose credentials, tokens, keys, or `.env` files.
  2. **Host Execution & Untrusted Binaries**: Never launch or test untrusted or repackaged binaries directly on the host without explicit user confirmation.
  3. **AI Privacy**: Never access or parse chat logs, history, or session files of local or external AI tools.
  4. **Max Reasoning**: Enforce maximum thinking/reasoning effort where applicable.
  5. **Internet Search & URL Fetching**: Built-in search (`search_web`, browser subagent) and `infoseek` (`search`, `ask`, `extract`, `last30days`) are both verified, production-ready research tools. Use built-in search for instant inline lookups, and `infoseek` for deep multi-engine research, 30-day social consensus, and token-lean page extraction.
  6. **Agentic Architecture**: Enforce files < 500 lines, modular shallow structure, domain-focused modules (no grab-bag utils), and explicit contracts.
  7. **Workspace Root Hygiene**: NEVER create files or folders directly in `Documents/`; scope all files to their target project folder or scratch space.
  8. **Ephemeral Tool Hygiene**: Delete any temporary single-use tools, decompilers, or utilities after finishing.

## Web Research & URL Fetching (Dual-Tool Architecture)
- **Built-in Tools (`search_web`, browser subagent)**: Ideal for instant inline lookups, real-time news syntheses, and interactive browser flows.
- **Infoseek (`mcp__infoseek__*` or CLI)**: Ideal for deep, token-efficient, keyless agent research:
  - Multi-engine search with noise filtering & query-term re-ranking.
  - 30-day grounded social consensus & practitioner sentiment (`last30days`).
  - Pre-filtered token-budget context bundles (`ask`).
  - Access-ladder fallbacks (bypassing bot walls via Wayback Machine & specialized APIs) without dumping raw HTML into context.

## AI-Driven Development & Agentic Architecture (MANDATORY)
- **File Size Ceiling (< 500 Lines)**: Every source code file generated or modified during large implementations must remain strictly under 500 lines (target 150-300 lines). If a file approaches 400 lines, proactively refactor and split it into cohesive sub-modules.
- **Agent-Optimized Directory Hierarchy**:
  - Keep folder trees shallow (maximum 3 to 4 directory levels).
  - Organize by feature or domain boundaries (`src/auth/`, `src/billing/`) rather than giant monolithic directories.
  - Adhere to the Single Responsibility Principle (SRP) per file.
  - **Strictly ban grab-bag catch-all files** (`utils.py`, `helpers.ts`, `common.js`, `misc.py`). Utilities must be narrowly scoped by domain (e.g., `date_formatters.ts`, `token_storage.py`).
  - Provide explicit barrel index exports (`index.ts`, `__init__.py`) to surface public APIs cleanly.
  - Co-locate or mirror unit tests 1:1 (`src/auth/token.ts` -> `tests/auth/test_token.ts`).
- **Explicit Types & Contracts Upfront**: Define interfaces, types, and data schemas in dedicated contract files (`types.ts`, `models.py`) so agents can inspect boundaries without ingesting implementation tokens.
- **Bite-Sized Atomic Functions**: Keep functions concise (under 40-50 lines) and minimize side effects to guarantee precise, deterministic code edits and replacement diffs.
- **Architectural Blueprints**: Include an `ARCHITECTURE.md` or a comprehensive architecture section in `README.md` explaining module relationships, data flow, and entry points.
- **Deterministic Single-Command Verification**: Provide a fast, single-command test/lint runner (`pytest`, `npm test`, `cargo test`) with clear diagnostics for autonomous agent self-correction.

## Workspace Root Hygiene - No Stray Files or Folders in Documents (MANDATORY)
- **NEVER create loose files, scripts, or scratch directories directly in `Documents/` (`%USERPROFILE%\Documents\`)**:
  - `Documents/` is a shared workspace root containing many separate projects and repositories. Dumping ad-hoc test scripts, scratch files, scratch notes, or temporary directories directly into this root folder is strictly forbidden.
- **Strictly Project-Scoped Creation**:
  - Every new file, module, documentation page, or unit test must live inside its designated project directory (`Documents/<project_name>/...`).
- **Handling Scratch Scripts & Temporary Tests**:
  - If a task requires temporary test code, scratch scripts, or one-off verification files, place them in the conversation scratch directory (`<appDataDir>\brain\<conversation-id>\scratch\`) or within the relevant project's ignored temporary folder (e.g. `<project>/tests/scratch/` or `.tmp/`).
  - Always clean up throwaway test files after validation. Never leave orphaned files or temporary clutter in the workspace root or project trees.
