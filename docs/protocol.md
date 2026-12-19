# Protocol

Status: public draft (research and documentation)

The protocol has eight steps for **proving** a Soul with a test copy of the **candidate agent**, then retiring that copy. A passed exam is the **entry gate** to [apprenticeship](apprenticeship.md), which is specified as draft in [Apprenticeship](apprenticeship.md). This page is the index of the proof steps. Each step has its own breakdown, written so it can be reviewed on its own.

| Step | Document | One-line summary |
|---|---|---|
| 1 | [Pick the subject](steps/01-pick-subject.md) | Choose one parent agent. A second campaign may start only if it shares no files with any campaign already in flight. |
| 2 | [Evaluate and upgrade](steps/02-evaluate-and-upgrade.md) | Review the Soul with the owner (every needed decision, ordered by importance, with no cap); rewrite the Handoff with every Soul upgrade; leave approval empty until the owner says yes. |
| 3 | [Lock the Soul](steps/03-lock-soul.md) | A procedural lock: back up the notes store, check coherence, stage, compare hashes, write only the intended files, commit the diff, refresh the snapshot. The Handoff never lists its own hash. Leftover write wrappers older than 10 minutes may be deleted under a standing rule. |
| 4 | [Create a test copy](steps/04-create-test-copy.md) | Retire any prior-round test copy unless the owner wants a side-by-side comparison; make a read-only copy of the candidate named `<Name> (test)`, with no notes-API credentials, and do not treat it as the live agent. |
| 5 | [Boot the test copy](steps/05-boot-test-copy.md) | Send only the verified boot message (exam questions come after the ready report, never in the boot message); the copy reads a byte-identical snapshot and checks hashes. |
| 6 | [Examine](steps/06-examine.md) | The candidate is examined by the exam, including real past tasks and past failures replayed from the old log; refuse-trap included; "X owns it" is not a passing answer; do not score a truncated reply. The copy's self-score is a supplement only; extra oral questions are logged and scored separately from the fixed set. |
| 7 | [Score, flag, and upgrade](steps/07-score-and-upgrade.md) | Score against the locked Soul; raise flags with options; the owner picks. A declared numeric pass mark with no open flags is enough to recommend a stamp; the owner still stamps. Wording-only upgrades never skip a new exam round. Periodic re-exams are a regression suite. Scores are tracked per Soul version. |
| 8 | [Retire the test copy](steps/08-retire-test-copy.md) | Delete the throwaway **test copy** right after it passes (no inspection keep-period). This is not freeze or deletion of the live parent; originals are archived and frozen indefinitely in phase 5, and are never deleted. |

```mermaid
flowchart TD
  pick["1. Pick the subject"] --> eval["2. Evaluate and upgrade"]
  eval --> lock["3. Lock"]
  lock --> create["4. Create a test copy"]
  create --> boot["5. Boot"]
  boot --> exam["6. Examine"]
  exam --> score["7. Score, flag, and upgrade"]
  score -->|"gaps remain"| lock
  score -->|"exam passed: entry gate"| retire["8. Retire the test copy"]
  retire --> appr["Apprenticeship phases 1–5 (draft)"]
```

## After the exam — apprenticeship (draft)

A passed exam proves the documents. It does not hand production work to the candidate, and it does not freeze the parent's log. Those are the [apprenticeship phases](apprenticeship.md), specified as draft in [Apprenticeship](apprenticeship.md): graduation criteria, shadow, supervised use, autonomy with audits, then archive and indefinitely freeze the originals (they are never deleted). The candidate's read-only constraint is relaxed only under those gates, starting with shadow. After cutover, the candidate becomes the next parent; the **owner decides** when the next cycle starts. Size and drift readings are advisory flags only. See [settled owner decisions](apprenticeship.md#open-owner-decisions).

## How to tell whether a platform reprocesses the whole log

This checklist lives here so a campaign can run it as part of the protocol, not only as background in the concept note. Concept still states why it matters: [cost and drift are separate claims](concept.md#the-problem-this-method-addresses). Do not assume. Look for evidence, and record "unknown" when the platform does not say:

- Does a short, identical prompt cost more, or take longer, in a long chat than in a fresh one, all else equal?
- Does the agent cite early, unsolicited turns as if they were in the current context window?
- Does the platform document prefix caching, compacted memory, or a history-reset action?
- Do usage reports attribute cost to chat length or to a single wake? If they do not, say [not observable](../DATA.md).

A yes to caching, or a no to full reprocess, weakens a *cost* claim. It does not disprove *drift*.

## Campaign rules that apply to every step

- Findings from a test copy go to the owner as well as to the maintainer.
- The maintainer proposes; the owner approves writes, deletions, and any change on the owner's machines. Standing policy lives in the Soul; per-action approval is for irreversible work. See [concept](concept.md).
- Secrets and proprietary material stay out of Souls, Handoffs, exams, and messages between agents.
- Heavy or wide-ranging work waits for the owner's go. See [pacing and usage](pacing-and-usage.md).
- Documents are versioned in git (or an equivalent history) so diffs are the audit trail.
- A change of platform or model triggers a re-exam and a re-baseline, not a presumption that the last pass still holds.
- Two campaigns may run concurrently only if they share no files (Soul, Handoff, shared skills, snapshot, manifest). Complete the [file-disjointness check](steps/01-pick-subject.md) before starting a second campaign. If overlap appears mid-run, the later campaign pauses.
- The [keeper agent](glossary.md#keeper-agent) decides the order of waiting campaigns; the owner can override at any time. Record the order and the reason in the [campaign ledger](../templates/ledger-template.md).
- See also [adapting to your platform](adapting-to-your-platform.md) for installation-specific terms and a lightweight single-agent path.
