# Small readings, part Y3: the audit

Auditor: Claude (Opus), Dec. 10, 2026. Patch `inbox/2026-12-09-small-readings-y3.yaml`, corrected in place. It passes `./bib patch-check` with 0 errors. The 60 "one event?" and "a duplicate of" warnings are the usual flags for new Laos entries on busy days; each new entry is a separate act. Two more warnings say that the edits of `cal.1960-01-02.laos-5` and `cal.1960-01-07.laos-6` set only `n`; both edits take something out of the note, so they cannot be additive ops. The reader's note: `notes/leftovers/small-readings-y3.md`.

## What I read again

- Tuomioja's letter to Hammarskjöld of Jan. 8, 1960, with its enclosures, in the Royal Library's PDF (the link the entries give). I read every page the patch cites as a page image: file pp. 6–11, 13–17, 20–25, 30–33, 36, 37 and 40–45. I turned the upside-down pages (31, 36, 37, 40, 41, 44, 45). I checked that pp. 18, 19, 26–29, 34, 35, 38 and 39 are second copies of 10, 11, 8, 7, 12, 13, 14, 15, 20 and 21. I also read Jakhelln's covering letter (file p. 3) to test the reader's ground for leaving it out.
- I enlarged the damaged date in the King's letter (file pp. 7 and 27). It reads "5 Janvier". I enlarged Sing's surname in communiqué no. 2 (file p. 45). It reads RATANASAMAY; the machine prints the capital A faintly.
- The entries the patch touches, with `./bib show`, and every Laos entry of Jan. 1–19, 1960 in the tree and the ledger, with `./bib find` and `./bib ledger find`. I also searched the other threads of those days for Laos, Vientiane, the generals, Katay, Heurtematte and Hammarskjöld.
- I merged the patch into a scratch copy of the tree to read the entries as they will stand. The scratch copy is deleted.

## What holds

The reader's readings are mostly right. These hold against the page with no change, or with small changes of wording: the new entries for communiqués nos. 3 to 8, 10 and 11, the proclamation, the audiences of Jan. 2 and Jan. 4, the directors' meeting of Jan. 2, Sounthone's letter to the King of Jan. 2, the notice to the press, the meeting of Jan. 4 at 8 a.m., the Plan committee's speaker, the Luang Prabang governor's New Year wishes, the army's gift at Samneua, Sounthone's letter of Jan. 5, the Bangkok trade talks, the Committee on Trade of Jan. 18 and Hammarskjöld's telegram. Every time field is right for Asia/Vientiane (UTC+7 in 1960). The `follows` from Sounthone's letter to the directors' meeting of Jan. 2 is right: communiqué no. 6 says he wrote after presiding over the meeting. The edit that moves `cal.1960-01-06.laos-2` to Jan. 5 at 4:15 p.m. (`kind: correct`) holds: communiqué no. 13 says "aujourd'hui 5 Janvier 1960" at "16 h.15" (file p. 13). Its new Check on "five generals" is right: the communiqué says "the officers". The bases are current.

## What I changed, and why

