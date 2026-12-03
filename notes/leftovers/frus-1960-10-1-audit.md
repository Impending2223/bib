# FRUS documents of Oct. 1–5, 1960, list 1: the audit

Audit (Opus, Dec. 3, 2026) of the Sonnet reader's patch `inbox/2026-12-03-frus-1960-10-1.yaml` and note `notes/leftovers/frus-1960-10-1.md`. The patch is corrected in place. It now holds 98 adds (the reader's 62, 44 of them changed, and 36 new) and 9 ops on entries in the tree (the reader had 7: 2 struck, 4 rewritten, 1 kept, 4 new). `./bib patch-check` shows 0 errors and 146 warnings, every one a duplicate flag (below).

## What was read

- The 29 documents of `notes/frus-reading/1960-10-1.tsv`, whole, with their source notes and footnotes, from `sources/frus-text/1960-10.json.xz`, each line of the patch checked against its page word by word.
- FRUS 1958–60, II, docs. 204 and 215 (editorial notes on the Assembly of Oct. 3 and Oct. 5), and IX, doc. 226, for the tree's entries of those days.
- The *Department of State Bulletin*, Oct. 24, 1960, 656 (Wadsworth's statement of Oct. 3, press release 3518), on archive.org.
- The tree's entries of every day the patch touches, the ledger, and the other open patches (`-10-2` to `-10-8`, `after-merges-2` and the rest in `inbox/`).

## Ops on entries in the tree

- cal.1960-10-03.soviet-union-un: the primary (doc. 206) is rewritten to say what it gives (the afternoon meeting opened by the address at 3 p.m.; A/PV.883; the *New York Times*, Oct. 4, for the ovation). The edit (kind: expand, base c4122a7c, with the hour, 3 p.m.) is checked against doc. 206 and tightened to about 100 words. A new `check` op: the tree's note gives the address as A/PV.882 (from X, pt. 1, doc. 166), doc. 206 gives A/PV.883.
- cal.1960-10-04.united-nations: the primary (doc. 212 n.2) checked and kept.
- cal.1960-09-28.laos-2: the add-words rewritten without "By telegram 646 of Sept. 29" (no document's number in a line); the record stays in `text:`. A new `names` op adds Kong Le and Boun Oum, whom the added words name.
- cal.1960-09-30.indonesia: the add-words struck. It put into a Sept. 30 line what Herter told Nash on Oct. 3, and doc. 207 n.4 says no record of a Herter–Nasution talk was found, so the page does not bear that this is the talk. The point is kept in cal.1960-10-03.soviet-union-un-5, with a Check asking which talk it was.
- cal.1960-10-05.soviet-union-un: the primary (doc. 214 n.2) struck. The note gives Argentina's point of order, not the striking of the titles that the line records; doc. 215, already the entry's source, gives the decision. A new `edit` (kind: correct, base b25f2447) sets the hour from doc. 215 ("That evening", nearly 3 hours): time_range 23:00Z Oct. 5 to 02:00Z Oct. 6, band evening, range_basis record, in place of the workday afternoon set by kind. The `follows` op (after cal.1960-10-05.soviet-union-un-3) is kept, its basis now citing docs. 214 n.2 and 215.
- cal.1960-10-02.soviet-union-un (Eisenhower's reply to the five): a new `follows` op, after cal.1960-10-02.soviet-union-un-2, since at that conference Eisenhower was still "working hard on a reply" (doc. 601). The reader's Check on that order is settled by it and dropped from -un-2.

## The reader's adds: changed

- Lines brought to about 100 words (R8a, ruling 114): cal.1960-09-28.middle-east, cal.1960-10-01.united-nations, cal.1960-10-01.laos-2, cal.1960-10-02.soviet-union-un-2, cal.1960-10-02.laos-3, cal.1960-10-03.africa-algeria-morocco, cal.1960-10-03.middle-east, cal.1960-10-03.berlin-and-vienna, cal.1960-10-03.soviet-union-un-5, cal.1960-10-03.soviet-union-un-7, cal.1960-10-04.soviet-union-un-2, cal.1960-10-04.united-nations-3, cal.1960-10-04.united-nations-4, cal.1960-10-04.europe-and-the-alliance-5, cal.1960-10-04.europe-and-the-alliance-6, cal.1960-10-05.soviet-union-un-2, cal.1960-10-05.defense-4. Two stay near 120 because the record will not bear less: cal.1960-10-03.europe-and-the-alliance (the President's decision on the NATO missile force, with its reasons, its figures, 300 missiles, 19 and 40 boats, $225 million against $750 million, two more boats in 1962, and the agreed formula) and cal.1960-10-04.europe-and-the-alliance-5 (the breakfast with Spaak: the force's form, France, the letters, Congress, who decides on use, the weapons).
- Corrections of fact: cal.1960-09-28.middle-east (Koirala was among those discussed; name and tag added); cal.1960-09-28.laos-5 (the Embassy, not Brown, would release the money; Brown's tag removed); cal.1960-10-01.united-nations (the U.K. Mission, not London, makes the recommendation; "if not withdrawal" restored; Wadsworth named); cal.1960-10-02.laos-3 (Brown judges negotiation with the Pathet Lao inevitable and would remind Souvanna of its risks; the reader had only "warned against"); cal.1960-10-03.soviet-union-un-5 (Nash's "conversation last April" is his own with Khrushchev, now linked to cal.1960-04-18.soviet-union-2; "you and him" quoted; Djuanda named); cal.1960-10-04.soviet-union-un-5 (the Home–Nehru talk and Bhutto's later account taken out of the Afro-Asian meeting's line: the first is its own entry, the second is in Bhutto's call of Oct. 5); cal.1960-10-04.soviet-union-un-4 (the approval by Herter and Macmillan is its own entry); cal.1960-10-03.soviet-union-un-4 (Averoff's seconding speech is its own entry, cal.1960-10-03.soviet-union-un-8; A/L.316 out of the line, into the note); cal.1960-10-04.soviet-union-un-2 (the Popović and Tito clauses are their own entries); cal.1960-10-04.europe-and-the-alliance-6 (Burgess's report of the French informing Spaak is its own entry, cal.1960-10-01.europe-and-the-alliance-2); cal.1960-10-05.defense-5 (the Planning Board's discussion is its own entry, cal.1960-10-05.defense-3; Irwin named; the writer put to a Check; the `follows` on defense-4 removed, since nothing in either record orders them); cal.1960-10-06.latin-america-peru ("at his own request" is not in the note; Neal named); cal.1960-10-01.united-nations-3 (the Mission's sending of the text is its own entry, cal.1960-10-01.united-nations-4).
- The four "similar instructions" telegrams (cal.1960-10-01.united-nations-2, cal.1960-10-05.united-nations-2, cal.1960-10-06.united-nations, cal.1960-10-06.united-nations-2): FRUS prints none of them, only calls them similar to the Tunis telegram, so the lines now say that and give no substance of their own. The Dakar line, of Oct. 1, no longer points forward to the Tunis entry.
- cal.1960-10-03.soviet-union-un-6 (Wadsworth's statement): the *Bulletin* text read and the line written from it, with its cite.
- cal.1960-10-03.europe-and-the-alliance-2 and cal.1960-10-03.middle-east (two lunches): time_range workday midday from the record's "luncheon" and "lunch"; a Check on the first, since Jones lunched with Jawad alone that same day by doc. 220.
- cal.1960-10-03.europe-and-the-alliance-3 (Dillon and Spaak): afternoon, from doc. 269 ("yesterday afternoon").
- cal.1960-10-03.latin-america-peru: the three callers named and tagged (register rows below; FRUS's notes 2 and 3 have their titles crossed, which the cite says).
- cal.1960-10-03.berlin-and-vienna: "(Morris)" out of the line, "signed Morris" into the cite.
- cal.1960-10-04.cuba-2: "Made public" gives the 1981 *Declassified Documents* release in part (doc. 586 n.1) and FRUS 1958–60, VI (1991) in full.
- cal.1960-10-04.united-nations-4: Per Lind named and tagged; the forward "See" to Oct. 12 removed. cal.1960-10-12.united-nations-2 now reads as the speech Unden said he was to give, the Check kept.
- cal.1960-10-04.united-nations-5: Dillon named in the line, as Names listed him.
- cal.1960-10-05.united-nations: when "By Oct. 5", with a Check on the day.
- cal.1960-10-05.south-asia-2: the line now says Bhutto reports telling the three; the telling is its own entry.
- cal.1960-10-05.soviet-union-un-3: the Eisenhower and Khrushchev names and tags removed (the line names neither); doc. 215 cited for the evening meeting.
- Name tags corrected: the King (savang-vatthana) on cal.1960-10-01.laos-2 and cal.1960-10-02.laos-3, named in both lines; Norstad on cal.1960-10-03.europe-and-the-alliance; tags of persons no longer in a line removed (Phoumi and Bounleut on laos-3; Kong Le and Phoumi on laos-2; Goodpaster on cuba-2; Eisenhower on Meeker's paper; Nasser, Sukarno and Nehru on Bhutto's call).
- Double spaces in the notes of cal.1960-10-01.laos-2, cal.1960-10-03.soviet-union-un-4, cal.1960-10-03.soviet-union-un-6, cal.1960-10-11.latin-america-peru, cal.1960-10-12.latin-america-peru and cal.1960-10-12.united-nations-2 removed.

## The reader's adds: checked and kept as written

- cal.1960-09-30.united-nations, cal.1960-09-30.berlin-and-vienna-4, cal.1960-10-01.laos-3, cal.1960-10-01.laos-4, cal.1960-10-02.united-nations, cal.1960-10-02.soviet-union-un-3, cal.1960-10-02.laos, cal.1960-10-02.laos-2, cal.1960-10-03.laos-2, cal.1960-10-03.latin-america-peru-2, cal.1960-10-04.soviet-union-un, cal.1960-10-04.united-nations-2, cal.1960-10-04.soviet-union-un-3, cal.1960-10-04.soviet-union-un-7, cal.1960-10-05.united-nations-3, cal.1960-10-05.europe-and-the-alliance-4, cal.1960-08-30.latin-america-peru.

## Added by the audit (36 entries, each claimed in the ledger under this patch)

- From doc. 412: cal.1960-10-01.laos-5 (the British, French and Australians told the substance of the instruction to Brown, all but his passage).
- From doc. 414: cal.1960-10-01.laos-6 (Phoumi, through Colonel Houmphan, suggests the King invite Souphanouvong to the political talks, para. 8).
- From doc. 205 and n.2: cal.1960-10-01.united-nations-4 (the Mission sends the Guinean text and proposes Boland rule it out of order).
- From doc. 270 and n.1: cal.1960-10-01.europe-and-the-alliance-2 (Couve de Murville tells Spaak of the stockpile negotiations, "last Saturday").
- From doc. 268 n.3: cal.1960-10-02.europe-and-the-alliance (Herter's briefing memorandum for the Spaak breakfast).
- From doc. 220: cal.1960-10-02.middle-east (Hussein and Jawad meet), cal.1960-10-02.middle-east-2 (Jordan recognizes Iraq's "form of government"; Jawad denounces Faisal's assassination), cal.1960-10-02.europe-and-the-alliance-france (the demonstrations in Paris), cal.1960-10-03.middle-east-4 (the Afghan Ambassador to Jones on Hussein's speech), cal.1960-10-03.middle-east-5 (By Oct. 3, Iraq settles the A–B–C case).
- From docs. 299 n.6, 209 n.4 and 220 n.1: cal.1960-10-03.middle-east-3 (Hussein addresses the Assembly, the morning meeting).
- From doc. 207 n.3: cal.1960-10-03.south-asia (Nehru addresses the Assembly, the morning meeting).
- From docs. 209 and 299: cal.1960-10-03.soviet-union-un-8 (Averoff seconds postponement, the afternoon meeting, after Hammarskjöld's address).
- From doc. 268: cal.1960-10-03.europe-and-the-alliance-4 (the meeting in Goodpaster's office on the paper's wording) and, from nn.6–7, cal.1960-10-03.europe-and-the-alliance-5 (Merchant sends Irwin the revised paper and the agreed formula).
- From doc. 299: cal.1960-10-03.europe-and-the-alliance-turkey (By Oct. 3, Sarper's hour and a quarter with Khrushchev), -turkey-2 (By Oct. 3, Sarper meets Tito and Nasser), -turkey-3 (Sarper leaves for Turkey, "yesterday" from Oct. 4); cal.1960-10-04.yugoslavia (By Oct. 4, Popović rebukes Averoff), cal.1960-10-04.yugoslavia-2 (By Oct. 4, Popović to Wadsworth on the Australian amendment and the U-2), cal.1960-10-04.yugoslavia-3 (Tito leaves New York), cal.1960-10-04.europe-and-the-alliance-7 (By Oct. 4, Averoff's Bucharest report through Briggs).
- From doc. 210 n.2: cal.1960-10-04.united-nations-6 (the delegation's meeting that morning; FRUS found no record of it, which the line and its Check say).
- From doc. 213 n.1: cal.1960-10-05.soviet-union-un-6 (Eisenhower sees the telegram, by Goodpaster's notation, dated by the telegram's day of receipt, R15a, with a Check).
- From doc. 213: cal.1960-10-04.soviet-union-un-8 (Herter and Macmillan approve the U.S.–U.K. text) and cal.1960-10-04.soviet-union-un-9 (Home sees Nehru); Matsudaira's wire to Tokyo put into cal.1960-10-04.soviet-union-un-6, which now follows -un-5 and -un-9 by the telegram's "in view of clear intention of Nehru".
- From doc. 214: cal.1960-10-05.south-asia-3 (By Oct. 5, Bhutto to Nehru, Tito and Nasser) and cal.1960-10-05.soviet-union-un-4 (By Oct. 5, Pakistan's delegation meets Menzies on the Australian amendment).
- From doc. 267: cal.1960-10-05.defense-3 (By Oct. 5, the Planning Board's discussion of the limited-war study).
- From doc. 270 n.2: cal.1960-10-07.europe-and-the-alliance (circular airgram 3258 sends the NATO capitals the non-military planning paper).
- From doc. 268 n.5: cal.1960-09-10.europe-and-the-alliance (By Sept. 10, Norstad and Spaak on medium-range missiles).
- From doc. 269 n.3: cal.1960-09-12.europe-and-the-alliance-france (By Sept. 12, Norstad and Debré on air defense, by Kohler's memorandum) and cal.1960-09-28.europe-and-the-alliance-5 (the North Atlantic Council approves integrated air defense and the press statement).
- From PE–50 n.6: cal.1961-01-19.latin-america-peru (By Jan. 19, 1961, Peru's bill under study by special committees of each house).
- From doc. 215, read for the tree's entry of Oct. 5: cal.1960-10-05.soviet-union-un-5 (the five's draft revised at the morning meeting, A/L.317) and cal.1960-10-05.united-nations-4 (Delgado's address, Khrushchev pounding his desk).

## Register rows (appended to `sources/people.yaml`, ruling 130)

- milo-m-brisco, martin-jones, per-lind, robert-alcock, eugene-burns (apart from burns-e-l-m, the Canadian general), representative-delgado (FRUS: "Philippine Representative Delgado"). Colonel Houmphan was already a row (colonel-houmphan); George Colley is colley-george.
- Untagged, with the ground: Moore of the U.K. delegation, Hoshi and Matsudaira of Japan, FRUS gives each a bare surname with no title (ruling 130); the Afghan Ambassador is unnamed.

## Duplicates

- True duplicate in another open patch: cal.1960-10-07.middle-east-7 in `2026-12-03-frus-1960-10-3.yaml` (Hussein addresses the General Assembly, "By Oct. 7", from Eisenhower's word of Oct. 7) is the address of Oct. 3 entered here as cal.1960-10-03.middle-east-3, dated by docs. 220 n.1, 209 n.4 and 299 n.6. Keep this patch's entry; at the merge, `./bib combine cal.1960-10-03.middle-east-3 cal.1960-10-07.middle-east-7`. The other patch is not edited.
- The reader's note named cal.1960-10-05.defense-3 and cal.1960-10.vietnam in the -10-2 patch; neither id is there now. The id cal.1960-10-05.defense-3 is now this patch's (the Planning Board), claimed in the ledger after -10-2 gave it up.
- No other add has an entry in the tree, the ledger or another open patch. Cal.1960-10-03.middle-east-2 in -10-3 (Hussein calls on Herter) and the -10-3 call of Jawad on Herter (doc. 221) are other meetings.
- Every one of the 146 warnings, each a duplicate flag that patch-check prints, names an entry of the same thread and day that records another act: settle each as distinct, `--take keep`.

## Ops on another open patch's entry

- None.

## What waits, and on what

- U.N. records not in hand (no copy): A/PV.882, A/PV.883, A/PV.888, A/PV.889, A/L.316 and A/L.317, for Hussein's and Nehru's addresses, the postponement motion and its vote, the revision of the five's draft, Delgado's address and the hours. Each entry has its "To check" or Check.
- Documents FRUS cites but does not print (no copy): the memoranda of Dillon–Spaak and Jones–Averoff of Oct. 3, Herter's briefing memorandum of Oct. 2, telegrams 238, 104, 377 and 122, telegram 869 with the Guinean text, telegram 1024 from Paris, Polto 437, Kohler's memorandum of Sept. 12, and the Bucharest report. Each is cited in its entry, and the Check says what it would settle.
- Covering notes and housekeeping, R18: Stoessel's memorandum of Oct. 12 and Goodpaster's "OK" of Oct. 28 on doc. 268; the approvals of docs. 269 and 425; the transmittal of doc. 211's summary in Secto 26; Irwin's covering memorandum on doc. 586.
- Herter's pardon of a Chinese prisoner as Governor of Massachusetts (doc. 299) is before Jan. 1, 1960, R1.

## Disregarded under R0

- Nothing in the audit brief narrowed what is an entry. The two events from doc. 215, a record outside the list of 29, are entered because the audit read it (R5); this is not a disregard of the brief, which names "the records their notes name".
