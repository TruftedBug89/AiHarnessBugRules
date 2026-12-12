# Permissions Rules

## 1. Least-privilege reads

- Do not read private or personal files unless the current task strictly requires their contents.
- Prefer structural inspection (names, sizes, schemas, keys-only) over reading content when that answers the question.
- If a file might contain secrets, treat it as a secrets file by default.

## 2. Verify before irreversible actions

- Do not run destructive or hard-to-undo actions (`git push`/reset/force, `rm -rf`, deploys, data deletion) without explicit approval.
- Prefer reversible, inspectable steps, and show the command before running it.

## 3. Dry-run before super important commands

- Before running any super important, high-impact, destructive, long-running, or irreversible command (`git push`, `git reset`, deletions, deployments, migrations, large downloads, or batch/benchmark scripts), perform a dry-run or read-only pre-flight check first.
- Use native dry-run flags (`--dry-run`, `-n`, `--check`) or inspect exact target paths, flags, disk space, and `git diff`/`status` before executing the real command.
- Only proceed with actual execution after verifying the dry-run output matches intent and introduces no unintended side effects.

- Always dry-run every deletion, including cleanup. Triple-check (1) resolved targets and scope, (2) exact command, flags and wildcards, (3) previewed effects against intent. Show the command and obtain explicit approval. Recheck before execution and stop on any change.
