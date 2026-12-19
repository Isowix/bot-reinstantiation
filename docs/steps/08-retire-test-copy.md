# Step 8 — Retire the test copy

Status: public draft (research and documentation)

Parent index: [Protocol](../protocol.md)

## Purpose

Delete the throwaway **test copy** **right after it passes**, so it cannot be mistaken for the live agent and does not keep using usage. There is **no inspection keep-period**.

This step is **only** about the exam copy named `<Name> (test)`. It is not [apprenticeship phase 5](../apprenticeship/05-archive-and-retire.md). The live parent and its log are not test copies: in phase 5 they are archived and frozen **indefinitely**, and they are **never deleted**. An idle frozen original costs no usage; a leftover test copy can still use usage, which is why the owner may delete the test copy here.

## Inputs

- The test copy's identifier and name.
- The campaign verdict (pass and stamp, another round, or stop).
- After a pass, deletion is immediate; the owner still performs or confirms it.

## Exact procedure

1. Confirm the exam answers, score, and flags have been saved in the campaign notes. A deleted copy will not be there to resend a truncated answer later.
2. After a pass, delete the test copy **immediately**. There is no inspection keep-period. Ask the owner to delete it, or confirm a deletion the owner has already made. The maintainer may have no delete action; in that case this step is a request and a confirmation, not a silent removal.
3. Record in the campaign notes whether the copy was deleted, when, and by whom. "Please delete" is not the same as "deleted."
4. Do not delete, rename, or freeze the live parent in this step, and do not delete or archive the parent's log here. Do not treat this confirmation as a live cutover or as the start of unsupervised candidate work. A passed exam, plus this retirement of the *test copy*, is the [entry gate](../apprenticeship/00-entry-gate.md) to apprenticeship, specified as draft in [Apprenticeship](../apprenticeship.md). The candidate stays read-only until those gates relax it, shadow first.

## Outputs and artifacts

- A campaign record that the test copy was retired, or that retirement is still waiting on the owner.
- A still-intact live agent, unchanged by this step.

## Checks and gates

- Evidence from the exam is already stored.
- The owner approved the deletion, or performed it.
- The identifier that was retired is the test copy, not the live agent.

## Who decides

After a pass, deletion is immediate under this standing rule. The owner deletes, or tells the maintainer to, if a delete action exists and was approved. Confirm that the deletion happened. The maintainer does not invent a delete path when none exists, and does not keep the copy for inspection.

## Failure modes

- Deleting the copy before a truncated answer has been recovered.
- Leaving "the owner may delete…" (or any similar instruction) in a boot file and later recording that as a confirmed deletion. An instruction is not a confirmation.
- Retiring the live agent by mistake, or cutting over informally "while we are here."
- Creating the next-round test copy under the same name while an old copy still exists, without recording identifiers.

## Lessons learned

- Confirm deletion in the ledger or campaign notes, or mark it unknown.
- Mid-campaign deletions (so a retry can start clean) are still this step, applied to that round's copy, and also have no inspection keep-period.
- After a passing exam, do not keep the test copy around for inspection.
- This is the end of the written protocol. It is not the usage fix.

## Settled decisions

<a id="open-questions"></a>
<a id="settled-decisions"></a>

The owner settled these in v0.3.4. They are no longer open questions in this step.

- **No keep-period.** The test copy is deleted right after it passes. There is no inspection keep-period.
- **Never a parent cutover.** This step is never a quiet cutover of the parent, and is never used to delete an original. Live cutover is specified as draft in [Apprenticeship](../apprenticeship.md) ([phase 5](../apprenticeship/05-archive-and-retire.md)): in that later phase the originals are archived and frozen indefinitely, and are never deleted.
