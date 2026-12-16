# Audit of frus-1961-01-2b (FRUS documents of Jan. 12–19, 1961, second part)

Opus audit, Dec. 10, 2026, of `inbox/2026-12-10-frus-1961-01-2b.yaml`, against the brief `notes/briefs/frus-1961-01-2b-audit.md`. Rulings applied: 114 as amended (each matter and each speech or statement at a sitting is a part; a sitting with one statement reported is one entry), 172 (register rows added at the end of `sources/people.yaml`), 77 as amended (no Japanese or Korean names arose), 121, 124, 128, 130, 148, 149, 151. The patch was also tested against `notes/proposals/frus-july-1960-what-went-wrong-2026-11-30.md` and `notes/leftovers/frus-1960-07b-r8a-audit.md`: no document numbers or form in lines, no transmittals as entries, no headings as lines, lines near 100 words, Names and tags only for the persons a line names or whose office it names.

## What was read

All 28 documents of `notes/frus-reading/1961-01-2b.tsv`, each whole with its notes, from `sources/frus-text/1961-01.json.xz`: XXII 1, 2; XXIII 1, 41; V 5, 6, 7; VII 1; VIII 2; IX 1, 2, 40, 84; X 20, 23; X–XII supp. 238; VII–IX supp. 229, 230, 340; XVII 3; XXIV 5, 6; XXV 2, 85, 86, 87, 326, 357.

## Counts

The reader's patch had 121 ops (94 adds, 14 primaries, 9 add-words, 3 checks, 1 edit). The audited patch has 152 ops. Every op was checked against its page. Three adds were struck, two ops moved to a held file, 33 entries added, and one edit added ("Made public: FRUS 1961–63, XXIV (1994)" in the note of `cal.1961-01-14.laos`, base 7c1a7b8b). About 70 ops were changed: lines rewritten or trimmed, notes, Names and tags corrected, forward "See" links taken out, "Made public" taken out of every primary text.

## Struck

