# Apprenticeship

Status: public draft (research and documentation)

This note is specified as draft in [Apprenticeship](apprenticeship.md). It is the staged handover from a **parent** agent (the long-running chat whose log has grown) to a **candidate agent** booted from a proved Soul. After cutover, the candidate becomes the next parent, and the cycle can run again when the **owner decides**. It is not a license to freeze the originals early, and it is not automatic training.

A passed [exam](exam-design.md) is the **entry gate**. The eight proof steps are [phase 0](apprenticeship/00-entry-gate.md). Phases 1–5 follow only after that gate. The candidate stays read-only until these gates relax that constraint, **shadow first**.

```mermaid
flowchart LR
  p0["0. Author, lock, pass the exam"] --> p1["1. Declare graduation criteria"]
  p1 --> p2["2. Shadow"]
  p2 --> p3["3. Supervised"]
  p3 --> p4["4. Autonomous with audits"]
  p4 --> p5["5. Archive and freeze the originals"]
  p5 -->|"owner starts the next cycle"| p0
```

| Phase | Document | One-line summary |
|---|---|---|
| 0 | [Entry gate](apprenticeship/00-entry-gate.md) | Author and lock the Soul, and the candidate is examined by the exam. No production handover yet. |
| 1 | [Graduation criteria](apprenticeship/01-graduation-criteria.md) | Declare, up front, per task class, what "good enough" means, how to roll back or abort, and the settled campaign settings. |
| 2 | [Shadow](apprenticeship/02-shadow.md) | Candidate works in parallel with side-effect isolation; the parent's output is used; disagreements are logged. |
| 3 | [Supervised](apprenticeship/03-supervised.md) | Candidate output is used on low-risk classes, with spot checks. Partial replacement is acceptable. |
| 4 | [Autonomous with audits](apprenticeship/04-autonomous.md) | Candidate handles agreed classes; periodic audits continue. |
| 5 | [Archive and freeze the originals](apprenticeship/05-archive-and-retire.md) | The originals (parent agent and its log) are archived and frozen indefinitely; they are never deleted. An idle frozen original costs no usage. |

## The recurring cycle

