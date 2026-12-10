# Small readings, part Y16: the audit

Auditor: Claude (Opus), Dec. 10, 2026. Patches audited and corrected in place: `inbox/2026-12-10-small-readings-y16.yaml` and its held patch `inbox/held/2026-12-10-small-readings-y16-held.yaml` (to merge after Y13). Reader's note: `notes/leftovers/small-readings-y16.md`. Sources: the Hammarskjöld papers on Laos, Royal Library, Stockholm, boxes 552 and 555, read at `weburn.kb.se/handskrifter/<box>/0043515<box>,70000NN.pdf`; FRUS 1958–60, XVI, docs. 241, 253 and 257 at history.state.gov. Rulings applied: 114 as amended Dec. 10, 121 and 172.

`./bib patch-check` on the main patch: 0 errors, 6 warnings (the "one event?" and "duplicate" flags on Feb. 6 and Feb. 8; each entry is its own act). The held patch cannot be checked against the tree as it stands, since its bases are the versions Y13 makes. I applied Y13 in memory, without writing anything, and ran patch-check on the held patch against that: 0 errors, 3 warnings (each `edit` sets only `n`; see below why it is not an additive op).

## What I read again, as page images

- Box 555, file 23 p. 15 (*Lao Presse*, Feb. 8, 1960, at A-4) and the headers of pp. 12–16; file 13 pp. 6–7 (Schaaf's note); file 16 p. 3 and file 20 p. 3 (Engers's notes of Jan. 25 and Feb. 1); file 1 p. 3 (Heurtematte's letter of Jan. 1, 1960); the unlinked pages of file 7, small, to read their dates and headings.
- Box 552, file 48 p. 5; file 86 pp. 8, 13 and 34 (and the cover's text, p. 3); file 30 p. 3; file 33 p. 3; file 51 p. 8; file 75 p. 3; file 85 pp. 3–4.
- FRUS 1958–60, XVI, doc. 257 (the text), doc. 253 (its notes) and doc. 241 (the text and its notes).

## The adds, against their pages

- `cal.1960-02-06.laos-7` (Tseng Hsu-pai and Nouphat). The page holds: Saturday, Feb. 6, 3:30 to 4:40 p.m.; the time field, 08:30 UTC by Asia/Vientiane, is right. Changed: Nouphat's office is "Minister of Information, Tourism and Social Affairs" on the page; the line now says so. Struck: the Check on the spelling of Tseng's name. The typewriter of this bulletin drops the letter A throughout ("L.O PRESSE", ".gency"), so "HSU-P.I" is Hsu-pai. The Check that the Agency and the Consul are Taipei's stays.
- `cal.1960-02-08.laos-3` (the school figures). Every figure holds. The page header is "Lao Presse du 8.2.60"; I compared it with pp. 12–14, which are A-1 to A-3 of the same issue. "By Feb. 8", with the Check on the day, is right (R15a).
- `cal.1960-11-01.laos` (Pa Mong). File 13 p. 7 holds: about 12 Australians, 18 months, "about 1 November 1960", after one week at Pa Mong and one at Sambor. Added to the note: the site on the Mekong is on p. 6, not p. 7.
- The place key `pa-mong`. The reader added it by a `place-key` op in the patch, which is where the series keeps a new place until the merge writes it into the gazetteer (`sources/places.yaml`); the reader did not write into `sources/places.yaml`. Changed: `in: la` to `in: [la, th]`. Schaaf's note says the site is where the Mekong forms the border between Laos and Thailand (p. 6), and "between Laos and Thailand" (p. 7).
- `cal.1960.farm` (the wheat quotas). The page holds: 80.8 percent, 210,178 voting, 169,760 to 40,427, the referendum of July 23, the final tally of Aug. 26, "in effect for the 1960 crop". The reader's Check on the sum is right: 169,760 and 40,427 make 210,187. Changed: the Check on the paper now says the other items cut with it are marked "Special to The New York Times". Added the tag `ok:result-form`: the line reports a referendum of 1959 in the words of the item, not a race the form is for.
- `cal.1961.south-asia` (the census). The page holds (S/4217, printed p. 9). Changed: the pinpoint is paras. 1–3, since the line's last sentence (the other Indian moves) rests on paras. 1 and 3.
- `cal.1966.south-asia` (the Mangla Dam). The page holds (S/4202, printed p. 4), every figure. Changed: the pinpoint is paras. 1–3, since "Indian territory Pakistan occupies" is para. 3.

## Forecasts: the reader against the Y13 audit

The Y13 audit, reading the same three items (census, dam, wheat), took a default that a forecast in a paper before the span is no entry (its default 2), and listed the items as leads. The Y16 reader entered them, as the Y12 and Y14 audits and the Y15 reader entered foreseen acts. I keep the reader's entries. R0 and R5 make every dated event a source reports an entry, dated by its report where it has no day of its own; R18 gives no ground for a forecast; and the FRUS briefs since January (point 1b) enter "a scheduled act the record says was set". Each line says the act is foreseen and carries a Check for the act done. The Y13 audit's default 2, and its three leads, should be dropped when this patch merges; its default 2 already gave this as the form if overruled.

## What the reader did not enter, judged under R0 and R18

- Engers's notes of Jan. 25 and Feb. 1 (file 16 p. 3, file 20 p. 3): each a bare transmittal ("please find attached"). R18 holds: a covering note. What they cover is entered and cites them (file 16 p. 3 is cited three times in the tree; the FBIS summary of file 20 is cited as enclosed with Engers's memorandum of Feb. 1–2).
- The tennis championship (file 23 p. 15): R18 does not hold. The page has Ngon Sananikone, Minister of Youth and Sports, receive the players at the opening, presented by the organizing committee's president, styled His Excellency. A minister's act in his office is not sport "with no trace in politics" (R18), and Ngon is a principal the calendar follows. Entered: `cal.1960-02-06.laos-10`, Saturday afternoon, Feb. 6, Vientiane. The page prints the president as "Oudom Souvannavong"; I took him to be Oudong Souvannavong, the minister in Kou Abhay's government in the tree, tagged him so, and left a Check on the name. The item goes on at A-5, which is not in the file.
- The printer's line of the Security Council's supplement (file 86 p. 34: "Printed in France ... 10011—November 1960—1,775", with the price and the sales agents): R18 gives no ground, as the Y11 and Y13 audits also said. The Y13 audit held it fails R5, since the work does not treat its own printing as an event. Under R0 I hold it an entry: a dated act of the United Nations inside the span, which the copy itself records, the printing and sale of the Council's official record. Entered: `cal.1960-11.united-nations`, Nov. 1960, with a Check on the day. This overrules the Y13 audit's default 1 for this item; the session should settle the two defaults together, and the Y14 audit's question on 554/48 (printed December 1960) takes the same answer.

## The gap pages of box 555, files 1, 5 and 7, against ruling 121

The reader wrote that these are papers of Dec. 29 to Jan. 4, before the span. That does not hold.

- File 7: the unlinked pages (16, 18, 19, 22, 23, 26 to 29, 34, 35, 38, 39 and 45) are *Lao Presse* of Jan. 1, 4, 6, 7 and 8, 1960, not of 1959. Acts of Jan. 1 to 5 are entries (ruling 121), and those of Jan. 6 on are in the span (R1). By their headings, their items are the High Command's communiqués nos. 2, 4, 5, 8, 9 and 13, the notices of Jan. 3, decision no. 1 and the note of service of Jan. 4, the press conferences of Jan. 4 and 6, the letter to the chaokhouengs, the King's letter of Jan. 6, Hammarskjöld's New Year telegram from Brazzaville, Pouëssel's reception and the weather of Jan. 8. Most match entries in the tree, and most of the pages are named in those entries' notes as "file pp.". Pages 18, 19, 28 and 45 are named in no note. I did not read these pages through: the reader's reading of them is not sound, and an audit makes no first reading. They wait for a Sonnet reader (below).
- File 1: pp. 5–8 are the three papers of the crisis (the Government's letter of resignation, Dec. 30, 1959; the Palace communiqué of the same day; the King's letter of Dec. 31) and p. 10 is the *Lao Presse* of Dec. 29, 1959. They are of 1959, but Heurtematte's letter of Jan. 1, 1960 (p. 3), a paper of the span, recounts them in paras. 1 and 2, and no entry named them. The resignation and the King's acceptance are named in `cal.1960-01-07.laos-12` and in the synopsis of Jan. 6; the Palace communiqué, and the King's Council's letter of Dec. 21 with the King's reply of Dec. 25, were named nowhere. Added, from p. 3: an `add-words` on `cal.1960-01-01.laos-7` (para. 1: the crisis culminated Dec. 31; the three papers) and one on `cal.1960-01-01.laos-8` (para. 2: the Council's letter and the King's reply). The Y19 patch also adds to `cal.1960-01-01.laos-7` (Phoui's account to Jakhelln); the two ops do not touch.
- File 5: pp. 10–13 are the *Lao Presse* of Dec. 21 and Dec. 30, 1959. Pp. 11–13 (the Plan committee of Dec. 26) are named in `cal.1960-01-01.laos-5`. P. 10 (Sisouk Na Champassak's interview on his return from New York, Dec. 21, 1959) I did not test against ruling 121; it waits with the rest.

## The held ops

The four entries are ones Y13 edits, so these ops wait for Y13. The reader wrote three of them as `primary`, which puts the text first in the note (addops STYLE 3), ahead of each entry's own record of 1960, and left the merger to move them. A merger cannot do that by op, and Y13's audit had already found the same fault in its own ops. I rewrote each as an `edit` of `n`, which puts the 1959 records after the entry's own record, in Y13's form, with `src` ops for the claim map. Each `edit` carries as its base the version the entry takes when Y13 merges as it stands (found by applying Y13 in memory): `cal.1960-12-19.laos-4` aaeba266, `cal.1960-01-03.laos-13` 460db6dc, `cal.1960-01-27.laos-4` aa9b835d. If Y13 changes before it merges, or another patch touches these entries first, the bases must be taken again.

- `cal.1960-12-19.laos-4`. Doc. 257 holds: at the meeting of Sept. 4, 1959, 4:30 p.m., Parsons says the Lao appealed to the U.N. that day without consulting the United States, Britain or France. Doc. 253 n.5 holds: Smith's telegram 535 of Sept. 4 reports his surprise at the suddenness of the appeal and the lack of consultation. Together they settle Y13's Check, which the edit drops and lists in `settles:`. Telegram 535 itself joins "To check:" (R35a: a note is not the record it cites). Struck: doc. 241 n.2. It is about the request of Aug. 14 for a U.N. observer, sent against U.S. advice, not about the appeal of Sept. 4 the line names; a source that does not bear out the line is no cite for it (R32).
- `cal.1960-01-03.laos-13`. The three pages hold as the reader read them. The Reuters items of Aug. 12 (file 30) and Aug. 17 (file 33) and the *New York Times* of Sept. 3 (file 51, Chen Yi at the North Vietnamese National Day reception) are Peking's charges of 1959 as the press reported them. They go after Y13's records, ahead of "Not on the policy's effect ...". The dateline is written Peking, the series' form (R19a); the cite gives the headline.
- `cal.1960-01-27.laos-4`. The reader's parenthetical was wrong. Neither release names Engers: SC/2113 (file 85 pp. 3–4) names the group for Sam Neua as Barattiere di San Pietro, Ahrens and Aoki, "accompanied by certain members of the secretariat". Kept: SC/2113, for the Sub-Committee's presence at Vientiane from Sept. 15 and its group's trip, with "Not on whether an aggression was aborted; it does not name Engers." Struck: SC/2107 (file 75 p. 3), the Sub-Committee's fifth meeting in New York on Sept. 12; it does not bear on its presence in Laos.
- `cal.1960-01-22.laos-2`. The `check` stays as an additive op, reworded. The reader's candidate (Kou Abhay's telegram of Jan. 13, 1960, on Laotians abducted by North Vietnam, and Phạm Văn Đồng's mild reply of Jan. 15) fits the dates and Engers's "more in sorrow than in anger", but not his "infiltration in southern Laos"; and "box 555 files 1–30 hold neither text" rests on pages the reader did not all re-read, so it now says "the pages ... read for part Y16 print neither text".

## What the merger must do

- Merge `inbox/2026-12-10-small-readings-y16.yaml` as it stands: 1 `place-key`, 8 adds (2 of them new by this audit, claimed in the ledger: `cal.1960-02-06.laos-10`, `cal.1960-11.united-nations`), 2 `add-words`. The duplicate flags on Feb. 6 and Feb. 8 are distinct acts: `./bib resolve ID --take keep`. No combine is proposed.
- Merge `inbox/held/2026-12-10-small-readings-y16-held.yaml` only after Y13. Its three `edit`s are based on the versions Y13 makes; check them with `./bib patch-check` once Y13 is in.
- When this patch is in, drop the Y13 audit's three leads (census, dam, wheat): they are entries now.

## Still waiting for a Sonnet reader

- Box 555, file 7, pp. 16, 18, 19, 22, 23, 26–29, 34, 35, 38, 39 and 45 (*Lao Presse*, Jan. 1–8, 1960): read each item, cite the page in the entry that holds it (pp. 18, 19, 28 and 45 are named in no note), and enter any item the tree lacks.
- Box 555, file 5 p. 10 (Sisouk's interview, *Lao Presse*, Dec. 21, 1959): whether an entry of the span recounts it (ruling 121).
- Box 555, files 1–30: the pages the tree and open patches link, which the reader did not re-read as images.
- Box 555, files 10, 11, 13, 15, 16, 20, 25, 26 and 28: the gap pages the reader calls annexes and duplicates; I did not test that.
- Box 552, from file 22 on: read by the reader by text layer only, but for file 30 p. 3, file 33 p. 3, file 48 p. 5, file 51 p. 8 and the pages the patch cites. Each file's pages to be read as images, for any act in the span they report or foresee, and for ruling 121.
- Box 552, file 85 (the rest) and files 67–84: for whether Engers was with the Sub-Committee in Laos, which the reader asserted and the release does not say.

## Other things seen

- `cal.1960-01-27.laos-4` and `cal.1960-01-22.laos-2` keep "Check: Engers has no name entry". The register has `j-f-engers`, and other entries tag him. Those notes are Y13's; the Check can go when someone next edits them.
- No rows were added to `sources/people.yaml` by this audit. The reader's two rows (`ting-yu-ching`, `tseng-hsu-pai`) stand.

## Disregarded under R0

Nothing in my brief narrowed the work. The brief's general text names parts a, b and c and the patch date Dec. 9; the message that sent me named part Y16 and its Dec. 10 patches, and I worked on those. I set aside the Y13 audit's two defaults (forecasts and the printer's line), which are an agent's defaults, not the owner's words.
