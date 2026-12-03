# FRUS, the 25 uncited documents of Sept. 29–30, 1960: the audit

Audit of `inbox/2026-12-03-frus-1960-09-11.yaml` against its pages. Nothing merged, built or committed. `./bib patch-check` ends with 0 errors and 94 warnings.

## Counts

The reader's patch had 72 ops: 62 adds and 10 ops on entries in the tree. I checked all 72 against the documents.

Of the 62 adds, 1 stands as the reader wrote it, 57 are changed (the line cut toward 100 words or corrected, or the date, time, place, tags, notes or order changed), and 4 are the same events moved to new ids because their dates were wrong. I added 15 new entries, so the patch now adds 77.

Of the 10 ops on tree entries, 3 stand as written, 5 are changed, 1 is struck and 1 is replaced. I added 1 op on a tree entry.

## What was read

I read all 25 documents again, with their source notes and footnotes. I also read the documents the notes point to that bear on a line: FRUS 1958–60, III, doc. 122 (the 461st NSC meeting, items 6 and 7, and the list of items); XIV, doc. 232 (the same meeting, the Congo); IX, doc. 221 (the British account of Home and Gromyko); and X, pt. 2, doc. 377 (Sarper and Herter, Sept. 21). I did not read the microfiche-supplement texts the notes name (telegrams 522, 523, 525 and 650, the State–JCS account of Laos, the Irwin memorandum). Each stands under "To check:" in the line it bears on.

## Corrections to the reader's lines

