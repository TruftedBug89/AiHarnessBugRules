"""Bounded local checks. Output identifies inputs by position only."""
import json
import os
from pathlib import Path
import re
import stat
import sys

LIMIT = 1024 * 1024
SOURCE = set(".py .js .jsx .ts .tsx .cs .rs .go .java .cpp .c .h .ps1 .sh .html .css .md".split())
BLOCK = re.compile(
    r"auth|credential|secret|token|password|passwd|private|key|vault|cookie|login|"
    r"chat|conversation|history|histories|session|transcript|prompt|memory|"
    r"codex|claude|ollama|lm.studio|lmstudio|openai|gemini|\.t3|\.env|"
    r"(^|[._ -])(jan|config|settings|logs?|export|backup|dump|users?data)([._ -]|$)",
    re.I,
)
PATTERNS = {
    "assignment": re.compile(
        r"""(?i)(?:api[_-]?key|password|passwd|secret|token|authorization|access[_-]?key)["']?\s*[:=]\s*["']?[^\s"']{6,}"""
    ),
    "key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----|(?:sk-|gh[pousr]_|github_pat_|AKIA|AIza)[\w-]{12,}"),
    "bearer": re.compile(r"(?i)\bbearer\s+[\w./+=-]{8,}"),
    "url_credentials": re.compile(r"://[^\s/:@]+:[^\s/@]+@"),
    "email": re.compile(r"[\w.+-]{1,100}@[\w.-]{1,150}\.[a-zA-Z]{2,}"),
    "home_path": re.compile(r"(?i)(?:[a-z]:[\\/]|/)(?:users|home)[\\/][^\\/\s]+"),
}


def target(raw: str) -> Path:
    path = Path(raw)
    if not raw or ".." in path.parts or raw.startswith(("\\\\", "//")):
        raise ValueError
    path = path.absolute()
    if not path.name or path.anchor.startswith("\\\\"):
        raise ValueError
    for part in path.parts[1:]:
        if BLOCK.search(part) or ":" in part or part.endswith((" ", ".")):
            raise ValueError
    for item in [*reversed(path.parents), path]:
        info = item.lstat()
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ValueError
    return path


def inspect(path: Path) -> dict:
    counts = {"directories": 0, "source": 0, "other": 0, "excluded": 0}
    with os.scandir(path) as entries:
        for index, entry in enumerate(entries):
            if index >= 5000:
                return {"partial": True, **counts}
            if BLOCK.search(entry.name) or entry.name.startswith(".") or entry.is_symlink():
                counts["excluded"] += 1
            elif entry.is_dir(follow_symlinks=False):
                counts["directories"] += 1
            elif Path(entry.name).suffix.lower() in SOURCE:
                counts["source"] += 1
            else:
                counts["other"] += 1
    return counts


def scan(path: Path) -> dict:
    info = path.stat()
    if (path.suffix.lower() not in SOURCE or path.name.startswith(".")
            or not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_size > LIMIT):
        raise ValueError
    with path.open("rb") as stream:
        data = stream.read(LIMIT + 1)
    if len(data) > LIMIT or b"\0" in data:
        raise ValueError
    hits = []
    for line, content in enumerate(data.decode("utf8").splitlines(), 1):
        for kind, pattern in PATTERNS.items():
            if kind == "email" and "@" not in content:
                continue
            if pattern.search(content):
                hits.append([line, kind])
                if len(hits) == 20:
                    return {"hits": hits, "partial": True}
    return {"hits": hits}


def main(args: list) -> int:
    if not 2 <= len(args) <= 33 or args[0] not in ("inspect", "scan"):
        print('{"usage":"inspect DIR ... | scan FILE ... (1-32 targets)"}')
        return 2
    status = 0
    for index, raw in enumerate(args[1:], 1):
        try:
            path = target(raw)
            result = scan(path) if args[0] == "scan" else inspect(path)
            if result.get("partial"):
                status = 2
            elif result.get("hits"):
                status = max(status, 1)
        except (OSError, ValueError, OverflowError):
            result = {"skipped": True}
            status = 2
        print(json.dumps({"input": index, **result}, separators=(",", ":")))
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
