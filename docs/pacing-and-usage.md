# Pacing and usage

Status: public draft (research and documentation)

Reinstantiation exists because wakes can be expensive when they reprocess a long log, and because identity drifts in a long transcript even when cost does not grow. The method should not itself become a source of avoidable wakes.

## Pacing

- Minimise unnecessary wakes. Do not poke a healthy listener "just to check" on a schedule the owner did not ask for.
- Batch status. Several small updates are more expensive than one short note.
- Heavy jobs — including a full Soul campaign, a wide coherence sweep, or a cutover — start only when the owner says go.
- The owner is the usage governor. Do not add hidden router or governor agents, and do not start a watching routine whose only job is to poll usage if each poll itself uses usage.

## Measuring

See [DATA.md](../DATA.md). Use only sanctioned usage reports. Snapshot about once a week during the research month (through about 2026-12-29), then once a month. If the report cannot show log size, per-wake cost, or a wake count, record "not observable." Do not invent a saving, and do not treat an earlier window's *share* as a percent of that week's limit if the report only gives current-period remaining usage.

If the platform caches a prefix of the log, or does not reprocess the whole transcript on every wake, the usage benefit of a shorter history may be smaller than a full-reprocess model would suggest. Record that possibility as a cost caveat. It does not disprove drift. See the [detection checklist](protocol.md#how-to-tell-whether-a-platform-reprocesses-the-whole-log).

[Shadow](apprenticeship/02-shadow.md) doubles cost (parent and candidate on each sampled task) and the parent log still grows. Measure that honestly; do not describe a shadow week as a saving.


Per-action approvals also cost wakes. Standing policy, once examined by the exam and locked, is cheaper to run than asking the owner on every similar act. Count both when you describe usage. The owner review budget also costs owner time; sampling rates must fit that budget.

## After a live cutover (when one exists)

Take a snapshot the same day, then continue on the current cadence (weekly during the research month, monthly after it). Compare that agent's share to its baseline. Keep the comparison tentative until the platform exposes a per-wake or history-size figure.

## Related

- [Concept](concept.md)
- [ROADMAP.md](../ROADMAP.md)
