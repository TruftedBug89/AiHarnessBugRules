"""Check the configured upstream without printing remote URLs or Git errors."""
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def git(*args: str) -> str:
    result = subprocess.run(
        ["git", "-c", "credential.interactive=false",
         "-c", "fetch.recurseSubmodules=false", *args],
        cwd=ROOT, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL, timeout=15, check=True,
        env=dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="never"),
    )
    return result.stdout.decode("utf8").strip()


def clean(head: str) -> bool:
    return (git("branch", "--show-current") == "main"
            and git("rev-parse", "HEAD") == head
            and not git("status", "--porcelain", "--untracked-files=normal")
            and not any((ROOT / ".git" / marker).exists() for marker in (
                "MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge",
                "rebase-apply", "sequencer", "BISECT_LOG", "index.lock")))


def refresh(apply: bool) -> str:
    if (Path(git("rev-parse", "--show-toplevel")).resolve() != ROOT
            or not (ROOT / ".git").is_dir()
            or git("branch", "--show-current") != "main"
            or git("rev-parse", "--abbrev-ref", "@{u}") != "origin/main"):
        return "wrong-checkout"
    head = git("rev-parse", "HEAD")
    tip = git("ls-remote", "--exit-code", "origin", "refs/heads/main").split()[0]
    if tip == head:
        return "current" if clean(head) else "local-edits"
    if not apply:
        return "different"
    if not clean(head):
        return "local-edits"
    fetch = ["--no-tags", "--no-prune", "--no-write-fetch-head",
             "origin", "refs/heads/main:refs/remotes/origin/main"]
    git("fetch", "--dry-run", *fetch)
    git("fetch", *fetch)
    if git("rev-parse", "origin/main") != tip or git("merge-base", head, tip) != head:
        return "review-history"
    changes = git("diff", "--raw", "--no-renames", head, tip)
    if any(line.split()[1] != "100644" or line.split()[4] not in ("A", "M")
           for line in changes.splitlines()):
        return "review-changes"
    git("read-tree", "--dry-run", "-m", "-u", head, tip)
    if not clean(head):
        return "local-edits"
    git("merge", "--ff-only", "--no-overwrite-ignore", tip)
    return "updated" if clean(tip) else "review-state"


def main(args: list) -> int:
    if args not in ([], ["--apply"]):
        print("usage: refresh.py [--apply]")
        return 2
    try:
        status = refresh(bool(args))
    except (OSError, subprocess.SubprocessError, ValueError, IndexError):
        status = "check-failed"
    print(status)
    return 0 if status in ("current", "updated") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
