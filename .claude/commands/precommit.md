---
description: Run every offline check CI runs (lint, leak guard, doc counts, index/catalog drift, engine selftests, unit tests) and report pass/fail per step.
---

Run each step below from the repo root, in order, even if an earlier one fails. Then report one line per step: pass, or fail with the key error. Fix nothing unless I ask.

1. `python3 scripts/lint_skills.py`
2. `python3 engine/skill_map.py`
3. `python3 scripts/gen_skill_index.py --check`
4. `python3 scripts/gen_skill_catalog.py --check`
5. `python3 scripts/test_scan_identifiers.py && python3 scripts/scan_identifiers.py`
6. `python3 scripts/test_doc_counts.py && python3 scripts/check_doc_counts.py`
7. Engine selftests: `python3 engine/agent.py`, `python3 engine/recon.py`, `python3 engine/scope.py --selftest`, `python3 engine/state.py`, `python3 engine/memory.py`
8. Mock orchestration, in a fresh temp dir `$scratch`:
   `BUGHUNTER_MEMORY_DIR="$scratch/memory" python3 engine/engine.py --scope engine/engagement.example.json --base "$scratch" --mock --hunt`,
   then check `$scratch/.mock/demo-local/arsenal.md` and `report.md` are non-empty, and `python3 scripts/cbh.py --help` exits 0.
9. Unit tests: `python3 -m unittest discover -s engine` and `python3 -m unittest discover -s tests`
10. Eval harness: `python3 -m py_compile eval/*.py && python3 eval/oracle_portswigger.py && python3 eval/test_harness.py`

These mirror `.github/workflows/` (skill-lint, leak-guard, doc-count-check, runtime-tests, eval-harness). If a workflow changes, update this list.
