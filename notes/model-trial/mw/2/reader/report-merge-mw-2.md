Merge report (tree /home/user/trials/a-2; also in notes/book-checks/merge-frus-1961-09-2-a.md)

**Patches merged:** c first, then b. `./bib check` ends at 0 errors. I did not build, commit or push.

**c's merge was refused at first.** Six keys in sources/people.yaml were written twice, once by each run: lardner, stoops, burnstan, richard-collins, carlos-rafael-rodriguez and don-d-humphrey. I deleted the later copies and kept the accented "Rodríguez". The merge then went through.

**Entries:** c changed 82 entries at its merge. b changed 1.

**Duplicates:** the two merges flagged 139 entries.
- **Combined (47):** these were b entries telling acts c already had. I combined each into c's entry, because c's lines were the fuller ones. I worked into the kept line only what b adds:
  - the terms of the tin meeting of Sept. 1;
  - the King's absence (Sept. 5);
  - the satellites' 59 divisions;
  - the Intelligence Board's concurrence in NIE 14.2/42-61;
  - Thanat Khoman's remark of Sept. 4;
  - Spain's and Stoops's words at the Iran Task Force;
  - the Somali army commander's wish for arms "regardless of source";
  - Johnson's account of the Indonesia briefing.
- **Fact disagreement:** b has Thant briefing Yost on Sept. 6. c has Hammarskjöld, and I kept c's reading, since Hammarskjöld was Secretary-General until Sept. 18.
- **Kept distinct (92):** these were c's own same-day units or unrelated 1960-61 entries. I resolved each with `resolve --take keep`.

**Notes:** the join keeps both runs' cites. A few notes now repeat a document link or carry two "Check:" sentences. `cal.1961-09-06.cuba` also lists Rodriguez and Rodríguez in "Names:". These are left for an audit.

**Other fixes:** b's witness file used `form: document`, which isn't an allowed form, so I changed it to `original`. The runs' leads are copied to notes/leads.md. Neither run had press lines.

**Left for the session:** b's note has 24 leave-out lines marked "not entered in this pass". c's note has 1. I did not add them. Disregarded under C1: nothing.
