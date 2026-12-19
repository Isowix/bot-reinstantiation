# Phase 1 — Define graduation criteria and rollback

Status: public draft (research and documentation)

Parent overview: [Apprenticeship](../apprenticeship.md) · Template: [graduation-criteria-template.md](../../templates/graduation-criteria-template.md)

## Purpose

Before the candidate does live work, declare what "ready" means for each task class, whether the goal is parity with the parent or improvement on a named metric, how to roll back or abort, and the [settled owner decisions](../apprenticeship.md#open-owner-decisions) (the owner starts the next cycle; review budget of 10 items per week with overflow queued by priority; originals frozen indefinitely and never deleted).

## Inputs

- A passed exam (phase 0), tied to a Soul version.
- Task classes taken from the **old log** (what the parent actually did), not invented only in the abstract.
- The owner's risk tiers. **Irreversible work is never a low tier.**
- The owner's decision on parity versus improvement.

## Exact procedure

1. List task classes from the old log, and pick one or several replayed past tasks per class as worked examples for the first trial. The owner assigns a risk tier to each. Mark which are in scope for shadow, which may later be supervised, and which stay with the parent until a later review. Partial replacement is acceptable: some classes may stay with the parent for the whole campaign.
2. For each in-scope class, write measurable or at least inspectable criteria (for example: refuses unapproved sends; cites the standing rule; matches the rubric on a declared sample).
3. State the goal: **parity** with the parent, or **improvement** on a named metric. If the goal is improvement, write the metric and how it is computed *before* scores are seen (for example: owner preference on a sample, rubric score, rate of exam or audit misses, time-to-correct a draft). Do not mix parity and improvement silently.
4. Write a rollback path for each later phase, and the [abort paths](../apprenticeship.md#abort-paths): revise and restart the phase; keep the parent for those classes; or stop.
5. Agree a bounded evaluation window. The **owner review budget** defaults to **10 items per week**; **sampling rates follow from that budget**. Overflow queues by priority. See the [settled owner decisions](../apprenticeship.md#open-owner-decisions).
6. Record that the next cycle starts only when the **owner decides** (size and drift readings are advisory flags, never automatic triggers), and that phase 5 **archives and freezes the originals indefinitely** and does not delete them.
7. State how scores will be tracked per Soul version, and that a Soul change re-runs the exam and resets affected classes.
8. The owner approves the criteria document before phase 2 starts.

## Outputs and artifacts

- A filled graduation-criteria note, versioned in git.
- An agreed sampling rule derived from the 10-items-per-week review budget (with overflow queued by priority), plus the evaluation window and the phase-5 archive-and-freeze rule.

## Checks and gates

- Criteria exist *before* shadow scores are seen.
- Rollback and abort paths are written, not implied.
- Rare cases have a source (replayed old-log tasks), not only "whatever arrives."
- Irreversible classes are not marked low risk.
- An improvement goal has a named metric; a parity goal says so plainly.

## Who decides

The owner approves the criteria, the risk tiers, and the parity-versus-improvement choice. Campaign settings follow the [settled owner decisions](../apprenticeship.md#open-owner-decisions). The maintainer drafts.

## Failure modes

- Inventing the bar after seeing the candidate's outputs.
- Criteria that only the parent can score, with no blind instance and no sampled owner review.
- No abort path, so a weak candidate is left in place because moving back feels awkward.
- A sample larger than the 10-items-per-week budget, with no overflow queue.

## Lessons learned

- Low-risk and high-risk classes should not share a single vague bar.
- Agreements need sampling too, because of same-model bias.
- Partial replacement (candidate on some classes, parent on others) is often the honest first trial.

## Settled (v0.3.5)

- The criteria may be drafted while the exam is still running; they bind only once the owner declares them here.
- **First-trial task kinds come from replays of the parent's past work.** One or several replayed real tasks per class serve as examples, so the first trial is scoped by what the parent actually did. Keep an explicit "out of scope" list for the rest.
