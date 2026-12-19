# 5. Knowledge tiers with provenance and expiry

Status: public draft (Phase 1 shared boundary)

Back to [integration](README.md)

## The idea

What an agent learns climbs a promotion path: an escalation answer becomes a **skill note**; one that recurs becomes a **Corrections** row; a lasting one becomes a **standing rule**, and finally a **Soul** change. Each item carries its source, the escalation ID, a review date, and how it was verified. Prefer verification by execution (a check that passes) over the parent's say-so. The parent can be wrong, so its replies are data.

## Settled decision (v0.3.5)

**Two tiers now.**

- **Tier 1, automatic with a log:** skill notes only, updated automatically with every update logged. Each update records its source and escalation ID, and is reversible. Nothing else is in Tier 1.
- **Tier 2, owner-locked:** Souls, Corrections, and standing rules stay owner-locked. They change only through the owner-approved, locked path in [write discipline](../vault-write-discipline.md) and [flags and options](../flags-and-options.md). The Handoff keeps its existing owner-approved write path; Tier 1 does not touch it.

The intermediate tiers above can be added when volume justifies them.

## Write ownership per path (Phase 1)

The machine-readable map is [contracts/write-ownership.v1.json](../../contracts/write-ownership.v1.json), shared byte-for-byte with ShadowClone. Paths are logical, relative to the notes-store root; `<bot_id>` is the lowercase kebab slug from [contracts/naming.v1.json](../../contracts/naming.v1.json).

| Path | Tier | Single writer | Mode |
|---|---|---|---|
| `bots/<bot_id>/soul.md` | 2 | owner | owner-approved edit, locked |
| `Corrections.md` | 2 | owner | owner-approved edit; shared by all bots |
| `bots/<bot_id>/standing-rules.md` | 2 | owner | owner-approved edit |
| `bots/<bot_id>/handoff.md` | - | owner | rewritten with every Soul upgrade, owner-approved |
| `manifest.sha256` | - | owner | regenerated at lock; never lists itself |
| `skills/<bot_id>/notes/` | 1 | librarian | append-only, logged |
| `journal/<bot_id>/` | - | bot | append-only runtime journal |
| `escalations/<bot_id>/` | - | bot | append-only stored packets; data, no write-back |

Tier 1 stays **skill notes only**. `tools/contracts_check.py` refuses a map where Tier 1 sits outside `skills/` or is not append-only, or where a Tier 2 path has any writer other than the owner.

## Tier 1 skill-note frontmatter (`shadowclone.skill.v1`)

Every Tier 1 note starts with this frontmatter (snake_case; spec in [contracts/skill-frontmatter.v1.json](../../contracts/skill-frontmatter.v1.json)):

```yaml
---
schema: shadowclone.skill.v1
bot_id: <bot_id>
tier: 1
writer: librarian
source: escalation        # escalation | execution | owner
escalation_id: <id>       # required when source is escalation, else null
task_class: <slug>        # optional, null allowed
verified_by: <how it was verified, by execution where possible>
review_by: YYYY-MM-DD
updated: YYYY-MM-DD
---
```

`python3 tools/contracts_check.py --skills-dir <root>` checks every note under `<root>/skills/`: required keys present, no camelCase or unknown keys, `tier` is 1, `bot_id` matches its folder, and `writer` is the single owner of that folder.

## How it maps to this method

- Tier 2 is unchanged: "training" still means owner-approved document edits for identity and rules.
- Tier 1 is new and covers skill notes only. It never edits a Soul, a Corrections row, a standing rule, or the Handoff, and it is not evidence that the candidate's behaviour was accepted.
- A Tier 1 note that recurs is proposed as a Corrections row through a flag; the owner confirms.

## Open questions

- Who writes Tier 1 updates: the agent itself, or only the single writer (see [8](08-single-writer.md))? *Phase 1 draft takes the conservative option, the single writer (`librarian`); flagged for the owner.*
- What review date or expiry does a Tier 1 note get by default?
- Which verification methods count as "by execution" per class?
