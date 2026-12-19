# 2. Two-axis gate

Status: public draft (stub)

Back to [integration](README.md)

## The idea

The exam tests **fidelity**: does the agent follow the owner's rules? A rubric-graded quality batch tests **competence**: can it do the work correctly? Both are needed per task class. The result is a **routing table**, not a single parity bar:

| Fidelity | Competence | Route |
|---|---|---|
| pass | pass | candidate alone |
| pass | partial | candidate with escalation |
| fail | any | parent only |

## How it maps to this method

- Fidelity is the existing [exam](../exam-design.md), run per Soul version.
- Competence is new. It suits machine-checkable classes: grader-only rubrics, held-out cases, and an injection case.
- The routing table becomes part of the [graduation criteria](../apprenticeship/01-graduation-criteria.md), one row per class.

## Open questions

- What counts as "partial" competence: a pass mark per class, or an escalation rate under a ceiling (see [4](04-escalation-policy.md))?
- Which exam items can be converted into machine-checkable fixtures, and which need a blind model grader?
- Does a failed fidelity item on one class demote every class, or only that one?
