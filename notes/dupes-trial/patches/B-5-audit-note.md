# Audit: inbox/2026-12-17-frus-1961-03-5.yaml

Auditor: Claude, 2026-12-17. The patch is the reader's calendar patch from the 32 uncited FRUS documents of Mar. 21-25, 1961 (`notes/frus-reading/1961-03-5.tsv`). Its book-check is `notes/book-checks/frus-1961-03-5.md` and its witnesses are `inbox/witnesses/2026-12-17-frus-1961-03-5.yaml`.

**Pages opened:** all 32 documents, each with its source note and footnotes, read from `sources/frus-text/1961-03.json.xz` (a scratch copy, deleted after reading, C36). The reader reached every page, so none are left for the next batch.

**Ops checked:** all 206 ops, that is 180 adds, 25 additive ops and one place-key. Tags, places and threads were checked on every entry, because two faults turned up early.

**After the audit:** 284 ops.
- 256 adds: 78 new; 2 struck adds (`cal.1960-10.latin-america-7` and `cal.1961-03-24.european-community-2`, both released from the ledger).
- 3 additive ops struck.
- 5 records added on tree entries (`primary`) and 1 to-check.
- One row added to `sources/people.yaml`: `kim-to-yon`.

**Final checks:** `./bib patch-check` reports 0 errors. `tools/daybook/leaveouts.py` reports 0 lines.

**Tokens:** not metered in the session; about 0.6M by estimate, over two contexts.

**Disregarded under C1:** nothing.

## Faults by kind

