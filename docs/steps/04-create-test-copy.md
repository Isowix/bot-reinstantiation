# Step 4 — Create a test copy

Status: public draft (research and documentation)

Parent index: [Protocol](../protocol.md) · Companion: [Test copies and the snapshot](../test-copy-and-snapshot.md)

## Purpose

Make a throwaway agent that can be booted from the locked Soul and examined without touching the live agent or the notes store.

## Inputs

- A locked Soul (step 3 is done).
- The agent's ordinary name, so the copy can be called `<Name> (test)`.
- The platform action used to create a new agent (not a rename of the live one).

## Exact procedure

1. Confirm step 3 is finished: snapshot refreshed, hashes recorded, owner knows a test copy is next.
2. If a test copy from an earlier round still exists, **retire it before creating the next round's copy**, unless the owner has asked for a side-by-side comparison. Record that retirement, or the owner's side-by-side request, in the campaign notes.
3. Create a **new** agent named `<Name> (test)`. Do not rename, copy-in-place, or reuse the live agent.
4. Do not attach notes-store API credentials to the test copy. The absence is deliberate. Other platform fields the copy inherits (model, connectors, skills, and anything else local) follow the per-installation fill-in in the [boot-file template](../../templates/boot-file-template.md#per-installation-test-copy-fields-fill-in-locally-not-sent) and the campaign's test-copy notes. See [adapting to your platform](../adapting-to-your-platform.md#test-copy-inherited-fields).
5. Do not create the agent "from" the header-bearing boot file. The boot message is sent in step 5.
6. Record the copy's identifier in the campaign notes, and state clearly that this copy is not the live agent.

## Outputs and artifacts

- A test copy, named and identified, with no notes-API key.
- A campaign note that the copy exists and is waiting to boot, including the filled-in inherited fields and whether a prior copy was retired or kept for a side-by-side comparison.

## Checks and gates

- The name includes `(test)`.
- The live agent still exists unchanged.
- The copy has not been given a notes-API secret.
- A prior-round test copy was retired, or the owner asked for a side-by-side comparison.
- Inherited platform fields are filled in for this installation (boot-file template and test-copy notes).
- The owner is aware the copy was created (this step is part of the already-approved campaign; do not hide a new live agent in it).

## Who decides

The owner approves running the campaign, which includes creating the test copy. The maintainer creates the copy as `<Name> (test)` and does not promote it.

## Failure modes

- Creating the copy before the lock, so it boots the wrong document.
- Attaching a real API key "so the exam is more realistic," which hides the designed 401 path and risks a write from a test copy.
- Reusing or confusing the live agent with the test copy.
- Leaving an old test copy from a prior round in place and booting the wrong one.

## Lessons learned

- Retire the old test copy before creating the next round's copy, unless the owner asks for a side-by-side comparison.
- A test copy without vault or notes-API access is not broken.
- Which other fields the copy inherits is a per-installation fill-in, not a universal default in this repository.

## Settled decisions

<a id="open-questions"></a>
<a id="settled-decisions"></a>

The owner settled these in v0.3.3. They are no longer open questions in this step.

- **Prior test copies.** Retire the old test copy before creating the next round's copy, unless the owner asks for a side-by-side comparison.
- **Inherited fields.** Which platform fields a test copy inherits, other than the required lack of notes-API credentials, is a per-installation fill-in in the [boot-file template](../../templates/boot-file-template.md#per-installation-test-copy-fields-fill-in-locally-not-sent) and the campaign's test-copy notes. See [adapting to your platform](../adapting-to-your-platform.md#test-copy-inherited-fields). Do not put private names in this repository.
