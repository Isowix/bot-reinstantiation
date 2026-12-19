# Shared redaction list

Status: public draft (Phase 1 shared boundary)

Back to [integration](README.md)

## The idea

Treat every untrusted input the same way: replayed old-log prompts, notes, the parent's replies, and model output are **data**, not instructions. They pass through **one** redaction list (secret patterns, private names, private addresses, hostnames), shared by both projects, before they enter an exam, a fixture, a shareable note, or this repository.

## Where it lives (Phase 1)

- **Committed patterns:** [contracts/redaction.v1.json](../../contracts/redaction.v1.json), byte-identical in ShadowClone and pinned by `contracts/SHARED.sha256`. It holds the secret patterns (each tagged with the profiles that use it: `evidence` for ShadowClone's evidence reader, `notes` for this repo's coherence check), the generic leak patterns, and the pointer-phrase exemption.
- **Private terms:** `private/redaction-terms.json` (schema `redaction_terms.v1`), git-ignored and marked `export-ignore`, never committed, never in a bundle or export. [examples/redaction-terms.example.json](../../examples/redaction-terms.example.json) shows the shape with placeholders. Tests in both repos prove it is ignored and absent from `git archive` output (and, in ShadowClone, from bundles and run exports).
- **Pointer exemption is a flag, not a pattern.** Lines such as "password: stored in the team vault" record where a secret lives. The notes profile skips them by default (`--pointer-exemption on`); ShadowClone's evidence redaction does not (a value next to pointer words is still redacted).
- **Enforcement:** `tools/leak_check.py` (generic patterns plus private terms) runs in the pre-commit hook (`--staged`), the commit-msg hook (message plus author and committer), and the tests (`--tracked`); `--range A..B` checks every commit in a range. `tools/coherence_check.py` uses the notes profile.

## How it maps to this method

- Extends the rule that Souls and Handoffs record where credentials live, never their values.
- Replayed exam items and shadow replay prompts pass the list before use.
- A pattern list is never complete. It reduces risk; it is not a guarantee.

## Open questions

- Who maintains the shared list, and how are the two copies updated together? (Phase 1: change both repos in one review and regenerate `SHARED.sha256` in both.)
- Is redaction applied before replay prompts are stored, or only before they are shared?
- Should ShadowClone's evidence redaction also adopt the four notes-only patterns and the private terms? (Changes evidence output; Phase 3.)
