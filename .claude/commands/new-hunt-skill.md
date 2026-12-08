---
description: Scaffold a new skills/hunt-<class>/SKILL.md in house format, then regenerate the index/catalog and fix doc counts.
argument-hint: <vulnerability-class, e.g. prototype-pollution>
---

Create a new hunt skill for the class: `$ARGUMENTS`.

1. Normalize the name to `hunt-<class>` (lowercase, `^[a-z0-9-]+$`). Stop if `skills/hunt-<class>/` already exists, or if an existing hunt-* skill already covers this class; say which one.
2. Read two or three existing hunt skills (e.g. `skills/hunt-cors/SKILL.md`, `skills/hunt-idor/SKILL.md`) and match their structure and tone.
3. Write `skills/hunt-<class>/SKILL.md` with frontmatter:
   - `name: hunt-<class>` (must equal the directory name)
   - `description:` 40–1024 chars; say what pays, what does not, and when to use it
   - `sources:` provenance (e.g. `hackerone_public`)
   - `report_count: <n>` with the number of disclosed reports actually cited, or `curation: uncited` if the class has no standalone disclosures. Never both, never an invented count.
   Body: what actually pays, detection, payloads/bypasses, chains, false positives, reporting notes. Keep it under the lint body-length guideline; put long material in `references/`.
4. Do not include any client, program, or engagement identifiers, or real secrets.
5. Run `python3 scripts/gen_skill_index.py` and `python3 scripts/gen_skill_catalog.py` to regenerate.
6. Run `python3 scripts/check_doc_counts.py` and update the hardcoded skill / hunt-skill counts it flags in README.md, USAGE.md and INSTALL.md.
7. Run `python3 scripts/lint_skills.py skills/hunt-<class>` and `python3 scripts/scan_identifiers.py`; fix anything they flag.
8. Add a CHANGELOG.md entry under the unreleased section.

Report the files created and changed.
