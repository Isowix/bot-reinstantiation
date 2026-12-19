# Step 3 — Lock the Soul in the notes store

Status: public draft (research and documentation)

Parent index: [Protocol](../protocol.md) · Companion: [Write discipline](../vault-write-discipline.md)

## Purpose

Publish the approved Soul (and usually its Handoff and any companion notes) into the notes store so that a test copy, and later a live agent, can be booted from a known, hashed original.

A lock is **procedural, not technical**. It is not a cryptographic seal and not an uneditable file. It is an agreement: the owner approved this version, write discipline was followed, hashes and a changelog row were recorded, and the diff was committed to version control. The owner authorizes a later version the same way. There is no separate unlock key. Older versions remain in git and in backups.

## Inputs

- The approved Soul draft and any companion notes the owner has agreed to write in the same lock.
- A current inventory of backup and write commands (the inventory wins on paths).
- A place to keep a whole-store backup and a staging area that is not the live store.

## Exact procedure

Follow [write discipline](../vault-write-discipline.md) without skipping steps:

1. Refresh the working snapshot from the notes store.
2. Run the coherence check on that snapshot plus the staged drafts. Target: no errors and no warnings, unless the owner has set a different gate. Pending is not an error.
3. Take a whole-store backup (timestamped folder, manifest, write report, and a full archive when that is the agreed method). Do not stage until the backup exists.
4. Stage only the intended files.
5. Compare SHA-256 and confirm the path set.
6. Write only those files. Set `approved_by` to the owner and append a Soul changelog row as part of the staged content, not as a later surprise write.
7. Delete staging copies. Leftover write-wrapper scripts **older than 10 minutes** may be deleted without a fresh owner OK (a standing rule). Do not delete wrappers younger than 10 minutes under that rule; they may still be in use.
8. Refresh the snapshot so it is byte-identical to the store.
9. Refresh the snapshot and write `manifest.sha256` covering every first-hour file, including the Handoff. The Handoff **never lists its own hash**, and does not carry a hash list; those belong in the separate manifest. Record the trust anchor (manifest SHA-256 or git commit ID) in the campaign notes, for the boot message. See [snapshot manifest](../snapshot-manifest.md).
10. Commit the change to version control (or an equivalent history). The diff is the audit trail.

## Outputs and artifacts

- Locked notes in the store, with changelog and `approved_by` set.
- A backup identifier (timestamp or archive name) recorded in the campaign notes.
- A refreshed snapshot and a complete hash list.
- A clean coherence report from after the write.

## Checks and gates

- The owner asked for this write and approved the backup, stage, and hash plan.
- Pre-write and post-write checks are clean at the agreed gate.
- Post-write hashes of intended files match the staged hashes.
- The snapshot matches the store for those files.
- No secret file was opened as part of the write.

## Who decides

The owner authorizes the write. The maintainer may prepare the plan and the staging, and may not write until asked.

## Failure modes

- Writing without a backup because the diff looks small.
- Writing an extra file that was sitting in the staging directory.
- Recording hashes for only some of the first-hour files, so a test copy cannot verify what it was told to read.
- Refreshing the snapshot before the write, then forgetting to refresh after.
- Packing the snapshot with broken path separators, or a duplicate file at the root.

## Lessons learned

- The checker does not replace a hash compare of the files just written.
- Companion notes (an index, an inventory line, an access map) should be listed in the intended set up front, not discovered mid-write.
- A lock is not a cutover, and not a technical freeze. The live agent is unchanged at the end of this step. A later Soul change is a new lock, not an "unlock."
- The Handoff never lists its own hash. `manifest.sha256` is the hash list.

## Settled decisions

<a id="open-questions"></a>
<a id="settled-decisions"></a>

The owner settled these in v0.3.3. They are no longer open questions in this step.

- **Handoff self-hash.** The Handoff never lists its own hash. First-hour hashes live in the separate `manifest.sha256` introduced in v0.3. There is no placeholder, and no second write, for a self-hash inside the Handoff.
- **Leftover write wrappers.** Write-wrapper scripts older than **10 minutes** may be deleted without a fresh owner OK. This is a standing rule.
