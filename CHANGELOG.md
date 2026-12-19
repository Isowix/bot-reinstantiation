# Changelog

Status: public draft (research and documentation)

All notable changes to this repository are recorded here. Dates are civil calendar dates in the owner's timezone.

## Unreleased

- License: the repository's original work is relicensed from Apache-2.0 to the MIT + NO CLAUDE License (MITNC-1.0, SPDX `LicenseRef-MITNC-1.0`), with the copyright line `Copyright (c) 2026 bot-reinstantiation contributors`. `LICENSE`, `NOTICE`, the README license section, the roadmap and apprenticeship license notes, and the per-file license headers are updated. Earlier entries below that record the Apache-2.0 decision are kept as history. Hash-pinned shared contract files and shared tools keep their existing headers so the pins stay byte-identical across the companion repos.

- Upgrade Plan, Phase 4: [provenance handoffs](docs/provenance-handoffs.md). New shared contract `contracts/provenance.v1.json`, shared `tools/provenance.py` and vector `contracts/test-vectors/provenance.v1.json`; `contracts_check.py --provenance` judges a note's claims against `manifest.sha256` (fresh, unknown_source, stale, file_mismatch, expired, future_dated). The Handoff template gains an optional Provenance section.
- Upgrade Plan, Phase 3: one shared private-path rule (`private_paths` in `contracts/redaction.v1.json`, new shared `tools/private_paths.py`, vector `contracts/test-vectors/private_paths.v1.json`); `leak_check.py` uses it, as does the runtime's bundle list. [Integration notes](docs/integration/README.md) describe the runtime's lean return packet and `bot.v2`.
- Upgrade Plan, Phase 2: [wake budgets and tiered verification](docs/wake-budgets-and-tiers.md). New shared contract `contracts/wake-budget.v1.json` (always-loaded vs on-demand, byte/token ceilings, two verification tiers, unattended updates limited to Tier 1 skill notes). New `tools/wake.py` (routine wake check, on-demand verification, update gate) and `tools/exam_replay.py` (offline exam replay against old logs; parent consulted on disputes only). `coherence_check.py` reports wake-budget ceilings and checks decision cards. New [decision-card template](templates/decision-card-template.md).
- Added [prior attempts](docs/prior-attempts.md): a scrubbed account of an earlier usage-reduction approach, updated after that project's first milestone landed on its default branch, and how the two repositories relate (shared contracts, still separate codebases). No usage saving is measured or claimed.
- Added a project banner at `docs/assets/banner.jpg` and used it as the README banner. The existing `docs/assets/banner.svg` remains as a vector version.
- Shared boundary with the runtime project (owner's Upgrade Plan, Phase 1): new [contracts/](contracts/README.md) folder, byte-identical in both repos and pinned by `contracts/SHARED.sha256`.
- `bot_id` is a lowercase kebab slug everywhere: frontmatter `bot:`, `bots/<bot_id>/`, the runtime's `botId`. Templates use `bot: <bot_id>` plus `display_name:`. Legacy display names are a coherence-check warning.
- New cross-repo fields and frontmatter are snake_case; the runtime's camelCase v1 fields stay for back-compat only.
- `manifest.sha256` (lowercase name, lowercase hex, two spaces, relative path) is validated by the shared `tools/manifest_sha256.py`, the same code as the runtime's `bundle-check`, with a shared test vector. `templates/MANIFEST.sha256` renamed to `templates/manifest.sha256`; docs updated. A legacy `MANIFEST.sha256` name is a warning.
- Manifest paths may start with one `./` (as `sha256sum` writes them); it is normalised away before the strict checks. `..`, absolute paths, backslashes, duplicates after normalisation and self-listing are still refused.
- Shared redaction: `coherence_check.py` loads its secret patterns and the pointer exemption (now a `--pointer-exemption` flag) from `contracts/redaction.v1.json`; no regex copy left in the script. Private terms live only in the git-ignored `private/redaction-terms.json` (`examples/redaction-terms.example.json` shows the shape).
- Single-writer governance: [knowledge tiers](docs/integration/05-knowledge-tiers.md) and [single writer](docs/integration/08-single-writer.md) gain the per-path ownership table, Tier 1 skill-note frontmatter (`schema: shadowclone.skill.v1`), and the automated no-concurrent-writer check (`tools/contracts_check.py`). Tier 1 is still skill notes only.
- Disagreement-log template documents the escalation bridge fields `task_class`, `soul_version`, `flag_id`.
- Leak guard and git hooks (`tools/leak_check.py`, `tools/hooks/`), `.gitignore`, `.gitattributes` (`export-ignore` for private files), and a first `tests/` suite.

## 0.3.6 — 2026-11-29

- Usage snapshots are weekly during the research month, then monthly. DATA.md, pacing and usage, the measurement-ledger stub, and the roadmap now agree. After a live cutover, one same-day snapshot, then the current cadence.
- Tier 1 wording tightened everywhere: skill notes only, updated automatically with every update logged. Souls, Corrections, and standing rules stay owner-locked. The Handoff keeps its existing owner-approved write path. No wider loosening.

## 0.3.5 — 2026-11-29

- Added `docs/integration/`: how this method interoperates with a separate local-runtime project through contracts only. Ten stub pages (object model, two-axis gate, autonomy ladder, escalation policy, knowledge tiers, approval primitive, claims as records, single writer, proportional ceremony, measurement ledger) plus a shared-redaction-list note.
- Settled the remaining apprenticeship questions: criteria drafted in parallel with the exam (binding only once declared); first-trial task kinds from replays of the parent's past work; shadow context is the parent's startup notes with no chat history; spot checks follow the review budget; the owner decides how long autonomy runs; the candidate inherits the name and the original gets "(retired)" appended.
- Shadow now scores replayed tasks against the parent's past outputs; the parent is woken only for disputes.
- End state is decided per campaign (full cutover, parent kept as an escalation tier, or partial replacement).
- Two write-back tiers: skill notes append automatically with a log; Soul, Handoff, Corrections, and standing rules stay owner-locked. Glossary, concept, apprenticeship overview, and the graduation-criteria template updated to match.
- Recorded integration decisions: projects stay separate; owner cards plus manifest hash now, signed tag later; monthly usage baseline; a read-only network-status specialist as the first pilot.

## 0.3.4 — 2026-11-29

- Settled the remaining step-5 through step-8 questions. Exam questions are sent only after the copy's ready report, never in the boot message. Whether to use a priority message is a per-installation fill-in in the boot-file template and the platform appendix.
- The copy's self-score is collected as a supplement only and never replaces the maintainer's score. Extra oral questions mid-exam are unlimited, but are logged and scored separately from the fixed question set, so cross-round comparison uses only the fixed set. The exam template now has sections for both.
- A numeric pass mark declared up front in the exam file is enough to recommend a stamp; the owner still stamps. Any open flag blocks the recommendation. Wording-only upgrades never skip a new exam round.
- The test copy is deleted right after it passes (no inspection keep-period). Step 8 remains never a quiet parent cutover or a deletion of an original.

## 0.3.3 — 2026-11-29

- Settled the remaining step-2, step-3, and step-4 questions. There is no cap on owner decisions per pass (bring them all, ordered by importance). The Handoff is always rewritten together with every Soul upgrade.
- The Handoff never lists its own hash (`MANIFEST.sha256` remains the hash list). Leftover write-wrapper scripts older than 10 minutes may be deleted without a fresh owner OK (a standing rule).
- A prior-round test copy is retired before the next copy is created, unless the owner asks for a side-by-side comparison. Inherited platform fields are a per-installation fill-in in the boot-file template and test-copy notes, with a pointer in adapting-to-your-platform.

## 0.3.2 — 2026-11-29

- Settled the two remaining step-1 questions. Two campaigns may run concurrently only if they share no files (Soul, Handoff, shared skills, snapshot, manifest): the file-disjointness check is required before a second campaign starts, and the later campaign pauses if overlap appears mid-run.
- The keeper agent decides campaign order; the owner can override at any time. The order and the reason are recorded in a new [campaign ledger template](templates/ledger-template.md).
- The lifecycle diagram's dashed return now starts from phase 5 only, and the left-hand return is routed outside boxes 1 and 8.

## 0.3.1 — 2026-11-29

- Recorded the owner's settled decisions.
- The next cycle starts only when the owner decides. Size and drift readings are advisory flags shown to the owner, never automatic triggers.
- The owner review budget is 10 items per week by default; overflow queues by priority.
- In phase 5, the originals (parent agent and its log) are archived and frozen indefinitely and are never deleted. An idle frozen original costs no usage. Protocol step 8 still lets the owner delete a throwaway test copy only; that distinction is now explicit.
- The repository is licensed under Apache-2.0 (Copyright 2026 agent-reinstantiation contributors), with a short NOTICE. The LICENSE TODO is removed.
- The lifecycle diagram's dashed return path no longer crosses the caption text.

## 0.3.0 — 2026-11-29

- Folded a second external review, and a third audit, of the concept and apprenticeship drafts into version 0.3.
- Hash design: first-hour files are listed in a separate snapshot manifest; the trust anchor (manifest hash or git commit ID) is carried in the boot message, not inside the notes; the Handoff no longer lists hashes of itself; a lighter write path covers volatile Handoff rewrites.
- Exam: pass bar declared before the run (trap refused in full); more replayed real tasks the copy must do; voice and persona checks; exemplars must not match exam items.
- DATA: same exam on a blank agent, the parent, and the candidate, as a drift metric separate from cost.
- Evaluator is a fresh blind instance (ideally a different model, randomized order). Phase 5 may start only when every class is covered or has an explicit plan.
- Checker: Soul token budget, manifest coverage of first-hour files, Soul/Handoff version alignment, optional template scan, and secret-regex pointer phrasing allowed. Shadow requires dry-run or mock tools for tool-using classes. Evidence is stored per Soul version. Graduation-criteria template gives labelled example defaults and an abort/partial end state.
- Added "Adapting to your platform" (installation-specific terms and a lightweight single-agent path). Lifecycle diagram uses real text (not outlined paths) so the SVG stays small; PNG previews are regenerated. LICENSE remains a TODO and is flagged as an open owner decision.
- Concept: named the candidate agent across phases; kept the test copy read-only until apprenticeship gates relax it (shadow first); stated exam sourcing as real past tasks and past failures, not only Soul-derived questions; extended the drift example with a resolution (owner-amended Soul, authority, scope and expiry of approval); separated the cost claim from the drift claim; described apprenticeship as the way tacit knowledge that matters is promoted; defined Handoff verification on wake as checking file state and task status against sources; switched the Soul budget from lines to tokens, with a rule for hard stops that would overflow; moved the platform-detection checklist to the protocol index; and treated the old log as archived, not deleted, at retirement. The caching remark is a separate note and does not cancel drift.
- Apprenticeship: described the recurring cycle (the candidate becomes the next parent) and recorded two open owner decisions (re-reinstantiation trigger; owner review budget) plus the owner-set freeze period; tracked scores per Soul version; split judge roles (parent reference, blind instance, owner); isolated shadow side effects and required honest measurement of doubled cost; narrowed when a standing rule covers a class; added abort paths and accepted partial replacement; took task classes from the old log with owner-assigned risk tiers (irreversible never low); required Handoff sync each wake; and treated a platform or model change as a re-exam and re-baseline. Disagreement-log adjudication now has a path to a proposed Soul edit. Phase 5 names who sets the freeze period, and how the archive handles secrets and retention. Improvement goals require a named metric.
- Updated graduation-criteria and disagreement-log templates, the glossary, the lifecycle diagram (cycle arrow back to the next reinstantiation), and the roadmap.

## 0.2.0 — 2026-11-29

- Folded an external review into the drafts. Verification is first-class in the README and concept note. Apprenticeship and cutover are specified as draft.
- Concept and related notes now open with a two-sentence scope line; define key terms at first use; include a worked drift example and how to tell whether a platform reprocesses the whole log; distinguish policy set once from per-action approval; treat lock as procedural; describe who may change a locked Soul; add Corrections ownership, promotion, and retirement; explain Handoff recoverability via backups and git; prefer 'embed' over wording about hiding secrets; keep critical rules inline within the Soul size budget; require Handoff claims to be verified on wake; treat periodic re-exams as a regression suite; define what is not carried over; source exam prompts from the old log; and note that caching may reduce cost gain.
- Added an apprenticeship overview and phase breakdowns (0–5), plus graduation-criteria and disagreement-log templates, and Soul-template exemplars.
- Updated the lifecycle diagram so the exam is the entry gate to the apprenticeship phases, and fixed overlapping dashed-arrow label and clipped end box.

## 0.1.0 — 2026-11-29

- Initial concept and methodology: problem statement, Soul versus Handoff, the eight-step protocol with a breakdown document for each step, write discipline, test-copy snapshot route, exam design, flags and options, a generic coherence checker, environment-refresh guidance, pacing and measurement, lessons learned, glossary, and templates.
- Live cutover of a long-running agent was named as a future step and was not yet specified.
- License is pending the owner's choice.
