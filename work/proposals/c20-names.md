# C20 and C13: every person the line names, named and tagged

For the owner, Dec. 20, 2026, from the queue session. Sent to the workspace reorganization session for its view.

## The issue

People the calendar's lines name go untagged and off the "Names:" line, so they get no name entry. The owner calls it "our general problem of under-naming." Three cases the owner found on the site:

- `cal.1960-01-23.europe-and-the-alliance-france-2`: the line names "Admiral Barjot" and "Admiral Ortoli" (FRUS 1958–60, VII, pt. 1, doc. 250, nn.7, 8: Admiral Pierre Barjot, Naval Deputy, Allied Command Europe; Vice Admiral Paul A. Ortoli). Neither was tagged; neither had a name entry. The session has since added register rows and tags.
- `cal.1960-01-23.democratic-party`: the line says "by Schlesinger's journal," of a dinner Schlesinger attended. He was not tagged; the session has since tagged him. Harriman, in his dinner clothes that afternoon, is in the note but not the line, so nothing names him.
- `cal.1960-01.congress`: twelve senators lost a conference vote 51 to 12. The minutes attach no roll, and no one has looked for the names. A reading for them is queued.

Why it happens. The rules disagree:
- C13's tags field already says "`name:<key>` for every person the entry names", and "A person with no row in `sources/people.yaml` gets one, added by whoever tags the person, without asking leave."
- C20 says "'Names:' lists every person in `c` with a name entry." A reader can take "with a name entry" as leave to pass over anyone who has none, as happened with Barjot and Ortoli. The register only grows from people readers choose to name.
- C13 also leaves untagged "an author named only as the source of an account." That reaches a diarist present at what he records, as Schlesinger was at the dinner.
- C18 already asks that "who took part" and "a list of those present" go into `c`, with each person added tagged. That part is a matter of applying the rule, not changing it.

The check does not catch it either: `[name-untagged]` (940 warnings now) sees only a person with a name entry written out whole, never a bare surname ("Schlesinger's") or a person with none ("Admiral Barjot"). An Opus job is widening it now (branch `claude/names-untagged-wider`), as warnings.

## The owner's words (Dec. 20, 2026, in order)

1. "Claude, do you know why Barjot and Ortoli were not given name tags here? (This seems indicative to me of our general problem of under-naming.)"
2. "A different, less pressing question: Why was Schlesinger not tagged here? Or some of the names in the citation block I take as attendees? I would like to name the name figures we know to have been in attendance, if at all practicable."
3. (On the twelve:) "Could we not name the twelve in the minority, either in the line or the note? The count seems small enough to make naming the individuals worthwhile."
4. "Take the fixes, the code jobs, and the reading jobs. Prepare a C20 proposal to the workplace reorganization session, with a statement of the issue we've found that we mean it to address, and tell it to answer the questions we've asked about our other rule proposals."

## The proposal

**C20 [97c4].** For

> "Names:" lists every person in `c` with a name entry, by surname

read

> "Names:" lists every person `c` names, by surname, each tagged, and one with no name entry given a register row (C13)

**C13 [0e49], the tags field.** For

> an author named only as the source of an account

read

> an author named only as the source of an account of what he did not witness

Together they add 80 bytes or so; `rules/content.md` has 102 to spare under its limit. If the languages file (`work/proposals/languages-rules.md`, the workspace session's) goes first, there is room to spare. Same commit: `./bib rules stamp`, then `./bib rules`. Under S16 it goes to main alone, in its own pull request, ahead of the data.

**Carrying it out:**
- The widened `[name-untagged]` (the Opus job above) finds the omissions, as warnings.
- Readers fix them as they read; a script may add the tags where the check is sure.
- The register rows come with the tags.
- The reading of the twelve and of the dinner's company is queued.
