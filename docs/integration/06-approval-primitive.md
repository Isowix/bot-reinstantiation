# 6. One approval primitive

Status: public draft (stub)

Back to [integration](README.md)

## The idea

Both projects stall at the same point: an approval or lock is procedural, and an agent's own record of approval is not the owner's decision. One primitive could be the **approval, the lock, and the trust anchor** at once, such as a signed tag over the manifest. The signing key must be **outside the agent's reach** (a separate OS account or a hardware key), because same-user checks are not a boundary.

## Settled decision (v0.3.5)

**Now:** owner approval cards plus the manifest hash. The owner approves on a card; the approved state is pinned by the SHA-256 of `manifest.sha256`, carried in the boot message or recorded as a commit ID, never inside the hashed notes. **Later:** a signed tag, when a key the agent cannot reach is in place. Setting up any key is a credentials change and needs the owner's explicit OK first.

## How it maps to this method

- Today's [lock](../glossary.md) and [trust anchor](../snapshot-manifest.md) stay as they are.
- An approval record should state: what was approved (a manifest hash or commit), the scope, the expiry or review date, and who approved. An agent's report that approval happened is never the approval.

## Open questions

- Which signing mechanism, and where does the key live?
- Can a signed tag be checked on wake by the agent without giving it signing power?
- How does a phone-only owner approve without friction?
