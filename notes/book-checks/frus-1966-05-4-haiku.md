# Book-check: *Foreign Relations of the United States, 1964–1968*, vols. IV, VIII, IX, X, XII–XIV, XVIII, XXI, XXII, XXIV, XXV, XXIX (pt. 2), XXX, XXXIII, XXXIV (reading 1966-05-4, Haiku reader)

## Run 1 (Dec. 23, 2026; patch `inbox/2026-12-23-frus-1966-05-4-haiku.yaml`, witnesses `inbox/witnesses/2026-12-23-frus-1966-05-4-haiku.yaml`)

**The copy.** `/tmp/claude-0/s/530152238032/scratchpad/readers/texts/1966-05-4.txt`, a text file of 828 lines (the FRUS documents of May 18–23, 1966, as the frus-1966-05-4 assignment gives them, 34 documents). No page offset: each document is cited by its volume, document number and footnote number, with its history.state.gov address. The copy was not changed or deleted; nothing in it was run.

**Pages read.** All 34 documents, whole: volumes IV (doc. 142), VIII (doc. 97), IX (doc. 318), X (doc. 127, 128), XII (doc. 13), XIII (doc. 165 and its footnotes), XIV (doc. 68, 75, 76, 143, 144, 153, 154, 169, 292), XVIII (doc. 209, 536, 339, 152), XXI (doc. 13), XXII (doc. 138–144), XXIV (doc. 291), XXV (doc. 338, 339), XXIX pt. 2 (doc. 290), XXX (doc. 153, 154), XXXIII (doc. 76), XXXIV (doc. 147), and the documents of the Vietnam, Iran and China groups as listed in the entries. Documents are dated 1966-05-18 to 1966-05-23, with some earlier and later documents where the note or the record is dated differently (see Counts).

**Cites held up.** Each entry's cite to the volume, document and footnote was taken from the copy's own header line and footnote text as drafted; the cites were not re-read after the patch was built. The Made public years are the volume years (IV 1998, VIII 1998, IX 1997, X 2001, XII 2001, XIII 1995, XIV 2001, XVIII 2000, XXI 2000, XXII 1999, XXIV 1999, XXV 2000, XXIX pt. 2 2006, XXX 1998, XXXIII 2004, XXXIV 1999). Unread sources are behind "To check:" only, never cited as read.

**Counts.** 108 new entries in the patch (109 drafted; `cal.1964.china-nuclear-diplomacy` dropped, a year-only date the calendar does not carry). 14 carry `ok:fields-time`: the hour in the note is a telegram's time or a receipt time, not the act's (the telegram times 1015Z, 1520Z, 7:52 p.m., 7:15 p.m., 8:37 p.m., 4:05 p.m., 4:53 p.m., 11:19 a.m., the receipt at 3:20 p.m., and the vague "morning", "evening", "at lunch", "noon" in c). Four clock times are the act's own, set as time fields with their zones: the Johnson–Rusk call of 5:11 p.m. (cal.1966-05-27.transition-and-staff-cabinet), the Goldberg meeting 12:25–1:20 p.m. (cal.1966-05-24.china-3, a time range), and Britain's 5 p.m. London announcement (cal.1966-05-20.africa-rhodesia-3).

