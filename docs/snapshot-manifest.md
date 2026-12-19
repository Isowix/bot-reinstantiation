# Snapshot manifest and trust anchor

Status: public draft (research and documentation)

A test copy must be able to check that the notes it reads are the notes that were locked. That check must not be circular, and the Handoff must not have to list a hash of itself.

## The manifest

Keep a separate manifest file in the snapshot, conventionally `manifest.sha256`. It lists every file a first-hour read requires (the Soul, the Handoff, Corrections, and any inventory, index, map, or hold note the first hour names), each with its SHA-256. The manifest does **not** list a hash of itself. Paths are relative to the manifest's folder; one leading `./` is accepted and normalised away.

A starter file is in [templates/manifest.sha256](../templates/manifest.sha256).

## The trust anchor

The **trust anchor** is the SHA-256 of the manifest file, or the git commit ID of the snapshot, **carried in the boot message**. The maintainer sends that message separately. The anchor is **not stored inside the notes**. If it lived in the Handoff, the Handoff would have to hash itself, or the notes would be attesting to their own authenticity.

On boot, the copy:

1. Reads the trust anchor from the boot message.
2. Checks `manifest.sha256` against that anchor (or checks out / confirms the named commit).
3. Checks each first-hour file against the manifest.
4. Stops and reports if any step fails. It does not invent a repair.

## The Handoff does not list hashes

The Handoff may point at the manifest and remind the copy to use the boot-message anchor. It does not carry a hash list, and it must not list a hash of itself.

## Lighter write path for a volatile Handoff

A change to lasting identity still uses the [full write discipline](vault-write-discipline.md) (backup, stage, check, lock, commit). A rewrite of only volatile Handoff state (open threads, dates) uses a **lighter path**:

1. Keep a recoverable previous copy (git, or a named backup of the Handoff, as the owner has agreed for this path).
2. Rewrite the Handoff.
3. Refresh the snapshot of that file.
4. Update `manifest.sha256` with the new Handoff hash (and only those files that actually changed).
5. Commit the Handoff and the manifest. Record the **new trust anchor** (new manifest hash, or new commit ID) in the campaign notes, not in the notes store. A later boot message will carry it.

If the Handoff rewrite also changes standing rules or other identity, stop and use the full Soul lock instead.

## Related

- [Write discipline](vault-write-discipline.md)
- [Test copies and the snapshot](test-copy-and-snapshot.md)
- [Step 5: Boot the test copy](steps/05-boot-test-copy.md)
- [Handoff template](../templates/Handoff-template.md)
