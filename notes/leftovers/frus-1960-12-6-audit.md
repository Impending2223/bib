The audit of `inbox/2026-12-03-frus-1960-12-6.yaml` (list 6: 32 FRUS documents dated Dec. 19–24, 1960), Dec. 3, 2026. The patch was corrected in place. `./bib patch-check` now shows 0 errors and 122 warnings; every warning is a same-day or same-thread flag, listed below.

## Counts

- The reader's patch had 74 ops: 72 adds, 1 `check` and 1 `place-key`. All were checked against their pages.
- Kept: 71 of the 72 adds. Changed: 35 of them (the wording, the names, the tags, the place, the time, the threads or `follows`). Struck: 1, cal.1961-01-21.indonesia, the transmittal of NSC 6023 to the Council on Jan. 21, 1961: a covering memorandum and no act of its own (R18). Its claim in the ledger was dropped.
- Added: 55 new entries, all claimed in the ledger; 6 `add-words`, 5 `primary` and 1 `check` on entries already in the tree or in another open patch.
- The patch now has 140 ops: 126 adds, 6 `add-words`, 5 `primary`, 2 `check`, 1 `place-key`.
- Three rows were added at the end of `sources/people.yaml` for names the patch tags: Musa'ad bin Abdul Rahman (Saudi Arabia), Jorge Nicholson and Enrique Fuller (Peru).

## What was read

All 32 documents of `notes/frus-reading/1960-12-6.tsv`, with their source notes and footnotes, from `sources/frus-text/`; also XVI doc. 492 (the Laos item of the 470th NSC meeting), XIV doc. 288 (the Nepal item), XXIII doc. 51 (the Dec. 20 NSC briefing), and the three editorial notes the reader passed over: XV doc. 291, IV doc. 145 and XIII doc. 328. These three date only events of 1957–59, before the calendar's span begins on Jan. 6, 1960 (R1). The tree's entries for every day the patch's entries fall on, the ledger and the other open patches in `inbox/` were checked for the same events. `tools/times/day_order.py` was run for December 1960 with no time limit; the tree's entries of Dec. 19–25 carry no hours that conflict with the patch's.

## Changes to the reader's entries