**Day and place.** Each entry is on the day of its record (C6, the report's day for "yesterday" and "last week"). Places are the gazetteer's keys; the place is set only where the record is a government paper or a place is given in it (C15). Missing gazetteer keys (tirana, luichow, khang-kay, naha, new-york) were not used.

**Threads.** Belgium is filed under `europe-and-the-alliance` (no belgium thread exists). India is filed under `south-asia` (no india thread), the USSR under `soviet-union`, and the Asian and African nations whose threads are being made elsewhere (belgium, east-germany, guinea, tanzania, uganda, nepal) under their parent.

**Approval date variant.** The FRUS note to doc. 141 gives the President's approval of the $200 million Iran package as May 21, to be checked against the memorandum for the record of May 23 (doc. 144). Both are entered: the May 21 margin notes on the paper (`cal.1966-05-21.middle-east-iran-arms-5`, to check), and the May 23 record of the approval (`cal.1966-05-23.middle-east-iran-arms-9`). Check: the day the President signed.

**Bundy's resignation.** McGeorge Bundy's resignation from the White House is dated Feb. 28, 1966 (the Feb. 28 Bundy resignation, [FRUS 1964–68, XIV, doc. 68](https://history.state.gov/historicaldocuments/frus1964-68v14/d68)). It is entered on that day under `transition-and-staff-nsc` (`cal.1966-02-28.transition-and-staff-nsc`), with the Mar. 1 notice of his replacement under the same thread.

**Duplicate flags (31).** `patch-check` flags 31 entries as possible duplicates. Most are duplicates of other entries in this patch (the Vietnam struggle of May 19–21, the Iran arms entries of May 21–23) or of entries of the same day in the tree. I compared each new entry with the `./bib dupes` list before its add (C7) and added nothing to an existing entry where its own unit was not already told; the flags are left for the merger to settle with `./bib resolve` or `./bib combine`. `cal.1966-05-26.africa-3` (the President's reception for the OAU ambassadors) is the same unit as `cal.1966-05-26.africa`; it is flagged, not dropped, and the merger should decide it.

**Names (warnings).** Patch-check warns on names given by a title or surname alone with no tag (Fenoaltea, Driss, Shoaib, Chairman Robertson, and others). They are flagged for the merger; no name was guessed.

**People rows.** One row added to `sources/people.yaml`: `howard-wriggins: {name: Howard Wriggins}` (name alone, no title). Tags for named persons were corrected to existing name-entry keys (for example `kosygin-aleksei`, `dobrynin-anatoly`, `brezhnev-leonid`, `harmel-pierre-c-j-m`, `wheeler-earle`, `mills-wilbur-d`, `smathers-george-a`, `talmadge-herman-e`, `feinberg-abraham`, `mcconaughy-walter-p-jr`, `nguyen-cao-ky` for Ky, and `thich-tri-quang`). Brig. Gen. Peterson (doc. 143, the military team) has no name entry and is untagged, to be given a row if a source gives his name.

**Witnesses.** 36 rows: 34 read (`x.<date>.frus-1964-68-<vol>-doc-<n>`, kind, date, form print, read), 2 open: the McNamara recommendations of May 25 on France (`x.1966-05-25.mcnamara-recommendations-france`, not held) and the JCS 2227 FY 1966 ceilings of May 17 (`x.1966-05-17.jcs-2227-fy66-ceilings`, not found).

## Passed over

None. Every unit of the 34 documents is entered, joined to an entry, or told as a "To check:" against a source not read (C10 not used).

## Leads

### Calendar

- XIII, doc. 165 n.7: Acheson's memorandum (doc. 163), not in this list.
- XIV, doc. 160 n.1: the Thompson-Dobrynin memoranda on the other subjects, S/AL Files, Lot 67 D 2, not read.

The Haiku reader's other leads are told in entries or cited under "To check:" in the merged patches; an undated-in-the-copy unit is dated by its report (C6), not a lead.

## Merger (Dec. 23, 2026)

The notes above describe the patch as the reader handed it in. The two readers were paired by document. Of the 108 new entries, 106 told units that an entry of the Sonnet reader's patch, of the tree or of another run's patch tells; they were taken out, their ledger claims released, and what they had beyond it put in as `add-words` or `check` ops (in places with wording from the text that neither reader had). Kept: `cal.1964-09-08.defense-soviet-forces` (the DDR&E study, its day and author) and `cal.1966-04-12.china-2` (the A3B shot down), both rewritten from the text. The reader's witness file was removed: its rows repeat documents the Sonnet reader's file registers (the XXX, doc. 154 row is an editorial note). `howard-wriggins` is tagged nowhere in the two patches.