- Links: every link to the PDF now carries its page (`#page=N`), as part Y2's entries do.
- `cal.1960-01-01.laos-2`: the King does not thank the ambassadors "for conveying" his wishes. He thanks them and asks them to carry his wishes to their heads of state (file p. 40). Corrected. I added that his hope rests on the country's wish for peace at home and abroad.
- `cal.1960-01-01.laos-3`: the King's audience of Dec. 31 is the King's act, recounted in the line. I tagged and named him.
- `cal.1960-01-01.laos-4`: the reader put the Civil Servants' Union's visit to the funeral home into the governors' telegrams. These are separate acts by a different body (R17). I moved the visit to a new entry, `cal.1960-01-01.laos-6`. I added that Khammouane's telegram is signed Phya Sisouvan and answers the Ministry's telegram announcing the death (file p. 43).
- `cal.1960-01-02.laos-12` (Heurtematte's trip): the page says Khamfone Boutsavath was the Foreign Ministry's representative to the mission, and that Tiao Somsanith was a former deputy for Haut-Mékong. It also says a colonel and the chaomuong received Heurtematte at Muong Sing. I added all three (file p. 17). The stop at Luang Prabang on the way back falls on another day, after the night of Jan. 2 at Namtha. I moved it to a new entry, `cal.1960-01-03.laos-7`, with a Check on the day. I tagged Tiao Somsanith as `somsanith`: the same name and title, in Laos, in the same week as the Interior Minister of Jan. 7. A Check asks that this be confirmed. I added `also: [united-nations]`.
- `cal.1960-01-03.laos-6` (the proclamation): I added its last recital, that legality must be restored and public worry calmed at once (file p. 32).
- `cal.1960-01-04.laos-13` (communiqué no. 11): "their calm and understanding are noted" was too weak. The communiqué says their calm has shown the Lao people friendship, and asks them to go on with their work within the laws (file p. 30). Corrected.
- `cal.1960-01-04.laos-10` (communiqué no. 12): the reader left out that the generals call the National Assembly "the very image of the Nation" (file p. 31). It is part of what they told the King, so I added it.
- `cal.1960-01-04.laos-11`: I added the names that sign two of the telegrams, Khamleuanh Boungnaseng (Attopeu) and Rattana Panya (Sayaboury) (file p. 33).
- `cal.1960-01-05.laos-9`: I took out of the line the sentence about the King's reply, which was a note about the source. The Check now asks whether the letter was handed over at the audience of Jan. 5. I added a pointer to that audience, `cal.1960-01-06.laos-2`, and a tag for the King.
- `cal.1960-01-05.laos-10` (Pouëssel's reception): "a sixth-form class" was a wrong translation. The page says "une classe de 6ème", the first year of French secondary school. Corrected. The page names five guests: Nhouy Abhay, Bong Souvannavong, Tiao Somsanith, Ourot Souvannavong and P. S. Nginn. The reader named only Nhouy Abhay and left out the others as "identity uncertain". Bong and Ourot Souvannavong are in the series' FRUS names under those exact names, and Tiao Somsanith is discussed above. I tagged all three. The page says they were invited, so a Check asks which of them came.
- `cal.1960-01-05.laos-12` (the Bangkok talks): the reader gave the entry a span of ten days, Jan. 5–14. A span longer than a week is too long (R17). The entry is now dated Jan. 5, and the line says the talks were to run to Jan. 14. The arrêté is the Prime Minister's, Phoui's, so I tagged and named him.
- `cal.1960-01-06.laos-11` (Sisouk's press conference of Jan. 6): "it was stirred by the public's torpor" says the opposite of the page. The page says the army shook the public out of its torpor before the danger of subversion (file p. 16). Corrected, and the passage shortened. Two of the political advisers are already in the series. Leuam Rajasombat is `leaum-rajosombat` (series spelling "Leaum Rajosombat", R19a). Inpeng Suryadhay is `inpeng`. I wrote the series' form, tagged both, and noted the page's spelling in the note.
- `cal.1960-01-08.laos-13` (Hammarskjöld's telegram): Khamphan's New Year wishes, which the telegram answers, are a separate act. I entered them as `cal.1960-01-08.laos-14` and made the telegram follow them. Y2's `cal.1960-01-08.laos-12` (the *Lao Presse* prints the message) now follows the telegram, because printing comes after sending (R25c).
- `cal.1960-01-18.laos`: the page names the body, "Comité du Commerce". It does not say whose committee it is. The Check now says so.
- `cal.1960-01-04.laos-4` (the press conference of Jan. 4): the *Lao Presse* also bears out the tree's own line ("pas de 'dictature militaire'", A-11, file p. 20). I cited it for that sentence. The added words now say "by his account", because the claims about the Constitution are the spokesman's. The 10 a.m. time rests on A-8 by a claim-map row, so the same page is not printed twice.
- `cal.1960-01-07.laos` (the Palace communiqué): I kept both cites. I took out the Check's list of portfolios, because the line's short forms do not contradict the communiqué. The Check now covers only the Privy Council and the spelling.
- `cal.1960-01-07.laos-6` (Vientiane radio on the governors): the reader added the whole of the High Command's letter to the governors to this line, with a Check that the letter does not say what the line says. The letter is a different act from the radio report. I made it a new entry, `cal.1960-01-07.laos-12` (By Jan. 7). It adds the letter's line on the National Assembly, which the reader left out (file p. 10). On `laos-6` an edit (base 810f5e76) takes out the "To check:" for enclosure no. 6, because it has now been read, and adds the reader's Check and a pointer to the new entry. I dropped the reader's names op on `laos-6`, because Phoumi and Phoui are no longer in its line.
- `cal.1960-01-04.laos-9`, `cal.1960-01-06.laos-10`, `cal.1960-01-08.laos-11`: the reader cited each page twice, once by a `cite` op and once by the `add-words` item. Both would have printed. I kept the add-words item and tied the old line to it by a claim-map row (`src`). Each "To check:" sentence for the enclosure goes, because the enclosure has now been read. Each entry gets `place: vientiane`, because each document is dated at Vientiane. In `laos-10` I took the place sentence out of the added words, and I dropped the reader's Check, which held nothing to check. In `laos-11` I took the letter's number out of the line (R8a: it belongs in the cite). The Check now says the letter is dated Jan. 4, and that its words are those of the letter of Jan. 2 to the dean, which communiqué no. 9 prints. The reader said "communiqué no. 9 of Jan. 2", which is wrong: the letter is of Jan. 2, and the communiqué carries no date.
- `cal.1960-01-02.laos-5` (Sounthone's letter of Jan. 2 to Gassouin, from FRUS): the reader missed that communiqué no. 9, in the *Lao Presse* of Jan. 4, prints this letter's text (file p. 15). I cited it for the first sentence. The entry said "Made public: FRUS 1958–60, XVI (1992)", but the letter was printed two days after it was sent. An edit (base f8a62ae6) now says "Made public: the High Command's communiqué no. 9, *Lao Presse*, Jan. 4, 1960." A Check notes that the text says "current business", not "the powers of government" as Smith's telegram has it.

## New entries the audit added

Each is on a page the reader read. No rule takes any of them out. Each id is claimed in the ledger under this patch.

- `cal.1960-01-01.laos-6`: the Civil Servants' Union's delegation and wreath, split from `laos-4` (file p. 43).
- `cal.1960-01-02.laos-14`: a meeting of several services' representatives at the Direction des Conférences Internationales, Saturday, Jan. 2 (file p. 33). See "Disregarded under R0", below.
- `cal.1960-01-02.laos-15`: the Royal Palace's communiqué on the King sending his brother, Tiao Thongsouk, to Katay's bier (file p. 41). It is dated by its report, By Jan. 2. The sending followed the news of the death, which falls on Dec. 29, so the sending is out of the span. The communiqué has no date of its own, so it is entered with a Check, as the reader did with the governors' telegrams. The reader had passed over only the visit, as of Dec. 29.
- `cal.1960-01-03.laos-7`: Heurtematte at Luang Prabang on his way back, split from the trip of Jan. 2 (file p. 17).
- `cal.1960-01-07.laos-12`: the High Command's letter to the governors (file pp. 10–11), split from `laos-6`.
- `cal.1960-01-08.laos-14`: Khamphan's New Year wishes to Hammarskjöld (file p. 8).
- `cal.1960-01-08.laos-15`: the Ministry of Information's song contest, Jan. 8 and 9 at 8 p.m., at the Seng Lao cinema (file p. 24). The reader left it out as art or entertainment. R18 takes out entertainment only where it has no trace in politics or policy. This contest is run by a ministry's committee, so it is a ministry's act. It has a Check on whether it was held.

## Duplicates

No new entry repeats an entry in the tree or one of part Y2's. Every Laos entry of Jan. 1–8 and Jan. 18 was compared with the new ones. Things that look close but are separate acts:

- Y2's `cal.1960-01-04.laos-9` is the notice calling the meeting. The new `cal.1960-01-04.laos-12` is the meeting itself.
- `cal.1960-01-02.laos-5` is the letter to the dean. Communiqué no. 9 prints that letter; it is cited there, not entered again.
- `cal.1960-01-06.laos-2` is the audience of Jan. 5. The new `cal.1960-01-05.laos-9` is Sounthone's letter of the same day. The King's reply cites the letter as its own document.
- `cal.1960-01-08.laos-12` is the printing of Hammarskjöld's message. The new `laos-13` is the telegram itself.

At the merge, resolve each "duplicate of" flag on this patch's new entries with `./bib resolve ID --take keep`.

## Laos-11 and laos-9: the dates

- Y2's `cal.1960-01-08.laos-11` is Sounthone's letter no. 2/H/C. It is dated "Vientiane, le 4 Janvier 1960" on its face (file p. 9). The page bears out the reader. The entry should be dated Jan. 4.
- Y2's `cal.1960-01-04.laos-9` ("By Jan. 4, Phoumi convokes the heads of administration") is the "Avis de convocation", dated "Vientiane, le 3 Janvier 1960" (file p. 14). The reader saw this and added only a Check. This entry should be dated Jan. 3, with `when: Jan. 3`.
- How to move them. The tree already holds 274 calendar entries whose id keeps an older date while `date` was corrected. The reader's own edit of `cal.1960-01-06.laos-2` moves that entry to Jan. 5 the same way. The simplest move, and the one that matches the tree, is an `edit` with `kind: correct`. After this patch merges, run `./bib show` for each entry and set `when` and `date`. Add to `n` the sentence "The letter is dated Jan. 4." (or "The notice is dated Jan. 3."), with `settles: ['Check: the letter is dated Jan. 4']` (or the notice's Check, and laos-9's old "Check: the day of the convocation").
- If the session wants the id to match the date (a new entry and an alias): run `./bib new-id cal 1960-01-04 laos` and claim the id. Write the new entry as an exact copy of `cal.1960-01-08.laos-11` with only `id`, `when` and `date` changed. Then run `./bib combine NEW cal.1960-01-08.laos-11` and `./bib resolve NEW --take ours`; the only conflicts are on `when` and `date`. Do the same for `cal.1960-01-04.laos-9`, to Jan. 3. In that case `cal.1960-01-06.laos-2` should be handled the same way, so that all three follow one rule.
- I did not make either move in the patch. The task leaves the move to the session. A `combine` inside a patch leaves conflicts that patch-check refuses.

## What the reader left out: each ground tested against R0 and R18

- Acts of December 1959 stay out (R1; ruling 121). Each one below is dated December on its own page. Each is still named in the entry that tells of it.
  - The audience of Dec. 31 and communiqué no. 2 (file pp. 45, 42).
  - The unnumbered communiqué of Dec. 31 on Phoui's resignation (file p. 45).
  - The King's letter to Phoui, "hier" in the paper of Jan. 1 (file p. 44).
  - The Paksé visit of Dec. 28 (file p. 32).
  - The airfield inspection of Dec. 18 (file p. 41).
  - The arrêtés of Dec. 30 and the ordinance of Dec. 12 (file p. 36).
  - The King's sending of Tiao Thongsouk on the news of the death (file p. 41).
  - The reader did not list these Dec. 1959 items, which the press conference of Jan. 4 recounts: the Assembly bureau's reading of Dec. 12, the Assembly's Standing Committee's communiqué of Dec. 23, Phoui's reshuffle of Dec. 15, and the Rassemblement du Peuple Lao's communiqué on that reshuffle (file pp. 25, 23). The road accidents of Dec. 26–30 in Vientiane (file p. 24) are also missing from the list.
- The weather reports and the sunrise and sunset times (file pp. 8, 24). These are the routine of a day, with no bearing on public business (R18, "Private"; the owner's example, "a remark on the weather"). The ground holds.
- The Wattay airport timetable for Jan. 2 (file p. 43). An airline schedule is the routine of a day, with no bearing on public business. The ground holds.
- The song contest of Jan. 8–9. The ground does not hold (see above). Now entered.
- Jakhelln's covering letter to Cordier (file p. 3) is a transmittal (R18, "the passed-over papers"). The ground holds for the sending of the letter. Its own events are already entered by part Y2: the generator, the King's audience, and Heurtematte leaving. Its aside that the power has not failed is a remark, not an act.
- The meeting at the Direction des Conférences Internationales. The ground was that page A-5 is not in the file. That is not an R18 ground, and the page that dates the meeting (A-4) was read. Now entered from A-4. Only its list of services waits.

## Waits for a Sonnet reader, then an Opus audit

None of these pages is in the Tuomioja file. Each waits for another copy of the *Lao Presse*. I did not read any of them.

- Page A-5 of the *Lao Presse* of Jan. 4: the services at the meeting of Jan. 2 at the Direction des Conférences Internationales, and its subject (`cal.1960-01-02.laos-14`).
- Page A-4 of the *Lao Presse* of Jan. 1: the opening of the report on the Plan's permanent executive committee, with its day, place and speaker (`cal.1960-01-01.laos-5`).
- Page A-2 of the *Lao Presse* of Jan. 2: the dean's address to the King and the place of the New Year homage (`cal.1960-01-01.laos-2`).
- Communiqué no. 1 of the High Command. It is not in the file.
- Page A-5 of the *Lao Presse* of Jan. 2: the end of the airfield report (an act of Dec. 18, but read it in case it reports a later act).
- Tuomioja's cablegrams nos. 21 and 23 stay behind "To check:" where they bear on an entry.

## The day's order (R25c): pairs left open

I read the pages for each of these days. They give no order for these pairs:

- Jan. 2: the audience at 11:30 a.m. (`laos-8`) and the directors' meeting (`laos-9`, no hour).
- Jan. 4: Phoumi's note de service (`laos-8`) and the meeting at 8 a.m. (`laos-12`). The note confirms instructions given "at meetings" at the Presidency of the Council, but gives no day.
- Jan. 5: Sounthone's letter (`laos-9`) and the audience at 4:15 p.m. (`cal.1960-01-06.laos-2`).
- Jan. 7: the letter to the governors (`laos-12`) and the radio report (`laos-6`), whose words differ.

## People's rows for the session to add to `sources/people.yaml`

Each key and form is checked against the page named. Add these rows, then add the `name:` tags and "Names:" entries on the entries listed.

- `sing-ratanasamay: {name: Sing Ratanasamay, polity: la}`. Communiqué no. 2 prints Sing RATANASAMAY (file p. 45). Other forms in `sources/name-forms.yaml`: Singh Ratanasmay (p. 21), Sing Rathanasamay (p. 11). Tag on `cal.1960-01-02.laos-8` and `cal.1960-01-06.laos-11`.
- `amkha-soukhavong: {name: Amkha Soukhavong, polity: la}` (pp. 21, 45). Tag on the same two entries.
- `khamfone-boutsavath: {name: Khamfone Boutsavath, polity: la}` (p. 17). Tag on `cal.1960-01-02.laos-12`.
- `tiao-bovon: {name: Tiao Bovon, polity: la}`, governor of Namtha (p. 17). Tag on `cal.1960-01-02.laos-12`.
- `tiao-khamtan-ounkham: {name: Tiao Khamtan Ounkham, polity: la}`, governor of Luang Prabang (p. 17). Tag on `cal.1960-01-03.laos-7`.
- `heurtematte: {name: Mr. Heurtematte}` and `jakhelln-carl-j: {name: Carl J. Jakhelln}`, already proposed by the part Y2 audit. Tag Heurtematte on `cal.1960-01-02.laos-12` and `cal.1960-01-03.laos-7`. Tag Jakhelln on `cal.1960-01-02.laos-12`.
- `lucien-pouessel: {name: Lucien Pouëssel, polity: fr}` (p. 13) and `morisset: {name: Mr. Morisset, polity: fr}` (p. 13; the page gives no first name). Tag on `cal.1960-01-05.laos-10`.
- `p-s-nginn: {name: P. S. Nginn, polity: la}` (p. 13). Tag on `cal.1960-01-05.laos-10`.
- `thanom-prakhin: {name: Thanom Prakhin, polity: la, apart: [thanom-kittikachorn]}` (p. 31). Tag on `cal.1960-01-05.laos-11`.
- `souvanthong-phenglamphanh: {name: Souvanthong Phenglamphanh, polity: la}`, `sisouk-sisombath: {name: Sisouk Sisombath, polity: la, apart: [sisouk-na-champassak]}`, `oun-inthavong: {name: Oun Inthavong, polity: la}` (p. 36). Tag all three on `cal.1960-01-05.laos-12`, and Oun Inthavong also on `cal.1960-01-18.laos`.
- `phya-sisouvan: {name: Phya Sisouvan, polity: la}`, governor of Khammouane (p. 43). Tag on `cal.1960-01-01.laos-4`.
- `khamleuanh-boungnaseng: {name: Khamleuanh Boungnaseng, polity: la}` and `rattana-panya: {name: Rattana Panya, polity: la}` (p. 33). Tag on `cal.1960-01-04.laos-11`.
- `tiao-thongsouk: {name: Tiao Thongsouk, polity: la}`, the King's brother (p. 41). Tag on `cal.1960-01-02.laos-15`.
- Not new rows, contrary to the reader's list. Leuam Rajasombath is the series' `leaum-rajosombat`. The series' form "Leaum Rajosombat" comes from a reading of the characters; the records print Leuam Rajasombath (Palace communiqué, p. 6) and Leuam Rajasombat (p. 17). I suggest the session give the row the name Leuam Rajasombath, keep the old form in `name-forms.yaml`, and correct the two lines that use it (`cal.1960-01-07.laos`, `cal.1960-01-06.laos-11`). The row must not be confused with `leuam-insisiengmay`, who is another man. Inpeng Suryadhay is the series' `inpeng`; I suggest the row's name become "Inpeng Suryadhay". Tiao Somsanith, Bong Souvannavong and Ourot Souvannavong are already in the series and now tagged. Chao Sopsaisana is named only in a note, so he needs no row.
- Part Y2's rows (`phouangpheth-phanareth`, `bouavan-norasing`, `lien-pravongviengkham`, `samlith-ratsaphong`) stand as the part Y2 audit gave them. This patch tags none of them.

## What the merger does

1. Merge `2026-12-09-small-readings-y3`, alone. Parts Y and Y2 are merged. Its edits carry these bases, all current on Dec. 10:
   - `cal.1960-01-04.laos-4`: c924e57a
   - `cal.1960-01-06.laos-2`: 09da56e7
   - `cal.1960-01-02.laos-5`: f8a62ae6
   - `cal.1960-01-07.laos-6`: 810f5e76
   - `cal.1960-01-04.laos-9`: a51dcc01
   - `cal.1960-01-06.laos-10`: e9634465
   - `cal.1960-01-08.laos-11`: d649e27b
2. Resolve each "duplicate of" flag on the new entries with `--take keep`. There are no combines.
3. Then the session adds the people's rows and their tags, and settles the dates of `laos-11` and `laos-9` as above.

## Disregarded under R0

The session's message listed the Jan. 2 meeting at the Direction des Conférences Internationales as waiting for a Sonnet reader. R0 and R5 say that every dated event a source in hand reports is an entry. Page A-4 dates the meeting, and the reader had already read that page. So I entered the meeting from A-4. Only the part on page A-5, which is not in the file, waits. Nothing else was disregarded.
