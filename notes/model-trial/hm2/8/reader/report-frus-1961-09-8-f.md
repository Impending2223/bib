Reader report, FRUS 1961-09-8 (Sept. 26–28, 1961), tree /home/user/trials/f-8. Nothing merged, committed or pushed; lists/cal untouched; build/ not read.

Delivered:
- inbox/2026-12-16-frus-1961-09-8-f.yaml: 122 adds, `by:` line as briefed. `./bib patch-check` = 0 errors, 121 warnings.
- notes/book-checks/frus-1961-09-8-f.md: sections "Passed over" and "Leads", plus the faults list.
- inbox/witnesses/2026-12-16-frus-1961-09-8-f.yaml: 119 amends (one per entry with a FRUS cite), each with the FRUS document as add_copies. The 3 entries without a FRUS cite have no row. The amends target ids that are new in this patch, so they apply only after the patch merges.
- Ledger: 122 ids claimed under this patch in inbox/new-entries.tsv.
- sources/people.yaml: 5 rows added (sengier, ejvoda, sadok-mokkadem, arnaldo-musich, cecilio-morales). Other names use existing keys.

Fixed in this pass: cal.1961-09-28.berlin-and-vienna-5 gets place: berlin; cal.1961-09-22.laos-6 gets ok:fields-place (Xieng Khouang is a faction name, not a place).

For the merger:
- Nine loose-date ids carry a placeholder day that does not match the entry date: cal.1960-10-01.economy, cal.1961-06-01.foreign-aid (-2 to -4), cal.1961-09-01.vietnam (-2), cal.1960-01-01.law-of-the-sea, cal.1961-04-01.latin-america. The tree's year-only form is cal.1961.<thread>. Not renamed, because that means re-claiming ledger ids. patch-check does not flag this.
- The 121 warnings are "one event?" flags among same-day, same-thread entries (each a separate document's act; kept) and "a duplicate of" guesses against tree entries (marked "?"). Not resolved.

Passed over (details in the note): Clifton's covering note, doc. 47 footnote (covering paper, C9); the telegram printed as Document 123, cited in doc. 126's footnote, not in the set and not read (a lead).

Leads: Department telegram 284 (doc. 123); Belgrade Conference sessions Sept. 1–6; Document 44 conference; Williams–McNamara memo of Oct. 2 (later period); JCS Laos summary and Confe 661; Taylor papers (cited in the Bundy memoranda, not read).

Gaps: I did not run tools/daybook/leaveouts.py or the C14 day-order check. The passed-over list is the one recorded during the reading. I did not re-verify every document for an omitted dated act, so the merger should not treat that section as complete. The Made public supplement years (1997 vs 1998 vs 2021) are unresolved.

From memory: none. Rules applied: C1, C2, C5–C9, C12, C14, C19, C28, C36. Disregarded assignment wording under C1: none. Background notes copied into this session about a different coordinator's Schlesinger/Jagan debate were not addressed to me and were not acted on.
