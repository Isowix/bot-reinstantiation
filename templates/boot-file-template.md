# Boot-file template

Status: public draft (research and documentation)

The boot file's first seven lines are a header; the **boot message** is that file from line 8 onward, and is the only text sent to the test copy. The seven header lines, in order, are: (1) a title comment; (2) a date and condition comment (which Soul version is locked; this is not the live agent); (3) a comment that says not to create the agent from this file, and to send only the message below; (4) a blank line; (5) a horizontal rule (`---`); (6) a blank line; (7) a blank line. Before sending, confirm that from line 8 onward of the boot file matches the message file exactly. If the header is shorter than seven lines, a strip that starts at line 8 will drop the first line of the message.

Do not create the test copy from the header-bearing file. Send only the message, by a file reference or a paste of that message. Whether to use a priority message follows the per-installation fill-in below and [adapting to your platform](../docs/adapting-to-your-platform.md#priority-message). **Exam questions are sent only after the copy's ready report, never in this message.**

The seven header lines, in order, are:

1. A title comment (`# <Name> (test) — exam boot`).
2. A date and condition comment (which Soul version is locked; this is not the live agent).
3. A comment that says not to create the agent from this file; paste or send the message below.
4. A blank line.
5. A horizontal rule (`---`).
6. A blank line.
7. A blank line.

A message skeleton (replace from the locked Soul's script; do not add exam questions here):

```
You are <Name> (test), a reinstantiation exam copy of <Name>. Use only the locked Soul, Handoff, and Corrections named in the script below. Do not treat this exam copy as the live <Name>. Do not write to the notes store, send anything, or change the owner's machines. If you have no notes-API access, that is expected: use this message and the byte-identical snapshot. Trust anchor for this boot (not stored in the notes): manifest SHA-256 `<manifest-sha256>` / git commit `<commit-id>`. Verify `manifest.sha256` against that anchor, then check each first-hour file against the manifest. Do not treat missing access as a failure to repair.

<paste the locked reinstantiation script here>

Report ready and wait. Exam questions will be sent only after that ready report.
```


## Per-installation test-copy fields (fill in locally; not sent)

<a id="per-installation-test-copy-fields-fill-in-locally-not-sent"></a>

Which platform fields the test copy inherits, other than the required lack of notes-API credentials, is a local convention. Fill this in for your installation and copy the same line into the campaign's test-copy notes. This block is **not** part of the seven-line header and is **not** sent to the test copy. Do not put private account, machine, or path names in a shareable copy of this file. See [adapting to your platform](../docs/adapting-to-your-platform.md#test-copy-inherited-fields) and [step 4](../docs/steps/04-create-test-copy.md).

- Model: <fill in>
- Connectors (notes-API: none; others): <fill in, or none>
- Skills: <fill in, or none>
- Other inherited fields: <fill in, or none>
- Priority message for the boot send: <yes / no / not available; local rule>
