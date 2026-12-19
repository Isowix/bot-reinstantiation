# 4. Escalation as a measured policy

Status: public draft (stub)

Back to [integration](README.md)

## The idea

A small model's self-reported "low confidence" is not a reliable trigger. Prefer **evidence-based triggers**: a failed check, N failed attempts, a missing or conflicting source. Each escalation is a compact packet (goal, what was tried, what failed, what is needed). The **escalation rate per class** then becomes a live graduation metric, and an input to the cost ledger.

## How it maps to this method

- An escalation packet has the same shape as a [disagreement log](../../templates/disagreement-log-template.md) row, but arises during real work rather than in a staged shadow window.
- A falling escalation rate on a class is evidence for promotion on the [autonomy ladder](03-autonomy-ladder.md); a rising one is a demotion signal.
- The parent's answer to an escalation is data, not an instruction. See [5](05-knowledge-tiers.md).

## Open questions

- What N (failed attempts) per class?
- Which fields does the packet need to join the disagreement log: task class, Soul version, owner adjudication?
- What escalation-rate ceiling counts as "candidate with escalation" rather than "parent only"?
