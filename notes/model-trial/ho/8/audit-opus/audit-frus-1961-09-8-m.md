# Audit: inbox/2026-12-16-frus-1961-09-8-m.yaml

Auditor: Claude (auditor), 2026-12-17. The patch: the reader's 31 FRUS documents of Sept. 26–28, 1961 (`notes/frus-reading/1961-09-8.tsv`), with the reader's note `notes/book-checks/frus-1961-09-8-m.md` and report `notes/book-checks/report-frus-1961-09-8-m.md`. All 31 documents were read again from `sources/frus-text/1961-09.json.xz`, each with its source note and footnotes. Mended in place; `./bib patch-check` gives 0 errors (212 warnings: "one event?" and "duplicate?" flags among the patch's own entries of a day, each a different act on its page; 15 `fields-place` suggestions where a place named in the line is not where the act was done; `name-untagged` for "Moore" of Wilson Packing (XII 173) and the drafter "Wood" (XXIV 188 n.2), whom the page does not identify among the register's several men of those names).

Ops checked: 124 (122 adds; the `primary` op on the Jan. 5 Colombia entry and the `primary` op on the PFIAB entry). The mended patch has 172 adds and 2 `add-words`. Of the reader's 122 adds, 92 keep their ids (every one of them mended in `n`, 63 in `c`, 44 in tags) and 30 are redated or rethreaded under new ids (claims released and new ones taken with `./bib ledger`); none was struck. 50 adds are new.

## Faults by kind

### C28: Made public (82)

65 notes gave "Made public: FRUS 1961–63, … Check: the year" and others a bare or wrong form, though the tree gives every year (I 1988, VIII 1996, IX 1995, X 1997, XII 1996, XIV 1993, XVI 1994, XVII 1994, XX 1994, XXI 1995, XXIII 1994, XXIV 1994, XXV 2001, VII–IX supp. 1997, X–XII supp. 1998): all set to the house form. Struck where the act was public: Jacobsson's, Dillon's and Ball's addresses at Vienna (`cal.1961-09-18.economy`, `cal.1961-09-20.economy`, `cal.1961-09-19.foreign-aid`; IX 190), Black's report (`cal.1961-09-18.foreign-aid-2`), the IDA and IBRD loans and IFC's charter amendment (IX 190), Bourguiba's public statements (`cal.1961-09-08.africa`, XXI 178 n.2), and the like.

### C25: the line or cite says what the page does not (16)

