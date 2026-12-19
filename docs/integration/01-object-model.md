# 1. Shared object model

Status: public draft (stub)

Back to [integration](README.md)

## The idea

Today a Soul mixes persona, rules, and tool lists. Split an agent into four parts with different owners and change rates:

- **Identity:** the Soul. Owner-locked; changes rarely.
- **Capability:** the model plus its tools. Measured, not declared.
- **Authority:** the policy (what may be done, where, with whose approval). Owner-set.
- **Memory:** the Handoff, skills, and the journal. Changes every wake.

Mark which Soul sections are expected to **survive a model swap**. A Soul written for a large cloud model may not hold on a small local one. Treat "survives" as a hypothesis the exam tests, not a label.

## How it maps to this method

- Identity = [Soul](../soul-vs-handoff.md); Memory = Handoff plus Corrections; Authority = standing rules and the approval rules in the Soul.
- Capability has no home yet. Today it is implied by the platform. In a local runtime it is a model id plus a tool catalog with effect classes (read, mutate, external).
- A Soul change re-runs the exam. A Capability change (a new model or tool) should re-run it too. See [3](03-autonomy-ladder.md) for demotion.

## Open questions

- Should Authority move out of the Soul into a separate policy file, with the Soul pointing at it?
- Which Soul template sections are tagged "model-portable" and which "platform-specific"?
- Does the runtime's instructions slot reference the Soul alone, or the manifest that hashes the Soul and Handoff together?
