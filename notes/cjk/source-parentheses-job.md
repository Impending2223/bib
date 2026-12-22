# The source in a *Cankao xiaoxi* or FBIS cite: what the code must do

For the queue's item "Warnings for C25 and C27". Reported by the rules session, Dec. 22, 2026, from trials of `claims.mechanical` on made-up notes; not yet checked by the queue session.

- `./bib patch-check` warns on a *Cankao xiaoxi* cite with no source in parentheses. The parenthesis may follow the item's title, not the page: look for it within the item, up to the semicolon or full stop. `./bib check` does not take the warning up: the older cites are not being filled in.
- `./bib patch-check` warns where words going into a line name the author or title of the work cited for them, unless that person is tagged on the entry (C27).
- The claim map, `tools/bib/claims.py`:
  - Two cites of one page, "(AFP)" and "(UPI)", give one row, by the page's address. They must stay two.
  - "[[w.x]], 123 (AFP) (the meeting)", with no link, raises an error: `CARD_ITEM` allows only one parenthetical. Some notes already have two of other kinds ("106 (Mahoney's words) (cited by ...)").
  - With no link, "(AFP)" is read as a limit (`?`, not yet mapped). A source does not limit.
  - A cite whose page is linked is mapped to the whole line (`all`) whatever follows it, so a limit such as "(the meeting)" is not read.
  - Wanted: the source is recognized and does not limit; the limit after it does.
- Tests for each form.
