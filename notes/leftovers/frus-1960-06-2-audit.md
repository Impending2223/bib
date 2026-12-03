# FRUS run 1960-06-2: the audit

The Opus audit of `inbox/2026-12-02-frus-1960-06-2.yaml`, under the audit brief `notes/briefs/frus-1960-06-2-audit.md`. The patch was corrected in place. It passes `./bib patch-check` with 0 errors and 271 warnings. Every warning is a same-day or duplicate flag (all distinct, below), a missing place or time the record does not give, or a name with no key. Nothing was merged, built or committed.

## Counts

- The reader's patch: 93 adds, 2 `primary`, 2 `place-key`. All were checked against their pages.
- Struck: 4 adds. `cal.1960-06-04.cuba` (list 1's `cal.1960-05-31.cuba-2` is the same meeting; its claim released; see Cuba below). `cal.1960-05-23.middle-east` (the tree's `cal.1960-05-24.middle-east-4`). `cal.1960-07-01.middle-east-8` (the tree's `cal.1960-07-01.middle-east-5`). `cal.1960-06-09.berlin-and-vienna` (the act is Khrushchev's at Paris and after, re-dated as `cal.1960-05-21.berlin-and-vienna-2` and `cal.1960-05.berlin-and-vienna`).
- Struck: the 2 `primary` ops on `cal.1960-04-25.south-asia` and `cal.1960-06-15.south-asia`. Doc. 260 adds words to each, so each became an `add-words` with the record as its `text:`.
- Kept: 89 of the reader's adds. 29 stand as written. 60 were changed: 50 lines rewritten to the record's substance in about 100 words, with document forms and numbers taken out; the rest had notes reordered, forward links taken out, "Made public" dropped on public acts, names, tags, places or times fixed. The reader's `cal.1960-06-09.soviet-union-u2` is now `cal.1960-05-19.soviet-union-u2-7`, dated by the French newspaper item it records.
- Added by the audit: 100 entries, each claimed in the ledger first; the ledger and the patch now match exactly.
- Ops on tree entries: 1 `edit` (kind expand, `cal.1960-07-15.china`, base 287f2520, read from `./bib show` this session: the hour of the 99th Warsaw meeting, set at the 98th for 2 p.m.), 6 `add-words`, 2 `check`.
- The audited patch holds 189 adds, 1 `edit`, 6 `add-words`, 2 `check`, 2 `place-key` (Kumamoto, Port-au-Prince).

## What was read

All 26 documents of `notes/frus-reading/1960-06-2.tsv`, whole, with source notes and footnotes, from history.state.gov: II, doc. 431; III, microfiche supplement, docs. 565, 567; IV, doc. 125; V, microfiche supplement, Haiti doc. 21, Nicaragua doc. 21, Peru doc. 43; VI, docs. 526, 528, 529; VII, pt. 2, docs. 275, 392; IX, doc. 197; X, pt. 2, doc. 295; XIII, docs. 150, 151, 152; XV, doc. 260; XVIII, docs. 170, 171, 172, 320; XIX, docs. 333, 334; I, docs. 171, 172. Also XIX, doc. 335, to settle the brief's question on it, and VI, doc. 525, for Bonsal's date. Records cited in the lines and read online: 68 Stat. 832 (govinfo), the *New York Times* of June 7, 1960 (TimesMachine), the *Department of State Bulletin* at archive.org.

## Changes, by subject

