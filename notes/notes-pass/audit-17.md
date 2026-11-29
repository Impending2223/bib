# Audit of the notes pass, batch 17

Auditor: Claude (Opus), Nov. 28, 2026. Patch audited and corrected in place: `inbox/2026-11-28-notes-pass-17.yaml`, now 205 ops, 25 of them new entries, each claimed in the ledger under the patch's name. `./bib patch-check` (run in the foreground): 0 errors, 41 warnings. The warnings are the merge's usual notice that a new entry shares a day and thread with others ("one event?", "a duplicate of ...?"): each new entry is a distinct act split out under R17 and R25b, so the merger settles each flag with `./bib resolve ID --take keep`. Not merged, not built, nothing committed.

## How the pages were read

Every work was fetched once from the owner's Drive with curl (the DTIC copies of Drea and Schlight from archive.org), read for every entry of the batch that cites it, and deleted. Nothing failed to download and the Drive quota held. Books with a text layer were read with `pdftotext`, the printed page taken from the running head; the page image was checked for Berman 175 (PDF + 22) and Clifford 529 (PDF + 40). Read as page images: the NARA transcript of Edwards's testimony, pp. 7–8 (PDF 11–12); the Zhou Enlai waijiao huodong dashiji, 530 (PDF 543); the Ye Jianying nianpu, II, 977 and 984 (printed = PDF + 553); the Chen Yi nianpu, 1209 (PDF 1222); the Zhu De nianpu, III, 1966 (PDF 1972); the Chen Yun nianpu, III, 164 (PDF 169); the Liu Shaoqi nianpu, II, 660 (PDF 665); the Deng Xiaoping nianpu, III, 1947 (PDF 619); CQ Weekly Report, June 7, 1968, 1434 (PDF 70 of the 81-page scan). The Mao nianpu and the *Mao zhuan* were read in their EPUBs; Yang Jisheng's *Tiandi fanfu*, II, in its text layer (625 at PDF 47, 720 at PDF 142, 1102 at PDF 524); Chen Jian's *Zhou Enlai* in its text layer (592 at PDF 612, 622 at PDF 642). FRUS 1964–68, VI, docs. 30, 31, 43, 60, 72, 175, 178, 185, 186 and VII, doc. 76 were read in `sources/frus-text/`; Executive Order 11392 at the American Presidency Project.

Pages read: Berman 141, 144, 156–59, 175 and the notes to ch. IX; Clifford 469, 473, 489, 525–30, 531–32, 575, 582; Bernstein 474–75, 490–91, 516, 518; Branch 680–81, 704, 718–20, 747–48, 752–54; Longley 38, 56–57, 71 and n. 57, 173–74, 211, 259–60; Zaroulis 150, 156–57; Witcover 59–60, 62, 68, 72, 220–21, 240, 255; White, *1968*, 147–48, 165–66, 231, 269, 295–99; Thomas 358–60, 362, 386–87; Shesol 414, 423–24, 446; Schlesinger, *Journals*, 280–83; Schlesinger, *Robert Kennedy*, 854–55; Chester 221–23, 153, 749–50; Mrs. Johnson's diary 647–48, 661–62, 779–81; O'Brien 236–37, 260, 264; Humphrey 361, 405; Westmoreland 362; Smith 528; Califano 282, 292–93, 313, 334; Cohen 470; Solberg 348, 394–95; Goldberg 248; Palermo 120; Goodwin 488–90; Woods, *Fulbright*, 473–74, 477; Woods, *Vietnam and the Search*, 165, 168–69; McNamara, *In Retrospect*, ch. 5 at n. 18; Drea 184, 489, 491; Schlight 305; Dikötter 245; MacFarquhar 289, 315–16; Nixon, *RN*, 317.

Not read: the Public Papers' own page 509 for the signing of Apr. 11 (the Papers' 1968 volume is one PDF of 677 MB at govinfo); the words were read in the American Presidency Project's text of that item, and the cite stays to the Papers. The President's Daily Diary images were not opened.

## The reader's ops: held, changed, struck

