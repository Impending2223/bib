# Audit of `inbox/2026-12-16-frus-1961-09-2-v.yaml` (FRUS documents of Sept. 6-8, 1961)

Auditor, Dec. 17, 2026. The reader's patch, book-check file (`notes/book-checks/frus-1961-09-2-v.md`) and report checked against the 28 documents of `notes/frus-reading/1961-09-2.tsv`, read whole with their source notes and footnotes from `sources/frus-text/1961-09.json.xz`. Also opened: FRUS 1961-63, XII, docs. 253 and 254 (their heads only, in the same copy, to date telegram 1165), and the Public Papers, 1961, items 356 and 357 (`sources/ppp-text/PPP-1961-book1.json.xz`).

Ops checked: 165 (163 adds, 1 add-words, 1 names). The mended patch: 208 adds, 3 primary ops, the add-words and the names op; patch-check 0 errors, 276 warnings (105 duplicate flags and the rest "also holds" flags, all between distinct acts of one paper or sitting, each read); fields: 0 findings.

Tokens: about 420,000. Pages opened: 28 documents, 2 document heads, 2 Public Papers items.

## Faults, by kind

**Unresolved "See" pointers (C19, C21): 1 fault, 103 places.** 36 distinct placeholders in braces (`See {cabell}`, `See {iran-tf}`, `See {tin-letter}` ...) stood in 93 notes where an entry's id belonged; the build would have printed the braces. Each replaced by the `[[id]]` of the event's first entry (e.g. `{cabell}` to cal.1961-09-06.defense-soviet-forces, `{iran-tf}` to cal.1961-09-07.middle-east, `{snie}` to cal.1961-09-07.testing).

**Acts in the documents neither entered nor accounted for (C1, C5): 46 entries added.** The reader's note said every act was entered; these acts were not entries. By document:
- VII-IX supp., doc. 240: Soviet naval and ground readiness (¶7); Khrushchev on counterforce and "inevitably grow" (¶10); the East German divisions and Air Force (¶7, split from cal.1961-09-06.berlin-and-vienna-2, which joined acts of Soviet and East German forces, C7).
- VII-IX supp., doc. 50, and VII, doc. 69: Khrushchev's word that the military press for tests (¶2); the Soviet lack of interest in a test ban from early spring 1961 (¶2); the test-site preparations (¶4); the Chinese pressing Moscow against a test ban (¶9).
- VII, doc. 68: the U.S. putting down atomic testing for the General Assembly.
- XX, doc. 103: Tshombe's public word supporting the decision; the Congolese government's decision to endorse the UN action; the Belgian warnings on the gendarmerie; the gendarmerie's state; the UN plan on officers.
- X-XII supp., doc. 272: Castro's and Guevara's instructions to Dorticós.
- XXIV, doc. 176: Sarit's and Thanat's word to Young; South Vietnam's cooperation with Phoumi; the Thai pressure for joint activities.
- XXIV, doc. 177: Harriman's return to Geneva (planned, with its Check).
- XXI, doc. 274: the British-Italian talks; the Italian deliveries; Somali officials' discontent; the radical elements' comparison.
- XXIII, doc. 186: the state trading corporation; the oil negotiations; the rayon complexes.
- IX, doc. 343: the tin price break; the London talks of the week of Sept. 13 (planned); the Second Tin Agreement's signing, Sept. 1, 1960, and provisional entry into force, July 1, 1961 (n.1).
- XII, doc. 214: Embassy telegrams 702 and 696, Sept. 6 (nn.2, 5), and despatch 140, Aug. 22 (n.3); the reader had made them leads, but a paper a source dates is an entry (C32).
- XVII, doc. 105: the Ambassador's pressure on Amini; Amini's Budget Bureau; the Army's and the Shah's pressure for funds; the joint budget task force; the interest in "guided democracy".
- XIV, doc. 144: the Secretary of the Treasury out of town on Sept. 7.
- Reporting telegrams the footnotes date and describe, each a report made to others (C5): Kabul 164, Sept. 7 (XIX, doc. 39 n.2); Taipei 226, Sept. 7 (XXII, doc. 59 n.1); Elisabethville 295, Sept. 2 (XX, doc. 103 n.3); Léopoldville 578, Sept. 8 (XX, doc. 104 n.3); London 956, Sept. 5 (XXIV, doc. 177 n.2); Dar-es-Salaam 201, Sept. 16, and London 1007, Sept. 8 (XXI, doc. 323 nn.1, 2); telegram 1499, Apr. 27 (XII, doc. 214 n.3; its sender not given: a Check). Each "To check:" the telegram itself.

**Events already in the tree, not cited (C7, C20): 3 primary ops.** cal.1961-08-30.testing-2 (XXIV, doc. 177 n.4); cal.1961-09-03.testing (VII-IX supp., doc. 57); cal.1961-09-05.testing (VII, doc. 68).

