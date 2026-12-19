# Tools

Status: public draft (research and documentation)

## coherence_check.py

A generic, read-only checker for a notes snapshot. It looks for missing Soul and Handoff structure, snapshot-manifest coverage and drift, Soul token budget, Soul/Handoff version alignment, boot-file header drift, and secret-like lines (reported by file and line, without printing the secret). Pointer phrasing such as "password: stored in X" is allowed.

It does **not** ship team-specific contradiction rules (particular machines, listeners, or product facts). Those belong in a local rule pack you keep private.

Usage and when to run it: [docs/coherence-checker.md](../docs/coherence-checker.md).

```text
python3 tools/coherence_check.py --snapshot-dir ./snapshot
python3 tools/coherence_check.py --snapshot-dir ./snapshot --strict --report report.md
python3 tools/coherence_check.py --snapshot-dir ./snapshot --manifest manifest.sha256
python3 tools/coherence_check.py --boot-dir ./boots
python3 tools/coherence_check.py --templates-dir ./templates
```

The script uses the Python standard library only.

## wake.py and exam_replay.py (Phase 2)

- `wake.py check`: the routine verification tier. Trust anchor against the manifest bytes, manifest format, hashes and byte/token ceilings of the always-loaded files only (`contracts/wake-budget.v1.json`), hard stops inline in the Soul, and the tier decision against the previous lock. Exit 0 routine, 3 change tier required, 1 failed.
- `wake.py on-demand`: verify one on-demand file against the manifest before loading it.
- `wake.py gate-update`: unattended writes are automatic only for Tier 1 skill notes; the Handoff needs owner approval; Tier 2 is owner-locked.
- `exam_replay.py`: change-tier exam replay against old logs; the parent is consulted only on disputes. Offline, no model calls.

See [docs/wake-budgets-and-tiers.md](../docs/wake-budgets-and-tiers.md).

## Shared with ShadowClone (Phase 1)

These files are byte-identical in both repos and pinned by [contracts/SHARED.sha256](../contracts/SHARED.sha256):

- `manifest_sha256.py`: the one `manifest.sha256` validator (ShadowClone keeps it at `shadowclone/manifest_sha256.py`).
- `contracts_check.py`: checks the pins, the single-writer map, and (with `--skills-dir`) Tier 1 skill-note frontmatter. With `--provenance NOTE --manifest manifest.sha256 [--notes-root DIR] [--now STAMP]` it judges only the note's provenance claims (exit 0 all fresh, 1 not fresh, 2 malformed); see [provenance handoffs](../docs/provenance-handoffs.md).
- `provenance.py`: shared provenance-claim rule (`contracts/provenance.v1.json`), used by `contracts_check.py`.
- `leak_check.py`: refuses private details in tracked content (`--tracked`, `--staged`, `--rev`, `--range A..B`, `--message`). Generic patterns come from `contracts/redaction.v1.json`; private terms from the git-ignored `private/redaction-terms.json`. Which paths count as private comes from the shared `private_paths` rule (`tools/private_paths.py`).
- `hooks/pre-commit` (leak check on staged files, then the contract check) and `hooks/commit-msg` (message plus author and committer). Install once per clone: `git config core.hooksPath tools/hooks`.

Tests: `python3 -m unittest discover -s tests`.
