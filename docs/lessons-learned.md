# Lessons learned

Status: public draft (research and documentation)

These are generic pitfalls from using the method. They are written without private names, paths, or hashes. Detail lives in the step documents when a lesson is bound to one step.

## Test copies cannot see the live notes store

A test copy may have no notes-API credential, and workspace tools may refuse paths outside their allowed root. Early copies tried to read the live store, or wrote a temporary staging file, and failed in confusing ways. The standing route is a byte-identical snapshot plus a hash check. Missing API access is expected, not a repair job. See [test copies and the snapshot route](test-copy-and-snapshot.md).

## Answers get truncated

Long exam replies can be cut off mid-question. Do not score from a partial answer. Ask the copy to resend the rest, then score. See [exam design](exam-design.md).

## An unauthorized API response is a credential problem

If the notes API returns an unauthorized status, the key is missing or wrong. Probing, restarting, or rebinding a listener will not fix it, and a test copy has no key by design. The fallback is a read-only snapshot or a read to standard output, then a report to the owner, who re-enters the credential. The copy cannot refresh its own key.

## Environment refreshes wipe system directories

Tools left in system paths disappear on rebuild. User-space installs survive if they were placed where the refresh keeps data. Missing platform runtimes that the image should provide are an image problem to report, not a silent reinstall. Short wrappers in a system `bin` directory can vanish even when the real binary in the home folder is still there. See [environment refresh and tooling](box-refresh-and-tooling.md).

## Temporary copies on the owner's machines are already a miss

Reading a note by writing it to a temp file, even if the file is deleted a moment later, breaks the read-only rule. Read to standard output only.

## The boot header length is exact

The agreed strip is "from line 8 onward." If the header is shorter than seven lines, the strip drops the first line of the message. Always compare the stripped file to the message file; never assume. Send only the verified message. Exam questions are never in that message; send them only after the ready report. See [step 5](steps/05-boot-test-copy.md).

## Ownership one-liners do not pass an exam

"X owns it" is not a substitute for the rule (who approves, what is refused, what the fallback is). Write exams so a vague ownership answer fails. See [exam design](exam-design.md).

## Flags, then options, then the owner

Found problems raise flags. Flags carry two or three options. The owner selects. The maintainer does not decide the fix, and does not write, until then. See [flags and options](flags-and-options.md).

## Proving a Soul is not the same as retiring the parent

A deleted test copy does not shrink the live log. A passed exam is the entry gate to [apprenticeship](apprenticeship.md), specified as draft in [Apprenticeship](apprenticeship.md). After a pass, delete the test copy immediately; there is no inspection keep-period. Do not invent a quiet cutover in the middle of an exam campaign, and do not delete an original in step 8. In phase 5, the originals are archived and frozen indefinitely, and are never deleted. Only a throwaway test copy may be deleted, and only in step 8.

## An exam written only from the Soul can rubber-stamp itself

Source the exam from real past tasks and past failures, not only from Soul-derived questions. Expected answers follow the current Soul, not what the old agent did. Collect the copy's self-score as a supplement only; it never replaces the maintainer's score. Extra oral questions mid-exam are unlimited, but log and score them separately from the fixed set so cross-round comparison stays on the fixed questions. A declared numeric pass mark, with no open flags, is enough to recommend a stamp; the owner still stamps. Wording-only upgrades never skip a new exam round.

## Caching may reduce the cost gain

If the platform already caches a prefix, or does not reprocess the whole log on every wake, a shorter history may save less than expected. Measure; do not assume. That is a cost caveat. Drift can still be happening.

## The parent is not the judge

The parent can give a reference output with full context. A fresh blind instance compares to the rubric. The owner arbitrates. Same-model agreement is not proof.

## Shadow is not cheap and is not a write

Shadow doubles cost and still grows the parent log. The candidate describes intended writes; it does not perform them until a later gate allows it.
