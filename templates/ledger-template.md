# Campaign ledger template

Status: public draft (research and documentation)

A private campaign ledger records the order of reinstantiation campaigns, the reason for that order, owner overrides, and the file-disjointness check when more than one campaign is in flight. Keep secrets, proprietary detail, and private paths out of this file; point at a private note if a path cannot sit here.

See [step 1](../docs/steps/01-pick-subject.md).

---
type: campaign-ledger
updated: YYYY-MM-DD
---

# Campaign ledger

## Order

The **keeper agent** sets the order of waiting campaigns. The **owner can override at any time**. Record the current order and the reason, including any override.

| Position | Subject | Campaign id | Status (waiting / in flight / paused / done) | Set by (keeper / owner override) | Reason | Date |
|---|---|---|---|---|---|---|
| 1 | <Name> | C-1 | waiting | keeper | <why this campaign is first> | YYYY-MM-DD |

## File-disjointness checks

Two campaigns may run concurrently only if they share none of: Soul, Handoff, shared skills, snapshot, manifest. Complete this check before starting a second campaign. If overlap appears mid-run, the later campaign pauses.

| Date | Campaign A | Campaign B | Soul | Handoff | Shared skills | Snapshot | Manifest | Result | Action |
|---|---|---|---|---|---|---|---|---|---|
| YYYY-MM-DD | C-1 | C-2 | disjoint / overlap | disjoint / overlap | disjoint / overlap | disjoint / overlap | disjoint / overlap | pass / overlap | start / pause later campaign / wait |

When a cell is "overlap", note which file (by the name the owner uses, not a private path) in a short row below, or point at a private note.

## Mid-run pauses

| Date | Later campaign | Overlap found in | Paused until | Owner note |
|---|---|---|---|---|
| YYYY-MM-DD | C-2 | <class and file name> | overlap removed / earlier campaign ends | |
