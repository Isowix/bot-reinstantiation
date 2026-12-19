# Prior attempts

Status: reviewed by owner 2026-11-30

This method is not the first attempt to reduce usage on a long-running cloud agent. This note records an earlier approach, what it actually built, what it measured, and how it relates to reinstantiation. It does not invent a usage saving.

## The earlier approach

The earlier project began as a **plan for a local specialist roster**. Routine work would run on the owner's hardware against a local model. Each specialist would have its own notes, skills, and tools. When a specialist hit a gap in context, instructions, or confidence, it would not guess. It would send the cloud agent a compact **escalation packet** (the goal, what was tried, and what failed). The answer would be written back into that specialist's skills and notes so the same gap would not be escalated twice.

The usage problem it attacked was the cost of sending ordinary work, and repeated questions, to the cloud agent. The intended saving was fewer cloud wakes, not a shorter cloud-agent transcript.

A first milestone was later started on a side branch and opened as a pull request. That pull request was **merged onto the default branch on 2026-11-30**. The work is still **not deployed**. The milestone is much narrower than the roster plan: one headless, **read-only evidence assistant**. It checks the shape of a presented spec, reads existing files through an allowlist, and returns three drafts in one result — an evidence packet, an escalation packet, and a draft note. Conflicts are recorded and not resolved. A numerical fit is not treated as physical acceptance. The assistant does not choose the next test, change acceptance, or promote a result into a design constraint.

On the evidence path, a model reference may be stored in config but is **not called**. Escalation packets are **stored and not sent**. Skills and notes-store writes are off. Live transport, shell, and URL fetch are off. Same-user in-process checks are not claimed to be an operating-system sandbox.

The default branch now also holds work that landed after that first milestone:

