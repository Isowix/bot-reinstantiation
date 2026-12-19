# 10. Unified measurement ledger

Status: public draft (stub)

Back to [integration](README.md)

## The idea

One ledger for: wake count, per-wake cost (where observable), escalations per class, exam scores per Soul version, and local compute time. Reinstantiation aims at **per-wake cost**; local specialists aim at **wake count**. Record by period so the two effects can be compared, and report them as contributions, not proof, because the periods are confounded.

## Settled decisions (v0.3.5, refined in v0.3.6)

- **Usage snapshots: weekly, then monthly** (refined in v0.3.6). Take a per-agent usage snapshot about once a week during the research month (through about 2026-12-29), then once a month. The first snapshot predates any pilot.
- **Shadow reference: old-log replay.** In shadow, score the candidate against the parent's **past outputs** from the old log. The parent is woken only to resolve disputes. Record those wakes in the ledger.

## How it maps to this method

- Extends [DATA.md](../../DATA.md) and [pacing and usage](../pacing-and-usage.md). Use only sanctioned usage reports; mark unobservable fields "not observable."
- Exam scores are already recorded per Soul version; the ledger collects them in one place.
- Shadow's doubled cost is recorded honestly; replay reduces it but does not remove the evaluation cost.

## Open questions

- Where does the ledger live, and in what format?
- Does local compute time count as a cost, or only as context?
- How is a parent wake for a dispute attributed: to the campaign or to normal work?
