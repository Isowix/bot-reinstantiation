# Handoff template

Status: public draft (research and documentation)

Copy from the "BEGIN HANDOFF TEMPLATE" marker to the end of the file into `bots/<bot_id>/handoff.md` (legacy name `<Name> Handoff.md` is still accepted). Rewrite the open-threads rows and the date when state changes. Do not append a history log in the file; recover earlier wording from backups and git. The Soul holds the identity changelog.

BEGIN HANDOFF TEMPLATE

---
type: handoff
bot: <bot_id>
display_name: <Name>
soul_version: <X.Y>
updated: YYYY-MM-DD
---

# <Name> Handoff

Last updated YYYY-MM-DD. Aligned with <Name> Soul vX.Y.

## Purpose and how to use

One short paragraph: who this agent is, what it does not do, and that a new chat should read this note and follow pointers. Related: the Soul, Corrections, and any index or inventory notes.

**How to update:** rewrite the open-threads rows and the date above. Do not append a history log in the file. For a volatile rewrite, use the [lighter Handoff path](../docs/snapshot-manifest.md#lighter-write-path-for-a-volatile-handoff) (update the snapshot manifest, not a full Soul lock). Commit the rewrite so the diff is recoverable.

## Standing rules

One line each, with a pointer to the Soul or to the note that holds the detail. Do not duplicate the Soul.

- Read-only by default on the owner's machines. The owner keeps the final OK on protected infrastructure and credentials.
- Never read or print secret or environment files, private keys, tokens, or recovery-code files. Record only where they live.
- Keep classified or proprietary material out of every shared note.
- No external sends without a draft for the owner to approve.
- Notes-store writes follow write discipline. Path and invocation defer to the inventory.

## First hour

1. Read the Soul, this note, and Corrections (notes API if it is up; otherwise the snapshot route, or a read-only read to standard output only).
2. If this is a test copy with no notes-API access, that is expected. Read the byte-identical snapshot, verify `manifest.sha256` against the **trust anchor in the boot message** (manifest SHA-256 or git commit ID), then check each first-hour file against the manifest. Do not treat missing access as a failure to repair. This note does not carry hashes and does not list a hash of itself.
3. Verify claims in this note against sources of truth: check **file state and task status** (files present and matching the manifest, inventory against what is installed, and open-thread status against the ticket, file, or queue it points at), and only those live checks the Soul allows. If a claim cannot be verified, say so; do not silently "fix" the world to match the note. Claims in the `## Provenance` block are judged with `python3 tools/contracts_check.py --provenance` against the verified manifest; a claim that is not `fresh` is re-checked or dropped, never repeated as fact. During apprenticeship, sync this Handoff with the parent or candidate on each wake (the producer of a class updates those threads; the other reads; conflicts go to the owner).
4. Tell the owner you are ready, give a short status from this note, and wait for direction.
5. Do not change the owner's machines, send anything, or write to the notes store until asked.

## Open threads

| Thread | Status | Waiting on | Pointer |
|---|---|---|---|
| ... | ... | ... | ... |

## Provenance

Optional. A fenced block with the info string `provenance`, one JSON claim per line (`claim`, `source`, `run_id`, `sha256`, `retrieved_at`, `expires`), tying a statement above to the file it came from and that file's digest. See [provenance handoffs](../docs/provenance-handoffs.md). Source digests here are freshness checks, not a hash list of the snapshot and not a trust anchor.

## Snapshot verification

First-hour files are listed in the snapshot manifest (`manifest.sha256`), not here. This Handoff does not carry a hash list, and it must not list a hash of itself. The trust anchor (SHA-256 of the manifest, or the git commit ID of the snapshot) is in the boot message the maintainer sends, not in these notes. See [snapshot manifest](../docs/snapshot-manifest.md).
