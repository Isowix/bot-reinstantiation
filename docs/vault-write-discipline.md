# Write discipline for the notes store

Status: public draft (research and documentation)

A Soul lock is a write to the owner's notes store. The point of this discipline is that a mistake should be recoverable, and that only the intended files change.

The word **vault** in this repository means that notes store: the curated, backed-up collection of Souls, Handoffs, and related notes. It does not name a particular product or path. The owner chooses the location; an inventory note, if one exists, wins on paths and commands.

## The sequence

1. **Refresh the working snapshot** of the notes store, so checks run against what is actually locked, not a stale copy. The checker should not be assumed to read the live store itself.
2. **Run the coherence check.** Target: no errors and no warnings. Pending items are recorded, not treated as errors, unless the owner has asked for a stricter gate. See [coherence checker](coherence-checker.md).
3. **Take a whole-store backup** first, into a timestamped location, with a manifest and a write report (and, where practical, a full archive). Do not start staging until that backup exists.
4. **Stage** the intended files in a working area that is not the live store.
5. **Compare SHA-256** of each staged file to what will be written, and confirm the set of paths is exactly the intended set.
6. **Write only those files.** Leave every other note untouched.
7. **Delete the staging copies.**
8. **Clear leftover tool wrappers** from the write (temporary scripts a shell integration may leave behind). Wrappers **older than 10 minutes** may be deleted without a fresh owner OK (a standing rule). Do not delete wrappers younger than 10 minutes under that rule; they may still be in use.
9. **Refresh the snapshot** so it is byte-identical to the store, and write (or update) the snapshot manifest (`manifest.sha256`) listing SHA-256 of every first-hour file, including the Handoff. The manifest does not list itself. Record the **trust anchor** (SHA-256 of the manifest, or the git commit ID) in the campaign notes and in the next boot message. Do not write the anchor, or a hash of the Handoff, into the Handoff. See [snapshot manifest](snapshot-manifest.md).
10. **Commit the change to version control** (or an equivalent history the owner has approved). The diff is the audit trail. A Handoff rewrite is recovered from this history and from the backup, not from an appended log in the file.

## Gates

- The owner has asked for this write, and has approved the backup, stage, and hash plan if this is a new Soul or a material change.
- The coherence check is clean at the agreed gate.
- The backup completed and is named in the campaign notes.
- Post-write hashes of the intended files match the staged hashes.
- The snapshot was refreshed after the write.
- The change is in version control (or the owner has accepted a recorded exception).
- The manifest covers every first-hour file, and the new trust anchor is recorded outside the notes.

## Lighter path for a volatile Handoff

When only open threads or dates in the Handoff change, do not run this full ten-step Soul lock. Use the [lighter Handoff path](snapshot-manifest.md#lighter-write-path-for-a-volatile-handoff): a recoverable previous copy, rewrite, refresh the snapshot, update the manifest, commit, and record the new trust anchor in the campaign notes. Identity changes still use the full sequence above.

## A lock is procedural, not technical

A lock is not a cryptographic seal and not an uneditable file. It is an agreement: the owner approved this version, write discipline was followed, hashes and a changelog row were recorded, and the diff was kept. The same files can be changed later by a new, equally disciplined lock. The owner authorizes that new version; there is no separate unlock key. Older versions stay in git and in backups.

## What never happens during a write

- Reading or printing secret files in order to "confirm they exist."
- Writing a file that was not in the approved intended set.
- Skipping the backup because the change looks small.
- Leaving staging files or temporary copies on the owner's machines.

## Related

- [Step 3: Lock the Soul](steps/03-lock-soul.md)
- [Test copy and snapshot](test-copy-and-snapshot.md)
