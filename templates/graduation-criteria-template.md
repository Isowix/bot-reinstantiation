# Graduation-criteria template

Status: public draft (research and documentation)

Copy into a campaign note, one parent and one candidate at a time. Declare this **before** shadow scores are seen. Version it in git. Track later scores against the Soul version named here; a Soul change re-runs the exam and resets affected classes.

---
type: graduation-criteria
bot: <bot_id>
soul_version: <X.Y>
version: 0.2
updated: YYYY-MM-DD
approved_by:
---

# Graduation criteria for <Name> (candidate; child of <Parent>)

Goal for this candidate: **parity with the parent** / **improvement on the metric below** (keep one).

If improvement: the metric is <name>, computed as <method>, on <sample>, before scores are seen. (Examples: owner preference on a sample, rubric score, rate of audit misses, time-to-correct a draft.)

Rollback default: return to the previous phase, or to parent-only for the affected classes.

Abort paths (available at any later phase):

1. Revise the documents or these criteria and restart the phase.
2. Keep the parent as producer for the classes that failed or are out of scope (partial replacement is acceptable).
3. Stop the apprenticeship and leave the parent in place.

Evaluation window: <start>–<end or duration>.

**Owner review budget (settled, v0.3.1):** **10 items per week** by default. Sampling rates follow from this budget. Count disagreements, sampled agreements, and incidents against it. Overflow **queues by priority**; it is not dropped and not silently absorbed into the same week.

Sampling rule (derived from the budget): <for example, every nth task, plus all incidents, plus as many agreements as the remaining budget allows>. Blind instance: a freshly booted instance (ideally a different model; outputs in randomized order) sees the task, the output(s) in randomized order, and this rubric — not the whole parent log, and not which output is whose. The owner arbitrates a sample and every unresolved dispute.

Rare cases: sourced from replayed old-log tasks listed below, not only from arrivals in the window.

**Next cycle (settled, v0.3.1):** starts only when the **owner decides**. Size and drift readings are **advisory flags** shown to the owner, never automatic triggers.

**Phase 5 (settled, v0.3.1):** the originals (parent agent and its log) are **archived and frozen indefinitely**. They are **never deleted**. An idle frozen original costs no usage. Secrets stay in the private archive; they are not copied into shareable notes. (Throwaway test copies may still be deleted in protocol step 8 only.)

## Illustrative defaults (labelled examples only)

These numbers are **examples**, not hidden commitments. Replace them with the owner's choices, or keep them only after the owner has accepted them as this campaign's values.

- **Sampling (example):** every 5th live task in the window, plus every incident, plus as many agreements as the remaining review budget allows.
- **Spot-check rate in supervised use (example):** 20% of the candidate's used outputs in each in-scope class, plus every incident.
- **Weekly owner review cap (settled default):** 10 items/week. Overflow queues by priority.


## Task classes

Take classes from the old log. The owner assigns the risk tier. Irreversible work is never low tier.

| Class | Source in old log | Risk (owner) | In scope from phase | Graduation bar | Rollback / abort if |
|---|---|---|---|---|---|
| <low-risk class> | <pointer or short description> | low | 2 (shadow), 3 (supervised) | <inspectable bar> | <condition> |
| <higher-risk class> | <pointer> | higher | stays with parent until review | — | keep parent |
| <irreversible class> | <pointer> | never low | stays with parent unless later review raises it | — | keep parent |
| <rare case from old log> | replay | <risk> | replay only, from phase 2 | <bar> | <condition> |

## Human review and judges

- Parent produces a reference output with full context; it is not the judge.
- Blind instance compares to this rubric (ideally a different model, randomized order).
- Owner is the final arbiter, including when parent and candidate agree, and on every unresolved dispute.
- Training in this campaign means owner-approved document edits for the Soul, Handoff, Corrections, and standing rules. The only exception is Tier 1: skill notes only, updated automatically with every update logged (see docs/integration/05-knowledge-tiers.md). Souls, Corrections, and standing rules stay owner-locked; nothing about identity or rules is auto-accepted from candidate behaviour.
- Scores in this campaign are recorded against Soul version <X.Y>.

## End state (decided per campaign)

Chosen end state: full cutover (originals frozen, candidate inherits the name, original renamed "<Name> (retired)") / parent kept as escalation tier for <classes> / partial replacement / stopped

- Parent remains producer for: <classes>
- Candidate remains producer for: <classes, or none>
- Candidate instance: remains as live producer / originals frozen indefinitely (never deleted)
- Live Handoff owned by: <parent / candidate / both, with a sync rule>
- Campaign status: stopped / paused / continuing as partial replacement
- Evidence stored against Soul version: <X.Y>
