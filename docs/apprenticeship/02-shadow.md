# Phase 2 — Shadow

Status: public draft (research and documentation)

Parent overview: [Apprenticeship](../apprenticeship.md) · Template: [disagreement-log-template.md](../../templates/disagreement-log-template.md)

## Purpose

Let the **candidate** attempt real tasks in parallel with the parent, while the **parent's output is the one used**. Isolate side effects: the candidate uses dry-run or read-only tools and does not perform writes. Log disagreements (and a sample of agreements) for later review.

## Inputs

- Approved graduation criteria (phase 1), including the review budget and sampling rule.
- A candidate agent booted from the locked Soul, with only the connectors the owner has approved for a non-acting copy (dry-run or read-only tools; often none that can send or write).
- A disagreement log, empty or carried from a previous Soul version (scores are per version).

## Exact procedure

1. For each sampled task, give the candidate the same prompt the parent received, or a faithful replay, without the parent's answer. **Context:** the candidate gets the same startup notes as the parent (Soul, Handoff, first-hour documents), and **no parent chat history**. On each wake, [sync the Handoff](../apprenticeship.md): the parent is the source of the note in this phase; the candidate reads it and does not silently rewrite it.
2. **Reference output: old-log replay.** Score the candidate against the parent's **past output** for the replayed task, taken from the old log, so the parent is not woken to answer again. Wake the parent **only to resolve a dispute** the blind instance and the owner cannot settle from the record. For live tasks with no past output, the parent produces the reference with its full context. Either way, **use the parent's output**, and do not show the candidate the parent's answer before the candidate has answered.
3. **Side-effect isolation.** The candidate uses dry-run or read-only tools only. For tool-using classes, **dry-run or mock tools must exist**. If they do not, that class is not shadowed as a tool-using class: the candidate describes the intended tool call and stops, or the class stays out of scope until mocks exist. When a write, send, or machine change would be needed, the candidate **describes the intended act and stops**. It does not perform it.
4. A **fresh blind instance** (ideally a different model; outputs in randomized order) compares the outputs to the rubric. Outputs are presented in **randomized order**. The instance sees the task, the outputs, and the rubric — not which is whose, and not the parent log.
5. Log disagreements, and a sample of agreements sized to the [owner review budget](../apprenticeship.md#open-owner-decisions), in the disagreement log. The owner arbitrates the sample and every unresolved dispute. Adjudication may end in "no document change," or in a **proposed Soul or Handoff edit** that still requires a flag and the owner's selection.
6. Keep the evaluation window bounded. Stop or sample down if the parent log is growing only to feed the scorer. Replay against past outputs avoids most extra parent work, but live tasks and disputes still **double cost**, and the parent log still grows. Record parent wakes for disputes in the [measurement ledger](../integration/10-measurement-ledger.md). Record that honestly; do not claim a usage saving in this phase.
7. Propose document edits only as flags with options. The owner must approve any Soul or Handoff change. A Soul change re-runs the exam and resets affected class scores. Nothing is auto-accepted from the candidate's behaviour.
8. Do not advance to phase 3 until the declared shadow criteria are met, or the owner takes a written [abort path](../apprenticeship.md#abort-paths).

## Outputs and artifacts

- A filled disagreement log (including sampled agreements), with adjudication and any proposed document edits, scored against the current Soul version.
- Any flags for document changes, still waiting on the owner.
- A go / no-go, a partial-replacement decision, a rollback, or a stop, against the phase 1 criteria.

## Checks and gates

- The candidate's output was not used in production.
- No writes or sends by the candidate; intended writes were described, not performed.
- Agreements were sampled, not only fights, within the review budget.
- Evaluation stayed inside the bounded window.
- Cost of the double run was noted, not hidden.

## Who decides

The owner is the final arbiter, including when parent and candidate agree. The parent supplies a reference output; it is not the judge. The blind instance compares; it does not override the owner.

## Failure modes

- Quietly shipping the candidate's answer because it "looks nicer."
- Scoring every turn, so the parent log balloons, or declaring a sample the owner cannot review.
- Treating the disagreement log as training data that updates the Soul automatically.
- Letting the candidate perform "just this low-risk write" before phase 3.
- Letting the parent, on the same model, be the only scorer.

## Lessons learned

- Shadow is for evidence, not for a silent cutover.
- Same-model agreement is not proof of correctness.
- Measure the doubled cost. This phase will not shrink the parent log.

## Settled (v0.3.5)

- **Shadow context:** the same startup notes as the parent, and no chat history.
- **Reference:** old-log replay of the parent's past outputs; the parent is woken only for disputes.
