# Provenance handoffs

Status: public draft (research and documentation)

A Handoff says what is true right now: which run finished, which file holds the
current answer, what a thread waits on. Those statements go stale quietly. A
provenance claim ties one statement to the file it came from and that file's
digest, so the next wake can tell a still-true claim from a stale one without
re-reading every source.

Contract: [`contracts/provenance.v1.json`](../contracts/provenance.v1.json),
shared byte-for-byte with the runtime project. Code: [`tools/provenance.py`](../tools/provenance.py).

## Format

Put claims in a fenced block with the info string `provenance`, one JSON object
per line, usually under a `## Provenance` heading in the Handoff:

````markdown
```provenance
{"claim": "Run TEST61 finished at step 400", "source": "logs/2026-12-01-test61.md", "run_id": "TEST61", "sha256": "<64 hex of that file>", "retrieved_at": "2026-12-01T15:00:00Z", "expires": null}
```
````

| Field | Rule |
|---|---|
| `claim` | One line, 1-500 characters. A statement, never an instruction. |
| `source` | Relative POSIX path exactly as listed in `manifest.sha256`. No `..`, no private path. |
| `run_id` | `null`, or the runtime's run id when the claim comes from a run export. |
| `sha256` | Digest of the source file when the claim was made (lowercase hex). |
| `retrieved_at` | UTC `YYYY-MM-DDTHH:MM:SSZ`. |
| `expires` | `null`, or a later UTC time after which the claim must be re-checked. |

Keys are exactly these six. Anything else makes the block malformed.

## Check

```bash
python3 tools/contracts_check.py --provenance bots/<bot_id>/handoff.md \
  --manifest manifest.sha256 [--notes-root .] [--now 2026-12-04T22:00:00Z]
```

Each claim gets one status; the claim text is never printed.

| Status | Meaning | What the wake does |
|---|---|---|
| `fresh` | The manifest lists the source with the same digest (and the file matches, with `--notes-root`), not expired. | Use it. |
| `unknown_source` | The source is not in the manifest, or is a private path. | Treat as unverified; say so. |
| `stale` | The manifest lists a different digest. | Re-read the source, then rewrite or drop the claim. |
| `file_mismatch` | The file on disk differs from the manifest. | The snapshot is inconsistent; stop and report (full verification tier). |
| `expired` | Past `expires`. | Re-check before relying on it. |
| `future_dated` | `retrieved_at` is later than now (5-minute skew allowed). | Treat as unverified. |

Exit codes: 0 every claim fresh, 1 at least one not fresh, 2 malformed.

## Rules

- A claim never overrides the Soul, Corrections or the owner.
- The digest in a claim is a freshness check, not a trust anchor. The snapshot
  is still verified against the anchor in the boot message first
  ([snapshot manifest](snapshot-manifest.md)); a claim is only judged against a
  manifest that already verified.
- A non-fresh claim is not repeated as fact in the next Handoff. Re-check it or
  drop it.
- Claims from the runtime project come from an export verified against an
  outside digest (`shadowclone claims --expect-manifest-sha256`), so `run_id`
  and `sha256` point at a file the runtime hashed itself.
- Provenance blocks count toward the Handoff ceiling in
  [wake budgets and tiers](wake-budgets-and-tiers.md). Keep only claims the
  next wake needs.
