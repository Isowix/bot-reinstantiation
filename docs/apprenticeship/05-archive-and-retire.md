# Phase 5 — Archive and freeze the originals

Status: public draft (research and documentation)

Parent overview: [Apprenticeship](../apprenticeship.md)

## Purpose

Leave the parent's long log behind **deliberately**, without destroying the originals. **Archive** the parent log as cold storage, and **freeze the parent agent read-only, indefinitely**. The originals are **never deleted**. An idle frozen bot costs no usage, so there is no usage reason to delete it, and rollback stays possible. This is the draft specification of live **cutover**, specified as draft in [Apprenticeship](../apprenticeship.md). After this, the candidate is the next parent. The **owner decides** when, if ever, the next cycle starts; size and drift readings are advisory flags only.

This phase is not [protocol step 8](../steps/08-retire-test-copy.md). Step 8 is only the throwaway **test copy**, which the owner may delete. The live parent and its log are not test copies.

## Inputs

- A satisfactory audit record from phase 4, accepted by the owner, for the current Soul version.
- A class-coverage check: every class is handed over or has an explicit plan.
- A rollback path while the originals remain frozen, and the abort paths (including "keep the parent as producer" for some or all classes).
- A cold-storage location the owner has approved (not a shareable or public place). This repository does not name private paths.

## Exact procedure

1. Confirm graduation criteria for this phase are met, in writing. **Entry check:** every task class is either already produced by the candidate, or has an **explicit written plan** (stays with the parent, deferred to a later campaign, or abandoned). Do not enter phase 5 with an uncovered class and no plan.
2. **Archive the parent log** to cold storage the owner has approved. Archive it; **do not delete it**. Do not use the archive as daily context for the candidate.
3. **Secrets and retention.** The archive is private and access-controlled, with at least the same protection as the live chat, and is kept **indefinitely** with the frozen original. Do not extract secrets, tokens, or proprietary detail from the log into shareable notes, exams, or this repository. If the live chat contained credentials, they may still be in the archive — treat it accordingly, and do not copy them out. Destruction of the archive is out of scope for this method; the originals are not deleted.
4. **Freeze the parent indefinitely:** read-only, no new work, no new sends. Record the freeze start. Append "(retired)" to the original's name; the candidate takes the parent's name. There is no end date and no later deletion step. An idle frozen original costs no usage.
5. After the freeze, the candidate remains the producer for agreed classes. Sync the Handoff as in phase 4. If rollback is needed, the owner may un-freeze the parent and return to the written fallback, because the original is still there. The owner may also abort: revise, or keep the parent as producer for some or all classes.
6. The candidate does not inherit the parent's log as working memory. The candidate is now the parent of the next cycle, which starts only when the **owner decides**.

## Outputs and artifacts

- An archive record (where, when, and a hash or manifest if one is used — stored privately, not in this repository).
- A freeze start, with no scheduled end, and any later un-freeze or rollback.
- A record that the originals were not deleted.
- A note that the next cycle waits on the owner; size and drift flags, if any, are advisory only.

## Checks and gates

- Every task class is covered by the candidate or has an explicit written plan.
- The log was archived, not deleted, and the parent agent was frozen, not deleted.
- The freeze has no end date and no deletion step.
- The candidate was not pointed at the parent archive as its working memory.
- Secrets were not extracted into shareable notes.
- Credentials that would let the frozen parent send or write were disabled or made unusable, without deleting the agent or its log.

## Who decides

Only the owner authorizes the archive location, the freeze, any later un-freeze or rollback, and when (if ever) a next cycle starts. The maintainer does not delete the originals.

## Failure modes

- Deleting the parent, or its log, on the same day as the first good audit, or at any later time as a "tidy-up."
- Using the archived log as the candidate's hidden context, which brings the cost and the drift back.
- Losing the archive, or leaving the parent able to send during a "freeze."
- Copying secrets out of the archive into a Soul, a Handoff, or a shared exam.
- Treating a leftover **test copy** and a frozen **original** as the same thing. Only the test copy may be deleted, and only in step 8.

## Lessons learned

- This phase is the usage fix, if the platform actually charges for long logs. The exam and the earlier phases only made the fix safe enough to try. Caching may still reduce the cost gain; drift was the other reason to do the work. An idle frozen original does not undo the fix, because it costs no usage.
- A freeze is not delay for its own sake; because the original is kept indefinitely, rollback remains possible.
- Archiving the log is how tacit knowledge remains *recoverable* if the owner later wants to promote something; it is not how the candidate loads memory.

## Settled (v0.3.5)

- **Naming:** the candidate **inherits the parent's name**. The original stays archived and frozen with **"(retired)" appended** to its name, so the two are never confused.
- **End state is decided per campaign.** Phase 5 is one possible end. A campaign may instead end with the parent kept as a permanent escalation tier for some or all classes, or as a partial replacement. The owner records the chosen end state in the graduation criteria; see [abort or partial end state](../apprenticeship.md#abort-or-partial-end-state).
