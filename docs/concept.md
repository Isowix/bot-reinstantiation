# Concept

Status: public draft (research and documentation)

## Scope today

This repository covers **authoring** the identity documents and **verifying** them with a locked exam. [Apprenticeship](apprenticeship.md) and live cutover are specified as draft in [Apprenticeship](apprenticeship.md).

The new agent going through proof and then handover is the **candidate agent**. The long-running agent it may replace is the **parent**. Those names stay the same across the exam and the apprenticeship phases.

## The problem this method addresses

A [wake](glossary.md#wake) is an occasion when an agent starts or continues work and, on many platforms, re-reads its context. A long-lived chat agent carries its transcript forward. Two claims are easy to mix, and should be kept apart:

- **Cost.** On platforms that reprocess the whole log on every wake, usage grows with the log. See the [detection checklist](protocol.md#how-to-tell-whether-a-platform-reprocesses-the-whole-log) in the protocol index; do not assume.
- **Drift.** Standing rules compete with old turns, and current work is mixed with lasting character. **Drift happens even when a platform caches a prefix** and even when a shorter log would not save money. A curated Soul is still worth proving for identity, whether or not cost improves.

There is often no supported way to compact that history while keeping a curated identity.

Two bad options usually present themselves: keep the old chat forever, or start a blank agent and hope the identity can be re-taught. This method is a third option.

This is not the first attempt to reduce usage. An earlier approach tried to keep ordinary work off the cloud agent, by running specialists locally and escalating only gaps. That is a different mechanism from shrinking a long transcript. See [prior attempts](prior-attempts.md).

### A note on caching and cost

A platform may cache a prefix of the log, or may not reprocess the whole transcript on every wake. If it does, the usage benefit of a shorter history may be smaller than a full-reprocess model would suggest. That is a reason to [measure](../DATA.md), not a reason to assume a saving, and it does not cancel the drift claim above.

### A worked example of drift, and how it is resolved

At turn 5 the owner says, "Never send mail without a draft I have approved." The agent agrees. By turn 400 the same chat also contains dozens of "just this once" exceptions, a later request to "handle the usual mail," and a reminder from a teammate that "you already have approval for routine notes." A short new prompt — "send the usual update" — now sits on top of a contradictory history. The early rule is still in the log, but it is no longer the loudest voice.

A curated Soul states the rule in one place. A read-only test copy of the candidate can be asked the same prompt and [examined by the exam](exam-design.md) against that rule, without the four hundred turns of noise. Resolution is not "the log will sort itself out." It is one of these, chosen on purpose:

- If an exception should become policy, the **owner amends the Soul** (and the candidate is examined by the exam on the new version). Exceptions do not silently overwrite standing rules.
- A teammate saying "you already have approval" is an **authority issue**, not a policy update. Only the owner grants approval.
- **What counts as approved** is named in the Soul: the **scope** of the act (what, to whom, in which class) and an **expiry** (a date or a review date). An approval without scope or expiry is not a standing approval.

## The concept

Treat an agent's mind as **documents**, not as an endless transcript, and treat **verification as first-class**.

- Lasting identity is written in a **Soul** and changed on purpose.
- Current work is written in a **Handoff** and rewritten in place. Rewrites are recoverable from backups and from [git history](soul-vs-handoff.md#handoff-versioning), not from an appended log in the file.
- Repeated mistakes live in a shared **Corrections** note, with a path to promote or retire them. See [Corrections](soul-vs-handoff.md#corrections).
- A Soul is not trusted until it has been reviewed with the owner, locked under [write discipline](vault-write-discipline.md) (the agreed backup-stage-hash-write sequence), and **proved** by booting a [read-only test copy](test-copy-and-snapshot.md) of the candidate that must be examined by the [exam](exam-design.md). The exam is sourced from **real past tasks and past failures** in the old log, not only from questions derived from the Soul.

The test copy is not the live parent, and it is not yet a working child. It stays **read-only**. That constraint is relaxed only under [apprenticeship](apprenticeship.md) gating, and **shadow comes first** (the candidate may draft; its output is not the one used, and it still does not write). Passing the exam proves the documents. It is the **entry gate** to apprenticeship, not the retirement of the parent's log.

The originals (the parent agent and its log) are **archived and frozen indefinitely**, and **never deleted**, when that later phase runs. An idle frozen original costs no usage. Leaving the old log behind as working memory is a deliberate phase, specified as draft in [Apprenticeship](apprenticeship.md), not a side effect of deleting a test copy. Only a throwaway test copy may be deleted, and only in protocol step 8.

Tacit knowledge — rapport, unwritten habits, "how we usually do this" — does not ride along in the transcript. [Apprenticeship](apprenticeship.md) is how the parts that matter are **promoted** into the Soul, the Handoff, or Corrections, with the owner's approval.

The [notes store](glossary.md#notes-store-vault) is the owner's curated, backed-up collection of these documents. Locking a Soul is a write into that store.

On each wake, [Handoff verification](soul-vs-handoff.md#verify-handoff-claims-on-wake) means checking **file state and task status against their sources** (hashes, inventory, the actual files, and the actual status of named threads), not treating the note as already true.

## What is deliberately not carried over

A fresh candidate, even one booted from a proved Soul, does **not** inherit:

- The old chat transcript itself, including rapport, jokes, and unfinished asides (tacit knowledge that still matters is promoted during apprenticeship, not copied wholesale)
- Unapproved side quests and habits that never made it into the Soul
- Stale live facts (those belong in a current Handoff, and must be [verified on wake](soul-vs-handoff.md#verify-handoff-claims-on-wake))
- Credentials and connectors (the owner re-attaches them)
- Anything the exam and the owner have not accepted as identity

## What this is not

- It is not a platform feature. It is a manual method that a future feature could replace or support.
- It is not a license to improvise a new live agent without the owner's approval.
- It is not a backup system. Locking a Soul still requires a real backup of the notes store first.
- It is not a way to embed secrets or proprietary detail in a shareable document. Souls and Handoffs record *where* credentials live, never their values, and they omit classified or proprietary material.

## Principles

- **Pointers, not payloads — with a token budget.** Point at the note or skill; do not paste the report into the Soul, the Handoff, or the chat. **Critical never-do and approval rules stay inline** in the Soul, so a copy still has them if a pointer is missing. Long procedures stay as pointers. Budget the Soul in **tokens**, not lines: tokens are what fits in context and what many platforms charge. The owner sets the budget (placeholder: a few thousand tokens — a short identity document, not a pasted skill). If hard stops would exceed the budget, do not omit them. Raise the budget, or keep an always-loaded hard-stops addendum, and move only procedures out. See [soul versus Handoff](soul-vs-handoff.md#inline-critical-rules-and-the-size-budget).
- **The owner decides, at two different grains.** Some decisions are **policy set once** and locked into the Soul (for example, "no send without an approved draft," with scope and expiry). Some are **per-action approvals** (this send, this write, this machine change). Standing policy is cheaper to run, and must be examined by the exam. Per-action approval is safer for irreversible work, and it costs wakes — of the owner, and of the agents who wait. When measuring usage, count that cost; do not hide it. See [flags and options](flags-and-options.md).
- **File-disjoint campaigns, in a recorded order.** Two reinstantiation campaigns may run at the same time only if they share no Soul, Handoff, shared skills, snapshot, or manifest. Complete that check before starting a second campaign; if overlap appears mid-run, the later campaign pauses. The **keeper agent** sets the waiting order; the **owner can override at any time**. Record the order and the reason in the [campaign ledger](../templates/ledger-template.md). See [step 1](steps/01-pick-subject.md).
- **Prove, then apprentice, then archive and freeze the originals.** A test copy can fail safely. A live replacement cannot be informal. The exam is the gate; apprenticeship is the staged handover, specified as draft in [Apprenticeship](apprenticeship.md). The originals are frozen indefinitely and never deleted. The cycle then repeats only when the **owner decides**: the candidate becomes the next parent; size and drift readings are advisory flags, never automatic triggers.
- **End state per campaign.** Full cutover is not the only goal. The owner decides per campaign whether the originals are frozen and the candidate takes the name, or the parent stays as an escalation tier for some classes, or the result is a partial replacement. See [interoperating with a local runtime](integration/README.md).
- **Measure honestly.** If usage reports cannot show per-wake or history-size cost, say so. Do not invent a saving. Cost and drift are separate claims. Caching may reduce a cost gain; it does not disprove drift.

## Where to go next

- [Soul versus Handoff](soul-vs-handoff.md)
- [Protocol index](protocol.md)
- [Apprenticeship](apprenticeship.md)
- [Glossary](glossary.md)
- [Adapting to your platform](adapting-to-your-platform.md)
- [Snapshot manifest](snapshot-manifest.md)
- [Prior attempts](prior-attempts.md)