- `cal.1961-01-12.laos-4` (Caccia transmits Home's letter): a transmittal, R18. Its fact goes into the note of `cal.1961-01-11.laos-6`. Ledger claim dropped.
- `cal.1961-01-17.defense-4` (the Executive Secretary's memorandum sending the attack-warning chart for action): a transmittal, R18. Named in the note of `cal.1961-01-19.defense-2`. Ledger claim dropped.
- `cal.1961-01-24.economy-gold` (Clifford's shorter memorandum of the Jan. 19 meeting): the same event as `cal.1961-01-24.transition-and-staff-3`, which patch 1961-01-4 adds. Patch 4's entry is kept; a held primary from IX doc. 1 n.0 goes on it. Ledger claim dropped.

## Corrections of substance

- XXIV doc. 6, the meeting of Jan. 17: "The Secretary" in the memorandum is Herter, not Rusk (the participants list names the Secretary of State and then Rusk as Secretary-designate; Herter opens the meeting). Corrected in the parts: Herter, not Rusk, speaks of the French mission's departure, asks whether Defense plans drastic steps, asks how to stop the airlift without escalation, asks Bohlen for Soviet intentions, and notes Nehru's proposal went Dec. 15 unanswered. The primary on `cal.1960-12-14.laos-2` now quotes Herter.
- The same meeting: the reader's part on Rusk's question (laos-14) also held Parsons's question and Lemnitzer's Paksane answer, which come after Dulles's Khrushchev remark. Split, with a new part (laos-22). Cumming's helicopter remark comes after Gates on propaganda, not with Dulles's estimate: a part of its own (laos-19). Bohlen's remarks are three speeches and now three parts (laos-11, -20, -21). `follows` now runs in the record's order: 6, 7, 8, 9, 10, 19, 11, 20, 21, 12, 13, 14, 4, 22, 15, 17, 16. The parent's `also: vietnam-diplomacy`, its "Check: the hour" and its forward link were taken out.
- Merchant's remark (laos-13): it is the French, not the Pathet Lao, who refuse to acknowledge the Boun Oum Government and to ask Souvanna Phouma to resign.
- `cal.1961-01-14.laos-4` was misread: telegram 1633 from Moscow is the ground for Bohlen's agreement with Thompson that the Soviets seek no complete victory but would not accept complete defeat. Rewritten as Thompson's view.
- `cal.1961-01-14.laos-3` (Kuznetsov with Thompson): telegram 1640 is of Jan. 14, so the talk cannot be the protest of Jan. 16; the Check is simplified.
- Lemnitzer, Bohlen and others who were only the reporters were taken out of the Names and tags of the reported events (laos-3 and laos-6 of Jan. 9–10, laos-3 of Jan. 17, laos-5 of Jan. 10); the Thai reconnaissance flights lost `place: bangkok`, and Home's letter `place: london`, which the record does not give.
- XXV docs. 86 and 20, X doc. 23: paragraph numbers, item numbers and the meeting hour were taken out of the parts. Gray of the Joint Planning Committee is David W. Gray; Scott is read as Joseph W. Scott, the Under Secretary's special assistant (Barnes's memorandum of Jan. 17 is addressed to that office), with a Check. The Joint Planning Committee's part -2 no longer repeats the study's figures, which `cal.1961-01-16.cuba` holds; the spontaneous-uprising discussion is a part of its own (-5).
- IX doc. 1: Eisenhower's ICA remark belongs to the gold exchange (-3), not to the dependents part (-2). The parts lost their time (the parent has it).
- XXV doc. 85: the line now gives the substance of the paper (the two recommendations, the DCI's answer, the recommendation). The Hull Board report of Oct. 30, 1958 is out of the span (R1).
- XXV doc. 87: `cal.1961-04-27.intelligence` names Bundy (the Special Assistant's draft). Coyne was taken out of the add-words on `cal.1961-05-04.intelligence`: small-readings-w4 already adds him. A `names` op tags Baker, Doolittle, Langer, Murphy and Taylor. Clifford's figures (25 meetings, 170 recommendations, and so on) go into a `gloss` on `cal.1961-05-15.intelligence` by an edit with base, not into the line (R19b); the line already said "Killian its chairman".
- XXV doc. 357: the reader's Check on `cal.1960-01-12.space-2` stands, reworded: the tree's line has the NSC meeting, Haskins has the Space Council adopt NSC 5918 that day.
- XXV doc. 326: the instructions were signed for the Secretary of State by Wilcox on Jan. 19, when the Secretary was Herter; Rusk was taken out of the Names and tags and Herter tagged, with a Check on the volume's heading.
- XXIII doc. 41: telegram numbers taken out of the lines; `cal.1960.burma` given `when: '1960, fall'` and `at: before 1960-09-22`; U Ohn's point that the irregulars help the Communists by diverting the Army and arming the KNDO added; Spinks tagged.
- XXII doc. 2: "NSAM 3" taken out of the line of `cal.1961-02-03.china-2`.
- VII–IX supp. doc. 229: the NIE 1–61 line cut to about 100 words and its "Made public" made one sentence.

## Added (33)

From XXIV doc. 6: laos-19, -20, -21, -22 (parts); the events the meeting reports, each dated by its report: Khrushchev to Thompson on a 14-nation conference (laos-23), Nehru on the Souvanna government (laos-24), Boun Oum and Phoumi willing to have the ICC back (laos-25), Sihanouk's doubt of the ICC (laos-26), Khrushchev on supplying the Pathet Lao for seven years (laos-27), the Polish ambassador in London (laos-28), the talk with the British and Canadians of Jan. 17 on an Indian representative (laos-29), and Lemnitzer's directive to Heintges of about January 1960 (`cal.1960-01.laos-3`). From XXIII doc. 1: the French position on SEATO (`cal.1961-01-18.laos-8`). From XXIII doc. 41: joint Chinese–Burmese operations by Dec. 8 (`cal.1960-12-08.burma-2`) and the Burma Army's stepped-up attacks by Jan. 12 (`cal.1961-01-12.burma-2`). From XXV doc. 86: Wright joins the Board of Estimates (intelligence-10), the Dulles–Henderson talks (intelligence-11), the briefing note of Jan. 17 (`cal.1961-01-17.intelligence`), Ash's paper of Jan. 6 (`cal.1961-01-06.intelligence`), the Seventh Report of Oct. 4, 1960 (`cal.1960-10-04.intelligence-2`); under R18 the preparation of a meeting is an entry. From XXV doc. 87: Clifford leaves the Board's chairmanship early in 1968 (`cal.1968.intelligence`). From X doc. 20: cuba-bay-of-pigs-5 of Jan. 16. From X doc. 23: Justice on Masferrer (cuba-bay-of-pigs-7) and Mann on Ydigoras (-8), each by Jan. 19, and a primary on `cal.1961-01-18.cuba-2` (n.1). From VII–IX supp. doc. 229: NIE 11–4–60 of Dec. 1, 1960 (`cal.1960-12-01.defense-soviet-forces-2`). From IX doc. 1: the transition discussion (part `cal.1961-01-19.transition-and-staff-3`), Japan's reserve ratio (economy-gold-6) and the ICA study (economy-gold-5). From IX doc. 84: Hare's request (`cal.1961-01-19.foreign-aid-2`). From XVII doc. 3: Israel's assurances by Jan. 17 (`cal.1961-01-17.middle-east-dimona-2`). From XXV doc. 2: McGhee named Rusk's representative on Laos, the briefing books, and Williams's briefing (transition-and-staff-4, -5, -6, each by Jan. 16).

The id `cal.1961-01-19.economy-gold-4` was claimed and released: another patch's note names it, though no patch now adds it; the Japan entry took -6.

## Register rows (ruling 172)

Appended to `sources/people.yaml`: charles-n-spinks, spore, william-o-webb, robert-o-piland, john-t-rettaliata. Phillips and Beckler already have keys (phillips-franklyn-w, beckler-david-z). Curtis (the Joint Planning Committee's drafter) and Conway (of the Joint Committee on Atomic Energy's staff) are left untagged: the register refuses a bare surname that other persons' keys hold, and the record gives neither man's given name.

## Held (step 4)

- `inbox/held/2026-12-10-frus-1961-01-2b-after-4.yaml`, to merge after patch 1961-01-4: the primary and add-words from IX doc. 40 on `cal.1961-01-13.europe-and-the-alliance-federal-republic` (the add-words corrected: the attachment gives the probable elements of a settlement, and Dillon hopes to move immediately after Jan. 20; patch 4's Check "Dillon's text, not printed here" is answered by it); a primary from IX doc. 1 n.0 on `cal.1961-01-24.transition-and-staff-3` (it gives "Clark M. Clifford", which settles patch 4's Clifton/Clifford Check); primaries from XVII doc. 3 on `cal.1961-01-30.middle-east-dimona-2`, `-4` and `-5`, with Checks on -2 and -4: the State summary of Jan. 17 already reports the French assurances and the offer of a visit, so those entries' "By Jan. 30" should become "By Jan. 17" when the owner or a later audit settles it.
- `inbox/held/2026-12-10-frus-1961-01-2b-after-1.yaml`, to merge after patch 1961-01-1: primaries from XXV doc. 85 on `cal.1960-12-16.intelligence` (it gives the request's content) and from XXV docs. 85 and 86 on `cal.1960-05-24.intelligence`, and from IX doc. 40 n.2 on `cal.1961-01-10.europe-and-the-alliance-federal-republic` (the paper's title and its place as the attachment to Dillon's memorandum, which bears on patch 1's Check on author and addressee).
- No op in the main patch sits on an entry that only another open patch adds. Patch 1961-01-3 puts two add-words on this patch's `cal.1961-01-19.economy-gold-2`, anchored "a full division to be a central reserve." and "has been recalcitrant in bringing dependents home."; both anchors are kept word for word, and patch 3 must merge after this one.

## Duplicates and the merge (steps 2 and 5)

Every "one event?" flag patch-check gives is a distinct event on the same day and thread: `--take keep` for all of them (the parts of the Jan. 17 Laos meeting, of Gray's meeting of Jan. 18, of the Joint Planning Committee of Jan. 16 and the Special Group of Jan. 19, of the Cabinet Room meeting of Jan. 19; the reported events by Jan. 17, 18 and 19; the Herter–Rusk meetings beside the tree's other transition entries; NIE 1–61 beside patch 2's `cal.1961-01-17.soviet-union`; the Dimona entries; `cal.1960-02.space-2` beside the Discoverer failure). No true duplicate remains in the patch: the one found (the Clifford memorandum of Jan. 24) was struck in favor of patch 4's entry. Small-readings-w3's `cal.1961-01-18.intelligence` (the CIA creates the coordination staff) and patch 1's `cal.1961-01-19.cuba-bay-of-pigs` (WGBS broadcasts) are distinct from the entries here.

## Left as they are, with grounds

- Out of the span (R1): the Hull Board report of Oct. 30, 1958; Executive Order 10656 of 1956; Gray's invitation to the Space Council, Aug. 19, 1958; NSC 5814/1 of August 1958; Piland (Sept. 1958) and Phillips (Jan. 1959) as acting secretaries; Doolittle's resignation and Rettaliata's appointment (May 1959); Burden's resignation (Oct. 1959); the 1953–54 evacuation of the irregulars, the 1958 Taiwan Strait crisis and the 1959 Tibetan revolt; the Deputy Director for Plans' review of 1959; the suspension of the State historians' access to PFIAB records (the 1990s; the reader gave R18a, which applies only to the owner's clippings).
- Transmittals (R18): Caccia's delivery of Home's letter; the Executive Secretary's memorandum of Jan. 17 sending the chart; the list of briefing-book subjects sent to Persons through Patterson; copies of Macomber's letter to the AEC and CIA (in the line).
- The Space Council's informal meetings and Lay's attendance as Gray's alternate: a practice of 1958–60 with no meeting dated; the one meeting in the span, Jan. 12, 1960, is in the tree.

## Nothing disregarded under R0

Nothing in the brief narrowed what is an entry.
