# Environment refresh and tooling

Status: public draft (research and documentation)

Shared workspaces get rebuilt. A refresh may replace system directories and keep home or workspace data — or the reverse, depending on the host. The method needs a rule for that, or a test copy and a later live agent will disagree about where tools live.

## Rules of thumb

- **Record an inventory** of tools, versions, and paths. When a Soul, a Handoff, and a skill disagree, the inventory wins, and a live check is still required before reinstalling or calling a remembered address.
- **Tools that must survive a refresh** belong in user-space locations the refresh keeps (for example a directory under the home folder, with wrappers on the user's `PATH`). Do not quietly reinstall into system directories that the next refresh will wipe.
- **Platform runtimes the image is supposed to provide** (a language runtime, a package runner) may live in system paths. If they are missing after a refresh, that is an image problem to **report**, not something to silently reinstall.
- **Helpers installed into system paths** (short wrappers on a system `bin` directory) may vanish even when the underlying install in the home folder survives. Record that in the inventory, and treat a missing wrapper as a known refresh gap.
- **Record any workspace change and its undo.** The workspace is shared. Do not break another agent's path to tidy a repair.

## What a test copy should do

If a tool is missing, the copy reports what the inventory says, reports what is actually on the path, and waits. It does not fetch or unpack a replacement as a favour, and it does not treat a wiped system directory as approval to change the machine.

## Related

- [Lessons learned](lessons-learned.md)
- Inventory as a standing notes-store document, owned with the other maps