- Laos. Dec. 19: the Bangkok sentence cut from the Council Representatives' meeting; Caccia named as the British Ambassador who called Parsons, and tagged; `Names:` added where Brown and Phoumi act. Dec. 23, Felt's telegram: cut to the courses of action proposed. Dec. 25: Felt alone, in Honolulu.
- Indonesia (the Pope case). Dec. 9 and 10 trimmed; Herter's approval moved into the note of the Dec. 21 memorandum where the record puts it; Dec. 19 (the NSC paper) trimmed; Jan. 2, 1961 given a `Check:` on the day.
- The 470th NSC meeting, Dec. 20. The parent restyled ("NSC, 470th meeting, with Eisenhower ...") with `also:` space, congo, south-asia, laos, korea. Its parts restyled to begin "NSC, on ...": the Congo (the Zorin and Hammarskjöld tags dropped, as neither acts in the line), Nepal, space (cut to about 115 words), Laos (`follows` the Congo part; the Check answered from doc. 492's note 5) and Korea. The parent now `follows` the five events the briefing reports: the four Congo items and the Ethiopian revolt.
- The 471st NSC meeting, Dec. 22. The parent given `also:` defense, europe-and-the-alliance; the two defense parts restyled and their tags trimmed to those who speak.
- Mauritania, Dec. 21: the note points back to the new entry for the Soviet veto's first report, cal.1960-12-08.africa-3. Morocco, Dec. 21 (the Pentagon conversation): rewritten to the record's points; Grantham's key corrected to `grantham-elonzo-b`. Algeria, Dec. 22 and 30: Hart named where the record names him.
- Nepal, Dec. 20: the officers Shaha met are those of the Office of South Asian Affairs, as the record has it. Saudi Arabia, Dec. 21: Suwayyil named; the line given as Meyer's account. Dec. 23: the cabinet figures corrected to the record (five portfolios to six commoners, not eight and three); Jones and Nasser tagged.
- Greece, Dec. 21: Averoff called Calhoun, not the reverse; the time set as an evening band in Athens.
- Cuba, Dec. 21: the memorandum is Hall's to Devine. Dec. 22: the agenda cut, the Swan Island item added.
- Peru, Dec. 23: Nicholson and Fuller named and tagged. The second call to Fuller is part of the same act and stays in the one line.
- Vietnam: Dec. 19 given `also: thailand`; Steeves's letter of Dec. 20 trimmed and set to follow the two events it reports.
- Bolivia, Dec. 24: rewritten, and set to follow the new entry for the event it announces.
- The United Nations, Dec. 23 (Herter's staff meeting): trimmed; Hammarskjöld's remark to Wilcox split out as its own event, cal.1960-12-23.congo-2, which the meeting follows.

## New entries (55)

- Laos: cal.1960-12-25.laos-2 (the Joint Chiefs authorize action with Phoumi and Sarit).
- The NSC and defense: cal.1961-01-03.transition-and-staff-nsc; cal.1961-01-18.korea; cal.1960-12-29.defense-3; cal.1961-01-10.defense; cal.1961-01-12.defense; cal.1961-01-18.defense-5; cal.1961-01-18.defense-6; cal.1960-12-08.defense-9; cal.1960-12-21.space.
- Indonesia: cal.1960-12-21.indonesia-2, -3, -4.
- Vietnam: cal.1960-12-20.vietnam-3, -4.
- Africa: cal.1960-12-21.africa-2; cal.1960-08-29.africa-5, -6; cal.1960-12-08.africa-3; cal.1960-12-20.africa-2 (the Ethiopian revolt).
- Cuba: cal.1960-12-22.cuba-2; cal.1961-01-17.cuba.
- Yugoslavia, from the Board's report: cal.1960-02-10.yugoslavia; cal.1960-05-13.yugoslavia; cal.1960-09-08.yugoslavia; cal.1960-12-21.yugoslavia-3, -4, -5; cal.1960.yugoslavia, -2, -3, -4.
- Morocco and Algeria: cal.1960-09-15.africa-algeria-morocco; cal.1960-12-21.africa-algeria-morocco-3, -4, -5, -6.
- Nepal: cal.1960-12-09.south-asia; cal.1960-12-21.south-asia-3.
- The Middle East: cal.1960.middle-east-2, -3.
- The Congo: cal.1960-12-23.congo-2; cal.1960-12-14.congo-12; cal.1960-12-20.congo-11, -12, -13, -14; and, from the CIA's briefing for the NSC of Dec. 20, cal.1960-12-20.congo-16 (Kasavubu plans a round table of the parties), -17 (the U.A.R. supplies Gizenga through its U.N. battalion and keeps it in the force), -18 (tribal fighting in northern Katanga) and -19 (Mobutu's units outnumber Gizenga's).
- Foreign aid: cal.1960-12-20.foreign-aid. Korea: cal.1960.korea. Bolivia: cal.1960-12-24.latin-america-2. NATO: cal.1960-12-21.europe-and-the-alliance-2 (Briggs, Ambassador to Greece, stays on in Paris after the ministerial meeting; the record says "apparently", and the line carries a `Check:`).

Entries the record dates only by its own report carry that date with "Check: the day" (R15a). Four carry `ok:fields-place`, as the place named in the line is not where the act was done: cal.1960-05-13.yugoslavia, cal.1960-12-21.yugoslavia-4, cal.1960-12-20.congo-12, cal.1960-12-20.congo-17.

## Ops on entries already in the tree or in another patch

- `add-words` on cal.1960-12-19.china-leadership-3 (tree): Zhou's attack on the United States at the treaty's signing, and Sihanouk's passing over it (doc. 158). The reader's `check` there on the day, Dec. 12 against Dec. 19, is kept.
- `add-words` on cal.1960-10-12.africa-algeria-morocco-3 (tree): the emergency reentry rights and the runway costs (doc. 370).
- `primary` (X pt. 2 doc. 177) on cal.1960-09-29.soviet-union, cal.1960-09-22.yugoslavia, cal.1960-07-17.yugoslavia and cal.1960-07-06.yugoslavia-2, all in the tree.
- `primary` (X pt. 2 doc. 177) on cal.1960-11-21.yugoslavia-2, which only the patch `inbox/2026-12-03-frus-1960-11-1.yaml` adds. That patch merges first.
- `check` on cal.1960-12-19.defense-3, which only `inbox/2026-12-03-frus-1960-12-5.yaml` adds: Smith's memorandum to Herter dates the paper Dec. 7. That patch merges first.
- `add-words` (XXIII doc. 51, the CIA's briefing) on four entries that only `inbox/2026-12-03-frus-1960-12-5.yaml` adds: cal.1960-12-20.congo-6 (a joint military command, apparently outside the U.N.), -7 (Gizenga's people have plans to flee), -8 (Dayal blames the crisis on those who build up Mobutu) and -9 (Mobutu will allow civil government only on his terms). That patch merges first. Its reader entered the Congo items of the 470th meeting from Boggs's record (XIV doc. 288); the items of the briefing it does not hold are entered here.
- The reader's `place-key` for Kathmandu is kept.

## Duplicate flags

Every flag patch-check prints is a same-day or same-thread entry of a different event. All are distinct, and the merge should settle each with `--take keep`. No true duplicate was found. The main pairs checked: the tree's Laos entries of Dec. 16, 19, 20 and 21 (Phoumi takes Vientiane, the British embassy's report, Abramov leaves, Toland's flight); the tree's National Liberation Front entry of Dec. 20; the tree's Lebanon aid entry of 1960; the tree's Peru oil entries of Oct. 3; the tree's Senate hearings of Jan. 18, 1961; the Iran loans of Dec. 22 in the 12-8 patch; the AFL-CIO entry of Dec. 5 in the 12-3 patch; the Dec. 8 Africa entries in the 11-7 and 12-3 patches; the 472d NSC parts of Dec. 29 in the 12-7 patch; the Satterthwaite memorandum of Dec. 21 in the 12-3 patch; the India helicopter and Ceylon entries of Dec. 19–21 in the 12-5 and 12-7 patches; the General Assembly votes on the Congo of Dec. 20 in the 12-5 patch; Herter and Caccia on Dec. 23 in the 12-7 patch; the IMF entry of Dec. 21 in the 12-5 patch; Brazzaville on Dec. 19 in the 12-5 patch; the Sudan, the African contingents, Mobutu, Dayal and Lumumba items of Dec. 20 in the 12-5 patch (each a different item of the briefing from the four entered here); the Planning Board's NSC 6024 on Finland, Dec. 21, in the 12-8 patch.

## For the other audits

- The 12-5 patch's cal.1960-12-19.defense-2 repeats the tree's cal.1960-09-15.defense-2.
- The 12-5 patch's cal.1960-12-17.laos-3 folds in Lay's circulation of Dulles's memorandum on Dec. 19, a covering note (R18).
- The 12-7 patch's cal.1960-12-15.laos-2 and -3 are probably Herter's talks in Paris that doc. 492, note 5, describes.
- The 11-8 patch's cal.1960-12-03.africa holds the Soviet veto of Mauritania's admission; the Dec. 21 entry here is not linked to it, as it is in another patch.
- The 12-8 patch's cal.1960-12-29.indonesia (the Council adopts NSC 6023) is a different event from the President's approval on Jan. 2 entered here.
- The 12-7 and 12-8 patches both claim the 472d NSC meeting of Dec. 29; it is for their audits to keep one.
- The 12-5 patch's cal.1960-12-15.congo-2 is probably the Sudan's refusal of Dec. 15 that the briefing reports, which the new cal.1960-12-20.congo-12 names by its date.
- Already in the tree, so not entered again: Indonesia's written assurances on West New Guinea (cal.1960-05-29.indonesia-7); the events of Durbrow's review (the Lao Dong congress of September 1960, the coup attempt of November); Zhou's visit to Cambodia in May 1960.

## Given ground

- R18, covering notes: Lay's transmittal of Dec. 19; the transmittal of Jan. 21, 1961 (struck); the Deputy Executive Secretary's covering memorandum of Dec. 7.
- R1, before Jan. 6, 1960: Kamphan Panya's appeal of 1959; Pope's capture in 1958; Benson's visit of September 1959; Dap Chhuon's plot of 1959; Sihanouk's comment on Tibet of April 1959; the end of military grant aid in December 1957; the events of XV doc. 291, IV doc. 145 and XIII doc. 328.
- One act, one line: the second telephone call to Fuller (Peru, Dec. 23) is the same act as the first and is in its line. The Lumumba report Dulles discounts is in the 12-5 patch's cal.1960-12-20.congo-10.

## What waits

Each of the 60 entries with a `Check:` waits on a record not in hand. Most are the day of an event the record dates only by its report. Others: the hour of Felt's telegram of Dec. 23 (3:39 p.m. Honolulu against the group 232339Z); the hours of the 470th and 471st meetings and the 471st's participants; the place of the SEATO Council Representatives' meeting; the FY 1952 misprint in the space memorandum; the date of the Sino-Cambodian signing (Dec. 12 in doc. 158, Dec. 19 in the Chinese chronologies); what the Treasury proposed on Dec. 8; the Yugoslav ports and the West German speaker at Havana.

Lines kept a little over 100 words, as their records are rich and the points are separate decisions: the NSC space part, the NSC Laos part, the continental defense part, the Cambodia telegram and Felt's telegram (about 105–115 words each).

## Disregarded under R0

Nothing in the brief narrowed an entry. The reader's three "nothing" findings rest on R1 and hold.
