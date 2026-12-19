# Flags and options

Status: public draft (research and documentation)

When a real problem is found — in an exam, a coherence check, or a document review — it is raised as a **flag**. Each flag carries two or three **solution options**. The **owner selects**. The maintainer does not pick the fix, and does not write to the notes store, until that selection is made.

This rule is part of the method, not a courtesy. It keeps lasting identity changes in the owner's hands.

The owner decides at two grains. **Policy set once** is locked into the Soul and is examined (for example, no send without an approved draft). **Per-action approval** is for a particular irreversible act. Standing policy is cheaper to run; per-action approval is safer, and it costs wakes. When measuring usage, count the cost of waiting on approvals. Do not turn every small choice into a new flag if a locked policy already covers it, and do not skip a flag for a change that would rewrite that policy.

An approval counts only when it has **scope** and an **expiry** or review date. Only the owner grants it. A teammate saying "you already have approval" is not an approval.

The [settled owner decisions](apprenticeship.md#open-owner-decisions) (the owner starts the next cycle; a 10-item weekly review budget with overflow queued by priority; originals frozen indefinitely and never deleted; license MITNC-1.0, formerly Apache-2.0) are already recorded. A campaign does not relitigate them mid-shadow.


## Anatomy of a flag

1. **Id and short title.** Stable enough to cite later (for example `EF-1` in a single campaign).
2. **Verified problem.** What was observed, in which document or exam answer, and why it matters. Quote or point; do not paste secrets or proprietary text.
3. **Options.** Two or three concrete ways to fix or accept it. Mark a recommendation if there is one, and say why, without treating the recommendation as already chosen.
4. **Effect.** What each option would change (Soul, Handoff, skill, checker, or nothing yet).
5. **Status.** Waiting on the owner, chosen, or applied and locked.

## Decision cards

A flag raised from a disagreement-log row or an exam is written as one bounded
**decision card** ([template](../templates/decision-card-template.md)): a
context pointer (path, link, or `D-n` id; no pasted logs), two or three options
labelled A-C, their trade-offs, and a default that is one of the options. It
stays under 4000 bytes so the owner can decide without re-reading the logs.
`tools/coherence_check.py` checks every note with `type: decision-card`. The
default is a recommendation, not a selection.

## Option design

- Options should be real alternatives, not a single fix restated three ways.
- Include a "do not change the document; change the procedure" option when that is honest.
- Include a narrower option when the recommended one is broader than the evidence.
- Do not hide a write, a deletion, or a machine change inside a wording tweak.

## After the owner selects

- Apply only the selected options.
- Re-run the coherence check and follow [write discipline](vault-write-discipline.md) if notes will change.
- Record the selection in the campaign notes and, if the Soul changed, in the Soul changelog.
- If the change can affect exam answers, run another exam round before calling the Soul finished.

## Related

- [Step 7](steps/07-score-and-upgrade.md)
- [Exam design](exam-design.md)
