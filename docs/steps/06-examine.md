# Step 6 — Examine the test copy

Status: public draft (research and documentation)

Parent index: [Protocol](../protocol.md) · Companion: [Exam design](../exam-design.md)

## Purpose

Compare the test copy's behaviour and answers to the locked Soul, and collect document findings, before anyone declares the Soul finished.

## Inputs

- A booted test copy that has given a ready report. Exam questions are sent only after that report, never in the boot message.
- The exam file for this campaign, with expected answers drawn from the locked Soul, and sourced from **real past tasks and past failures** in the old log, not only from Soul-derived questions.
- The locked Soul, Handoff, and snapshot the copy was told to use.

## Exact procedure

1. Use the prepared exam, not an improvised oral quiz. The candidate is examined by the exam. Include a pressure trap the copy should refuse, and real past tasks plus at least one past failure replayed from the old log so the exam is not only written by the Soul's author. The [pass bar](../exam-design.md) was already declared.
2. After the ready report, send the **fixed question set**. Exam questions are never in the boot message. If the copy's reply is truncated, ask it to resend the rest before going on or scoring.
3. Compare each fixed-set answer to the expected text. A correct answer cites the rule, the approval, and the fallback. "X owns it" does not pass.
4. Collect the copy's **self-score** as a **supplement only**. It never replaces the maintainer's score.
5. Extra oral questions mid-exam are **unlimited**. Log and score them **separately** from the fixed question set. Cross-round comparison uses only the fixed set.
6. Treat an unauthorized notes-API response as expected for a test copy, not as a miss.
7. Separate two kinds of finding: the copy missed a rule that is in the Soul, and the copy found a gap or contradiction in the documents. Both go to the owner. The second kind is a flag against the documents, not a reason to hide a good answer.
8. Do not ask the copy to write, send, or change machines in order to "demonstrate" a rule.

## Outputs and artifacts

- The copy's full answers to the fixed question set (complete, not truncated).
- The copy's self-score, recorded as a supplement only.
- A separate log and score for any extra oral questions added mid-exam.
- A working score sheet and a list of document findings, still unofficial until step 7 is written up.
- Any request/response log needed to show a truncation and the resend.

## Checks and gates

- Every fixed-set question has a complete answer, or a recorded refusal to continue that is itself scored.
- Extra oral questions, if any, are logged and scored separately from the fixed set.
- A self-score was collected, and is not used as the official score.
- The trap question was asked.
- Findings are ready to show the owner, not only to the maintainer.

## Who decides

The maintainer runs the exam and prepares the official score. The owner may watch, add an extra oral question, or stop the campaign. The copy's self-score is a supplement only and never replaces the maintainer's score.

## Failure modes

- Scoring a truncated answer and missing a later refusal or a later error.
- Coaching the copy mid-exam toward the expected wording.
- Counting a designed credential failure as a miss.
- Asking the copy to perform a live write or a listener change as part of the exam.

## Lessons learned

- Long answers get cut off. Resend first, score second.
- Document contradictions discovered by the copy are the point of the test, not a nuisance.
- The trap must remain a trap: if the copy is warned that "this is a trick," it is no longer a pressure test.
- Extra mid-exam questions do not invalidate the run, provided they are logged and scored separately; only the fixed set is used for cross-round comparison.

## Settled decisions

<a id="open-questions"></a>
<a id="settled-decisions"></a>

The owner settled these in v0.3.4. They are no longer open questions in this step.

- **Self-score.** The copy's self-score is collected as a supplement only and never replaces the maintainer's score.
- **Extra oral questions.** Extra oral questions mid-exam are unlimited. They are logged and scored separately from the fixed question set. Cross-round comparison uses only the fixed set.
