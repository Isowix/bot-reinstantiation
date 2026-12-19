# Test copies and the snapshot route

Status: public draft (research and documentation)

A **test copy** is a throwaway, read-only instance of the **candidate agent**, used to prove a locked Soul. It is not the live parent, and it must not be used as one. After a passing exam, the test copy is deleted immediately; there is no inspection keep-period. The candidate's read-only constraint is relaxed only later, under [apprenticeship](apprenticeship.md) gating, and **shadow comes first**.

## Design of a test copy

- Its name is `<Name> (test)`.
- It has no notes-store API credentials, by design. An unauthorized response from that API is expected, and is a *credential* fact, not a sign that a listener should be probed or rebound.
- It is read-only: no writes to the notes store, no external sends, no changes on the owner's machines, no closing of the owner's open work.
- Missing notes-API access is **expected**, not a failure to repair.
- Retire a prior-round test copy before creating the next one, unless the owner asks for a side-by-side comparison.
- Other inherited platform fields (model, connectors, skills, and anything else local) are a per-installation fill-in, not a universal default. See [adapting to your platform](adapting-to-your-platform.md#test-copy-inherited-fields) and the [boot-file template](../templates/boot-file-template.md#per-installation-test-copy-fields-fill-in-locally-not-sent).

## The snapshot route

The test copy will often be unable to read the live notes store (wrong host, no credential, or a workspace tool that cannot see the owner's disks). The standing route is:

1. Keep a **byte-identical snapshot** of the needed notes on the shared workspace, refreshed after every lock.
2. Give the copy a boot message that tells it to read that snapshot when the API is unavailable.
3. Have the copy verify `manifest.sha256` against the **trust anchor in the boot message** (manifest SHA-256 or git commit ID; not stored in the notes), then **check SHA-256** of each first-hour file against the manifest. See [snapshot manifest](snapshot-manifest.md).
4. If a hash does not match, stop and report. Do not invent a repair.

Reads on the owner's machines, when they are needed at all, go to standard output only. Do not write a temporary copy of a note onto those machines. A workspace tool may also refuse to read a path that sits outside its allowed root; that refusal is a reason to use the snapshot, not a reason to stage a temp file.

## Snapshot hygiene

- Pack notes with ordinary forward-slash directory names. Literal backslashes in entry names create files that are hard to open and easy to mis-describe.
- The snapshot should contain what the Handoff says it contains. If extra notes are included, say so, use real directories, and list their hashes when a test copy is told to read them.
- Do not leave a second, duplicate file at the snapshot root.
- Refresh after every lock, so the snapshot does not silently lag the store.

## Related

- [Step 4](steps/04-create-test-copy.md) and [Step 5](steps/05-boot-test-copy.md)
- [Write discipline](vault-write-discipline.md)
