# 8. Single writer and coordination

Status: public draft (Phase 1 shared boundary)

Back to [integration](README.md)

## The idea

One agent is the **sole writer** to the notes store; every other agent submits proposals. A single local model serves one request at a time, so define a **queue**. Inter-agent messages follow written contracts (fields, size, who may send what).

## Phase 1: one writer per path, checked automatically

- **Ownership map.** [contracts/write-ownership.v1.json](../../contracts/write-ownership.v1.json) gives every logical path exactly one writer (`owner`, `librarian`, or the `bot` itself). The table is in [5](05-knowledge-tiers.md#write-ownership-per-path-phase-1). The same file is pinned in ShadowClone.
- **No-concurrent-writer check.** `tools/contracts_check.py` (run by the pre-commit hook and the tests in both repos) fails when two map entries name the same path, when nested paths have different writers, or when a placeholder other than `<bot_id>` appears. With `--skills-dir` it also fails when a folder of Tier 1 notes shows more than one `writer`, or a writer other than the folder's owner.
- **What it is not.** It is a static check of declared ownership and of what landed on disk. It is not a runtime lock: two processes could still race on a write. A runtime lock (lock file or queue) is a later item and is flagged for the owner.

## How it maps to this method

- Matches [write discipline](../vault-write-discipline.md): backup, stage, hash compare, write only the intended files.
- The keeper agent already orders campaigns and checks file-disjointness; the single writer is the same idea applied to every write.
- Proposals follow [flags and options](../flags-and-options.md) for Tier 2 items (see [5](05-knowledge-tiers.md)).

## Open questions

- Is the single writer the keeper agent or a separate local agent? *(The map names the role `librarian`; who fills it is open.)*
- Queue order: priority, arrival, or class risk?
- What happens to proposals when the writer is down: wait, or fail closed?
