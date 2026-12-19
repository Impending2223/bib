I finished the audit of `inbox/2026-12-16-frus-1961-09-8-m.yaml` in `/home/user/trials/m-8-y`. The mended patch passes `./bib patch-check` with 0 errors and 212 warnings. The warnings are "one event?"/"duplicate?" flags between the patch's own entries of a day, each a different act on its page, plus 15 place suggestions and two name-untagged warnings. Those two are for "Moore" and "Wood", whom the page does not identify among the register's several men of those names. `leaveouts.py` on the audit note prints 0 lines. I merged nothing, committed nothing and pushed nothing.

**Ops checked:** 124 (122 adds and 2 `primary` ops). The mended patch has 172 adds and 2 `add-words`:
- 92 of the reader's adds keep their ids.
- 30 are redated or rethreaded under new ids. I released and re-claimed them with `./bib ledger`.
- 50 adds are new.
- I struck the PFIAB `primary` op: it cites a note, VII–IX supp. 245 n.3, that does not exist.
- I turned the Jan. 5 `primary` op into an `add-words`.

**Faults by kind:**

| Rule | Fault | Count |
|---|---|---|
| C28 | Made public form | 82 |
| C26 | footnoted record not behind "To check:" | 43 |
| C12 | names and tags | 44 entries |
| C5 | items on the page never entered | 36 |
| C25 | line or cite says what the page does not | 16 |
| C7 | compound entries split | 14 |
| C8 | form numbers in the line | 13 |
| C8 | debriefs entered | 9 |
| C11 | "a loan, for" | 14 |
| C4 | threads | 5 |
| C14 | times and order | 4 |

The main C25 faults: 23 IDA/IBRD loans dated Sept. 26 although the page gives the fiscal year to June 30, and the Steinstucken helicopter claim.

**Entries added from "Passed over":** one, the report's aggregate figures (`cal.1961-09-26.economy-2`). The "telegram not printed" rows are each now an entry. Withheld text is valid under C1/C9.

**Pages left unread:** none. The reader reached all 31 documents and I read all 31 again. Beyond them I opened only VIII 44's heading and date, and the headings of XX 123 and XXIV 185.

**Shared file:** I added two rows to `sources/people.yaml`, `frontistis` and `sengier`.

**Disregarded under C1:** nothing.

**Memory:** none used, and nothing new to save.

Scratch copies are deleted (C36). My token use was about 450,000.

Files are in `/home/user/trials/m-8-y`:
- `inbox/2026-12-16-frus-1961-09-8-m.yaml`
- `notes/book-checks/audit-frus-1961-09-8-m.md`
