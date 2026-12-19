# Step 1 — Pick the subject

Status: public draft (research and documentation)

Parent index: [Protocol](../protocol.md) · Template: [ledger-template.md](../../templates/ledger-template.md)

## Purpose

Choose which agent this campaign will prove. Confirm it is next in the recorded campaign order (or that the owner has overridden that order), and that it is **file-disjoint** from any campaign already in flight.

## Inputs

- The current roster of agents, and whether each already has a Soul (draft or locked).
- The [campaign ledger](../../templates/ledger-template.md): the current order, the reason for that order, and any owner override.
- For every campaign already in flight, the list of files it uses: Soul, Handoff, shared skills, snapshot, and manifest.
- The owner's direction, if the owner is choosing or overriding the subject now.

## Exact procedure

1. Name the subject agent. Use the name the owner uses for that agent.
2. Read the campaign ledger. The **keeper agent** decides the order of waiting campaigns; the **owner can override at any time**. If this subject is not next, stop unless the owner has overridden the order. Record the current order and the reason (including an override, if any) in the ledger.
3. Confirm there is no other open reinstantiation campaign on the **same agent**.
4. If any other campaign is already in flight, run the **file-disjointness check** before starting this one. List this campaign's Soul, Handoff, shared skills, snapshot, and manifest, and compare each class to every in-flight campaign. Two campaigns may run concurrently **only if they share no files** in those five classes. If any file is shared, do not start the second campaign; it waits. Record the check in the ledger.
5. Locate the existing Soul draft or locked Soul, the Handoff, Corrections, and any template version the campaign will use.
6. Tell the owner the proposed subject, the recorded order, and the disjointness result, and wait for confirmation before evaluating.
7. If, after a second campaign has started, overlap appears mid-run (a shared Soul, Handoff, shared skill, snapshot, or manifest), **the later campaign pauses** until the overlap is removed or the earlier campaign ends. Record the pause and the overlapping files in the ledger.

## Outputs and artifacts

- A named subject, recorded in the campaign notes and in the ledger.
- The current campaign order and the reason for it, recorded in the ledger.
- If a second campaign is starting, a completed file-disjointness check in the ledger.
- A short list of the source documents that step 2 will read.

## Checks and gates

- The owner has confirmed the subject.
- The order and the reason are recorded in the ledger.
- If another campaign is in flight, the file-disjointness check has passed, or this campaign is waiting.
- The campaign will not treat a test copy as the live agent, and will not rename the live agent in this step.

## Who decides

The owner picks the subject, or confirms a proposed subject, and may override the campaign order at any time. The keeper agent decides the order of waiting campaigns when the owner has not overridden it. The maintainer does not start step 2 unprompted on a new agent.

## Failure modes

- Starting two campaigns that share a Soul, a Handoff, a shared skill, a snapshot, or a manifest, so hashes and snapshots fight.
- Finding mid-run overlap and continuing the later campaign instead of pausing it.
- Picking "all agents" as one subject, and producing a review no one can finish carefully.
- Beginning evaluation on a live chat without having named a test-copy campaign, so later steps blur into the live agent.

## Lessons learned

- One subject, one campaign on that subject. A second campaign, on a different subject, may run at the same time only when the file-disjointness check has passed.
- Naming the test copy happens in step 4. This step only names the subject.

## Settled decisions

<a id="open-questions"></a>
<a id="settled-decisions"></a>

The owner settled these in v0.3.2. They are no longer open questions in this step.

- **Concurrent campaigns.** Two reinstantiation campaigns may run concurrently only if they share no files: Soul, Handoff, shared skills, snapshot, or manifest. Complete the file-disjointness check before starting a second campaign. If overlap appears mid-run, the later campaign pauses.
- **Campaign order.** The keeper agent decides the order of waiting campaigns. The owner can override that order at any time. Record the order and the reason in the [campaign ledger](../../templates/ledger-template.md).