- `cal.1967.cuba`: the edit held against the transcript, but its last sentence, Edwards's "told them the truth" of 1975, is a later recollection: moved to a gloss (R19b). "The plan" made "a plan involving members of the syndicate," the report's words.
- `cal.1968-01-25.japan-and-korea`: the 28 units and Zaroulis's twenty minutes held. Struck: "Johnson approves the call-up that evening: 14,787 men and 372 aircraft" and its Zaroulis cite; the entry already carries Drea's evening and figures as variants. Added a gloss: Johnson's later account (1971) as Longley quotes it.
- `cal.1968-01-29.vietnam-khe-sanh`: the reader put the meeting's words into the Chiefs' written memorandum. FRUS VI, doc. 31 is the meeting, 1:04–1:40 p.m. in the Cabinet Room; doc. 30, n. 1 shows the memorandum approved at the Chiefs' own meeting at 11 a.m. The words are struck from the memorandum and the meeting is a new entry, after it, with Berman and Clifford.
- `cal.1968-01-30.vietnam`: read and left held. Branch's Pleiku remark belongs to the Tuesday lunch: added to `cal.1968-01-30.vietnam-tet-2`.
- `cal.1968-01-31.vietnam-tet`: the 35 battalions and Schlight's 55 percent held. Struck: the embassy's nineteen commandos and five Americans; the embassy's raid is `cal.1968-01-31.vietnam-tet-11` (seventeen men, by the Vietnamese history), so Bernstein's and Clifford's readings go there as variants.
- `cal.1968-02-07.vietnam-khe-sanh`: the forward headquarters is Wheeler's report at the meeting, and now says so; "held" made "occupied," the record's word.
- `cal.1968-02-08.robert-kennedy`: Shesol's two sentences held. Walinsky's draft and Goodwin's polish are the drafting of Feb. 7, an entry already (`cal.1968-02-07.robert-kennedy`): moved there, with Palermo 120.
- `cal.1968-02-20.vietnam`: the edit held against Woods and McNamara; Herrick's cable reads "recorded contacts," not "reported," corrected; the claim map rebuilt and its checksum taken on the bare line.
- `cal.1968-02-23.elections-1968`: the drafting at the Perkins Motel (midnight to about 3 a.m.) and McCarthy's approval at breakfast are acts of their own: two new entries, each before the luncheon; the luncheon takes Goodwin's words for its occasion and the midday range.
- `cal.1968-02-25.vietnam-205000-2`: struck. Drea's figures are Wheeler's recommendation on his return (Drea 184), already cited on `cal.1968-02-27.vietnam`; Drea's dates of the visit, Feb. 23–25, go in as a variant.
- `cal.1968-02-27.press-and-broadcasting`: held; Branch's "if unsatisfactory" added as a variant.
- `cal.1968-03-07.robert-kennedy`: Fulbright's demand placed after the line's first sentence, where the debate has it.
- `cal.1968-03-09.robert-kennedy`: Kennedy's words to Reilly and Seigenthaler came after the dinner: a new entry.
- `cal.1968-03-11.vietnam`: held, with Woods's "Monday morning" set as the first day's time. Fulbright's "He never did answer us" is his remark to reporters after the hearing: a new entry (Mar. 12, with a Check on the day).
- `cal.1968-03-12.elections-1968-3`: White does not put "How do you liquidate that war with honor?" in quotation marks (it is his paraphrase); the line now says it as White's account, without them.
- `cal.1968-03-13.elections-1968`: Edward Kennedy's options held. The evening (after Schlesinger's return at 6:30; Dolan's books; the $4 million) is a new entry.
- `cal.1968-03-16.elections-1968-4`: the aide's words held; Mudd's CBS bulletin is a broadcast of its own: a new entry, after the leak.
- `cal.1968-03-18.king`: Lawson's call to Los Angeles was days before; the line now has Lawson meeting the plane that evening and the count, and the call is a new entry (March, before the 18th); the evening range set.
- `cal.1968-03-21.elections-1968`: the ballroom held; Hinman's calls of the morning are a new entry; the afternoon range set from Chester.
- `cal.1968-03-31.elections-1968-3`: Busby's "not a whisper" held; the 8:40 p.m. showing to Rostow and Clifford is a new timed entry, with Branch's 8:25 as a variant.
- `cal.1968-04-03.king`: King's words to reporters at Centenary Methodist and the marshals' service at 2:30 are two new timed entries; struck from the night's entry.
- `cal.1968-04-03.vietnam`: the advisers' meeting is FRUS VI, doc. 178, 3:15–5:05 p.m., a new entry. The record gives "the public appearance of hesitancy" to Katzenbach; Clifford's memoir gives it to Harriman, now a variant.
- `cal.1968-04-04.democratic-party`: the edit held but for its last clause: Johnson's cancelled plans and the trip to Hawaii are words of his televised statement, another act, and are struck.
- `cal.1968-04-06.vietnam`: the four aces and the cease-fire question held (FRUS VI, doc. 185 has the answer given to Katzenbach; the line says it is Clifford's account); the time of the meeting, 1:30 p.m., set. The helicopter flight is `cal.1968-04-07.civil-disorders-king-2`: Westmoreland added there, with a Check on the day.
- `cal.1968-04-10.transition-and-staff`: O'Brien's meeting with Johnson is a new entry, before the press conference.
- `cal.1968-04-11.open-housing`: the reader's words were Mrs. Johnson's paraphrase with quotation marks added; replaced by the Papers' words ("violence cannot redress a solitary wrong, or remedy a single unfairness"; "some twenty messages").
- `cal.1968-04-18.elections-1968-2`: Lindsay's remark on the advance copy and Morrow's after the speech are two new entries, each dated loosely with a Check.
- `cal.1968-05-28.robert-kennedy-campaign-primaries-2`: the stairway exchange, shortly before 8:30 p.m., is a new timed entry before the flight.
- `cal.1968-06-01.elections-1968`: "a set piece" (the *Sunday Times* team's judgment) struck from the line.
- `cal.1968-06-06.crime-and-hijacking-safe-streets` (not settled by the reader): CQ, 1434, read. The conference refused on June 5 is another day's act, now its own entry with Celler's words, Albert and Boggs, Ford and Poff (a Check on their day); the June 6 line takes the votes of 60–301 and 349–40.
- `cal.1968-07-16.court-fortas`: held. Califano's "so misleading and deceptive" (313, not 312) goes in as a gloss.
- `cal.1968-07-25.elections-1968`: the drafters' exchange of the afternoon struck; Humphrey's words to Van Dyk after the meeting and Van Dyk's story are a new entry. Longley's judgment goes in as a gloss.
- `cal.1968-08-25.elections-1968-chicago-5`: the flight is a new entry before the arrival.
- `cal.1968-08-28.elections-1968-chicago`: held; White's 7:55 added as a variant of the time; Nixon's "pitched battle" (RN, 317, read) as a gloss.
- `cal.1968-09-30.conservation`: the *Arizona Republic*'s headline struck (another act, of a day not given); Goldberg's $1.3 billion moved to a gloss of estimates.
- `cal.1968-10-01.china-leadership` (built on in part by the reader): the evening's fireworks are a new entry; the 10 a.m. time set; the two Zhou dashiji items made one; Zhu De, Chen Yi, Ye Jianying and Chen Yun added from their nianpu; Mao's words to Balluku added from the nianpu and the *Mao zhuan*; the dashiji's placing of the Pakistani delegation at the fireworks is a variant.
- `cal.1968-10-16.china-leadership-2` (not settled): the Liu nianpu's sentence on Lin Biao and Jiang Qing is the book's later judgment: a gloss.
- `cal.1968-10-16.vietnam`: Rostow's 9:30 a.m. memorandum to Johnson is a new entry.
- `cal.1968-10-27.elections-1968-chennault`: Clifford's "regularly in touch" added as a variant.
- `cal.1968-11-03.elections-1968`: a Check on Chester's "two Sundays before the election."
- `cal.1969-01-20.transition-and-staff-2`: "twenty in all" struck (the diary says "seventeen others").
- `cal.1969-03-12.china-leadership` (built on in part): the *Mao zhuan*'s words ("would you three, Kang, Zhang and Yao") and the nianpu's and the Deng nianpu's remark on Deng Xiaoping added; Yang dates the change of writers Mar. 13, a variant; the afternoon set.
- `cal.1969-05-13.china-leadership` (not settled): Yang, II, 625 read; the six Inner Mongolian leaders and Mao's and Lin Biao's approval added.
- `cal.1969-09-17.china-leadership-4` (built on in part): the report's title and its triangle (Yang, II, 1102; Ye nianpu, II, 984) and Jian's Kosygin briefing added; Yang's seventeen meetings a variant.
- The others held as written. Where the reader cited a short new item beside the same work's existing item, the existing item is used, so each note keeps one.

## The four leads, entered

Johnson's "Cronkite was it" is a new entry (Feb. 27), with Longley's version by Christian in the note and a Check. Johnson's answer to Sorensen through Califano was already in `cal.1968-04-26.elections-1968`, with Murphy's memorandum; the reply is now its own entry and the memorandum's line keeps the complaint. "Did you hear about the Indians?" is a new entry (June 4, the evening), with Witcover's reversed figures in a Check. The Salt Lake City night session was already `cal.1968-09-29.elections-1968-humphrey-6`; O'Brien's and Bernstein's pages are added to it, with Bernstein's 4 a.m. as a Check.

## Left for a later pass

These were met on the pages and not done in this audit, for want of room in one run, and are not passed over: splitting McNamara's call of 7:24 a.m. and Westmoreland's report of Feb. 1 out of `cal.1968-01-31.vietnam-tet`; the airport and the McCarthy meeting in `cal.1968-03-13.robert-kennedy`; the night's three hours (11 p.m., 5 a.m., 7 a.m.) in `cal.1968-03-15.robert-kennedy-campaign-2`; Kansas State and the University of Kansas in `cal.1968-03-18.robert-kennedy`; Johnson's 5:05 p.m. statement and the note through Vientiane in `cal.1968-04-03.vietnam`; the Apr. 7 meeting in `cal.1968-04-06.vietnam`; the crossing at 11:30 a.m. and Johnson's statement in `cal.1968-12-22.japan-and-korea`; Dutton's telegram in the Oregon flight. Dated acts met and not yet entered: Kennedy's decision to speak on Tet, four days before Feb. 8 (Palermo 120); Rusk with Dobrynin, Oct. 13 (Clifford 575); Johnson's call to O'Brien after the press conference, Apr. 10 (O'Brien 237); Nixon watching the night of Aug. 28 on television (RN 317); Mao's remarks of Mar. 22 and Apr. 23, 1969 on Deng (Deng nianpu, III, 1947). Not dated by its page, a lead: the *Arizona Republic*'s headline (Goldberg 248); Goldwater's lobbying for the project (Goldberg 248).

## Under R0

The brief narrowed nothing; nothing was disregarded.
