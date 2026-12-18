Reader report, trial tree /home/user/trials/n-8. I wrote a patch with 33 entries and one follows op. patch-check gives 0 errors and 47 warnings. The warnings are "one event?" and "duplicate?" flags among entries that are distinct (the individual IBRD loans, the Colombia and South Africa entries). Nothing was merged or committed, and the earlier -c patch is untouched.

Copy: sources/frus-text/1961-09.json.xz. Cited by document number, so there is no page offset. I read all 3 documents whole, with source notes and footnotes: IX 190 (Sept. 26), X-XII microfiche supp. 54 (Sept. 27) and XXI 387 (Sept. 28). No pages are left.

Cites held up (C29): the list's three suggested entries (cal.1961-09-26.economy and the two china-leadership entries) do not record doc. 190. No cite was made to them. Docs. 54 and 387 named none.

New entries by document:
- **IX 190:**
  - Britain's $1.5 billion IMF drawing, dated by the Aug. 15 issue.
  - Britain's balance-of-payments crisis (spring and summer 1961) and the United States' (fall 1960), both loosely dated.
  - Parts of the Dillon, Ball and Black remarks at Vienna that the earlier patch's lines omit.
  - 14 IBRD loans, one per country: the 8 power loans, British Guiana, Mexico, the Sudan, Japan steel, and the India and Pakistan development banks.
  - The record level of survey activity.
- **Supp. 54:**
  - Extremist and pro-Castro acts.
  - Congress's delay on the aid bill.
  - Colombia's planned elections of Mar. 1 and May 1962, each with "Check: that it took place as announced".
- **XXI 387:**
  - Embassy telegrams 161 (Aug. 29), 220 (Sept. 20) and 229-230 (Sept. 25), and Deptel 190 (Aug. 29), with `follows` on the last.
  - The Sept. 12 drafting and clearance of the telegram.
  - The aide-memoire's reading, as the Embassy reports it.
  - Louw's remark that no further IMF drawing may be needed.
  - South Africa's plan to buy military aircraft.

Fields left unset: place on the "by"-report entries and the Embassy telegrams, because the record gives none. Pretoria is only inferred, so those entries carry `ok:fields-place`. The two seasonal entries carry `ok:fields-at`. Order: only Deptel 190 after urtel 161 is shown.

Witnesses: the 3 documents are read. Not read, behind "To check:": issue 630 of Aug. 15 and Embassy telegrams 161, 220, 229 and 230. No new witnesses file and no rows added to sources/people.yaml. Wight, Martin, Brubeck and Fredericks are untagged, with names left as leads.

Passed over (C31), 3 rows only: the 1959 trade surplus and the 1957 deposing of Colombia's dictator (both outside the span), and the unprinted "articles on unrelated matters". leaveouts.py shows 0 lines.

Leads: first names and identities of the persons above, from Department of State lists.

Disregarded under C1: nothing in the brief or assignment narrowed the entries. I took the trial instruction (enter only acts the earlier patch lacks) as a rule against duplicating it, not as a limit on what counts as an entry.

Things to know:
- Because the earlier patch is unmerged, its ids are not links. In my notes I wrote them as bare ids, since a `[[id]]` to them fails patch-check. They should become links after the merge.
- Several of mine split what the earlier patch lumped, so a merge may flag them as duplicates to resolve with `keep`.
- Two earlier-patch lines may carry the same facts as mine. The Colombia entry cal.1961-09-27.latin-america-3 states the extremists' unrest briefly. The Louw entry cal.1961-09-06.africa covers part of the aide-memoire exchange.
- The 33 ids are claimed in the ledger under 2026-12-16-frus-1961-09-8-n.
- `./bib ledger add` took about a minute and a half for the 33 claims.

Files:
- /home/user/trials/n-8/inbox/2026-12-16-frus-1961-09-8-n.yaml
- /home/user/trials/n-8/notes/book-checks/frus-1961-09-8-n.md
