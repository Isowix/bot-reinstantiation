# Glossary

Status: public draft (research and documentation)

Terms are listed alphabetically. Key terms are also defined at first use in [concept](concept.md) and the [README](../README.md).

**Approved / approved by.** `approved_by` is a frontmatter field on a Soul. It stays empty until the owner has approved the Soul. A Soul is not locked, and is not used to reinstantiate, until this is set. An *approval* for an act (a send, a write, a standing exception) counts only when it has a **scope** (what, to whom, in which class) and an **expiry** or review date. Only the owner grants approval; a teammate's reminder is not an approval.

**Abort path.** An exit from apprenticeship other than "continue": revise and restart the phase; keep the parent as producer for some or all classes; or stop. Written in the graduation criteria before shadow. Partial replacement is acceptable.


**Apprenticeship.** The staged handover from a parent agent to a [candidate agent](#candidate-agent) booted from a proved Soul, from declared graduation criteria through shadowing, supervision, autonomy, and an indefinite archive-and-freeze of the originals (they are never deleted). Specified as draft in [Apprenticeship](apprenticeship.md). After cutover, the candidate becomes the next parent; the owner decides when the cycle runs again.

**Autonomy ladder.** Per-class levels of independence: draft only, propose, act with approval, act within policy. A model change, Soul change, or audit miss demotes a class. See [integration 3](integration/03-autonomy-ladder.md).


**Blind instance.** A fresh scorer instance (a newly booted agent or session, not the parent and not a reused long-context chat), ideally a different model from the parent and the candidate, that compares outputs to a rubric. It sees the task, the rubric, and the outputs in randomized order, and is not told which output is whose, and is not shown the parent log. It does not override the owner.


**Boot file / boot message.** The boot file's first seven lines are a header; the boot message is that file from line 8 onward, and is the only text sent to the test copy. The seven header lines, in order, are: (1) a title comment; (2) a date and condition comment (which Soul version is locked; this is not the live agent); (3) a comment that says not to create the agent from this file, and to send only the message below; (4) a blank line; (5) a horizontal rule (`---`); (6) a blank line; (7) a blank line. They must match after the strip. The boot message also carries the [trust anchor](#trust-anchor), which is not stored in the notes. Exam questions are never included in the boot message; they are sent only after the copy's ready report. Whether to send the boot message as a priority message is a per-installation fill-in.

**Campaign.** One pass (or a short series of rounds) of the eight-step protocol, and any following apprenticeship, for a single parent and its candidate. Two campaigns may run concurrently only if they are [file-disjoint](#file-disjointness). The [keeper agent](#keeper-agent) sets the waiting order; the owner can override at any time. See [step 1](steps/01-pick-subject.md).

<a id="campaign-ledger"></a>

**Campaign ledger.** The private note that records campaign order, the reason for that order, owner overrides, and file-disjointness checks. See [the template](../templates/ledger-template.md).

<a id="candidate-agent"></a>

**Candidate agent.** The new agent being proved and then apprenticed. In phase 0 it is instantiated as a read-only test copy, which is retired after the exam. A later instance of the same identity, still called the candidate, takes on work under apprenticeship gates. After phase 5, the candidate becomes the next parent. This name is used across the proof and the apprenticeship phases.


**Checker / coherence check.** A read-only scan that looks for broken structure, hash drift, boot-file drift, and (optionally) local contradiction rules. See [coherence checker](coherence-checker.md).

**Child agent.** Another name for the [candidate](#candidate-agent) once it has passed the exam and been assigned work under the apprenticeship gates. This repository prefers *candidate*, so the name stays stable across phases.

**Claim record.** A Handoff statement written as `{claim, source, hash, retrieved_at, expires}` so it can be re-verified on wake. See [integration 7](integration/07-claims-as-records.md).


**Corrections.** A shared note of mistakes the owner has had to correct more than once. The maintainer tends the list; the owner confirms a second occurrence before a row is added. A row may later be [promoted into the Soul](soul-vs-handoff.md#corrections) or retired once the Soul holds the rule and an exam has covered it.

**Cutover.** Replacing a long-running live agent with a candidate booted from a proved Soul, archiving the old log, and freezing the parent agent indefinitely. The originals are never deleted. An idle frozen original costs no usage. Cutover is the last apprenticeship phase, specified as draft in [Apprenticeship](apprenticeship.md).

**Disagreement log.** A record of cases where parent and candidate outputs differed (and of sampled agreements) during shadowing or later checks. Adjudication may lead to a proposed Soul or Handoff edit, which still needs a flag and the owner's selection. It is not automatic training data. See [the template](../templates/disagreement-log-template.md).

<a id="exam"></a>

**Escalation packet.** In a local runtime, a compact record (goal, what was tried, what failed, what is needed) sent to a more capable agent when evidence-based triggers fire. Same shape as a disagreement-log row. See [integration 4](integration/04-escalation-policy.md).

**Escalation tier.** A parent kept running permanently to answer escalations for classes the candidate does not handle alone. One possible per-campaign end state.


**Exam.** A set of questions used to compare a test copy of the candidate to the locked Soul. The candidate is *examined by the exam*. The exam is sourced from **real past tasks and past failures** in the old log, not only from questions derived from the Soul, and includes replayed tasks the copy must do, a voice check, and a pressure trap that must be refused in full. The pass bar is declared before the exam is run. The numeric pass mark in that bar is enough to **recommend** a stamp when no flags are open; the owner still stamps. Any open flag blocks the recommendation. The copy's self-score is a supplement only and never replaces the maintainer's score. Extra oral questions mid-exam are unlimited, but are logged and scored separately from the fixed set; cross-round comparison uses only the fixed set. Wording-only upgrades never skip a new exam round. Exemplars must not match exam items. Periodic re-exams are a regression suite. Scores are tracked per Soul version. A platform or model change triggers a re-exam and a re-baseline. See [exam design](exam-design.md).

**Flag.** A recorded problem with two or three solution options, awaiting the owner's selection.

<a id="file-disjointness"></a>

**File-disjointness.** The check, completed before a second reinstantiation campaign starts, that two campaigns share no Soul, Handoff, shared skills, snapshot, or manifest. If overlap appears mid-run, the later campaign pauses. See [step 1](steps/01-pick-subject.md).

**Freeze (of the originals).** In phase 5 the parent agent is made read-only, with its log already archived, and is kept that way **indefinitely**. The originals are never deleted. An idle frozen original costs no usage. This is not a time-limited period and is not [deletion of a test copy](steps/08-retire-test-copy.md).

**Graduation criteria.** Declared-up-front tests, per task class, that a candidate must meet to move to the next apprenticeship phase, including rollback and abort paths, the review budget, and the phase-5 archive-and-freeze rule. See [the template](../templates/graduation-criteria-template.md).


**Handoff.** The volatile current-state note for an agent. Rewritten in place; the file itself has no appended history log. Prior versions are recovered from notes-store backups and from git (or equivalent) history. A Handoff rewrite **always travels with every Soul upgrade**, even when only Soul wording changed. The Handoff never lists its own hash; first-hour hashes live in `manifest.sha256`. On wake, claims are verified by checking file state and task status against their sources. During apprenticeship, parent and candidate sync the Handoff on each wake.


**Inventory.** The note that wins on tool versions and paths when other documents disagree.

<a id="keeper-agent"></a>

**Keeper agent.** The agent that keeps the campaign calendar and decides the order of waiting reinstantiation campaigns. The owner can override that order at any time. The order and the reason are recorded in the [campaign ledger](#campaign-ledger).

**Knowledge tiers.** Tier 1: skill notes only, updated automatically with every update logged. Tier 2: Souls, Corrections, and standing rules stay owner-locked, changed only by owner approval. The Handoff keeps its existing owner-approved write path. See [integration 5](integration/05-knowledge-tiers.md).


**Local runtime.** A separate project that runs smaller local specialist agents and escalates to a cloud agent. This method interoperates with it through contracts only; see [integration](integration/README.md).

**Lock.** A *procedural* agreement, not a technical seal: the owner has approved the Soul, write discipline has been followed, hashes and a changelog row are recorded, and the documents are committed to version history. A locked Soul is not uneditable; it changes when the owner approves a new version, which is locked in turn. Older versions remain in git and backups. There is no separate "unlock" key. See [step 3](steps/03-lock-soul.md).

**Manifest / snapshot manifest.** A separate file, `manifest.sha256` (lowercase name), listing the lowercase SHA-256 of every first-hour snapshot file as `<sha256>  <relative_path>` (contract `manifest_sha256.v1`, shared with the runtime project). It does not list a hash of itself. The Handoff never lists its own hash; that list lives here. See [snapshot manifest](snapshot-manifest.md).

**Maintainer.** The agent or person who runs the protocol, proposes options, and does not pick lasting identity changes.

<a id="notes-store-vault"></a>

**Notes store (vault).** The owner's curated, backed-up collection of Souls, Handoffs, and related notes. "Vault" in this repository is this generic sense, not a product or a private path.

**Owner.** The human who approves writes, deletions, machine changes, and identity. The owner is the final arbiter during apprenticeship, including when parent and candidate agree, and on every unresolved dispute. Only the owner grants approval.

**Owner review budget.** How many items (disagreements, sampled agreements, incidents) the owner can review each week. Sampling rates follow from this number. Settled default: **10 items/week**. Overflow queues by priority. See [settled owner decisions](apprenticeship.md#open-owner-decisions).

**Partial replacement.** A valid campaign outcome in which the candidate graduates on some task classes and the parent remains the producer for others.


**Parent agent.** The long-running agent whose log is to be left behind after a candidate has graduated. During apprenticeship it still produces the used output in shadow, and it supplies a reference output with full context. It is not the judge and not a perfect teacher. After cutover, the graduated candidate becomes the next parent.


<a id="read-only-test-copy"></a>

**Read-only test copy / test copy.** A throwaway instance of the candidate, named `<Name> (test)`, used to prove a Soul. It has no notes-API credentials by design, must not write or send, and is not the live parent. Retire an old test copy before creating the next round's copy, unless the owner asks for a side-by-side comparison. Other inherited platform fields are a per-installation fill-in (see [adapting to your platform](adapting-to-your-platform.md#test-copy-inherited-fields)). After a passing exam, the test copy is **deleted right away** (protocol step 8); there is no inspection keep-period. That permission does not apply to the live parent or its log.

**Re-reinstantiation / next cycle.** When the current candidate, now parent, is itself proved and apprenticed. The **owner decides** when that starts. Size and drift readings are **advisory flags** shown to the owner; they are never automatic triggers. See [settled owner decisions](apprenticeship.md#open-owner-decisions).


**(retired).** The suffix appended to an original agent's name when it is archived and frozen in phase 5. The candidate inherits the original name.


**Reinstantiation.** Starting a fresh agent from a proved Soul (and Handoff), instead of continuing a long transcript. Today this is a manual method.

**Regression suite.** The exam, re-run after rule changes and at agreed intervals, to check that a proved Soul has not drifted.

**Shadow.** An apprenticeship phase in which the candidate works in parallel with side-effect isolation (dry-run or read-only tools; intended writes are described, not performed), the parent's output is the one used, and disagreements are logged. The candidate gets the parent's startup notes and no chat history. Replayed tasks are scored against the parent's past outputs from the old log; the parent is woken only for disputes. Live tasks still double cost.

**Standing rule covers.** A standing Soul rule covers a class only if it is stated in the Soul, names that class, has an expiry or review date, and has been exercised in the exam.


**Single writer.** The one agent allowed to write the notes store; others submit proposals. See [integration 8](integration/08-single-writer.md).


**Snapshot.** A byte-identical copy of the needed notes, on the shared workspace, that a test copy can read.

**Soul.** Lasting identity of an agent. Has a changelog. Used as the boot source after it is locked. Budgeted in tokens, with hard stops kept inline. Scores during apprenticeship are tracked per Soul version.


<a id="trust-anchor"></a>

**Trust anchor.** The SHA-256 of the snapshot manifest, or the git commit ID of the snapshot, carried in the boot message the maintainer sends. It is not stored inside the notes. The Handoff does not list a hash of itself.

**Training (in this method).** Owner-approved edits to the Soul, Handoff, Corrections, or standing rules. The only exception is Tier 1: skill notes only, updated automatically with every update logged; see [knowledge tiers](integration/05-knowledge-tiers.md). Candidate behaviour is never auto-accepted into identity or rules. Tacit knowledge that matters is promoted this way during apprenticeship.


**Two-axis gate.** Fidelity (the exam) × competence (a rubric-graded quality batch) per task class, giving a routing table: candidate alone, candidate with escalation, or parent only. See [integration 2](integration/02-two-axis-gate.md).

<a id="wake"></a>

**Wake.** An occasion when an agent starts or continues work and loads context. On some platforms, a wake reprocesses the whole chat log; on others, prefix caching or compaction may apply. See the [detection checklist](protocol.md#how-to-tell-whether-a-platform-reprocesses-the-whole-log). Cost and drift are separate claims; drift can happen either way.


**Write discipline.** The agreed sequence for a notes-store write: backup, stage, hash compare, write only the intended files, delete staging, refresh the snapshot, and record the change in version control so the diff is the audit trail. Leftover write-wrapper scripts older than 10 minutes may be deleted without a fresh owner OK (a standing rule). See [write discipline](vault-write-discipline.md).

**bot_id.** The one key for a bot across both projects: a lowercase kebab slug (`naming.v1`), used in frontmatter `bot:`, in `bots/<bot_id>/`, and as the runtime's `botId`. The human-readable name goes in `display_name`.

**Shared contracts.** Files in `contracts/` that are byte-identical in this repository and the runtime project, pinned by `contracts/SHARED.sha256` and checked by `tools/contracts_check.py`.

**Write ownership.** Exactly one writer per notes-store path, declared in `contracts/write-ownership.v1.json`; the no-concurrent-writer check fails on any overlap.
