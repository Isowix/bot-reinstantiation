# Phase 4 — Autonomous work with periodic audits

Status: public draft (research and documentation)

Parent overview: [Apprenticeship](../apprenticeship.md)

## Purpose

The **candidate** handles the agreed task classes without a parent reference output for every task, while **periodic audits** continue. The parent may still exist, and may still produce classes that were never handed over. Partial replacement is acceptable. This phase does not archive or freeze the originals, and it does not delete them.

## Inputs

- Met, or owner-accepted, supervised criteria, tied to the current Soul version.
- An audit schedule derived from the owner review budget, and still-valid rollback and abort paths.
- Confirmed access limited to the agreed classes.

## Exact procedure

1. Switch the default producer to the candidate for the agreed classes only. Keep the parent for everything else.
2. Run periodic audits on a declared sample, including agreements and rare-case replays from the old log. A fresh blind instance (ideally a different model; outputs in randomized order) compares against the rubric when a parent or stored reference exists; the owner arbitrates the sample and unresolved disputes.
3. Keep evaluation bounded. Do not wake the parent on every candidate task "just in case," which would erase the point of the handover and grow the parent log. Sampling stays inside the review budget.
4. On each wake, sync the Handoff: the candidate updates the threads it produces; the parent reads them; conflicts go to the owner. Verify claims against sources.
5. Still treat document changes as owner-approved edits. Audits may raise flags and proposed Soul edits; they do not auto-train the Soul. A Soul change re-runs the exam and resets affected classes.
6. Re-run the exam as a regression suite on the agreed interval, after any standing-rule change, and after a **platform or model change** (which also re-baselines audit scores).
7. Size and drift readings may be shown to the owner as **advisory flags**. They never start a next cycle by themselves. The **owner decides** when a next cycle starts, and not until [phase 5](05-archive-and-retire.md) has archived and frozen *this* parent.
8. Do not start phase 5 until the owner agrees the audit record is enough. Phase 5 will archive and freeze the originals **indefinitely**; they are never deleted.

## Outputs and artifacts

- Audit samples and any new flags, per Soul version.
- Regression exam results.
- A go / no-go toward archiving and indefinitely freezing the originals, or an abort path (including keep-the-parent for some classes).

## Checks and gates

- Audits actually ran on schedule and inside the review budget, or misses were reported.
- Rollback remains possible (parent not yet retired).
- The candidate's access has not grown past the agreed classes.
- Scores still refer to the current Soul version.

## Who decides

The owner keeps, rolls back, or stops autonomy, and decides when (if ever) to enter phase 5.

## Failure modes

- Stopping audits because the candidate "has been fine."
- Waking the parent on every task, so the long log keeps growing.
- Treating this phase as already a retirement of the parent, or deleting the parent log.
- Skipping re-exam after a model or platform change.

## Lessons learned

- Autonomy without audits is just an unexamined cutover.
- Keep the parent available for rollback until phase 5 says otherwise.
- The candidate that remains in this role will one day be the next parent.

## Settled (v0.3.5)

- **The owner decides** how long autonomy runs before the freeze of the originals is discussed. There is no default duration. The next cycle also waits on the owner; size and drift flags are advisory only.