- Rich lines cut to about 100–120 words: Thompson, Kohler and Hood, the NSC on Laos, Turkey and Spain, Timberlake and Mobutu, Canup and Tshombe, Byroade and Daud, Parsons and Nasution, Herter and Nasution, Dillon and Mizuta, Mann and Stimpson, Dillon and Lloyd, the Central American bank. Document forms and numbers taken out of the lines (NSC 6015, NSC 6016, NSC 5718/1, NSC Action numbers, paragraph numbers) and left in the notes.
- The NSC meeting's parent line named only items 1, 3, 4 and 5. It now names all seven items, from III, doc. 122, with Dillon's Cuba report (item 2), overseas bases (item 6) and Twining's retirement (item 7). The "To check: the minutes' items 2, 6 and 7" is gone. The order sentences now rest on the minutes' order of items, not "the printed order alone".
- The State–JCS meeting's parent line now names those present by the records: Merchant and Smith for State; Twining, Burke, White and Lemnitzer; Gates. The General Assembly part now gives Twining's question, Burke's question on the November conference, and Smith's report of Bohlen's view.
- Paksane: the reader dated it "By Sept. 29". Dulles reported it on Sept. 29 as past, alongside the meeting of "yesterday", so it is now "By Sept. 28" (`cal.1960-09-28.laos-4`), pointing back to Phoumi's opening move of Sept. 19. The "Check" asking whether it was the action of `cal.1960-09-29.laos` is gone: that entry is the Kading River fight near Thakhek, another action.
- The Committee of National Union's pro-Western decision: Dillon said "two or three weeks ago" on Sept. 29, and Sarper told Herter on Sept. 21 it came "some fifteen days" earlier. It is now "Sept., early" (`cal.1960-09.europe-and-the-alliance-turkey`). The postponement of the elections was known to Sarper by Sept. 21. It is now "By Sept. 21" (`cal.1960-09-21.europe-and-the-alliance-turkey-4`), with the date power passes, Oct. 29, 1961.
- Nasution and Irwin: the reader gave a day-dated id to a month-dated entry. It is now `cal.1960-09.indonesia`, "Sept., late".
- The General Committee's vote of "last night" now has its time: Sept. 29, evening, New York.
- "Made public:" taken off public acts: Qadir's statement, the General Committee, Paksane, the Baltika extension, Kimba's trip, the Paraguayan elections and trips, the Salvadoran coup and the junta's bulletin, the Japanese program, and the Peru loans.
- Tags added for persons a line names, or names by title: Khrushchev (Home and Gromyko); Kasavubu (Timberlake's "Chief of State"); Savang Vatthana (the King, in three lines); Felt (CINCPAC, Herter and Nasution); Sukarno (Parsons and Nasution); Lay (the Executive Secretary, now named in two lines); Gates (the Joint Chiefs' memorandum on Spain); Eisenhower (the Turkey approval); Rahman (Daud's talk); Dulles, Dillon and Twining (the NSC parent); the six named at the Central American bank meeting. Stroessner retagged to `stroessner-alfredo`, the FRUS key; the reader's duplicate register row `alfredo-stroessner` is gone.
- Works cards made with `./bib works new` and put behind "To check:": Documents on Germany, 1944–1985; the IMF's Annual Report for 1959–60; the World Bank's fifteenth and sixteenth annual reports; the Export-Import Bank's report to June 30, 1960. Khrushchev Remembers: The Last Testament, 472–73, goes behind "To check:" on the Oct. 1 entry.

## Entries added (R17, R25b, and events the reader missed)

- `cal.1960-09-28.laos-3`: Boun Oum alone with the King, split from the commanders' meeting at Luang Prabang.
- `cal.1960-09-24.congo-5`: the Department's instruction to Elisabethville, split from the talk with Bassompierre that it reports (`cal.1960-09-24.congo`, now "By Sept. 24").
- `cal.1960-09-27.congo-2`: Bassompierre's word of Belgium's agreement ("By Sept. 27"), split from the Department's telegram of Sept. 27 (`cal.1960-09-27.congo`).
- `cal.1960-09-29.congo-2`: Canup's recent talk with Munongo.
- `cal.1960-09-28.indonesia-4`: Jones's telegram of Sept. 28 on Sukarno's visit.
- `cal.1960-09-29.indonesia-3`: the reception at the Indonesian Embassy, after Nasution's talk with Parsons.
- `cal.1960-09-30.japan-2` to `-6`: Mizuta's search for foreign capital; the relaxation won from France and Adenauer; Japan's steps to ease foreign investment; Japan's liberalization program; the "yen oil" question.
- `cal.1960-09-29.latin-america-2`: Stimpson's two weeks of talks, with the IADB's figure of some $5 million.
- `cal.1960-11.latin-america-2`: Paraguay's Ambassador to go home about mid-November, split from the IADB officer's trip.
- `cal.1960-10-26.latin-america-2`: the junta's bulletin, split from the coup.
- `cal.1960-10-27.latin-america-2`: Déneke named Foreign Minister, split from his letter.

## Ops on tree entries

- `cal.1960-09-29.cuba` and `cal.1960-09-30.cuba-2`: the `part_of` edits stand (bases c84f2a66 and 6a6640f9 are current). The `follows` on `cuba-2` stands, its basis now the minutes' order of items. I added a `follows` putting `cal.1960-09-29.cuba` after `cal.1960-09-29.laos-2`. The tree's `cal.1960-09-29.cuba` holds two acts: Dulles's briefing of the NSC and the Joint Chiefs' memorandum to Gates the same day. It wants a split (R17); I have not made it, because an edit that cuts an entry in two is the merger's or a later reader's.
- `cal.1960-09-30.latin-america`: the expand edit (base 6ebd061f, current) now names the four ministers, Rochac, Barall and Rosenson, and drops the Honduran Central Bank president, whom the record lists but who says nothing; the `names` op carries their tags.
- `cal.1960-10-01.soviet-union-un`: the add-words reworded and cut; the `names` op stands; the reader's `check` op replaced by a `to-check` op carrying the Khrushchev Remembers card.
- `cal.1960-09-30.berlin-and-vienna`: the add-words struck. Hood's objection on Sept. 29 is a separate act, and it is entered in `cal.1960-09-29.berlin-and-vienna-2`.
- `cal.1960-04-09.transition-and-staff-nsc`: the add-words replaced by a `check` op. X, pt. 2, doc. 378 n.1 has part c direct the NSC Planning Board to revise the NSC papers; the tree's line says the OCB. Which is right needs the record of action.

## Duplicates and the other open patches

- Home and Gromyko: the 10 patch adds the same talk as `cal.1960-09-28.berlin-and-vienna-5`. I keep this patch's `cal.1960-09-28.berlin-and-vienna`, which now carries the British account from IX, doc. 221 as well. The merge should run `./bib combine cal.1960-09-28.berlin-and-vienna cal.1960-09-28.berlin-and-vienna-5`.
- The 461st NSC meeting: the 10 patch adds three of its items as stand-alone entries: `cal.1960-09-29.congo` (item 1, the Congo), `cal.1960-09-29.defense` (item 6, overseas bases) and `cal.1960-09-29.defense-2` (item 7, Twining). All three belong under this patch's parent. After both patches land, the merge should: set `part_of: cal.1960-09-29.transition-and-staff-nsc` on all three; set `cal.1960-09-29.congo` to follow `cal.1960-09-29.laos-2`; replace the 10 patch's `follows` on `cal.1960-09-29.defense` (it points to the Congo item) with `cal.1960-09-29.europe-and-the-alliance-2`, the Spain item, item 5; set `cal.1960-09-29.defense-2` to follow `cal.1960-09-29.defense`; and add `cal.1960-09-29.congo` to the `follows` of `cal.1960-09-29.europe-and-the-alliance` (Greece, item 3). None of these can be written in this patch, since `patch-check` cannot see the other patch's entries.
- Item 2 of the meeting, Dillon's report on Cuba (VI, doc. 583), has no entry anywhere, nor the acts it reports. It goes to a Sonnet reader and then an Opus audit (the owner, Nov. 28, 2026).
- Links the merge should add once both patches are in: Kohler and Hood (`cal.1960-09-29.berlin-and-vienna-2`) to the 10 patch's `cal.1960-09-28.berlin-and-vienna-3` and `-4` (Bonn's report and the Department's approval); Byroade and Daud (`cal.1960-09-29.south-asia`) to the 9 patch's `cal.1960-09-24.south-asia`; Parsons and Nasution (`cal.1960-09-29.indonesia`) to the 10 patch's `cal.1960-09-27.indonesia`, `cal.1960-09-28.indonesia-2` and `-3`; Timberlake and Mobutu (`cal.1960-09-28.congo`) to the 9 patch's `cal.1960-09-24.congo-2` and `cal.1960-09-26.congo-7`, the representations Timberlake speaks of; the Turkish entries to the 8 patch's `cal.1960-09-21.europe-and-the-alliance-turkey`, Sarper's talk with Herter; the "yen oil" entry to the 6 patch's `cal.1960-09-16.trade-3`.
- The 10 patch tags Franco `franco-y-bahamonde-francisco`; this patch and the tree use `francisco-franco`. The merge should bring them to one key.
- Every other duplicate flag `patch-check` prints is a distinct event, to settle with `--take keep`: the flags among this patch's own entries on a day, and those against the tree's `cal.1960-03-01.latin-america-peru` (Beltrán on arms), `cal.1960-09-26.middle-east` (Eisenhower and Nasser), `cal.1960-09-29.soviet-union` and `-un` (the five leaders' letter; Macmillan's speech), `cal.1960-09-30.soviet-union-un` and `-2` (the letter handed to Wadsworth; Moscow Radio on Castro), `cal.1960-10-05.europe-and-the-alliance` (Kreisky), and the 10 patch's `cal.1960-09-30.latin-america-9` (Alsogaray). None is a true duplicate.

## Ops that name entries only another open patch adds

None. Every op in this patch points to entries in this patch or in the tree. The merge instructions above are what needs the other patches.

## Register rows

Added at the end of `sources/people.yaml`: `ambassador-rahman`. Removed: the reader's `alfredo-stroessner`, a second key for a person FRUS already keys as `stroessner-alfredo`. The reader's `bassompierre` row holds a surname only, since the record gives no first name; it is kept, with "Check: Bassompierre's post" in the line.

## What waits

- VI, doc. 583, item 2 (Dillon's report on Cuba to the NSC) and the acts it reports: for a Sonnet reader, then an Opus audit.
- The split of the tree's `cal.1960-09-29.cuba` into Dulles's briefing and the Joint Chiefs' memorandum.
- The microfiche-supplement texts named under "To check:".

## Disregarded under R0

Nothing in my brief narrowed what is an entry. I disregarded nothing.
