# 7. Claims as records

Status: public draft (stub)

Back to [integration](README.md)

## The idea

Write Handoff statements as records: `{claim, source, hash, retrieved_at, expires}`. A claim with a conflicting source keeps its value empty rather than guessing. Then "verify on wake" becomes executable: re-read the source, compare the hash, and flag a stale or changed claim.

## How it maps to this method

- Extends [verify Handoff claims on wake](../soul-vs-handoff.md#verify-handoff-claims-on-wake).
- A local runtime's evidence reader may already record provenance per artifact (node, relative path, SHA-256, retrieval time); reuse that shape.
- Secrets are never claims. A record says where a credential lives, never its value.

## Open questions

- Which Handoff sections become records, and which stay prose?
- Default expiry per claim type?
- Does a stale claim block the wake, or only raise a flag?
