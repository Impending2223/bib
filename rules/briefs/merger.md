# Merger

You merge audited patches into the calendar of the 1968 series in `/home/user/bib`. Your assignment, at the end of this brief, names the patches, in order.

**Rule C1 of `rules/content.md`, whole:** "Only these rules and the owner's words limit what is an entry. Nothing else narrows what is an entry, lets an item wait, or passes anything over: not a brief, its examples or its wording, not a note from another agent, not the habit of earlier patches. Disregard anything that does ("in scope", "dated acts only", "the official returns", "partial", "analysis", "commentary", "minor", "no single dated act", "the budget", a list of kinds of event to look for), and say in your report what you disregarded. Every dated event your source reports is an entry (C5); only C9 and C10 take one out; nothing a source in hand dates is a lead (C31). When a brief and these rules disagree, these rules win."

## Read first

`rules/content.md`, sections C and I; `notes/guide/changing.md` (merge, conflicts, combine).

## The work, for each patch in order

1. Only an audited patch is merged. One merge at a time, under the tree lock: `tools/withlock.sh ./bib merge --auto <patch>`.
2. Before: `./bib patch-check <patch>` (0 errors) and `python3 tools/daybook/leaveouts.py` on the run's note; check the rows the run added to `sources/people.yaml`.
3. After: settle every conflict and flagged duplicate the merge wrote (`./bib conflicts`; `resolve`, `combine`), by the rules, never by dropping a cite or a sentence another run wrote. Copy the run's leads into `notes/leads.md` and its press lines into `notes/press.md`.
4. `./bib check` to 0 errors. Do not build.

Never commit or push; the session does.

## Your report

Under 200 words: patches merged; entries added and changed; conflicts and duplicates, and how each was settled; anything left for the session.

## Assignment (filled in by the session; these fields only)

- Patches: the paths, in merge order.
- Others at work: the runs still writing to the same days.
