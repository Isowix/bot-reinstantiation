# Step 2 — Evaluate and upgrade the Soul

Status: public draft (research and documentation)

Parent index: [Protocol](../protocol.md)

## Purpose

Make the Soul fit to lock: add what the agent should have, remove stale or harmful rules, sharpen judgment calls, and move volatile facts into the Handoff. The owner reviews and approves before any lock.

## Inputs

- The current Soul (draft or last locked version) and Handoff.
- The shared Soul template, Corrections, and any inventory or access map the agent relies on.
- Exam and flag notes from a previous round, if this is not the first pass.
- The owner's answers to any open campaign questions.

## Exact procedure

1. Read the Soul, the Handoff, and Corrections, then the maps the first hour will require. Follow pointers; do not paste those files into chat.
2. Compare the Soul to the current template headings. Note missing sections, volatile facts that belong in the Handoff, stale pointers, and rules that no longer fit.
3. Draft upgrades in a working copy, not in the live notes store. Keep `approved_by` empty.
4. Bring the owner **every decision this pass needs**, ordered by importance. There is **no cap** on how many. Each question should offer options, as in [flags and options](../flags-and-options.md). Do not drop a needed decision to keep the list short, and do not hide a machine change inside a wording question.
5. Apply the owner's answers to the draft. Sharpen two to four hard-call examples from real work, with no secrets and no proprietary detail.
6. **Rewrite the Handoff together with every Soul upgrade**, even when only Soul wording changed. Move listener state, dated checks, and open threads out of the Soul and into that Handoff draft.
7. Update the reinstantiation script so it points at the Soul, the Handoff, Corrections, and at most one first-hour pointer, and so a test copy is told to use the snapshot route when the notes API is unavailable.
8. Stop. Do not lock until the owner has approved this draft.

## Outputs and artifacts

- An upgraded Soul draft (`approved_by` still empty) and a rewritten Handoff draft. The Handoff is rewritten on every Soul upgrade, not only when first-hour text or hashes changed.
- A short evaluation note: what changed, what was removed, what is waiting on the owner.
- Campaign questions and the owner's answers, if any.

## Checks and gates

- The draft follows the template headings.
- Volatile state is not still sitting in the Soul.
- No secrets or proprietary material were introduced.
- The owner has approved the draft before step 3. Approval is explicit, not inferred from a lack of comment.

## Who decides

The maintainer drafts. The owner approves identity, standing rules, and any campaign question. An agent's report that "someone approved" is never the owner's approval.

## Failure modes

- Locking a first draft because it looks complete.
- Leaving current-week status in the Soul, so a copy booted later treats stale facts as identity.
- Dropping a needed decision to keep the list short, presenting decisions unordered, or hiding a machine change inside a wording question.
- Upgrading the Soul without rewriting the Handoff.
- Treating "the maintainer owns it" as a finished rule rather than writing the actual approval and fallback.

## Lessons learned

- Evaluate before every lock, including between exam rounds.
- Shared values and never-do lines stay in the Soul; dated "last checked" lines do not.
- The Handoff is rewritten together with every Soul upgrade, even when only Soul wording changed.
- The boot script is part of this review, not an afterthought in step 5.

## Settled decisions

<a id="open-questions"></a>
<a id="settled-decisions"></a>

The owner settled these in v0.3.3. They are no longer open questions in this step.

- **Owner decisions per pass.** There is no cap. Bring every decision this pass needs, ordered by importance.
- **Handoff with every Soul upgrade.** The Handoff is always rewritten together with every Soul upgrade, even when only Soul wording changed.
