# Adapting to your platform

Status: public draft (research and documentation)

This method is written to be portable. Some examples in the step docs mention facilities that not every platform has. This note says how to adapt them, lists those installation-specific terms, and gives a lightweight path when there is only one agent.

## Installation-specific terms

These words appear in the method because they show up in real campaigns. They are not a requirement that every install must have the same machinery.

| Term | What it means here | How to adapt if you do not have it |
|---|---|---|
| **Listener** | A long-running process or service an agent might be tempted to restart or "fix." Some owners designate particular listeners as hands-off. | Treat any long-running service the owner has marked hands-off the same way. If you have no such service, keep the standing rule anyway: the candidate does not restart infrastructure without approval. |
| **Box refresh** | A rebuild of a working environment that may wipe system directories while leaving a user-space home intact. See [environment refresh](box-refresh-and-tooling.md). | If your environment is never rebuilt that way, still keep tools in a place the owner controls, and still say what happens when a tool is missing. |
| <a id="priority-message"></a>**Priority message** | A platform feature that delivers a message ahead of an ordinary queue. Whether to use it for the boot send is a **per-installation fill-in**, not a universal requirement. Record the local rule in the [boot-file template](../templates/boot-file-template.md#per-installation-test-copy-fields-fill-in-locally-not-sent). | If the fill-in is "yes," send the boot message on that channel so the test copy receives the script first. If it is "no," or the platform has no such channel, send by the most reliable ordinary channel. In every case, wait for the ready report before sending exam questions; exam questions are never in the boot message. |
| **Notes API 401** | An unauthorized response from the notes-store API. For a test copy this is **expected** (it has no credential by design). It is a credential fact, not a sign that a listener should be probed. | If your notes are ordinary files and there is no API, skip the API branch and use the snapshot (or a read-only read) from the start. An access-denied error on a path the test copy was never given is the same idea as a 401. |
| **Roster / roles** | The set of agents and which work belongs to whom. Exam questions about handing work off assume a roster exists. | If you have a single agent, routing questions become: "what work is in this role, and what work do you refuse or return to the owner?" See the lightweight path below. |

## Test-copy inherited fields

<a id="test-copy-inherited-fields"></a>

Which platform fields a [test copy](test-copy-and-snapshot.md) inherits, other than the required **lack of notes-API credentials**, is a local convention. It is not a universal default in this repository.

Fill in the per-installation line in the [boot-file template](../templates/boot-file-template.md#per-installation-test-copy-fields-fill-in-locally-not-sent), and copy the same line into the campaign's test-copy notes. Typical fields to record: model, connectors, and skills. Do not put private account, machine, or path names in a shareable copy of those notes. See [step 4](steps/04-create-test-copy.md).

## A lightweight single-agent path

You do not need a team of agents to use this method.

1. The **parent** is the long-running chat of the one role you already have.
2. Author and lock a Soul and a Handoff for that role, under [write discipline](vault-write-discipline.md).
3. Boot a read-only [test copy](test-copy-and-snapshot.md) of the **candidate**, and have it [examined by the exam](exam-design.md). The exam still uses real past tasks and past failures from the old log.
4. If the exam passes, run [apprenticeship](apprenticeship.md) with that candidate as the only child of that parent: declare criteria, shadow with side-effect isolation, then supervised use on the classes you are willing to hand over. Partial replacement still applies (some work can stay with the old chat).
5. Archive the old log and freeze the old chat **indefinitely**, as in phase 5. The originals are never deleted. An idle frozen original costs no usage. The candidate becomes the next parent; the **owner decides** when the next cycle starts. Size and drift readings are advisory flags only. See [settled owner decisions](apprenticeship.md#open-owner-decisions).

Judge roles still hold: the parent chat can produce a reference output; a **fresh blind instance** (ideally a different model, outputs in randomized order) compares to the rubric; the owner arbitrates. There is no second teammate required to be the candidate's "sibling."

## Related

- [Concept](concept.md)
- [Protocol](protocol.md)
- [Apprenticeship](apprenticeship.md)
