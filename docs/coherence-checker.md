# Coherence checker

Status: public draft (research and documentation)

A checker exists so a contradiction that was already fixed does not return unnoticed on the next reinstantiation round.

## What it should catch

- Required structure: a Soul or Handoff missing agreed headings or frontmatter (including an empty `approved_by` when a lock is claimed).
- Wake budget (`wake_budget.v1`): Soul, Handoff and Corrections byte/token ceilings and the always-loaded total per bot are warnings (`--strict` fails them). The routine wake itself is checked by `tools/wake.py`; see [wake budgets and tiers](wake-budgets-and-tiers.md).
- Decision cards: any note with `type: decision-card` needs a context pointer, 2-3 options, trade-offs and a default that is one of the options, under 4000 bytes.
- Snapshot manifest format, coverage and hash drift: `manifest.sha256` must use the shared `manifest_sha256.v1` form (64 lowercase hex digits, two spaces, a relative POSIX path; one leading `./` is accepted and normalised away; no absolute or `..` paths, no duplicates after normalisation, never itself), validated by the same code ShadowClone's `bundle-check` uses. Paths are relative to the manifest's folder. A legacy `MANIFEST.sha256` name is a warning. First-hour files must be listed, and their SHA-256 must match. The Handoff must not carry a hash list of itself. The trust anchor lives in the boot message, not in the notes. See [snapshot manifest](snapshot-manifest.md).
- Soul token budget: a filled Soul that exceeds the estimated token budget (default 4000, or a `token_budget` frontmatter field) is a warning. Do not omit hard stops to meet it.
- Soul/Handoff version alignment: the Handoff's `soul_version` (or "Aligned with … Soul vX.Y") must match the Soul's `version`.
- Boot-file drift: a header-bearing boot file whose stripped body does not match the boot message file (the header is seven lines; the check is "line 8 onward equals the message").
- Secret-like material: assignments or private-key blocks that do not belong in these notes, using the `notes` profile of the shared [contracts/redaction.v1.json](../contracts/redaction.v1.json). Pointer phrasing such as "password: stored in X" is allowed by default; it records a location, not a value. `--pointer-exemption off` turns that exemption off. The tool should report a file and line, and should not print the secret.
- Bot identity: frontmatter `bot:` must be the lowercase kebab `bot_id` ([contracts/naming.v1.json](../contracts/naming.v1.json)); a legacy display name is a warning, anything that cannot be slugged is an error. Frontmatter keys must be snake_case (warning).
- Template scan: `--templates-dir` checks templates for structure and secret-like lines, without requiring a hash manifest.
- Optional local rules: team-specific contradictions (particular listeners, product facts, names) belong in a **local rule pack**, not in the shared script.

## The tool in this repository

[`tools/coherence_check.py`](../tools/coherence_check.py) is a generic, rules-light checker. It is read-only, uses the Python standard library only, and takes a snapshot directory plus optional flags:

```text
python3 tools/coherence_check.py --snapshot-dir ./snapshot
python3 tools/coherence_check.py --snapshot-dir ./snapshot --strict --report report.md
python3 tools/coherence_check.py --snapshot-dir ./snapshot --manifest manifest.sha256
python3 tools/coherence_check.py --boot-dir ./boots
python3 tools/coherence_check.py --templates-dir ./templates
python3 tools/contracts_check.py                      # shared-contract pins and write ownership
python3 tools/contracts_check.py --skills-dir ./store  # plus Tier 1 skill notes
python3 tools/leak_check.py --tracked                 # private details in tracked files
```

Exit 0 means no errors. Exit 1 means errors, or warnings if `--strict` is set. Findings marked pending do not fail the check.

A useful private checker is often full of installation-specific rules. Those rules are not published here. Teams may keep a local pack beside this tool.

## When to run it

- Before any notes-store write of a Soul, Handoff, or related map.
- At protocol step 7, and again after a later exam round.
- After a skill or standing-rule change that Souls are supposed to follow.

Refresh the snapshot first. The script reads the snapshot it is pointed at; it should not be assumed to see the live notes store.

## Related

- [Write discipline](vault-write-discipline.md)
- [Step 3](steps/03-lock-soul.md) and [Step 7](steps/07-score-and-upgrade.md)
- [tools/README.md](../tools/README.md)