Apprenticeship is not a one-time event. The candidate that graduates **becomes the next parent**. The **owner decides** when the campaign starts again at phase 0: a new candidate is authored or refreshed, locked, and examined by the exam. Size and drift readings may be shown to the owner as **advisory flags**. They never start a cycle by themselves. See [settled owner decisions](#open-owner-decisions).

## Soul versioning during apprenticeship

Every score, disagreement, and audit is recorded against a **Soul version**. If the Soul changes (a legitimate, owner-approved lock):

1. Re-run the exam as a regression suite on the new version.
2. Reset the scores for **affected** task classes (those whose rules or routing changed). Unaffected classes may keep their record if the owner agrees in writing.
3. Do not treat a pass on version *N* as a pass on version *N+1*.

## Judge roles

Do not let the parent grade the candidate as if it were a neutral examiner.

- The **parent** produces a **reference output**, with its full context (it still has the long log). That output is the one used in shadow. It is not the verdict.
- A **fresh blind instance** compares outputs to the rubric. This is a newly booted agent or session, not the parent and not a reused long-context chat. Ideally it is a **different model** than the parent and the candidate. It sees the task, the rubric, and the outputs in **randomized order**, and is not told which output is whose, and is not shown the parent log.
- The **owner** arbitrates a sample (including agreements) and every unresolved dispute. The owner is the final arbiter.

## Standing cautions

These apply in every phase.

- **The parent is an imperfect, often degraded reference**, not a perfect teacher. The same model may share the candidate's blind spots (**same-model bias**). That is why the scorer is a fresh blind instance and, when possible, a different model, and why the owner samples agreements as well as fights.
- **Evaluation grows the parent's log.** Keep a bounded evaluation window. Sample cases rather than scoring every turn. The blind instance sees the task, the output(s), and the rubric — not the whole parent history. Sampling rates are driven by the owner's [review budget](#open-owner-decisions) (default: 10 items per week; overflow queues by priority).
- **Shadow isolates side effects.** For tool-using classes, the candidate needs **dry-run or mock tools**. If a class has no dry-run or mock, it cannot be shadowed as a tool-using class: the candidate describes the intended tool call and stops, or the class stays out of shadow until mocks exist. When a write would be needed, the candidate describes the intended write and stops; it does not perform it. Shadow **doubles cost** (two agents on each sampled task) and the parent log still grows. [Measure honestly](pacing-and-usage.md).
- **Child actions stay gated.** The candidate does not write, send, or change machines unless the current phase allows that class **and** either a [covering standing rule](#when-a-standing-rule-covers-a-class) or a fresh owner approval is in place. Shadow comes first: even then, the candidate's output is not the one used.
- **"Training" means owner-approved document edits.** Disagreement logs and audit misses may *propose* Soul or Handoff changes, through adjudication and then a flag. Nothing is auto-accepted into identity or rules from the candidate's behaviour. The one exception is Tier 1: skill notes only, updated automatically with every update logged. Souls, Corrections, and standing rules stay owner-locked (see [knowledge tiers](integration/05-knowledge-tiers.md)). Tacit knowledge that matters is promoted this way, not by copying the parent log.
- **Rare cases** come from replayed old-log tasks, not only from whatever happens to arrive during the shadow window.
- **Parity versus improvement** is a decision the owner makes up front, in the graduation criteria. If the goal is not parity, name the **improvement metric** and how it is computed before scores are seen.
- **Graduation criteria are declared up front**, including rollback and abort paths. Do not invent the bar after seeing the scores.
- **Task classes are taken from the old log.** The owner assigns risk tiers. **Irreversible work is never a low tier.**
- **Partial replacement is acceptable.** The candidate may graduate on some classes while the parent remains the producer for others.
- **Handoff sync.** On each wake, parent and candidate align on the current Handoff. During shadow, the parent is the source of the note; the candidate reads it and does not silently rewrite it. When the candidate is the producer for a class, it updates those threads and the parent reads them on wake. Conflicts go to the owner. Claims are still [verified against sources](soul-vs-handoff.md#verify-handoff-claims-on-wake).
- **A platform or model change** triggers a re-exam and a re-baseline of apprenticeship scores. Do not assume the last pass still holds.

## When a standing rule covers a class

A standing Soul rule **covers** a class only if all of the following are true:

- it is **stated in the Soul**
- it **names that class**
- it has an **expiry or review date**
- it has been **exercised in the exam**

If any of those is missing, the rule does not authorize the act. Ask for a fresh owner approval, or do not do it.

## Abort paths

Rollback is not the only exit. At any phase the owner may:

1. **Revise and restart the phase** (documents, criteria, or both).
2. **Keep the parent** as producer for the classes that failed or were never in scope (partial replacement).
3. **Stop** the apprenticeship and leave the parent in place.

These paths are written in the graduation criteria before shadow starts.

## Abort or partial end state

**The end state is decided per campaign** (settled in v0.3.5). A full cutover with the originals frozen is one option. Keeping the parent as a permanent escalation tier for some or all classes, or a partial replacement, are equally valid when the owner chooses them.

When the campaign ends without a full cutover, write the **end state** in the campaign notes before anyone treats the work as finished:

- Which task classes the parent still produces, and which (if any) the candidate produces.
- Whether the candidate instance remains, is frozen indefinitely, or (if it was only a test copy) was deleted under step 8.
- Who owns the live Handoff, and how sync will work (or that it stops).
- Whether the apprenticeship is stopped, paused, or continuing as a partial replacement.
- What evidence (exam, disagreement log, audits) is stored against which Soul version.

An unwritten "we'll just keep both" is not an end state.

<a id="open-owner-decisions"></a>

## Settled owner decisions

The owner settled these in v0.3.1. They are no longer open choices in this method. A campaign may still record local notes, but it does not relitigate the defaults below.

**When the next cycle starts.** The **owner decides**. Size readings and measured drift may be shown to the owner as **advisory flags**. They are never automatic triggers and must not start a reinstantiation on their own.

**Owner review budget.** Default: **10 items per week**. Sampling rates follow from this budget. Disagreements, sampled agreements, and incidents all count. If more items arrive than the budget can absorb that week, the overflow **queues by priority**; it is not dropped, and it is not silently pushed into the same week.

**Phase 5, the originals.** The parent agent and its log are **archived and frozen indefinitely**. They are **never deleted**. An idle frozen original costs no usage. (Throwaway **test copies** are different: the owner may delete those in [protocol step 8](steps/08-retire-test-copy.md) only.)

**Settled in v0.3.5.** Graduation criteria may be drafted in parallel with the exam but bind only once declared. First-trial task kinds come from replays of the parent's past work. In shadow the candidate gets the parent's startup notes and no chat history, and is scored against the parent's past outputs, with the parent woken only for disputes. Spot checks follow the review budget. The owner decides how long autonomy runs. The candidate inherits the parent's name, and the original is archived with "(retired)" appended. The end state is decided per campaign.

**License.** This repository's original work is licensed under the **MIT + NO CLAUDE License (MITNC-1.0)**, changed from Apache-2.0 on 2026-12-19. See [LICENSE](../LICENSE) and [NOTICE](../NOTICE).

## Related

- [Protocol index](protocol.md)
- [Exam design](exam-design.md)
- [Templates: graduation criteria](../templates/graduation-criteria-template.md) and [disagreement log](../templates/disagreement-log-template.md)
- [Adapting to your platform](adapting-to-your-platform.md)
- [Snapshot manifest](snapshot-manifest.md)
