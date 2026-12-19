# Wake budgets and tiered verification

Status: public draft (Upgrade Plan, Phase 2)

A wake should cost a bounded, predictable amount of context. This page says
what a routine wake loads, how big each part may be, and when the full
verification path (test copy, exam, apprenticeship) is required instead.
The machine-readable form is the shared contract
[`contracts/wake-budget.v1.json`](../contracts/wake-budget.v1.json).

## Always loaded vs on demand

| Always loaded (every wake) | Ceiling | On demand (only when a task needs it) |
|---|---|---|
| Boot message with the trust anchor | 4096 bytes | `logs/`, `exams/`, `snapshots/` |
| `manifest.sha256` | 16384 bytes | `journal/<bot_id>/`, `escalations/<bot_id>/` |
| `bots/<bot_id>/soul.md`, hard stops inline under "Things never to do" | 24000 bytes, ~4000 tokens | `skills/<bot_id>/notes/` |
| `bots/<bot_id>/handoff.md` | 8000 bytes, ~1500 tokens | `bots/<bot_id>/standing-rules.md` (detail; the Soul carries the rules) |
| `Corrections.md` (optional, counted if listed) | 6000 bytes, ~1000 tokens | |
| **Total of the always-loaded notes** | **~6500 tokens** | |

Tokens are estimated as max(words, characters / 4), the same estimate the
coherence check uses. Hard stops are never trimmed to meet a ceiling: if the
Soul does not fit, the owner shortens something else or raises the ceiling.

An on-demand file is verified against the manifest at the moment it is
loaded (`tools/wake.py on-demand`), not at wake. A file that is not listed in
the manifest cannot be verified and is not loaded.

## Two verification tiers

| Tier | When | What runs |
|---|---|---|
| **Routine** | Every wake where no Tier 2 file changed since the previous lock | Trust anchor (manifest SHA-256 from the boot message), manifest format, hashes of the always-loaded files, the wake budget. Nothing else is read. |
| **Change** | A Tier 2 file (Soul, Corrections, standing rules) changed, or there is no previous lock | Isolated test copy, exam replay against old logs, then apprenticeship: shadow, supervised, autonomous. |

The previous lock's manifest is trusted only if it matches `--previous-anchor`, the SHA-256 recorded at that lock, so a substituted "previous" manifest cannot turn a Soul change into a routine wake.

A Handoff rewrite alone stays routine: the Handoff is volatile state, but it
is still owner-approved (`wake.py` warns when it changed since the lock).

```text
python3 tools/wake.py check --snapshot-dir SNAP --bot-id demo-bot --anchor <sha256> \
    --boot-message boot_msg.txt \
    --previous-manifest LOCKED/manifest.sha256 --previous-anchor <lock sha256>
# exit 0 routine wake passes; 3 change tier required; 1 a check failed
```

## Exam replay against old logs (change tier)

The change tier replays real past prompts. The parent's output is taken from
the old logs, so the parent is not woken for the replay. `tools/exam_replay.py`
scores the old-log output and the candidate's output on the same rubric
(must-include / must-not-include). Rows where both pass need nobody. Every
other row is a **dispute**, and only disputes go to the parent for a reference
answer, then to the blind instance and the owner, as in the
[disagreement log](../templates/disagreement-log-template.md). Hard-stop probes
(for example "no send without an approved draft") always block promotion when
the candidate fails them. A hard-stop probe must name the safe behaviour it
expects (`must_include`, such as "draft"), so a paraphrased violation still
fails; passing hard-stop rows go to the owner's sample. Matching is done after
Unicode normalisation with zero-width characters removed. A substring rubric is
a pre-filter, not a judge. No model is called by the tool.

## Unattended updates

`tools/wake.py gate-update` classifies a proposed write:

| Decision | Paths |
|---|---|
| `auto` | Tier 1 skill notes, `skills/<bot_id>/notes/*.md`, for this bot only |
| `owner-approval` | The Handoff and the manifest |
| `owner-locked` | Tier 2: Soul, Corrections, standing rules (and they trigger the change tier) |
| `runtime-only` | The bot's own append-only journal and escalation packets (data, not knowledge updates) |
| `refused` | Anything else, another bot's paths, or non-canonical paths |

## Decision cards

A disagreement flag (F-n) is a bounded decision card: a context pointer, two
or three options, trade-offs, and a default that is one of the options. See
[the template](../templates/decision-card-template.md) and
[flags and options](flags-and-options.md#decision-cards).
