# Roadmap

Status: public draft (research and documentation)

This method is meant to grow. The order below is a proposal for review, not a commitment.

## Now — research month (through about 2026-12-29)

- Review each document in this repository, one at a time, including the apprenticeship drafts, and revise from that review.
- Collect baseline usage snapshots as described in [DATA.md](DATA.md). Run the [detection checklist](docs/protocol.md#how-to-tell-whether-a-platform-reprocesses-the-whole-log). Record cost and drift as separate claims. If prefix caching is documented or observed, say so; it affects cost, not the fact of drift.
- Keep the eight-step *proof* protocol stable enough to use, while listing open questions in the step docs rather than inventing missing procedure.

## Done — shared boundary, Phases 1 to 4

- The owner's Architecture & Optimization Upgrade Plan runs in plan order; Phase 1 (shared boundary and naming, plus the escalation bridge fields) is in [contracts/](contracts/README.md), together with Phases 2 to 4 (wake budgets, the shared private-path rule, and provenance). See also [integration](docs/integration/README.md#phase-1-shared-boundary). Open choices stay flagged for the owner.

## Settled in v0.3.6

- **Usage snapshots:** about once a week during the research month (through about 2026-12-29), then monthly. After a live cutover, take one snapshot the same day, then continue on that cadence. See [DATA.md](DATA.md), [pacing and usage](docs/pacing-and-usage.md), and [measurement ledger](docs/integration/10-measurement-ledger.md).
- **Tier 1 scope confirmed:** skill notes only, updated automatically with every update logged. Souls, Corrections, and standing rules stay owner-locked. No wider loosening. See [knowledge tiers](docs/integration/05-knowledge-tiers.md).

## Settled in v0.3.5

Apprenticeship:

- Graduation criteria **may be drafted in parallel with the exam**; they bind only once the owner declares them in phase 1. See [phase 0](docs/apprenticeship/00-entry-gate.md).
- **First-trial task kinds come from replays of the parent's past work**, one or several per class, as examples. See [phase 1](docs/apprenticeship/01-graduation-criteria.md).
- **Shadow context** is the parent's startup notes, with **no chat history**. Shadow scores the candidate against **old-log replay of the parent's past outputs**; the parent is woken only for disputes. See [phase 2](docs/apprenticeship/02-shadow.md).
- **Spot checks** follow the owner review budget (10 per week). See [phase 3](docs/apprenticeship/03-supervised.md).
- The **owner decides** how long autonomy runs. See [phase 4](docs/apprenticeship/04-autonomous.md).
- The candidate **inherits the parent's name**; the original is archived and frozen with **"(retired)" appended**. The **end state is decided per campaign**. See [phase 5](docs/apprenticeship/05-archive-and-retire.md).

Interoperating with a separate local runtime (see [integration](docs/integration/README.md)):

- The two projects **stay separate**: no umbrella repository and no merge. Contract notes live in this repository for now; the runtime stays private.
- **All ten elaborations are written as stubs** first.
- **Approval:** owner cards plus the manifest hash now; a signed tag later.
- **Pilot:** one read-only network-status specialist, phases 0–2.
- **Write-back:** two tiers. Tier 1 is skill notes only, updated automatically with every update logged. Souls, Corrections, and standing rules stay owner-locked.
- **Usage snapshots:** weekly during the research month, then monthly (refined in v0.3.6).
- Deferred: where shared contracts eventually live, and any public/private split of the runtime.

## Settled in v0.3.4

- Exam questions are sent only after the copy's ready report, never in the boot message. Whether to use a priority message is a per-installation fill-in in the [boot-file template](templates/boot-file-template.md) and [adapting to your platform](docs/adapting-to-your-platform.md#priority-message). See [step 5](docs/steps/05-boot-test-copy.md).
- The copy's self-score is a supplement only and never replaces the maintainer's score. Extra oral questions mid-exam are unlimited, but are logged and scored separately from the fixed set; cross-round comparison uses only the fixed set. See [step 6](docs/steps/06-examine.md).
- The numeric pass mark declared up front in the exam file is enough to **recommend** a stamp; the owner still stamps. Any open flag blocks the recommendation. Wording-only upgrades never skip a new exam round. See [step 7](docs/steps/07-score-and-upgrade.md).
- The test copy is deleted right after it passes; there is no inspection keep-period. Step 8 is never a quiet parent cutover or a deletion of an original. See [step 8](docs/steps/08-retire-test-copy.md).

## Settled in v0.3.3

- There is **no cap** on owner decisions in a step-2 pass; bring them all, ordered by importance. The Handoff is **always rewritten** together with every Soul upgrade. See [step 2](docs/steps/02-evaluate-and-upgrade.md).
- The Handoff **never lists its own hash**; first-hour hashes live in `manifest.sha256`. Leftover write-wrapper scripts older than **10 minutes** may be deleted without a fresh owner OK (a standing rule). See [step 3](docs/steps/03-lock-soul.md).
- Retire the old test copy before creating the next round's copy, unless the owner asks for a side-by-side comparison. Inherited platform fields are a per-installation fill-in in the [boot-file template](templates/boot-file-template.md) and the campaign's test-copy notes. See [step 4](docs/steps/04-create-test-copy.md) and [adapting to your platform](docs/adapting-to-your-platform.md#test-copy-inherited-fields).

## Settled in v0.3.2

- Two reinstantiation campaigns may run concurrently only if they share no files (Soul, Handoff, shared skills, snapshot, manifest). The [file-disjointness check](docs/steps/01-pick-subject.md) is completed before a second campaign starts. If overlap appears mid-run, the later campaign pauses.
- The **keeper agent** decides the campaign order; the **owner can override at any time**. The order and the reason are recorded in the [campaign ledger](templates/ledger-template.md).

## Settled in v0.3.1

The owner settled the v0.3 decisions. See [settled owner decisions](docs/apprenticeship.md#open-owner-decisions).

- The **owner decides** when the next cycle starts. Size and drift readings are advisory flags only, never automatic triggers.
- The owner review budget is **10 items per week** by default; overflow queues by priority.
- In phase 5, the originals are **archived and frozen indefinitely** and **never deleted**. An idle frozen original costs no usage. Throwaway test copies may still be deleted in protocol step 8 only.
- The repository's original work is licensed under the **MIT + NO CLAUDE License (MITNC-1.0)**, changed from Apache-2.0 on 2026-12-19. See [LICENSE](LICENSE) and [NOTICE](NOTICE).

## Next — trial the apprenticeship draft

- After the owner has reviewed [apprenticeship](docs/apprenticeship.md), trial it on one subject: declare graduation criteria first (using the settled review budget and the indefinite archive-and-freeze rule), keep the candidate gated in shadow with side-effect isolation, and do not skip to freezing the originals early.
- Confirm evaluation uses a parent reference, a fresh blind instance, and owner arbitration, and that "training" means owner-approved edits for identity and rules, with Tier 1 limited to skill notes only, updated automatically with every update logged.
- Decide, per subject, whether the goal is parity with the parent or improvement on a named metric.
- Measure shadow's doubled cost honestly. Partial replacement is an acceptable trial outcome.

## Then — measurement and feedback

- Compare baseline shares to post-handover shares, if phase 5 was approved and the originals were archived and frozen (not used as the candidate's hidden context, and not deleted).
- Record log size and per-wake cost as "not observable" until the platform exposes them. Caching may reduce a cost gain; do not treat that as a disproof of drift.
- Any note to a product team waits until the research month ends and the data exists. This repository does not contain such a note.

## Later — tooling

- Extend the generic checker with optional, local rule packs (team-specific contradictions stay out of the shared script).
- Boot-file header verification as a small standalone helper, if the checker is not enough.
- Helpers for disagreement logs, blind-instance packets (randomized order, names stripped), and selecting replay prompts from an old log, still without putting private names, paths, or hashes in this repository.
