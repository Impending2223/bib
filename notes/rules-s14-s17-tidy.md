# S14 and S17: the wording to commit once `./bib tidy` is on `main`

From the rules session, Dec. 29, 2026, on the owner's ruling ("Yes to your script timing recommendation.", Dec. 29, about 9:05 p.m., in `rules/owner-words/2026-12.md` with pull request #309). To be committed in a pull request of its own, right after the calendar fixes are on `main`, not before: it names a command `main` does not have yet. Then `./bib rules stamp`, `./bib rules`, and this file deleted.

**S14 [f9af], added at the end:** "The permanent cleanup scripts run together by `./bib tidy`. What needs only an entry's own words is also done as the entry is written or merged. All of them run over the whole calendar before every pull request that changes entries, or a register or table they read. A script joins the command, or changes what it writes, only after a sample of its changes is read, and only if nobody need look over what it writes; where someone must, it is an error or a suggestion in `./bib patch-check` instead. A one-time repair stays out."

**S17 [15e9]:** after "in this order:" add "`./bib tidy`, committing what it writes;", and "The pull request is made only when all four pass." becomes "The pull request is made only when all pass."