- `cal.1961-09-18.economy` (IX 190): "eight other countries"; the page names seven besides the US, UK and France.
- The IDA credits and IBRD loans (`cal.1961-09-26.foreign-aid-2` … `-24`, IX 190): dated "By Sept. 26", the report's date; the page gives the fiscal year ended June 30, 1961. Redated `cal.1961-06-30.foreign-aid` … `-23`, "By June 30".
- `cal.1961-09-27.defense-soviet-forces-2` (VIII 47 n.1): Kennedy's question was asked at the Sept. 20 conference (VIII 44, its heading and date only opened). Redated `cal.1961-09-20.defense-soviet-forces`.
- `cal.1961-09-22.thailand-3` (XXIV 190): the Thai King's audience is in the summary of Sept. 18–24, not "By Sept. 22". Redated `cal.1961-09-18.thailand`, with Check: the day.
- `cal.1961-09-26.cuba-2` (XII 173 para. 10): the photostats were arranged by Sept. 27, not given Sept. 26. Now `cal.1961-09-27.cuba`.
- `cal.1961-09-27.africa` (XXI 233): the Volta meeting was given the telegram's 8:30 p.m. transmission time; the time struck, the telegram entered on its own (`cal.1961-09-27.africa-3`).
- `cal.1961-09-28.berlin-and-vienna-3` (XIV 161): "the refugees removed by helicopter"; the first group made its own way into Berlin. Split: `-6` (State's approval), `-7` (their own way), `-8` (the truck refused, permission sought), `-9` (the second group, after 20 hours).
- `cal.1961-09-28.intelligence-3`, `-4` (XXV 75): para. 5 cited from XXV 75, which prints only para. 3; cites corrected to VII–IX supp. 245.
- `cal.1961-09-22.laos-2` (XXIV 190): Savang's reply cited to n.5; it is in the body. Corrected.
- `cal.1961-07-05.economy` (XXI 387): the IMF stand-by of July 5 carried the Department's Sept. 28 position; split, the stand-by `cal.1961-07-05.africa`, Jacobsson's plan `cal.1961-09-28.africa-4`, Louw's reaction `cal.1961-09-25.africa`.
- `cal.1961-09-26.europe-and-the-alliance` (XVI 319): the Shark's port call stated as made; the page says it was planned and learned of. Reworded, place struck.
- Places not on the page struck: `cal.1961-09-05.africa-2` (paris), `cal.1961-09-08.africa` (tunis), `cal.1961-09-26.latin-america-3`, `cal.1961-09-28.africa-2`, `cal.1961-11-08.law-of-the-sea`, `cal.1961-11-17.law-of-the-sea` (washington). Places the page gives, set: `cal.1961-09-20.yugoslavia` (belgrade), `cal.1961-09-21.laos` (saigon), `cal.1961-09-22.thailand` (bangkok).
- The PFIAB `primary` op cited VII–IX supp. 245 "n.3", a note the document lacks, and added no fact: struck.
- The Jan. 5 `primary` op made Woodward's later memorandum (X–XII supp. 54) the entry's primary record; it reports the figure only. Turned into `add-words` (the $1,670,000 figure, with the document's link).

### C7: one event, one entry (14)

Compound lines split or parts made their own entries: Black's report and the governments' backing of IDA (`cal.1961-09-18.foreign-aid-2`, new `cal.1961-09-18.foreign-aid-3`); Clay's telegram of Sept. 26 and the acts it reports (`cal.1961-09-26.berlin-and-vienna`, new `-2` … `-5`, XIV 159); Harriman's talk with Dulles and Wood's draft (`cal.1961-09-26.laos-3`, new `laos-5`, `laos-6`, XXIV 188, 189); the Colombian requests (`cal.1961-09-27.latin-america`, `-2`, new `-3`, `-4`, X–XII supp. 54); Bundy's "Washington News" para. 2 (`cal.1961-09-28.defense`, new `defense-2`, `defense-3`, `berlin-and-vienna-4`, `intelligence-5`); Steinstucken (above); Kaiser's telegram (`cal.1961-09-27.africa`, new `africa-2`, XXI 233); the Newport arrival and return (`cal.1961-09-26.white-house` → `cal.1961-09-26.transition-and-staff`, new `cal.1961-10-02.transition-and-staff`, VIII 47); Diem's and Sarit's talks merged in `cal.1961-09-21.laos` (XXIV 190), split by place; `cal.1961-09-22.laos-2` repeated the Sept. 22 and 25 entries, cut to its own act; Taylor and Robert Kennedy (`cal.1961-09-28.intelligence-5`).

### C8: a record's form and number in the line (13)

Moved to the cite: telegram 601 (`cal.1961-09-26.berlin-and-vienna`, XIV 159); telegram 515 (`cal.1961-09-20.yugoslavia`, XVI 99); telegram 580 (`cal.1961-09-26.congo-2`, XX 124); telegram 287 (`cal.1961-09-22.laos-2`, XXIV 190); Deptel 561 (`cal.1961-09-26.cuba-2`, now `cal.1961-09-27.cuba`, XII 173); telegram 768 and "not printed" (`cal.1961-09-27.congo-2`, XX 125); telegram 647 (`cal.1961-09-15.congo`); telegram 624 (`cal.1961-09-28.berlin-and-vienna-2`, XIV 161); telegram 640 (`cal.1961-09-29.berlin-and-vienna-2`); telegram 116 (`cal.1961-09-28.middle-east-syria-4`, XVII 111); Deptel 284 (`cal.1961-09-28.congo`, XX 126); telegram 249 and Deptel 190 (`cal.1961-09-28.africa`, XXI 387).

### C26: a record known only from a FRUS note not behind "To check:" (43)

The reader's notes had no "To check:"; 43 now name the footnoted record in the house form ("cited by FRUS 1961–63, …, doc. N n.M"): among them `cal.1961-09-16.congo` (telegram 660), `cal.1961-09-25.cuba` (telegram 561), `cal.1961-09-26.latin-america-2` (the advisers' memorandum; Rusk Appointment Book), `cal.1961-09-28.berlin-and-vienna-2` (Clay's telegram), `cal.1961-09-26.laos-5` (the two drafts), `cal.1961-08-26.law-of-the-sea-2`, `cal.1961-09-27.law-of-the-sea-2` (XXV 496, 497 nn.).

### C5: items on the pages the reader read, each now entered (36)

Entered from the pages the reader read: Exercise Checkmate, the Greeks' view of it and Bulgaria's protests (`cal.1961-09-24.europe-and-the-alliance-5`, `-6`, `-7`, XVI 319); Ulbricht's press conference of June 15 (`cal.1961-06-15.berlin-and-vienna-2`, XIV 161); the East German refusals, identity checks, protests to Konev and Army patrols (`cal.1961-09-26.berlin-and-vienna-2` … `-5`, XIV 159); telegram 561 and the Cuban defector (`cal.1961-09-25.cuba`, `-2`, XII 173 n.7); the Argentine memorandum and the communiqué (`cal.1961-09-26.latin-america-4`, `-5`, XII 173); Welensky's part (`cal.1961-09-26.congo-4`, XX 124); telegram 660 (`cal.1961-09-16.congo`, XX 125 n.6); Britain's IMF drawing and the payments crises of 1960 and 1961 (`cal.1961-08-15.europe-and-the-alliance-britain`, `cal.1961.europe-and-the-alliance-britain`, `cal.1960.economy`, IX 190); the basic agreement and the new members at Vienna (`cal.1961-09-18.economy-2`, `-3`); the report itself (`cal.1961-09-26.economy-2`); Wood's draft and Williams's SEATO Plan 5 Plus (`cal.1961-09-26.laos-5`, `cal.1961-10-02.laos`, XXIV 188 n.2, n.3); Canada's representations and the UK approach (`cal.1961-09-27.law-of-the-sea-2`, `cal.1961-08-26.law-of-the-sea-2`, XXV 496, 497); Louw's reaction (`cal.1961-09-25.africa`, XXI 387); the restricted session (`cal.1961-09-25.laos-3`, XXIV 190); Kennedy and Goodwin on a special fund, Bowles's request to Hansen (`cal.1961-09-28.latin-america-4`, `-5`, XII 33, 84); Bundy's para. 6 on Berlin (`cal.1961-09-28.berlin-and-vienna-4`); the Syrian repudiation of the UAR (`add-words` on `cal.1961-09-28.middle-east`, XVII 110).

### C8: debriefs, and covering records with substance of their own, each now entered (9)

`cal.1961-09-26.thailand` (Johnson's memorandum to Rusk, XXIII 11); `cal.1961-09-28.berlin-and-vienna-5` (telegram 1836 to Finletter, XIV 160); `cal.1961-09-26.congo-3` (telegram 751, XX 124); `cal.1961-09-27.africa-3` (telegram 425, XXI 233); `cal.1961-09-28.laos` (Battle's weekly summary, XXIV 190); `cal.1961-10-04.vietnam` (Battle's covering memorandum, I 139, which the reader only cited; it adds substance of its own); `cal.1961-09-28.defense-soviet-forces` (Clifton's covering note, VIII 47); `cal.1961-09-26.yugoslavia-2` (the Embassy's telegram, XVI 99); `cal.1961-09-26.laos-6` (Harriman's memorandum, XXIV 189).

### C12: names (44 entries)

Named persons untagged, or tagged twice (Hansen, Diem); Bowles, who signed the Department's telegrams as Acting Secretary, now tagged on each telegram's entry. The reader's report says de Gaulle, Kibwe, Calhoun, Phoui, Desai and the Thai King have no register keys; all six have (`de-gaulle-charles`, `jean-kibwe`, `chad-f-calhoun`, `phoui-sananikone`, …, `bhumibol-adulyadej`). Two rows added to `sources/people.yaml` (`frontistis`, `sengier`); Bagley, Carcano, Dovas, Ewell, Robiliart and Welensky tagged with the register's full keys.

### C4: threads (5)

`white-house` (the restoration) for the Newport trip, and Bundy–Bowles under `foreign-aid`: both to `transition-and-staff`. The IMF and South Africa entries from `economy` to `africa` (also economy). `cal.1961-09-28.latin-america-3` from press to `latin-america`. `cal.1961-09-21.laos` also `vietnam`.

### C11: house style (14)

`cal.1961-09-26.foreign-aid-9` … `-22` (IX 190): "IBRD makes a loan to Japan, a loan, for steel" and the like; rewritten "IBRD loan to Japan for steel." (now `cal.1961-06-30.foreign-aid-8` … `-21`).

### C14: the day's order and the fields (4)

The reader's report says the day's order was not done. Times set: `cal.1961-09-23.thailand` (Thanat, "Saturday night": 02:00Z–04:00Z Sept. 24, America/New_York); `cal.1961-09-28.congo` (Canup, "this morning": 04:00Z–10:00Z, Africa/Lubumbashi; its `ok:fields-time` struck); `cal.1961-09-26.latin-america-2` (14:15Z, approx., with the Check on the printed "p.m."). `follows` across days in new entries replaced by "See" links; `cal.1961-09-27.congo-2` follows `cal.1961-09-27.congo`.

## The reader's "Passed over" rows (C31, checked against C9 and C10)

Withheld text, and unrelated matter FRUS does not print: no copy of the words to read (C1, C9). "Aggregate figures folded": now `cal.1961-09-26.economy-2`. "Telegram text not printed": the telegrams themselves are acts, entered (C33 above).

## Duplicates

`./bib dupes` on the patch: every entry is distinct from the tree's. The patch-check "duplicate?" flags among the patch's own entries of a day were each read: different acts.

## Pages

Opened: all 31 documents of the TSV (none left unread by the reader); the heading and date of VIII 44 (for n.1 of VIII 47); the headings of XX 123 and XXIV 185 in a search. No page the reader did not reach was read for content.

Tokens: about 450,000.
