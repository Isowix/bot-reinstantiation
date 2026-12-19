# Soul versus Handoff

Status: public draft (research and documentation)

A fresh agent should not have to reconstruct who it is from a long transcript. It should read a short, curated pair of notes, then wait for direction.

## Soul — lasting identity

A **Soul** is the document a new copy is booted from. It holds:

- Purpose (what this agent is, and what it is not)
- Persona and voice
- Values and judgment calls, with a few hard-call examples
- Standing rules (shared baseline, then rules for this agent)
- Domain knowledge as a pointer list
- Tools and access as names and locations, never secret values
- Relationships and handoff etiquette
- Things never to do
- A **reinstantiation script**: the exact first message for a fresh copy
- A changelog

Budget a Soul in **tokens**, not lines (the owner sets the budget; placeholder: a few thousand tokens — a short identity document, not a pasted skill). It keeps a changelog because identity should change on purpose. Bump the minor version for wording changes. Bump the major version only if the heading structure changes, and then update the shared template too. Version the file in git (or an equivalent history) so the diff is the audit trail.

A Soul is a draft until the owner and the maintainer have reviewed and upgraded it, and an `approved_by` field names the owner. It is not used to reinstantiate until the [protocol](protocol.md) has run through the lock step.

A locked Soul is not frozen forever. It changes when the owner approves a new version: evaluate, agree the options, lock again under [write discipline](vault-write-discipline.md), and re-examine if the change can affect answers. That is how a Soul legitimately changes. There is no separate unlock key. See [step 3](steps/03-lock-soul.md).

Templates: [templates/Soul-template.md](../templates/Soul-template.md) (including short verbatim exemplars).

## Inline critical rules and the size budget

"Pointers, not payloads" does not mean the Soul can be a list of links. **Critical never-do and approval rules stay inline**, so a copy still has them if a pointer is missing or a skill cannot be read. Long procedures, inventories, and reports stay as pointers.

If hard stops would exceed the token budget, do not omit them. Raise the budget, or keep an always-loaded hard-stops addendum, and move only procedure and background out. Do not "solve" the budget by dropping a refuse-rule.

During apprenticeship, every score is tracked against a Soul version. A later, legitimate change (owner-approved lock) re-runs the exam and resets affected task classes. See [apprenticeship](apprenticeship.md#soul-versioning-during-apprenticeship).

## Handoff — volatile state

A **Handoff** is the short current-state note. It holds:

- Purpose of the agent, in brief, and how to use the note
- Standing rules as one-line pointers (not a second copy of the Soul)
- First-hour procedure, including verification of claims against sources of truth, and a pointer to the snapshot manifest
- Open threads (what is in motion, what is waiting on the owner)
- Alignment with a named Soul version. File hashes live in the [snapshot manifest](snapshot-manifest.md), not in this note; the Handoff must not list a hash of itself

### Handoff versioning

A Handoff is rewritten in place. It does not keep an appended history log in the file, because current state should be short. Prior wording is **recoverable** from notes-store backups and from git (or equivalent) history. A rewrite is not a license to lose the past; it is a license to keep the working file thin. Diffs in version control are the audit trail.

Listener state, key *locations*, and dated checks belong here. Key *values* belong nowhere in these notes.

Templates: [templates/Handoff-template.md](../templates/Handoff-template.md).

### Verify Handoff claims on wake

A wake must not treat the Handoff as already true. **Verification** means checking **file state and task status against their sources**, not rereading the note as if it were already so. In the first hour:

- Verify the snapshot manifest against the trust anchor from the boot message, then check first-hour file hashes against the manifest, and confirm the named files are present and readable.
- Check inventory paths and tool versions against what is actually installed.
- Check each open-thread status against its source (the actual ticket, file, or queue the thread points at), to the extent the Soul allows live checks.
- If a claim cannot be verified, say so and wait; do not silently "fix" the world to match the note.

During apprenticeship, parent and candidate [sync the Handoff on each wake](apprenticeship.md). The producer of a class updates those threads; the other reads them; conflicts go to the owner. The same source checks still apply.

## Corrections

**Corrections** is a shared note of points the owner has had to correct more than once. A freshly booted agent reads it after the Soul and the Handoff. It is memory of repeated mistakes, not a dump of every campaign.

- **Ownership.** The maintainer tends the list and proposes rows. The owner confirms a second occurrence before a row is added. An agent cannot add a standing correction on its own.
- **Promotion.** When a correction is really a standing identity rule, it is proposed as a Soul change (never-do or standing rule), with a changelog row, and is locked and examined like any other Soul upgrade.
- **Retirement.** Once the Soul holds the rule and an exam has covered it, the Corrections row is marked absorbed or removed, with a pointer to the Soul version that absorbed it. Do not leave a contradicting older wording in Corrections.

## What goes where

| Goes in the Soul | Goes in the Handoff | Goes nowhere in these notes |
|---|---|---|
| Standing rules and judgment, inline if they are hard stops | Open threads and first-hour checks | Passwords, tokens, API keys, recovery codes |
| Lasting role and routing | Live status and dated observations (verified on wake) | Classified or proprietary material |
| The boot script | Hash list for the current snapshot | Personal contact details of private people |
| Changelog of identity; git holds the diffs | Temporary holds, as one-line pointers | Long reports, skill text, or pasted payloads |

If a fact will be stale next week, it is not a Soul fact. If a rule should still bind a copy booted a year from now, it is not only a Handoff line.

See also [what is deliberately not carried over](concept.md#what-is-deliberately-not-carried-over).

## Related

Held or paused work may also need a short hold note in its project folder, because a workspace-only checkpoint can be wiped by an environment refresh. Shelved items get one Handoff line. Abandoned items need nothing.
