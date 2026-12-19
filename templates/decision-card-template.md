# Decision-card template

Status: public draft (research and documentation)

A disagreement flag (F-n, raised from a disagreement-log row D-n or an exam) is
written as one bounded decision card so the owner can decide it without
re-reading the logs. Keep it under 4000 bytes. Point at evidence; do not paste
it. `tools/coherence_check.py` checks any note with `type: decision-card`.

Copy from the marker to the end of the file into the campaign notes.

BEGIN DECISION CARD TEMPLATE

---
type: decision-card
id: F-1
bot: <bot_id>
from: D-1
status: waiting
default: A
---

# F-1: <short title>

## Context

One or two sentences and a pointer: `disagreement-log.md#D-1`, the exam answer, or the note and line. No secrets, no pasted logs.

## Options

- **A.** <option>
- **B.** <option>
- **C.** <optional third option>

## Trade-offs

- A: <what it changes (Soul, Handoff, skill, checker, or procedure only), cost, risk>
- B: <...>
- C: <...>

## Default

A, because <one line>. The default applies only if the owner says so; nothing is applied from this card alone.