| Kind | Count | Ops (patch order before the audit; ids) and the page |
|---|---|---|
| C8: an act on the page not entered | 61 | Entered as new entries. The source and paragraph of each is in its note. XII 206: 3 (Kennedy agrees to receive the emissary; the Finance Minister's visit; Quadros's "independent" moves). XII 242: 7 (PPP couriers; United Force; PNC-UF coalition; the boundary commissioner; PPP and PNC positions; Bloc and Castro). XIII 380: 5 (Macmillan's topics, By Jan. 28; Labour split; British boredom; disenchantment after the Moscow statement; UK economy). XVII 25: 2. XXII 206: 9 (New Democratic Party; opposition; press; groups; police purges; food; "pro-Japanese"; demonstrations; Rostow sees the draft). XXIII 398: 1 (Sarit's concern for air defense). XXV 359: 3 (Eisenhower's NASA cut; Saturn not recommended; foreign interest). X 70: 4 (complaints against Bender; leaders arguing with Bender; Artime and the Batistianos; the ARA Miami office). X 72: 1 (Gray designated). XII 304: 4 (the nuclei; the Consulate's Aug. 1960 argument; Radio Caribe; standing since January). XIX 11: 6 (Pakistan normalizing with China and the USSR; military spending studies; demonstrations; anti-Muslim riots; Shoaib; Rountree's telegram 1621). XIX 13: 1 (Nehru to meet Souvanna, Mar. 22). XXV 9: 1 (the Bolivia mission). X-XII supp. 49: 4 (Lleras's instructions; contraband arms; the $70M credit; elections of 1962). XX 51: 4 (Indian troops; the sea movement; the Kitona and Ndjili claims; Hammarskjöld on Dayal and a triumvirate). XX 53: 3 (Seven Seas carries arms, By Mar. 27; Katangans advance on Manono; Commerce cancels the licences). XIII 2: 2 (French assurances; the Dutch disturbed). VII 10 n.1: 1 (Nusup 1095, which the book-check had passed over, now `cal.1961-03-20.testing-2`) |
| C7: two acts in one entry, split | 16 | op 10 (IMF approval / Moreira Salles's IMF talks); 11 (his approach, with the $140M, $400M and $2B figures / Cabot's and Berle's willingness); 14 (Jagans in Cuba / Bloc and Castro); 27 (Assembly resolution / Chang's urging); 32 (public works / surplus food); 34 (government / students on unification); 39 (police / students on corruption); 60 (industry / Advisory Committee); 61 (Committee III / Working Party, India and Pakistan / EEC and France: 2 new); 106 (bombing / the Afghan complaint); 120 (Iran / Congo); 141 (British suggestion / consensus); 160 (Stevenson's call / Cleveland's call to Kennedy); 162 (Canup / Dumontet); 179 (WEU reaction / Heath's statement); 184 (agents' vote of confidence / Miró Cardona's words, a new entry following `cal.1961-03-20.cuba`) |
| C25: the entry says what the page does not | 16 | op 19 (the invitation "arose from" the talk, XIII 380); 21 (wrong Check reasoning on the DAG date, XIII 380 n.6 and VII-IX supp. 372); 44, 45 (telegram not received was 2566, not 2579, XXIV 37 n.2); 49 (the Ambassador's letter to Thanat, not Eisenhower's, XXIII 398); 54 ("both sides agree to informal minutes", VII-IX supp. 372); 58 (overreach on the DAG agenda); 75 ("unconventional", not "underground" warfare, X 72); 79 (Battle's covering memo carried the despatch, XII 365 n.1); 86 ("cautiously", not on the page); 169 (Stevenson asks Gromyko to draft his own statement, VII 10); 171 (2588 transmits, does not table); 173 (Gromyko's draft of what he would say); 180 (a misreading of the Dutch opposition at Paris; struck, its point folded into op 174, XIII 2); 35 (dates the Kim faction's break-away after Aug. 19; rewritten as the divisions, with a new By Mar. 21 entry for the party, XXII 206 para. 3); 132 (Bundy's tasking dated Feb. 27 from the memo's date; now "Feb., late", and "passes on" dropped, XIV 12 n.1) |
| C28: "Made public" on an act done in public | 25 | `cal.1961-03-13.latin-america-6`, `-21.latin-america-2`, `cal.1961-08-21.latin-america`, `-21.latin-america-8`; `cal.1961-03-02.korea-2`, `cal.1961-01.korea`, `cal.1961-03-21.korea-2`, `-3`, `-4`, `-5`, `-8`, `-9`, `-10`; `cal.1961-02-16.trade`, `cal.1961-03-19.south-asia`, `cal.1961-03-22.south-asia-2`; `cal.1961-03-22.congo-8`, `-24.congo-5`, `-20.congo`, `-20.congo-2`, `-30.congo`; `cal.1961-03-23.soviet-union-2`, `-3`, `cal.1961-03-29.transition-and-staff`; `cal.1961-03-29.congo-4` (now "Made public: the Department's announcement, Mar. 30") |
| C14: fields | 12 | place removed on ops 65, 66, 67 (Miami) and 68 (Bern) (X 70), 154 (XX 52), 175 (XIII 2); a needless place Check on op 12; `part_of` on op 50; `follows` on ops 47, 48, 49; time on op 164 (5:00 p.m., 22:00Z) |
| C19: "Names:" lists a person not named in `c` | 9 | op 24 (McGhee), 59 (Rusk), 96 (McGhee; `c` now names his memorandum), 109 (Rountree), 116 (Khrushchev), 131 (Rusk), 136 (Stevenson; `c` now "asked by Stevenson"), 160 (Bowles), 174 (Bowles, Kohler) |
| C19: no period before "Made public:" | 7 | ops 184, 185, 191, 192, 198, 200, 201 |
| C17: the cite's parenthetical holds the entry's own facts, or does not say what it supports | 4 | op 43 (Schlesinger's account, from FRUS n.1, moved into `c`); 198, 200 (SNIE supports the Democratic win only, and the confirmation only); 203 (n.2: Harriman saw Souvanna in New Delhi; to-check added for the memorandum of Mar. 22) |
| Duplicate of the tree (`./bib dupes`) | 3 | op 81 (`cal.1960-10.latin-america-7` = `cal.1960-10-18.latin-america-2` and `cal.1960-10.latin-america-4`; struck, and the memorandum added as a record on both); 201, 202 (add-words and Check on `cal.1960-08-19.japan-and-korea` for Kim To-yon's rejection, already `cal.1960-08-17.korea`; struck, and the SNIE added as a record there and on `cal.1960-10-13.korea-4`) |
| C21: a work cited without its card | 3 | op 43 (Hilsman, now [[w.hilsman-to-move-a-nation]]); 166, 167 (*Current Documents, 1961*, 801, now [[w.current-documents-1961]] under "To check") |
| C2, C12: a person identified beyond the page | 2 | ops 2, 4 (`name:bell-david-e`: the memorandum gives no first name; dropped, with a Check pointing to the Nov. 1960 Weiss memorandum to John O. Bell) |
| C6: `when` for a known-by date | 2 | op 152 ("By Mar. 25"); 178 ("By Mar. 11") |
| Tags | 2 | ops 26, 36 (Rhee named in `c`, untagged) |
| Names op with nothing to add | 1 | op 196 (names Miró Cardona on `cal.1961-03-20.cuba`; struck with op 184's split) |
| C9 and C31: Passed over rows saying "already in the calendar" without the id | 4 | the Moscow statement and Jan. 6 speech, the Six meeting, the foreign-aid message, the 1960 Thailand rows: ids added; nine rows added (inbox and tree ids; the 1953 and 1957 Guiana items outside the span) |

Total faults: 167. That is 61 omissions plus 106 faults in the reader's ops and rows.

## Other changes

- **Day's order (C14):** `follows` was added for ops 47–49. The new entries follow their parents where the words show the order: Barnes after the DCI's checklist, Labouisse after the staff meeting, Cleveland's call to Kennedy after Stevenson's call, and Miró Cardona after the Council meeting. No other order is shown.
- **Pairs with `./bib dupes`:** these split entries come from one record on one day, and patch-check flags them at the merge:
  - `cal.1961-03-20.congo-5`
  - `cal.1961-03-22.congo-15` to `-18`
  - `cal.1961-03-24.europe-and-the-alliance-britain-2`
  - `cal.1961-03-24.european-community-3` and `-4`
  - `cal.1961-03-27.congo-2`
  - `cal.1961-03-28.congo-2` and `-3`
  - `cal.1961-03-29.congo-5`

  Each is a distinct act (C7). Resolve each with `--take keep`.
- **For the merger:** `cal.1961-03-21.latin-america-12` (Cabot and Berle make known the American willingness) may be the act of `cal.1961-03-02.latin-america` in patch 2026-12-17-frus-1961-03-1. Its Check says so.
