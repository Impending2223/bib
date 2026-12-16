# Small readings, part x7: the audit (Dec. 10, 2026; Opus)

Patch `inbox/2026-12-10-small-readings-x7.yaml` and held file `inbox/held/2026-12-10-small-readings-x7-held.yaml`, checked against their pages and corrected in place. The patch now passes `./bib patch-check` with 0 errors. The held file shows 21 errors, all of one kind: its parts name parents that only x5 and x6 add. I did not merge, build or commit. R0 was followed whole.

## What I read again

Every op was checked against its page, as images where the text layer was poor:

- Bulletin, Nov. 14, 1960, pp. 768–70 (the close of Wadsworth's statement; the list of documents).
- U.N. docs. S/4477; S/4480; S/4482 and Add.1, Add.2, Add.3; A/4468; A/4492; A/4501; A/4515's listing; A/4521.
- Bulletin, Sept. 5, 1960, pp. 377–83 (Lodge, the five-power report).
- Bulletin, July 18, 1960, p. 89; July 11, 1960, pp. 39 and 42 (Herter's news conference); June 27, 1960, p. 1018; June 13, 1960, p. 961; Aug. 22, 1960, p. 267.
- U.N. doc. A/AC.73/3, pp. 20–53 and 64–65 (the South West Africa hearings).
- ECOSOC resolutions 752 to 790 (not 766, 767, 774), every page from the page image.

## Changes, with their pages

Patch:

1. `cal.1960-09-07.congo-24` is removed, and its ledger claim released. It was a second entry for the fourth report, S/4482, which the tree already holds as `cal.1960-09-08.congo`. That entry instead takes S/4482 as its primary record for the fund (pp. 3–4), and the report's figures as new words (pp. 2–3). Its "To check" on the report is removed. A Check asks the day: the report is dated Sept. 7, and the *Times* has it issued just after midnight.
2. `cal.1960-09-09.congo-20`: the line now holds the rest of the Belgian reply on p. 3 (the Belgian experts in the gendarmerie, not contrary to the July 22 resolution; under local authority; no automatic return to the Belgian Army; their withdrawal would disorganize the gendarmerie and police). The line was shortened to make room. Page 4 is not read.
3. `cal.1960-09-04.congo-5` (tree): the reader's S/4482/Add.3 primary now ends with its parenthetical. An edit removes Add.3 from "To check" and folds the reader's dates into the Check on the day. "Made public" now names Add.3 of Sept. 10, 1960, not FRUS: the note was circulated then (R27).
4. `cal.1960-08-29.united-nations-2` (tree): the S/4480 primary is tied to the first sentence only; p. 1 is the covering letter and does not give the resolutions' content. An edit removes the "To check" on the same letter.
5. `cal.1960-09-24.middle-east` (tree): corrected to Sept. 29 (`kind: correct`). The request letter, A/4521, is dated Sept. 29. FRUS's memorandum of Sept. 24 says only that the delegations had decided to ask. The edit settles "Check: the day of the request" and folds in the reader's to-check on S/3865. Its place is unset, as the letter gives none. `cal.1960-09-24.middle-east-2` loses its `follows` on it and its "See" to it, since the two are now on different days. The reader's three separate ops on the entry are replaced by this edit.
6. `cal.1960-09-28.africa` (tree): the Bulletin listing is tied to the letter's sentence only.
7. `cal.1960-06-27.testing-13` (tree): the reader's cite claimed p. 379 bears the line, which it does not. It becomes new words, the quoted charge that the Western Powers "failed to take a single step" (p. 379).
8. `cal.1960-06-02.testing` (tree): p. 1018 n.1 answers the Check on to whom the letter went. The line takes new words: the note made public, sent to the heads of all governments with representatives in Moscow and to the United Nations. Eisenhower is added to its names. "Made public: FRUS" is removed, since the note was public June 2 (R27). The Check keeps its second question.
9. `cal.1960-09-19.united-nations-5`: the Bulletin lists A/4468 alone ("Sept. 19, 23 pp."), not A/4467 or A/4427.
10. `cal.1960-09-23.soviet-union-un-5`: the date line is legible ("23 September 1960"), so the Check is removed. The letter is Khrushchev's and is now said so. The draft Declaration is distributed as A/4502; A/4501 holds the letter and memorandum, which quotes the draft's three paragraphs (p. 3). A/4502 goes to "To check".
11. South West Africa, July 5: Kozonguizi's "Baveyton" is "Daveyton" (p. 31). His statement ends on p. 31, so the Check is removed. Nujoma's pages are corrected: the refusal of May 7 is at p. 40, the letter at 41 n.10. Kerina's line takes "morally and politically unfit" (p. 47) and his requests (p. 51). The parent takes "To check" on SR.132 and 133, where all three answered questions (nn.5, 6, 12).
12. South West Africa, Aug. 11: Kerina's pinpoint is p. 53, the only page read. "He attaches passes and permits" is removed, as p. 53 does not bear it. The *Sunday Times* is cited on p. 53, not n.13. In Nujoma's line (pp. 64–65): Tuhandeleni's exile is "between the Okavango and Ovamboland, near the Angolan border". June 1 is the day the cattle were seized, not of the shooting. The Nelengani order, Martin Joseph's arrest and the appeal to the Committee are added (p. 65).
13. Bulletin, Sept. 5: `cal.1960-06-28.testing-4` loses "which the Soviet bloc did not do in breaking off", the report's argument. It also loses Eaton's tag, as the line does not name him. `cal.1960-08-16.soviet-union-2` loses Lodge's answer, which is his own act in x6's entry. `cal.1960-08-12.testing-9` loses its second sentence, which is x6's report entry, and points back to June 27 and July 2. `cal.1960-07-31.testing` cites p. 382 for Padilla Nervo as Chairman.
14. `cal.1960-08-06.testing`: "Made public" is removed; the release was itself public.
15. `cal.1960-06-07.testing-6`: the line names Khrushchev and Eisenhower, as the note does ("from the Chairman ... to the President").
16. Herter's news conference of June 24 (Bulletin, July 11, pp. 39, 42). Under ruling 114 as amended, each opening statement and each answer is a part. New parts: the Korea anniversary (`cal.1960-06-24.korea`), Howe's press conference (`cal.1960-06-24.latin-america-8`) and the President's trips (`cal.1960-06-24.japan-and-korea-far-east`). The reader's `soviet-union-2` held three answers and had the policy-change answer wrong: Herter said the Geneva attitude may show a change in future, and he detects none so far. It is now three parts: which party (`-2`), policy change (`-4`) and propriety (`-5`). In `soviet-union-3`, the Leninism answer was inverted; it is now "possibly to justify his own orthodoxy with his present policies". `follows` links set the transcript's order: the three statements, then disarmament, which party, policy change, propriety, Leninism, Kishi.
17. U-2 at the Council: `cal.1960-05-26.soviet-union-u2-6` pointed to an NSC meeting; it now points to `cal.1960-05-23.soviet-union`, the debate of May 23–26. Its Check asked about the amendments of May 26, but these were voted May 27; it now asks for the meeting's record. `cal.1960-05-27.soviet-union-u2` points back to the same debate.
18. ECOSOC: the parents of Apr. 19, Apr. 21 and July 8 no longer say "among others". No page shows another resolution of those meetings; "To check: any other resolutions of the meeting" stays. 761 B is dated "21 April 1960" on p. 7 (checked at high resolution), not Apr. 20; that Check is removed. 752: "the agencies' executive heads". The rest of 752–764, 768, 769 and 775 is verified as written.
19. Places (R26a): a place no page gives is unset. These are the credentials of June 8, Herter's news conference and its parts, the ECOSOC resolutions, the U.N. documents of Sept. 9–23, the Council votes of May 26–27, and Aug. 6. Where a line names a city that is not where the act was done, the entry is tagged `ok:fields-place`. `ok:fields-time` is on `latin-america-8`, whose 2:30 is Howe's hour, not Herter's.
20. Korea's ambassador is printed "Chong Il-kwon" on p. 1018. The line keeps the series' form, Chung Il-kwon, with its tag.

Held file:

1. The `follows` putting x6's `cal.1960-08-17.testing-2` after `cal.1960-08-16.testing-3` is struck. It ran across two days; the dates give that order.
2. The `add-words` on x5's `cal.1960-10-19.testing-2` is rewritten. p. 769 does not say "greatest service ... without delay"; those are Lodge's words of Aug. 16 (Sept. 5, p. 377). The proposals recalled are conventional armaments in controlled depots (pp. 768–69), not fissionable materials. The new words follow the page: the 1.7 million second step, the "control without disarmament" charge called baseless, the dangers, priority to concrete agreements, negotiations renewed as soon as possible. Pinpoint 768–69.
3. 776: "notes with approval", not "approves". 770 F: the Secretary-General is to invite governments. 783 II: it assents to the preparation of the draft agenda, not to an agenda. 785: the Executive Chairman, not the Board, may authorize urgent commitments up to the set percentage. The rest of 765, 770–773 and 776–790 is verified.
4. ECOSOC places unset, as in the patch.
5. New: Lodge's history of 1946–58 (Sept. 5, p. 377) is named in his Aug. 16 statement by an `add-words` on `cal.1960-08-16.testing`, with Eisenhower added to its names (ruling 121; below).
6. The ids the X8 audit's held links name for 776–790 (`cal.1960-08-03.united-nations-15` to `-29`) are the ids my held entries carry. Nothing needed changing.

## Entries now added

New ledger claims, all under the patch:

- Herter's news conference: `cal.1960-06-24.korea`, `cal.1960-06-24.latin-america-8`, `cal.1960-06-24.japan-and-korea-far-east`, `cal.1960-06-24.soviet-union-4`, `cal.1960-06-24.soviet-union-5`.
- South West Africa, the events the two statements date (R5), each "by Nujoma's account" where his statement is the only source (R24):
  - Jan. 11, the Commission of Inquiry's use of seized letters (`cal.1960-01-11.africa-4`; the raids of Dec. 28, 1959 named in it, ruling 121).
  - May 7, the refusal to transmit petitions (`cal.1960-05-07.africa`).
  - June 1, Nghijalua's cattle (`cal.1960-06-01.africa-2`).
  - June 14, Tuhandeleni's arrest, from the telegram of June 15, "yesterday Tuesday" (`cal.1960-06-14.africa-3`), and Kashikuka's (`cal.1960-06-14.africa-4`).
  - June 17, Homateni and eleven deported (`cal.1960-06-17.africa-2`), Tuhandeleni's exile (`-3`), and Ja-Toivo's rearrest (`-4`).
  - June, Potgieter's assaults (`cal.1960-06.africa-3`).
  - By Aug. 11, the Nelengani order (`cal.1960-08-11.africa-6`) and Martin Joseph's arrest (`-7`).
- Two dates conflict, and Checks say so. Tuhandeleni's arrest is June 14 by the telegram and June 17 by the August statement. The telegram can be read to put Ja-Toivo's rearrest on June 27.
- Not entered: Akuenje's arrest at Cape Town and Huaraka's refused passport (p. 41) carry no date and may fall before the span. The threats to the headmen and the camp have no date, and stay in the statement's line.

Rows added to `sources/people.yaml` (ruling 172), each key the name as the record prints it: `hosea-kutako`, `witbooi`, `h-ja-toivo`, `eliaser-tuhandeleni`, `kashikuka`, `s-homateni`, `l-nelengani`, `martin-joseph`, `nghijalua`, `potgieter`, `goeiman`. The reader's July 5 and Aug. 11 Nujoma lines now carry these names and tags.

## The reader's two defaults, settled

1. Lodge's history of 1946–58 (Sept. 5, p. 377). The span opens in January 1960, so those proposals get no entries of their own (R18). Ruling 121 asks that they be named in the entry of the span that recounts them, which is Lodge's statement of Aug. 16 (x6's `cal.1960-08-16.testing`). The reader named them nowhere. The held file now adds them to that entry, since only x6 gives that line its present words.
2. A resolution adopted at one meeting is one entry, its lettered parts told in its line. The resolutions of one meeting are parts of one parent. This stands. It is ruling 114 as amended, applied to resolutions as x5 and x6 did: a sitting is one parent, and each act at it a part. A meeting with one resolution reported (752, 768, 769, 775) is one entry ("it's just one entry, not a parent with a part").

## For the merger

- Merge the patch as it stands. Every "duplicate?" flag is a same-day entry on another matter; answer each with `keep`. I checked the flagged days for the Council, disarmament, Soviet and Herter entries.
- The tree's range entry `cal.1960-05-23.soviet-union` (May 23–26) ends with the vote of May 26, which is now its own entry. A later edit could take that sentence out of the range entry.

## After the X5 and X6 merges

Merge the held file once both are in. For each op:

- `cal.1960-08-16.testing-3`: a part of x6's sitting `cal.1960-08-16.testing-2`. Its `follows` after x6's `cal.1960-08-16.testing` stands.
- The `add-words` and `names` on `cal.1960-08-16.testing` (Lodge's history): apply after x6's edit of that entry. Applied before it, x6's edit would conflict.
- `cal.1960-07-08.united-nations-9` (765): a part of x6's `cal.1960-07-08.united-nations-3`, the 1116th meeting. That parent should then say "adopts resolutions 765 to 767 (XXX)", without "among others".
- `cal.1960-07-25.united-nations-4` to `-7` (770–773): parts of x6's `cal.1960-07-25.united-nations`, the 1129th meeting. That parent should then say "adopts resolutions 770 to 774 (XXX)". Its "To check: resolution 790 (XXX), parts A and B ... pp. 15–16" should go, since that is 773 A and B, now entered. 769 is of the 1128th and 775 of the 1131st meeting, so neither belongs to it.
- `cal.1960-08-03.united-nations-15` to `-29` (776–790): parts of x5's `cal.1960-08-03.united-nations`, the 1132nd meeting. With x6's parts for 791 and 799–804, the parent should say "adopts resolutions 776 to 804 (XXX)". Its "To check" should then ask only for any others of the meeting.
- The `add-words` on x5's `cal.1960-10-19.testing-2`: apply as rewritten.
- The X8 audit's held links to 776–790 resolve to these ids once the held file is in.

## Waiting for a Sonnet reader (an audit makes no first reading)

- A/AC.73/3: pp. 54–63 (the rest of Kerina's Aug. 11 statement, the *Sunday Times* passage) and pp. 66–248. Also the letter of May 7 as reproduced, and the passes.
- A/AC.73/SR.132, 133 and 155 (the petitioners' answers).
- U.N. docs. S/4482/Add.3, p. 4; A/4502 (the draft Declaration); A/4467 and A/4427; S/3865.
- Bulletin, July 11, 1960, pp. 40–41 and 43–44; Aug. 22, 1960, pp. 268 on.
- The Security Council's records of May 23–27, 1960, and the Disarmament Commission's record of Aug. 16, 1960.
- The order of adoption in E/SR.1115, 1116, 1127–1129, 1131, 1132 (the reader's item 7).
- The TIAS texts of the 13 treaty actions in the Bulletin's table of Nov. 14, 1960. HathiTrust's catalogue (record 000888531) lists *United States Treaties and Other International Agreements* in full view. Vol. 11, pt. 1 (TIAS 4399–4462): uc1.c109575792, mdp.39015040112719, osu.32435032765653. Vol. 11, pt. 2 (TIAS 4463–4667): uc1.c109575808, mdp.39015040112727, msu.31293012256917, osu.32435032765661. Vol. 12, pt. 1 (TIAS 4668–4835): uc1.c109575817, mdp.39015040112735. HathiTrust's pages refused this machine (a challenge page). The reader needs a machine or a copy HathiTrust serves. The inventory of copies lists no UST or TIAS copy.
