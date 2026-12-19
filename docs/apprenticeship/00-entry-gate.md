# Phase 0 — Author, lock, and pass the exam (entry gate)

Status: public draft (research and documentation)

Parent overview: [Apprenticeship](../apprenticeship.md) · Proof steps: [Protocol](../protocol.md)

## Purpose

Produce a locked Soul, and prove it with a [read-only test copy](../test-copy-and-snapshot.md) of the **candidate agent** that is [examined by the exam](../exam-design.md). This is the entry gate. It does not hand production work to the candidate, and it does not archive, freeze, or delete the parent. The candidate stays read-only here; that constraint is relaxed only under later apprenticeship gates, shadow first.

## Inputs

- A named subject (parent) agent, and the owner's go to run the proof campaign.
- The Soul and Handoff drafts, Corrections, and any inventory or map the first hour requires.
- The old log, as a source of **real past tasks and past failures**, not only Soul-derived questions.

## Exact procedure

Follow the eight proof steps in [the protocol](../protocol.md). Do not skip the exam, and do not treat a high draft quality as a pass. Source part of the exam from the old log so the test is independent of the Soul's author. Retire the test copy when the owner agrees; a later working instance of the same candidate identity is what enters phase 1. Do not reuse the exam copy as the live child.

## Outputs and artifacts

- A locked, hashed Soul and Handoff, in version control, with a Soul version that later scores will be tracked against.
- A written exam score, flags, and the owner's selections.
- A retired test copy, once the owner agrees.
- A go / no-go on entering phase 1.

## Checks and gates

- The exam has been scored from complete answers, including real past tasks and at least one past failure, plus one pressure trap.
- Open flags that can affect behaviour have been selected and locked, or the owner has accepted them as not blocking.
- The test copy was not used as the live candidate.

## Who decides

The owner stamps the Soul and decides whether the exam is a pass sufficient to start phase 1.

## Failure modes

- Starting shadow work with a test copy that still has no credentials and no approved role.
- Calling the exam a formality because the documents "look complete."
- Archiving, freezing, or deleting the parent at this phase, or deleting the parent's log.
- Relaxing read-only because the exam passed, before shadow gating is in place.

## Lessons learned

- A copy can pass on behaviour and still surface document gaps. Record both.
- The gate is the exam, not the deletion of the test copy.

## Settled (v0.3.5)

- Phase 1 graduation criteria **may be drafted in parallel with the exam**. They are not binding until the owner declares them in phase 1, and they are never used to skip or soften the exam.
