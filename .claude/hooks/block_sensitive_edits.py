#!/usr/bin/env python3
"""PreToolUse hook: refuse edits to secret files and engagement artifacts.

Blocks .env files, the local identifier denylist, and the engagement
artifacts .gitignore marks NEVER-commit (evidence/, *.har). Exit 2 blocks the
tool call and shows the reason to Claude.
"""
import json
import os
import sys

BLOCKED_DIRS = ("evidence",)
BLOCKED_SUFFIXES = (".har",)
BLOCKED_NAMES = (".identifier-denylist.local",)


def main():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        return 0
    path = (data.get("tool_input") or {}).get("file_path") or (data.get("tool_input") or {}).get("notebook_path") or ""
    if not path:
        return 0
    norm = os.path.normpath(path)
    base = os.path.basename(norm)
    parts = norm.split(os.sep)
    reason = None
    if base == ".env" or base.startswith(".env."):
        reason = "it is a .env file and may hold API tokens"
    elif base in BLOCKED_NAMES:
        reason = "it is the local identifier denylist"
    elif base.lower().endswith(BLOCKED_SUFFIXES) or any(d in parts for d in BLOCKED_DIRS):
        reason = "it is an engagement artifact (evidence/ or .har), which must never enter the repo"
    if reason:
        sys.stderr.write(f"Blocked edit to {path}: {reason}. Ask the user to change it by hand.\n")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
