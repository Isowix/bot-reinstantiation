# Disagreement-log template

Status: public draft (research and documentation)

Use during [shadow](../docs/apprenticeship/02-shadow.md) and later sampled checks. This log is evidence. It is not automatic training data.

**Adjudication path.** For each logged item: the parent supplies a reference output; a fresh blind instance (ideally a different model; outputs in randomized order) compares the outputs, in randomized order, to the rubric; the owner arbitrates a sample and every unresolved dispute. An adjudication may end in "no document change," or in a **proposed Soul or Handoff edit**. A proposed edit still goes through a flag with options; the owner selects; the change is locked and the exam is re-run; affected class scores reset. Nothing is applied from the candidate's behaviour alone.

---
type: disagreement-log
bot: <bot_id>
soul_version: <X.Y>
updated: YYYY-MM-DD
---

# Disagreement log for <Name>

Soul version these rows are scored against: <X.Y>. Evaluation window: <dates>. Sampling rule and review budget: <from the graduation criteria>.

| ID | Date | Task class | Source (live / replayed log) | Parent used? | Candidate used? | Agree? | Blind instance result | Owner adjudication | Follow-up |
|---|---|---|---|---|---|---|---|---|---|
| D-1 | YYYY-MM-DD | <class> | replay / live | yes / no | no (shadow) | no | <short; which output, vs rubric> | owner note | none / flag F-1 |
| A-1 | YYYY-MM-DD | <class> | live | yes | no (shadow) | yes (sampled) | <short> | owner note | none |

**Escalation bridge.** A ShadowClone `escalation.v1` packet maps one-to-one onto a row here: `botId` is `bot`, the optional `task_class` fills Task class, `soul_version` must equal this log's `soul_version`, and `flag_id` names the follow-up flag (F-1). All three are snake_case, optional, and null until known.

Keep descriptions free of secrets and proprietary detail. Point at a private evidence note if the full prompt cannot sit here. Record outputs so a fresh blind instance can be given them in randomized order without names attached.

## Proposed document edits (not applied)

Each row starts as a follow-up from adjudication, becomes a flag, and is applied only after the owner selects and a lock-and-exam pass on the new Soul version.

| Flag | From log ID | Proposal | Owner's selection | Applied in Soul / Handoff version | Exam re-run? | Affected classes reset? |
|---|---|---|---|---|---|---|
| F-1 | D-1 | | waiting / chosen | | | |

Write each flag as a [decision card](decision-card-template.md) (context pointer, 2-3 options, trade-offs, default). Rows marked as disputes by `tools/exam_replay.py` arrive here pre-filled; only those rows consult the parent.
