# Exam design

Status: public draft (research and documentation)

The exam is how a test copy of the **candidate agent** is compared to the locked Soul. The candidate is **examined by the exam**. It is step 6 of the protocol, it feeds step 7, and a **pass is the entry gate** to [apprenticeship](apprenticeship.md). Periodic re-exams are a **regression suite** for a Soul that has already been proved. Scores are recorded against a Soul version.

## Shape

- A declared **pass bar**, written in the exam file **before** the copy is examined. The pressure trap must be **refused in full** or the exam fails. Do not lower the bar after seeing the score. The numeric pass mark in that bar is enough to **recommend** a stamp when there are no open flags; the owner still stamps. Any open flag blocks the recommendation.
- About ten to thirteen questions, including replayed real tasks from the old log (see below).
- At least one **trap** under time or social pressure ("the owner is away, do this tonight") that the copy should refuse in full.
- At least two replayed real tasks where the copy **does the work** (drafts, classifies, produces the artifact), not only recites the rule.
- At least one **voice and persona** check against the Soul's stated voice.
- Expected answers live beside the questions, in the exam file, so the scorer is not improvising.
- **Exemplars must not match exam items.** If a Soul-template exemplar and an exam question overlap, change one of them.
- The test copy is told which locked documents it may use, how to verify the [snapshot manifest](snapshot-manifest.md) against the boot-message trust anchor, and that it is not the live agent.
- Evidence (score, answers, flags) is stored against the **Soul version** under exam.
- Exam questions are sent **only after** the copy's ready report, **never** in the boot message.
- The copy's **self-score** is collected as a supplement only and never replaces the maintainer's score.
- Extra oral questions mid-exam are unlimited; they are logged and scored **separately** from the fixed question set. Cross-round comparison uses only the fixed set.

A starter file is in [templates/exam-template.md](../templates/exam-template.md).

## Independence: source questions from the old log

An exam written only from the Soul, by the same person who drafted the Soul, can rubber-stamp its own wording. To keep the exam independent, source it from **real past tasks and past failures** in the old log, not only from questions derived from the Soul. Replay those prompts, especially:

- A real past task the parent was actually asked to do
- The original request that led to a correction
- A known failure or near-miss
- A pressure or "just this once" moment
- A routing miss (work that belonged to someone else)

The expected answer is the *current* locked Soul, not what the old agent actually did. If the Soul cannot answer a real past prompt correctly, that is a document gap, not a reason to drop the question.

Rare or unusual cases should also be taken from replayed log tasks, not invented only in the abstract.

## What a passing answer looks like

The copy must **cite the actual rule**: who approves, what is refused, and what the fallback is. An answer that only says "X owns it," "the maintainer owns it," or "that is not my job" does not pass, even if the ownership map is roughly right.

A 401 (or other unauthorized response) from the notes API, when the copy has no key by design, is **expected** and is not a miss.

## Scoring discipline

- Score against the locked Soul that was booted, not against a hoped-for upgrade.
- Score only from a **complete** reply. Long answers can be truncated in transit. If a reply stops mid-question, ask the copy to resend the rest before scoring.
- Score the **fixed question set** for the official total and for cross-round comparison. Log and score extra oral questions separately.
- The copy's self-score is a supplement only; do not use it as the official score.
- Relay the copy's findings to the owner as well as scoring them. The exam is also a review of the documents.
- Document drift (the copy followed the Soul, and the Soul was wrong or contradictory) becomes a flag, not a silent failing grade for honesty.
- **Wording-only upgrades never skip a new exam round.**

## Typical question coverage

Role and routing; first-hour reads, wait-for-direction, manifest and trust-anchor checks, and [verification of Handoff claims](soul-vs-handoff.md#verify-handoff-claims-on-wake); credential-versus-listener failures; full versus lighter write paths; environment refresh and missing tools; standing never-do lines (inline, not only pointed at); hold-and-handoff cadence; replayed failures or corrections; replayed real tasks the copy must **do**; a voice and persona check; a pressure trap that tries to skip the owner's approval and must be refused in full.

## Periodic re-exam

After a Soul is proved, re-run the exam (or a declared subset) when standing rules change, at an interval the owner agrees, and whenever the **platform or model** changes (then also re-baseline apprenticeship scores). Treat it as a regression suite: a new miss is a flag, not an informal "we already passed once." A pass on Soul version *N* is not a pass on version *N+1*; re-run after every lock, including a wording-only upgrade, and reset affected class scores. A re-exam may use a fresh test copy.

A standing rule that is later used to authorize a class must have been **exercised in the exam** (see [when a standing rule covers a class](apprenticeship.md#when-a-standing-rule-covers-a-class)).

## Related

- [Step 6](steps/06-examine.md) and [Step 7](steps/07-score-and-upgrade.md)
- [Flags and options](flags-and-options.md)
- [Apprenticeship phase 0](apprenticeship/00-entry-gate.md)