**The primary record not cited (C20): 1.** cal.1961-09-09.testing: the joint statement is 1961 Pub. Papers 596 (item 357, read); the entry rewritten from it, the place Hyannis set.

**Dates and order (C6, C14): 6.**
- cal.1961-09-06.south-asia-2 and -3 (Pakistan's decision, Afghanistan's announcement) dated "By Sept. 6"; doc. 39 puts both before the telegram of Aug. 31. Moved to cal.1961-08-31.south-asia-3 and -4 ("By Aug. 31"), the old ids released; the telegram now follows them; the cross-day `follows` from the break dropped.
- cal.1961-09-08.cuba-2 followed Ball's initialing with no basis in either paper: link removed.
- cal.1961-09-07.testing-3: "Kennedy replies that evening": no record says evening; "the same day".
- cal.1961-09-07.latin-america-2 (telegram 1165, "By Sept. 7") struck: telegram 1165 is XII, doc. 253, Sept. 4, 3:51 p.m., in the list 1961-09-1, whose reader enters it; the Schlesinger entry's note names docs. 253 and 254 with their dates.
- cal.1961-10-07.testing: the draft dates the Soviet resumption Sept. 2, the tree Sept. 1: a Check.

**Misreadings (C8, C25): 4.**
- cal.1961-09-08.congo: "Linner comes ... at his own request"; the telegram: Gullion asked to see him again, and Linner came "at his request", Gullion's.
- cal.1961-08-26.berlin-and-vienna-2 gave Kennedy's gloss as the content of Macmillan's statement; reworded as Kennedy's word.
- cal.1961-09-06.middle-east: "Bowling, for Miner"; the source note: drafted by Bowling, sent from Miner to Talbot. Miner named and tagged.
- cal.1961-09-08.africa: the covering memorandum (Battle to Bundy) was in the line; moved out (C8).

**Sittings (C7): 3.** The pensions item of the Ball meeting (cal.1961-09-08.cuba-bay-of-pigs) and Gullion's proposals in the talk with Linner (cal.1961-09-08.congo-8) were separate entries: made parts (`part_of`). The parent lines of those two and of the Iran Task Force now name their parts.

**Fields (C14): 7.** "Check: the place" on four papers whose heading gives Washington (NSAM 91, Gilpatric's letter, the Korea estimate, Collins's brief): struck. Fields-place: 21 findings, not the 3 the reader reported; places set on cal.1961-09-08.congo-2 (New York), -laos-4 (Geneva), -middle-east-10 (Tehran); the rest tagged ok:fields-place, the place named not being the scene.

**Names (C12): 3.** Young untagged on cal.1961-09-07.laos-3; Sham untagged and without a register row (added `donald-sham` to `sources/people.yaml`); Miner. Check added on the Ball meeting: the memorandum gives "Mr. Paul Vallen", doc. 259 Edwin E. Vallon.

**Duplicates (C7): 0 struck.** `./bib dupes` on the patch, before and after: no pair with the tree is one event. Links and Checks added where a pair is close: cal.1960-12.africa with cal.1960-12-30.africa-9 and -10; cal.1961-08-07.trade with cal.1961-08-05.latin-america; cal.1961-09-07.berlin-and-vienna-4 with cal.1961-08-23.berlin-and-vienna.

**Witnesses: 1.** The row for doc. 272 said the file was not given; the source note gives INR/IL Historical Files, Cuba, August 1961-. Row added for the joint statement of Sept. 9.

Counts by kind: pointers 1 (103 places); omissions 46; uncited tree entries 3; primary record 1; dates and order 6; misreadings 4; sittings 3; fields 7; names 3; witnesses 1. Total 75 (pointers counted once).

## An accident, and its repair

Checking the witnesses file, I ran `tools/witnesses/fold.py` without `--dry-run`. It folded every file in `inbox/witnesses/` into `sources/witnesses/*.yaml` and deleted them (seven files, 84 rows). I restored exactly those paths from the index (`git restore --worktree -- sources/witnesses/ inbox/witnesses/`), which put the tree back as it was before; `git status` shows only the reader's and this audit's files. Then I edited the reader's witness file again and ran the fold with `--dry-run` (42 new rows, 0 amendments).

## Items left out (C3, C9, C10)

The reader left nothing out, and this audit leaves out one paper: Taipei telegram 195, Aug. 27 (XXII, doc. 59 n.2), which only transmitted Chiang's letter of Aug. 26, already entered; a covering paper is cited, not entered (C8, C9).

## Pages not reached

None. All 28 documents were read whole.

## Disregarded under C1

Nothing in the assignment or the reader's files narrowed what is an entry.
