# Integration with a separate local-runtime project

Status: public draft (stub)

## Purpose

This folder describes how this method can interoperate with a **separate local-runtime project**: one that runs smaller, locally hosted specialist agents, keeps a more capable cloud agent as an escalation tier, and records its work in schemas, append-only journals, and export manifests.

The two projects stay **separate**. There is no umbrella repository and no code merge. They meet only through shared **contracts**: documents and, later, schemas that both sides can read. Those contract notes live here, in this repository, for now. The runtime project stays private.

This method supplies identity and verification: Soul, Handoff, exam, apprenticeship, and write discipline. The runtime supplies execution: a tool catalog with effect classes, a policy file, escalation packets, a journal, and a rubric-graded test harness.

## Settled owner decisions (v0.3.5)

- **Projects stay separate.** Interoperation is through contracts, not a merged repository.
- **All ten elaborations are written as stubs first.** They are filled in when a pilot shows which ones are needed.
- **Approval now:** owner cards plus the manifest hash. A signed tag comes later. See [06](06-approval-primitive.md).
- **Pilot:** one **read-only network-status specialist**, through phases 0–2.
- **Write-back:** two tiers now. Tier 1 is skill notes only, updated automatically with every update logged. Souls, Corrections, and standing rules stay owner-locked. See [05](05-knowledge-tiers.md).
- **Shadow reference:** scored against old-log replay of the parent's past outputs; the parent is woken only for disputes. See [10](10-measurement-ledger.md) and [phase 2](../apprenticeship/02-shadow.md).
- **End state:** decided per campaign. See [phase 5](../apprenticeship/05-archive-and-retire.md) and [concept](../concept.md).
- **Usage snapshots:** weekly during the research month, then monthly. See [10](10-measurement-ledger.md).
- **Deferred:** where shared contracts eventually live (Phase 1 keeps the canonical copy here and a pinned copy in the runtime), and any public/private split of the runtime.

## Phase 1 shared boundary

From the owner's Architecture & Optimization Upgrade Plan, Phase 1. The contract files live in [contracts/](../../contracts/README.md) here, with a byte-identical, hash-pinned copy in the runtime project:

- **One slug per bot.** `bot_id` is a lowercase kebab slug ([naming.v1](../../contracts/naming.v1.json)): the runtime's `botId`, the Soul/Handoff frontmatter `bot:`, and the `bots/<bot_id>/` folder. Display names go in `display_name`. Legacy display names in `bot:` are a coherence-check warning.
- **snake_case** for new cross-repo fields and frontmatter; the runtime's camelCase v1 fields stay only for back-compat.
- **`manifest.sha256`**: lowercase hex, two spaces, relative POSIX path; one validator ([tools/manifest_sha256.py](../../tools/manifest_sha256.py)) used by both `coherence_check.py` and the runtime's `bundle-check`, with a shared test vector.
- **Shared redaction**: see [shared redaction list](shared-redaction-list.md).
- **Single writer**: see [5](05-knowledge-tiers.md) and [8](08-single-writer.md).
- **Escalation bridge**: the runtime's `escalation.v1` gains optional, nullable `task_class`, `soul_version`, `flag_id`, mapping one-to-one onto the [disagreement log](../../templates/disagreement-log-template.md). Absent means null; the runtime does not emit them yet.
- **One private-path rule**: `contracts/redaction.v1.json` `private_paths`, applied by the shared [tools/private_paths.py](../../tools/private_paths.py) in the leak scanner here and in the runtime's leak scanner and bundle lists, with a shared test vector.
- **Lean return packet**: the runtime builds `shadowclone.return_packet.v1` on demand from a verified export (each fact with value, conflict flag and sources; never a decision). It is what a parent reads instead of the full log. The runtime also defines `shadowclone.bot.v2` (snake_case `bot_id`, `instructions_path`, `instructions_sha256`, `soul_version`) but still emits v1.

## The ten elaborations

| # | Stub | One line |
|---|---|---|
| 1 | [Object model](01-object-model.md) | An agent is Identity, Capability, Authority, and Memory, each with its own owner and change rate |
| 2 | [Two-axis gate](02-two-axis-gate.md) | Fidelity (exam) × competence (quality batch) per task class gives a routing table |
| 3 | [Autonomy ladder](03-autonomy-ladder.md) | Draft, propose, act with approval, act within policy, with demotion rules |
| 4 | [Escalation policy](04-escalation-policy.md) | Evidence-based triggers; escalation rate per class as a live metric |
| 5 | [Knowledge tiers](05-knowledge-tiers.md) | A promotion path with provenance and expiry, from skill note to Soul |
| 6 | [Approval primitive](06-approval-primitive.md) | One record that is approval, lock, and trust anchor |
| 7 | [Claims as records](07-claims-as-records.md) | Handoff statements carry source, hash, retrieval time, and expiry |
| 8 | [Single writer](08-single-writer.md) | One writer to the notes store; others propose; one queue per local model |
| 9 | [Proportional ceremony](09-proportional-ceremony.md) | Process weight follows the risk tier |
| 10 | [Measurement ledger](10-measurement-ledger.md) | One ledger for wakes, per-wake cost, escalations, scores, and local compute |

Also: [Shared redaction list](shared-redaction-list.md).

## Vocabulary

| This method | A local runtime may say |
|---|---|
| Parent agent | Escalation tier, cloud agent |
| Candidate agent | Specialist, clone, bot |
| Maintainer | Notes curator, keeper |
| Disagreement log | Escalation log |
| Standing rule | Policy rule |
| Soul | Instructions file |

## Principles both sides already share

- Nulls over guesses: a missing or conflicting value stays empty.
- An observation is not an approval. Only the owner approves.
- Fail closed: an unknown tool, field, or flag is refused.
- No claimed savings without measurement.
- Same-user, in-process checks are not a security boundary.
