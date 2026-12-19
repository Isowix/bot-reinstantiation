# Step 7 — Score, flag, and upgrade

Status: public draft (research and documentation)

Parent index: [Protocol](../protocol.md) · Companions: [Exam design](../exam-design.md), [Flags and options](../flags-and-options.md)

## Purpose

Turn the exam into a decision: either the Soul is ready to stamp or the documents need a chosen upgrade and another lock. This is where findings become flags, and flags wait for the owner.

## Inputs

- The complete exam answers from step 6.
- The locked Soul that was booted.
- The coherence checker, and a current snapshot.

## Exact procedure

1. Score each **fixed-set** question against the locked Soul. Record a total only if every fixed-set question was scored from a complete answer. Log and score any extra oral questions separately; do not fold them into the fixed-set total used for cross-round comparison. Record the copy's self-score as a supplement only; it does not replace this score.
2. Write down misses and document findings separately.
3. For each real problem, open a flag with two or three options, as in [flags and options](../flags-and-options.md). Mark a recommendation if there is one. Do not apply a fix yet.
4. Show the score, the findings, the flags, the self-score (as a supplement), and any separately scored extra questions to the owner. The test copy's findings go to the owner as well as to the maintainer.
5. A **numeric pass mark** — the one declared up front in the exam file — is enough to **recommend** a stamp, provided there are **no open flags**. Any open flag **blocks** the recommendation. The **owner still stamps**. Do not treat a self-score, or a total that includes extra oral questions, as the pass mark.
6. Wait for the owner's selections. If the owner says the Soul is good enough and the flags are only housekeeping they want done, still apply only what they selected.
7. If any selected option changes notes, return to [step 3](03-lock-soul.md): check, back up, stage, hash, write, refresh the snapshot. Run the checker again after the write. **Wording-only upgrades never skip a new exam round.** After any such change, run another exam round (steps 4–6 on a fresh test copy, after retiring or clearly distinguishing the previous one) before calling the Soul finished.
8. If the owner stamps a version as finished (for example a first stable major version) and asks for no further rule changes, record that in the Soul changelog. Stamping is the owner's act; a met pass mark with no open flags is only a recommendation. Agree when the exam will be re-run as a regression suite (after rule changes, including wording-only upgrades, at an interval, and after a platform or model change). Record the fixed-set score against this Soul version. A later Soul change re-runs the exam and resets affected apprenticeship classes.

## Outputs and artifacts

- A written score and verdict.
- Flags, then the owner's selections.
- If needed: a new locked Soul and Handoff, a new snapshot, and a new exam round's files.

## Checks and gates

- No scoring from truncated replies.
- Every applied change was a selected option.
- Post-upgrade locks follow write discipline and a clean check.
- A stamp recommendation is made only when the declared numeric pass mark is met and there are no open flags.
- A "ready" stamp is explicit from the owner. A pass is the entry gate to apprenticeship, not retirement of the parent. Apprenticeship is specified as draft in [Apprenticeship](../apprenticeship.md).
- Every notes change, including a wording-only upgrade, was followed by a new exam round.

## Who decides

The maintainer scores the fixed set, drafts options, and may recommend a stamp when the declared pass mark is met and no flags are open. The owner selects, and the owner stamps. The copy's self-score is a supplement only.

## Failure modes

- Applying the recommended option without a selection.
- Quietly editing the Soul to make the last exam look better, then skipping a new lock and a new exam.
- Treating a high score as a stamp when document flags are still open, or recommending a stamp while any flag is open.
- Skipping a new exam round after a wording-only upgrade.
- Starting another exam round on the same test copy after the Soul has changed, so it is unclear which document was proved.

## Lessons learned

- A copy can score perfectly on behaviour and still surface document contradictions. Both results are useful.
- Flags with no options stall the campaign. Write the options before asking the owner to choose.
- After upgrades, including wording-only upgrades, the next exam is against the newly locked Soul, not the previous one.
- A met pass mark with no open flags is a recommendation only; the owner still stamps.

## Settled decisions

<a id="open-questions"></a>
<a id="settled-decisions"></a>

The owner settled these in v0.3.4. They are no longer open questions in this step.

- **Stamp recommendation.** The numeric pass mark declared up front in the exam file is enough to **recommend** a stamp. The owner still stamps. Any open flag blocks the recommendation.
- **Wording-only upgrades.** Wording-only upgrades never skip a new exam round.
