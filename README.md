# Agent Reinstantiation

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE)

Status: public draft (research and documentation)

The novel part of this method is not only splitting lasting identity from current state. It is treating **verification as first-class work**. A Soul is not trusted because it was carefully written. It is trusted after a [read-only test copy](docs/glossary.md#read-only-test-copy) of the **candidate agent** has been booted from the locked documents and has been [examined by the exam](docs/glossary.md#exam). Authoring is necessary. Proving the documents is what makes a later handover safe.

![Agent Reinstantiation banner](docs/assets/banner.jpg)

A [vector version](docs/assets/banner.svg) of the banner is also in the repository.

## Scope today

This repository covers **authoring** the identity documents and **verifying** them with a locked exam. [Apprenticeship](docs/apprenticeship.md) (the candidate taking on the parent's work, through shadowing to archival of the old log) and live cutover are specified as draft in [Apprenticeship](docs/apprenticeship.md).

## The problem

A [wake](docs/glossary.md#wake) is an occasion when an agent starts or continues work and, on many platforms, re-reads its context. Long-lived agents accumulate chat history. Keep two claims apart:

- **Cost.** On platforms that reprocess the whole log on every wake, usage grows with the log. See the [detection checklist](docs/protocol.md#how-to-tell-whether-a-platform-reprocesses-the-whole-log).
- **Drift.** Standing rules are buried in old turns, and volatile state is mixed with lasting identity. Drift happens even when a platform caches a prefix.

There is often no built-in way to shrink the history while keeping the identity, standing rules, and current-state notes already curated for that agent. Starting a new blank agent throws the identity away. Leaving the old chat running never reduces the cost.

### A note on caching and cost

A platform may already cache a prefix of the log, or may not reprocess the whole transcript on every wake. If it does, the usage benefit of a shorter history may be smaller than expected. That is a reason to [measure](DATA.md), not a reason to assume a saving, and it does not cancel the drift claim. See [concept](docs/concept.md) for a worked drift example and how a resolution is chosen on purpose.

## The idea

Split an agent's memory into documents, then **prove** the lasting one before any handover:

- A **Soul** is lasting identity: purpose, voice, values, standing rules, and a short boot script. It changes on purpose and keeps a changelog. Budget it in tokens; keep hard stops inline.
- A **Handoff** is volatile current state: open threads, first-hour checks, and the hashes a fresh copy uses to verify it has the right notes. On wake, check file state and task status against their sources.

A reviewed Soul is locked into the owner's [notes store](docs/glossary.md#notes-store-vault) under [write discipline](docs/vault-write-discipline.md). A read-only test copy of the candidate is then booted from it and examined by the exam, which is sourced from **real past tasks and past failures**, not only from Soul-derived questions. Problems become flags with options; the owner picks the fix. A passed exam is the **entry gate** to [apprenticeship](docs/apprenticeship.md). The candidate's read-only constraint is relaxed only under those gates, shadow first. The originals (the parent agent and its log) are **archived and frozen indefinitely**, and **never deleted**. The candidate then becomes the next parent; the **owner decides** when the next cycle starts.

Tacit knowledge that still matters is promoted during apprenticeship, with the owner's approval; it does not ride along in the transcript.

```mermaid
flowchart TD
  pick["1. Pick the subject"] --> eval["2. Evaluate and upgrade the Soul"]
  eval --> lock["3. Lock the Soul in the notes store"]
  lock --> create["4. Create a test copy"]
  create --> boot["5. Boot from the locked script"]
  boot --> exam["6–7. Examine, score, and flag"]
  exam -->|"gaps remain"| lock
  exam -->|"exam passed: entry gate"| p1["Apprenticeship 1: graduation criteria"]
  p1 --> p2["2. Shadow"]
  p2 --> p3["3. Supervised"]
  p3 --> p4["4. Autonomous with audits"]
  p4 --> p5["5. Archive and freeze the originals"]
  p5 -->|"owner starts the next cycle"| pick
```

A static version of the same picture, including the eight proof steps and the repeating cycle, is in [docs/assets/lifecycle.svg](docs/assets/lifecycle.svg).

## Quick overview

**Proof (phase 0 — entry gate)**

1. Pick one subject (the parent).
2. Evaluate and upgrade its Soul with the owner.
3. Lock it under write discipline: back up the notes store, stage, compare hashes, write only the intended files.
4. Create a copy of the candidate named `<Name> (test)`. It has no notes-API credentials, by design, and is strictly read-only.
5. Boot it with the locked script (the boot *message* only, after a seven-line header is stripped and checked). The seven header lines, in order, are: (1) a title comment; (2) a date and condition comment (which Soul version is locked; this is not the live agent); (3) a comment that says not to create the agent from this file, and to send only the message below; (4) a blank line; (5) a horizontal rule (`---`); (6) a blank line; (7) a blank line. The message is line 8 onward and must match the message file exactly. It carries the trust anchor (manifest SHA-256 or git commit ID), not stored in the notes.
6. The candidate is examined by the exam, including real past tasks and past failures replayed from the old log. An answer that only says "X owns it" does not pass.
7. Score the exam against that Soul version. Real problems become flags with two or three options. The owner selects. Upgrade and lock again if needed.
8. The owner may delete the **test copy** only. The exam, not this deletion, is the gate to apprenticeship. The live parent and its log are not test copies; they are never deleted in this step, and in phase 5 they are archived and frozen indefinitely.

**Apprenticeship (specified as draft in [Apprenticeship](docs/apprenticeship.md))** — after the exam: declare graduation criteria (including the [settled owner decisions](docs/apprenticeship.md#open-owner-decisions)), then shadow with side-effect isolation, supervised use, autonomy with audits, and only then archive the parent log and freeze the parent **indefinitely**. The originals are never deleted. The candidate becomes the next parent; the owner decides when the next cycle starts. See [docs/apprenticeship.md](docs/apprenticeship.md).

The method is documented so it can grow; it is not a finished product.

## Status

Research and documentation month through about **2026-12-29**. Version **0.3.6** sets usage snapshots to weekly during the research month, then monthly, and limits Tier 1 automatic updates to skill notes only (Souls, Corrections, and standing rules stay owner-locked). Version **0.3.5** recorded the remaining apprenticeship decisions (criteria drafted in parallel with the exam; first trials from replays of the parent's past work; shadow uses startup notes only and scores against the parent's past outputs, waking the parent only for disputes; the candidate inherits the name and the original gets "(retired)"; end state decided per campaign) and adds stub contracts for interoperating with a separate local runtime. Version **0.3.4** recorded settled step-5 through step-8 rules (exam questions only after the ready report; self-score is a supplement; extra oral questions are logged separately; a declared pass mark with no open flags recommends a stamp, and the owner still stamps; wording-only upgrades never skip a re-exam; the test copy is deleted right after it passes). Version **0.3.3** recorded settled step-2 through step-4 rules (no cap on owner decisions per pass; the Handoff is rewritten with every Soul upgrade; the Handoff never lists its own hash; leftover write wrappers older than 10 minutes may be cleared under a standing rule; retire a prior test copy unless the owner wants a side-by-side comparison; inherited test-copy fields are a per-installation fill-in). Version **0.3.2** recorded settled campaign-concurrency and campaign-order rules: campaigns may run at the same time only when their files are disjoint, and the keeper agent sets campaign order (the owner may override). Version **0.3.1** recorded earlier decisions: the owner starts the next cycle (size and drift are advisory flags only); the review budget is 10 items per week with overflow queued by priority; originals are archived and frozen indefinitely and never deleted; the repository's original work is licensed under MITNC-1.0 (changed from Apache-2.0 on 2026-12-19). Baseline usage measurement is still in progress, and the snapshots are kept outside this repository; no savings claim should be made until measurement exists.

## Repository layout

| Path | What it is |
|---|---|
| [docs/concept.md](docs/concept.md) | Why the method exists, drift and its resolution, and what it is not |
| [docs/adapting-to-your-platform.md](docs/adapting-to-your-platform.md) | Platform terms, how to adapt them, and a lightweight single-agent path |
| [docs/snapshot-manifest.md](docs/snapshot-manifest.md) | Snapshot manifest, trust anchor, and the lighter Handoff write path |
| [docs/soul-vs-handoff.md](docs/soul-vs-handoff.md) | Stable identity versus volatile state |
| [docs/protocol.md](docs/protocol.md) | Index of the eight proof steps, plus the platform-detection checklist |
| [docs/steps/](docs/protocol.md) | One breakdown document per proof step |
| [docs/apprenticeship.md](docs/apprenticeship.md) | Apprenticeship overview (specified as draft in [Apprenticeship](docs/apprenticeship.md)) |
| [docs/apprenticeship/](docs/apprenticeship.md) | One breakdown document per apprenticeship phase |
| [docs/vault-write-discipline.md](docs/vault-write-discipline.md) | Backup, stage, hash compare, write, clean up, git audit |
| [docs/test-copy-and-snapshot.md](docs/test-copy-and-snapshot.md) | Read-only exam copies and the snapshot route |
| [docs/exam-design.md](docs/exam-design.md) | How exams are written, sourced, and re-run |
| [docs/flags-and-options.md](docs/flags-and-options.md) | Flags carry options; the owner picks |
| [docs/wake-budgets-and-tiers.md](docs/wake-budgets-and-tiers.md) | What a routine wake loads, its ceilings, and when the full verification tier is required |
| [docs/provenance-handoffs.md](docs/provenance-handoffs.md) | Provenance claims in the Handoff: format, freshness check, statuses |
| [docs/coherence-checker.md](docs/coherence-checker.md) | What a checker is for, and the generic tool |
| [docs/box-refresh-and-tooling.md](docs/box-refresh-and-tooling.md) | Environment rebuilds and user-space installs |
| [docs/pacing-and-usage.md](docs/pacing-and-usage.md) | Pacing wakes, and how to measure |
| [docs/lessons-learned.md](docs/lessons-learned.md) | Generic pitfalls from practice |
| [docs/prior-attempts.md](docs/prior-attempts.md) | An earlier usage-reduction approach, and how it relates to this method |
| [docs/integration/](docs/integration/README.md) | Interoperating with a separate local-runtime project: ten stub contracts and a shared redaction list |
| [docs/glossary.md](docs/glossary.md) | Terms used in this repository |
| [templates/](templates/) | Soul, Handoff, exam, boot, graduation, disagreement-log, decision-card, and campaign-ledger templates |
| [tools/](tools/) | A generic, rules-light coherence checker, plus the shared manifest validator, contract check, leak guard and git hooks |
| [contracts/](contracts/README.md) | Shared contracts with the runtime project: bot_id slug, redaction, single-writer map, skill frontmatter, wake budget, test vectors (draft) |
| [tests/](tests/) | Standard-library tests for the tools and contracts |
| [DATA.md](DATA.md) | What to measure during the research month |
| [ROADMAP.md](ROADMAP.md) | Where the method is headed |
| [CHANGELOG.md](CHANGELOG.md) | Published changes to this repository |

## Companion repository

The separate runtime repository **ShadowClone** (`shadowclone`) carries a byte-identical, hash-pinned copy of the shared contracts in [`contracts/`](contracts/README.md). The two projects stay separate codebases and meet only through those contracts; see [prior attempts](docs/prior-attempts.md#how-it-relates-to-this-method) and [integration](docs/integration/README.md).

## Roadmap in brief

See [ROADMAP.md](ROADMAP.md). Immediate work is review of each document, including the apprenticeship drafts, and a month of baseline measurement. Owner decisions settled in 0.3.1 through 0.3.6 are recorded in the [roadmap](ROADMAP.md). Product-facing feedback waits until that measurement exists.

## License

This repository's original work is licensed under the [MIT + NO CLAUDE License (MITNC-1.0)](LICENSE) (SPDX `LicenseRef-MITNC-1.0`). Copyright (c) 2026 bot-reinstantiation contributors. See also [NOTICE](NOTICE).
