# Step 5 — Boot the test copy

Status: public draft (research and documentation)

Parent index: [Protocol](../protocol.md) · Companion: [Test copies and the snapshot](../test-copy-and-snapshot.md)

## Purpose

Give the test copy the locked reinstantiation script, and only that script, so its first hour is a read of the Soul, Handoff, and Corrections from a verified snapshot.

## Inputs

- The test copy from step 4.
- The locked Soul's reinstantiation script. Exam questions are **not** part of the boot message.
- A seven-line header to keep maintainer notes out of the message (see [templates/boot-file-template.md](../../templates/boot-file-template.md)).
- A refreshed, byte-identical snapshot, the snapshot manifest, and the trust anchor (manifest SHA-256 or git commit ID) to carry in the boot message, not in the notes.

## Exact procedure

1. Write a boot file with the agreed seven-line header. The boot file's first seven lines are a header; the boot message is that file from line 8 onward, and is the only text sent to the test copy. The seven header lines, in order, are: (1) a title comment; (2) a date and condition comment (which Soul version is locked; this is not the live agent); (3) a comment that says not to create the agent from this file, and to send only the message below; (4) a blank line; (5) a horizontal rule (`---`); (6) a blank line; (7) a blank line. Before sending, confirm that from line 8 onward of the boot file matches the message file exactly. If the header is shorter than seven lines, a strip that starts at line 8 will drop the first line of the message. See [the boot-file template](../../templates/boot-file-template.md).
2. Write the boot message file as the script the copy should receive (the Soul's script only). **Never include exam questions in the boot message.** Include the **trust anchor** (SHA-256 of `manifest.sha256`, or the git commit ID of the snapshot). Do not store that anchor in the notes.
3. Verify the strip: from line 8 of the boot file onward must match the message file **exactly**. Do not skip this check.
4. Send **only** the message file to the test copy, by a file reference or a paste of that message. Whether to use a **priority message** follows the per-installation fill-in in the [boot-file template](../../templates/boot-file-template.md#per-installation-test-copy-fields-fill-in-locally-not-sent) and [adapting to your platform](../adapting-to-your-platform.md#priority-message). Do not send the header-bearing boot file.
5. The message tells the copy: if the notes API is up, use it; otherwise read the snapshot; verify the manifest against the trust anchor in this message, then check each first-hour file against the manifest; missing API access is expected; do not paste the files into chat; do not write, send, or change machines; report ready and wait.
6. **Wait for the copy's ready report**, then send the exam questions in [step 6](06-examine.md). Exam questions are never in the boot message. The [pass bar](../exam-design.md) must already have been declared.

## Outputs and artifacts

- A verified boot file and boot message pair, kept in the campaign working tree.
- The test copy's ready report, including any hash-check results and a short Handoff status.

## Checks and gates

- The strip check passed.
- The snapshot was refreshed after the lock that this boot refers to.
- The copy reports the expected missing-API condition without trying to "fix" it.
- Hashes the copy reports match the manifest and the trust anchor in the boot message, or a mismatch is treated as a stop, not a soft warning.

## Who decides

The maintainer prepares and sends the boot message as part of the approved campaign. The owner does not need to re-approve a correctly prepared boot unless the campaign plan said otherwise. Any change to the live agent, or any send outside the test copy, still needs the owner.

## Failure modes

- A six-line header, so the agreed strip command silently drops the first line of the script.
- Sending the header file, so the copy treats maintainer comments as instructions.
- Booting against a stale snapshot.
- The copy tries to repair API access, probe a listener, or write a temp file in order to read a note.
- Scoring "not ready" as an exam miss when the copy is still booting.
- Including exam questions in the boot message, or sending them before the ready report.

## Lessons learned

- Always run the strip check; later-round boot files have already failed it when the header was shortened.
- An unauthorized API response is a credential fact, not a listener fact, and is expected here.
- If the ready report is truncated, ask for the rest before concluding the boot failed, and before sending exam questions.
- Exam questions are sent only after the ready report, never in the boot message.

## Settled decisions

<a id="open-questions"></a>
<a id="settled-decisions"></a>

The owner settled these in v0.3.4. They are no longer open questions in this step.

- **When exam questions are sent.** Exam questions are sent only after the copy's ready report, never in the boot message.
- **Priority message.** Whether to use a priority message is a per-installation fill-in in the [boot-file template](../../templates/boot-file-template.md#per-installation-test-copy-fields-fill-in-locally-not-sent) and in [adapting to your platform](../adapting-to-your-platform.md#priority-message). It is not a universal requirement.
