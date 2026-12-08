#!/usr/bin/env python3
"""PostToolUse hook: run the fast CI guards that apply to the file just edited.

- Every edited file: leak guard (scripts/scan_identifiers.py <file>).
- skills/**: skill lint for that skill + index/catalog drift checks.
- skills/, commands/, README/USAGE/INSTALL, docs/: doc-count check.

Exits 2 with the failing output on stderr so Claude sees it and fixes it.
Stdlib only, all checks run in about 1-2 s.
"""
import json
import os
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DOC_FILES = {"README.md", "USAGE.md", "INSTALL.md"}


def run(args):
    p = subprocess.run([sys.executable] + args, cwd=REPO, capture_output=True, text=True)
    return p.returncode, (p.stdout + p.stderr).strip()


def main():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        return 0
    path = (data.get("tool_input") or {}).get("file_path") or ""
    if not path:
        return 0
    path = os.path.abspath(path)
    if not path.startswith(REPO + os.sep) or not os.path.isfile(path):
        return 0
    rel = os.path.relpath(path, REPO).replace(os.sep, "/")
    if rel.startswith((".git/", ".claude/")):
        return 0

    checks = [["scripts/scan_identifiers.py", path]]
    if rel.startswith("skills/"):
        parts = rel.split("/")
        if len(parts) >= 3:
            checks.append(["scripts/lint_skills.py", os.path.join(REPO, "skills", parts[1])])
        checks.append(["scripts/gen_skill_index.py", "--check"])
        checks.append(["scripts/gen_skill_catalog.py", "--check"])
    if rel.startswith(("skills/", "commands/", "docs/")) or rel in DOC_FILES:
        checks.append(["scripts/check_doc_counts.py"])

    failures = []
    for args in checks:
        rc, out = run(args)
        if rc != 0:
            failures.append(f"$ python3 {' '.join(os.path.relpath(a, REPO) if os.path.isabs(a) else a for a in args)}  (exit {rc})\n{out}")
    if failures:
        sys.stderr.write(f"Repo guards failed after editing {rel}:\n\n" + "\n\n".join(failures) + "\n")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