- Law of the sea (II, doc. 431). Heeney's call trimmed. New: the U.S. refusal to canvass with Canada and Britain; the Argentine proposal reported from Buenos Aires; the Navy's judgment on a convention (each by June 6).
- Testing (III, docs. 565, 567). Kistiakowsky's memorandum trimmed to its substance; the Chiefs' memorandum of June 10 trimmed. New, each by June 6: the Soviet refusal at Geneva of decoupled and small shots and of the "black box"; Kistiakowsky's talk with three members of the Ad Hoc Panel; the Panel's acceptance of twelve shots; Defense's installations near "Lollipop"; the Joint Committee's cost figure; United Electrodynamics' two estimates; the high-altitude review; Lockheed's satellite work.
- Cuba (VI, docs. 525, 526, 528, 529). See Cuba below for Bonsal's date. New: the companies' decision to refuse (by June 4, `cal.1960-06-04.cuba-5`, replacing the struck add); Venezuela's part (`cal.1960-06-04.latin-america-2`); the National Security Council's Cuba items on June 8, one entry for each act the memorandum records (`cuba-5` to `cuba-16`, `cuba-8` the sugar bill), and the generals' speeches (`right-and-the-military-2`); Nicaro and Pawley on June 10.
- Korea and China (XIX, docs. 333, 334; XVIII, doc. 320). New: the Council's Korea items (`rhee-2` to `-8`), the Assembly set to debate (June 10); the Council's China items (`china-5` to `-9`, with `follows` where one answers another); the 98th Warsaw meeting put off (May 17); the hour of the 99th, by `edit`.
- Trade (IV, doc. 125; VII, pt. 2, doc. 392). New: the Hong Kong textile talks (June 8); the May 9 approach (Check: "a month" before June 9); five acts of June 9 (`trade-2` to `-6`).
- Japan (XVIII, docs. 170, 171, 172). New: three treaty entries and two far-east entries of June 6; Van Fleet, the Diet speech and the LDP men pressing Kishi (June 7); five treaty entries and the American press (June 8).
- South Asia (XV, doc. 260). Two `add-words` on the tree's Bunker entries; new, `cal.1960-06-07.south-asia-3`.
- Vietnam (I, docs. 171, 172). New: three entries of June 9 and two of June 10.
- Berlin and the Soviet Union (IX, doc. 197). New: three Berlin entries and two Soviet entries of June 9; Khrushchev's remarks at Paris in May and on May 21; the French item of May 19.
- Peru and Bolivia (V, supplement, Peru doc. 43). New: Peru entries of May 19, May 25 (the tree's May 25 entry now follows it), June 13 and July 6; Siles, and Hearst and Considine (June 9).
- Nicaragua, the Dominican Republic, Haiti (V, supplement, Nicaragua and Haiti docs. 21). Haiti's line links 68 Stat. 832. New: three Dominican entries and four Latin America entries of June 7; the Dominican unrest (June 9).
- Middle East (XIII, docs. 150, 151, 152). Fulbright's account of his trip adds words, with a Check on the day, to the tree's Nasser (May 12) and Ben-Gurion (May 17) entries; doc. 151 adds words to the tree's May 24 and July 1 entries. New: Herter and Ben-Gurion at Herter's home (Mar. 13) and Ben-Gurion's letter after it; the Palestinian in old Jerusalem, Davis of UNRWA, Avner, Meir (each by June 7); the criticism in Congress (by June 10).
- Greece (X, pt. 2, doc. 295). New: the $70 million request (by June 9); Munro's talks with the bondholders (by June 21; the existing June 21 entry follows it).
- Italy (VII, pt. 2, doc. 275 and the desk record). Lines trimmed to what the volume prints.

## Cuba: Bonsal's "perhaps on June 3"

Brewer told Bonsal on June 4 that Anderson met the companies "perhaps on June 3". Doc. 526 n.4 reads "Presumably the May 31 meeting", and Mann's call of May 31 (doc. 525) and Rubottom's memorandum put it on May 31. The meeting is May 31. List 1 keeps its own entry for it, `cal.1960-05-31.cuba-2` (the coordinator's ruling), so this patch's `cal.1960-06-04.cuba` was struck and its claim released. List 1 had not merged when this audit finished (`./bib show cal.1960-05-31.cuba-2`: no such entry), so the ops below are not in the patch. Once list 1 merges, put these three ops on its entry, exactly:

```yaml
- add-words:
    id: cal.1960-05-31.cuba-2
    after: end
    words: By Brewer's account to Bonsal, Barnes of the CIA attends; Anderson tells Texaco and Esso that an agreement among the American companies to refuse would not breach the antitrust laws, and that if Cuba intervened one refinery to run Russian crude, the other could stop supplying crude without antitrust consequences.
    text: '[FRUS 1958–60, VI, doc. 526](https://history.state.gov/historicaldocuments/frus1958-60v06/d526) (Bonsal to Rubottom, June 6, on Brewer''s account of June 4: "perhaps on June 3"; n.4: "Presumably the May 31 meeting")'
- names:
    id: cal.1960-05-31.cuba-2
    add: [Barnes]
    tags: ['name:barnes-c-tracy']
- check:
    id: cal.1960-05-31.cuba-2
    text: 'Check: which Barnes of the CIA; Brewer''s day, "perhaps on June 3," is set aside for the May 31 of Mann''s call ([[cal.1960-05-31.cuba]]) and Rubottom''s memorandum.'
```

List 1 links from `cal.1960-06-02.cuba` to this patch's `cal.1960-06-04.cuba-3`; that id is kept. List 1's audit note asks to combine this patch's `cal.1960-06-04.cuba` into its entry; the strike makes that step unnecessary.

## Doc. 335

XIX, doc. 335 is on `notes/frus-reading/1960-06-3.tsv`, and list 3 entered it as `cal.1960-06-11.china`. The reader's Hong Kong line carried a June 11 sentence from it; the sentence was taken out. Nothing about doc. 335 is left over.

## Duplicates

All duplicate flags are distinct acts; each takes `./bib resolve ID --take keep` at the merge.

- Against the tree: June 4 latin-america (Duvalier); June 6 cuba (Krebs) and china; June 7 latin-america, latin-america-2, testing, testing-2; June 8 latin-america and right-and-the-military (Kitchel); June 9 latin-america; June 10 china (Parsons); Mar. 13 middle-east; May 16 and May 31 china; May 28 south-asia; May 20 and 21 berlin-and-vienna; May 19 soviet-union-u2 to -6; Apr. 27 latin-america to -4.
- Against list 1: June 3 cuba-2 and -3; June 4 far-east-2; June 7 south-asia-2; June 8 latin-america-3; June 10 cuba-7 and -8.
- Against list 3: June 7 treaty; June 8 treaty-2; June 10 vietnam-2 to -5 and europe-and-the-alliance; June 14 latin-america-2 and -3. List 3's audit struck its Bonsal-letter add in favour of this patch's `cal.1960-06-06.cuba-2` and put a `primary` (doc. 530) on it.
- Against list 4: June 8 treaty-8 and -9; June 10 middle-east-4 to -6.
- Against list 5: June 2 and June 8 testing-2.
- Against list 6: June 9 latin-america-peru-2 (Beltrán with Herter); June 10 cuba-6.
- Inside the patch: every same-day flag is a separate act.

## For the merger

This patch does not link to entries that only other open patches add. Links that would belong, to restore once those patches merge:

- List 1: `cal.1960-05-31.cuba-2` (the ops above); `cal.1960-05-20.canada` (Green's trip; this patch's May 27 Lima stop is a separate entry).
- List 3: `cal.1960-06-11.china` (doc. 335). List 3 also took out its links to this patch's `cal.1960-06-08.china` and `cal.1960-06-06.cuba-2`, to restore at the merge.
- List 4: `cal.1960-06-21.latin-america-peru`.
- List 5: the Herter sugar testimony, related to `cal.1960-06-08.cuba-8`.
- List 6: `cal.1960-06-06.latin-america-dominican-republic` (a possible tie to the OAS statement of June 10); `cal.1960-06-09.latin-america-peru-2`.

## Events these documents report that are covered elsewhere or fall outside the span

- Already in the tree: the C-119 sale of May 9; India told of the Sidewinders, Apr. 12; Velasco's election, June 5; Nasser's talks with Fulbright, May 12 and 15; the Meir dinner, May 17; the principals' meetings of May 5 and 10; the Panama election. Where these documents add words, the words went in by `add-words` with the record as `text:`.
- Outside the calendar's span under R1, which opens Jan. 6, 1960: the Cuban landing in Haiti, August 1959; the Haiti agreement of 1955; the massacre of 1937; Guatemala, 1954; the UN General Assembly resolution of December 1959; Korea's FY1960 aid cut; Milton Eisenhower in Puerto Rico, 1958.
- Forecasts and judgments spoken in a meeting (Castro may recognize Peking; Khrushchev is waiting for invitations) are words said at that sitting and are in its line; they record no act of their own.

## What waits

Waiting for a Sonnet reader: the *Department of State Bulletin* aide-mémoire of June 20, 1960, pp. 994–995, and the telegrams and memoranda the notes name under "To check". None of these was read by this audit.

## R0

Nothing in the brief or the reader's note narrowed what is an entry, so nothing was disregarded under R0. `tools/daybook/leaveouts.py` on the reader's note flags its line 3, a summary of the patch; every event in that line is an entry in the patch.