- A Phase 0 **read-only tool menu** and an offline **menu benchmark**: four tools, and 25 synthetic cases in sets A–D. The four tool identifiers are asserted in `tests/test_menu.py` (`test_menu_is_closed_and_read_only`). The case count is the length of the `cases` array in `fixtures/menu/prompts.json`. `docs/phase0-gate.md` records the menu, synthetic sets A–D, the no-model control, and manual entry as built.
- A **no-model control** that plays the owner's manual picks from the grader-held answers, through the same validator and grader a model pick would use. `tests/test_menu.py` (`ControlTests.test_manual_control_matches_every_answer`) asserts that the number of passed cases equals the number of cases, and that the control's `all_passed` flag is true. Combined with the 25 cases above, that is 25/25. The same file records that the control opens no network socket and starts no subprocess (`test_control_makes_no_network_or_subprocess_call`).
- An **offline fake-model runner** for the same menu cases (`tests/test_menu_runner.py`). Replies come from deterministic fake models in process. That runner has no network transport.
- A **guarded real-model client** for the menu benchmark (`synthetic_model/menu_client.py`). It is built and tested only against a fake local HTTP server (`tests/test_menu_client.py`). A live call is refused unless the operator also passes `--confirm-live-call`. That live menu batch has not been run.
- **Leak guards**: a tracked-content checker (`tools/leak_check.py`) with git hooks for pre-commit and commit-msg, and a commit-range scan (`--range`).
- **Shared contracts** from Phase 1 of a joint upgrade plan: a `contracts/` folder, a shared redaction contract, a `manifest.sha256` format, and single-writer rules. See [How it relates to this method](#how-it-relates-to-this-method).

The long-term roster, the local-model loop, and write-back into skills were **not built**. Model server, weights, and harness remain unchosen in the first-milestone docs. The original plan's "no container runtime" line was later marked superseded; a container runtime is deferred and is not installed in that tree.

## What it recorded

No usage, cost, or per-wake figures appear in the plan or the first-milestone documentation, and none have been added since the first milestone merged. A live model-quality batch, and a live menu-benchmark batch against a real model, are explicitly recorded as **not run** (`docs/quality-batch.md`, section "Not run"; `docs/synthetic-model-draft.md`). Do not treat the test counts below as a usage saving.

The default branch's offline unit discovery is recorded as:

- `docs/quality-batch-test-log.txt`: `Ran 118 tests in 0.190s`, then `OK`.
- The per-module counts in `docs/quality-batch.md` (section "Offline counts") list every named module as passed, with 0 failed, 0 errors, and 0 skipped, including a milestone suite of 23 ran and 23 passed, and `tests/test_model_draft.py` as ran=6 passed=6.

The README states that `unittest discover` does **not** run the adversarial or recheck scripts. Those unedited results are pinned on the default branch in `tests/known_failures/KNOWN-FAILURES.md`:

- Original adversarial, unedited: ran 50, including 2 skipped; remaining failures F08, F10, and F15.
- Prior recheck, unedited: ran 33; remaining error V08b; V05b fails because it still expects the cached status word `finished`.
- A later independent recheck script: ran 41, with six failures (L01, L02, L04, L05, L06, and P14).
- Passing suites recorded there: milestone (23), the edited in-tree recheck (41), a later recheck (27), fourth-pass (5), and packet-integrity (5).
- Eleven pinned legacy failures, in three suites, are listed as listed exceptions in that file and in `docs/phase0-gate.md`.

A later isolated install of the review suites, and a live quality-batch against a model server, are documented as **not run**.

## Status and limits

- The default branch now holds the read-only evidence assistant, the Phase 0 menu benchmark, the offline fake-model runner, the guarded real-model client, the leak guards, and the Phase 1 shared contracts. The long-term roster is still unbuilt, and the work is not deployed.
- The evidence path does not call a model. The guarded client has not been called live. Neither path has started the planned reduction in cloud-agent usage, and no usage saving has been measured.
- `docs/phase0-gate.md` records contract definitions as still pending owner approval, and parser-coverage gaps as still remaining. The eleven pinned legacy failures above are listed exceptions, not a silent pass.
- Incomplete, conflicting, or stale evidence is a failed run, not a completed one. Replay re-reads the files; if they differ, the result is stale and is not success.
- Native Windows import of the reader is documented as failing (it depends on Linux file-control interfaces). A Windows-subsystem install of the review suites was not run.
- Approval rows written by the process are observations, not a person's grant. There is no approval authority and no trust root in that milestone.
- Secret redaction uses a shared contract of generic patterns, plus a git-ignored private terms file that is not part of the published tree. It is not every possible secret. Human notes are copied verbatim and are not redacted.

## How it relates to this method

The two approaches attack **different mechanisms** of usage, and they can sit beside each other.

- The earlier approach tries to keep ordinary work **off** the cloud agent, by running specialists locally and escalating only gaps.
- Reinstantiation stays on the cloud-agent platform and tries to stop a **long transcript** from being reprocessed, and from drifting, by proving identity documents and handing work to a fresh candidate. See [concept](concept.md).

They overlap in discipline more than in mechanism: do not guess; record a gap as a structured packet rather than an informal chat; write back only what the owner accepts; fail closed when evidence is incomplete; keep hashes and manifests outside self-referential notes; treat model output as untrusted; do not invent a saving.

Reinstantiation does not replace a local roster, and a local roster does not shrink a cloud-agent log by itself.

The two repositories remain **separate codebases**. This repository does not merge, vendor, or depend on that earlier tree. They now share a thin contract boundary: a `contracts/` folder, a shared redaction contract, a `manifest.sha256` format, and single-writer rules. On the earlier project's default branch those files live in `contracts/` (described in `contracts/README.md`). This repository recorded the same interoperation as stub pages under [`docs/integration/`](integration/README.md) (see v0.3.5 in the [changelog](../CHANGELOG.md)). The same contracts now live under `contracts/` on this repository's default branch, as Phase 1 of a joint upgrade plan. Equality is by byte-identical files and shared pins, not by merging the trees.

Ideas from the earlier work that are worth considering here, without importing that tree:

- A compact escalation packet with a fixed shape (goal, attempts, failure, what is needed), stored first and sent only when that is the approved path.
- Mandatory write-back of a resolved gap into the lasting notes, so the same question is not raised twice. In this method, that write-back is an owner-approved Soul, Handoff, or Corrections edit, not automatic training. See [flags and options](flags-and-options.md) and the glossary entry for training in this method, in [glossary](glossary.md).
- Keep "the files were consistent" separate from "the work succeeded" and from "the result is accepted." Reinstantiation already separates cost from drift; the same care applies to exam scores and to apprenticeship claims.
- An incomplete or stale packet is a failure, not a soft pass.

## Related

- [Concept](concept.md)
- [Pacing and usage](pacing-and-usage.md)
- [DATA.md](../DATA.md)
- [Integration stubs](integration/README.md)
