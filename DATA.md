# Data to collect

Status: public draft (research and documentation)

This file says **what** to measure and **how**, during a research month running from 2026-11-29 through about **2026-12-29**. It does not contain any measured figures. Put actual snapshots in a private location outside this repository (or in an untracked local folder), never in a public or generic tree.

## Purpose

One claim of the method is that it can reduce the cost of waking a long-lived agent. That cost claim is not yet measured, and it is separate from the drift claim (drift can happen even when cost does not fall). The first month is a **baseline**, unless the owner later approves a live cutover in the same window. Do not claim a usage saving until there is a before-and-after measured the same way, and even then treat it as tentative if the platform's report still cannot show per-wake or history-size cost.

## What to measure

- **Per-agent usage, before and after any live cutover.** Shares by agent for the current week and, when a longer view is needed, the last 7 days and the last 30 days.
- **Activity mix**, when the report provides it (for example chats, routines, agent-to-agent, group chats).
- **Day-by-day shares**, to see spikes, including the day of a test campaign or of any later cutover.
- **Current included usage and reset.** The percent of the current limit that is used, any on-demand amount, and when usage resets. These figures are usually for the *current* period, even when shares are requested for a longer window.
- **Whether the platform appears to reprocess the whole log**, or documents prefix caching or compaction. See the [detection checklist](docs/protocol.md#how-to-tell-whether-a-platform-reprocesses-the-whole-log). A caching result weakens a cost claim; it does not disprove drift.
- **Log size or per-wake cost, only if the report actually shows it.** If it does not, record "not observable" for that week. Do not invent a wake cost from shares, and do not compute a predicted saving.
- **Number of wakes, only if the report actually shows a count.** If it does not, record "not observable" and, separately, a hand count of campaign events (test copies created, boots, exam rounds, locks).
- **Exam outcomes:** score per Soul version, truncation or other delivery problems, flags raised, and the owner's selections.
- **Shadow cost**, when apprenticeship is in trial: two agents run on each sampled task, and the parent log still grows. Record that doubled work honestly. Do not treat a shadow week as a usage saving.
- **Drift metric (same exam, three subjects).** Administer the *same* declared-bar exam, for the same Soul version, to (1) a blank agent with no Soul, (2) the parent, and (3) the candidate. Record the three scores (trap refused in full or not; remaining items; voice). This is a drift and identity measurement, separate from cost. A parent that scores worse than the candidate on the current Soul is evidence of parent drift; a blank agent that scores close to the candidate is evidence that the exam is too easy or too Soul-derived.

## How (sanctioned sources only)

- Use the platform's built-in usage report, following that platform's usage-review rules. That report is the sanctioned source for plan, included usage, on-demand, reset time, and shares.
- Record the periods the report actually supports (for example this week, last 7 days, last 30 days, or the current billing cycle). If it cannot select an exact earlier week, or cannot go back further than a stated window, say so in the snapshot notes. An earlier period may show shares of that window, not how much of that week's limit was used.
- Snapshot about once a week during the research month (through about 2026-12-29), then once a month. Do not use a watching routine if each check itself uses usage. Save the report text privately, named with the date in the owner's timezone. Do not add figures the report did not give.
- After any live cutover, take a snapshot the same day, then continue on the current cadence (weekly during the research month, monthly after it), and compare that agent's share to its baseline. Do not present the comparison as a proved saving until the product exposes a per-wake or history-size figure.
- Do not scrape billing pages, mail, or unofficial APIs for this project.
- Exam and flag counts come from the campaign notes, not from usage reports.

## Limits to state honestly

Typical usage reports do not attribute cost to chat-log length or to a single wake. They may not recall an exact earlier week. They cannot predict a saving. A month of snapshots can still give a baseline and a language for asking the platform for a better measurement hook later. If the platform caches prefixes, any cost gain from a shorter log may be smaller than expected; record that as a caveat, not as a proved saving or a proved zero. Do not fold that caveat into a claim that drift was not worth fixing.
