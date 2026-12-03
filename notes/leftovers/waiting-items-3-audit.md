# Waiting items, third reading: the audit (patch inbox/2026-12-02-waiting-items-3.yaml)

Opus audit, Dec. 3, 2026. The patch was corrected in place. `./bib patch-check`: 0 errors, 165 warnings. The warnings are the merge's duplicate and "one event?" flags, plus the list of polity tags. Each is listed below.

## What was read

- The *Bulletin* of Mar. 7, 1960, pp. 362–65, from archive.org: the text and the page images.
- FRUS 1958–60, read in `sources/frus-text/`:
  - VII pt. 1, docs. 107, 110, 111 and 254;
  - XVII doc. 250 and XIX doc. 331;
  - X pt. 2, docs. 102, 103, 105 and 357;
  - XVIII docs. 303, 304 and 313;
  - XVI doc. 338;
  - II docs. 420, 422 and 424;
  - I doc. 125 n.3 and doc. 145;
  - III doc. 97, for the order of the National Security Council meeting.
- Vol. 33 of the Center's documents, read as page images from the Drive copy (the copy is deleted now):
  - pp. 439–56 (the Shanghai report, the whole of it, past the brief's p. 450);
  - pp. 457–70 (the Shanxi report);
  - pp. 472–77 (the experts' report);
  - pp. 523–30 (the Zhengzhou report).
- The calendar's entries for each day the patch touches, the ledger, and the open patches.
- Kistiakowsky's diary, pp. 242–44 and 253–54, still waits for a copy. The Drive has none.

## The ops: counts

The reader's patch had 65 ops: 61 adds, 2 edits, 1 primary and 1 check.

Of the 61 adds:
- 12 stand as written.
- 29 had their line corrected or rewritten.
- 14 had only their note, tags or fields corrected.
- 6 were struck and their claims dropped from the ledger (`./bib ledger drop`). Their content was folded into other entries:
  - the Shanxi conference's funds entry (cal.1960-04-06.china-agriculture-3) and its mess-hall entry (-5) went into one entry of the conference's agreements, cal.1960-04-06.china-agriculture-2;
  - the four Zhengzhou entries that said the committee "decides" (cal.1960-04-09.china-economy-3 and china-agriculture-2, -3 and -4) went into the line of the meeting that decided them. That is an `edit`, `kind: expand`, on cal.1960-04-07.china-agriculture, base 95a37d36. They were acts of the standing committee's meeting of Apr. 7–8, not separate events.

The primary and check ops on the Mar. 4 EEC entry became one `edit` of its note, base 2f46ecc0. The edit:
- puts doc. 107 first;
- removes the stale "To check: doc. 107", which a `primary` op cannot remove;
- adds "To check: the press release of Mar. 4";
- adds a Check: doc. 107 calls the endorsement a press release, while Dillon (doc. 111) has the press officer give the view.

Patch-check warns that this edit sets only the note. That is deliberate, because an additive op cannot take out the stale "To check".

New ops added in the audit:
- 51 new entries, each claimed in the ledger;
- 1 `cite` on cal.1960-02-17.canada (the *Bulletin*, p. 365, for the communiqué);
- 2 `add-words`:
  - on the 442d meeting of the National Security Council, "Dulles also on Turkey", with X pt. 2, doc. 357 as its record;
  - on cal.1960-07-21.foreign-aid, that the two governments signed the Record of Positions that day with the P.L. 480 agreement (doc. 103).

The patch now holds:
- 106 adds;
- 4 edits: Mar. 3 EEC (base f8d0e913, expand), Mar. 4 EEC (note), Feb. 9 Thailand (base 5c2d08f7, expand) and the Zhengzhou meeting (base 95a37d36, expand);
- 1 cite;
- 2 add-words.

No op touches an entry that only another open patch adds.

## Corrections, by item

- **The 442d meeting of the National Security Council, Apr. 28.** All six parts check against their editorial notes.
  - Order: the Taiwan Strait part now follows the Sino-Soviet part, not the Net Evaluation item. The two are consecutive paragraphs of Gleason's memorandum as XIX doc. 331 quotes it. The other parts keep "after the Net Evaluation item": Dulles's briefing was item 2. Their order among themselves is not printed, so it stays open.
  - Korea:
    - Dulles only "read an extract tending to show" the turning point;
    - the Ambassador is now named (McConaughy), with a Check, since the note says only "the U.S. Ambassador";
    - Magruder is added;
    - Henderson's word on mobs is added;
    - Eisenhower's answer that he did not foresee the U.S. being held responsible is added;
    - the line is cut to about 110 words.
  - The second Laos entry now says the Embassy at Vientiane reports. Its link forward was removed.
  - The parent line lacked Turkey, so an `add-words` op adds it.
- **Poland (X pt. 2, doc. 103).** All 19 entries were checked against the sentence that dates each one. All 19 stand. None is in the tree or another open patch.
  - The tree's cal.1960-04-26.trade (doc. 102) and cal.1960-07-21.foreign-aid (doc. 105) are other acts.
  - The six committee lines lose "The minutes are not printed", which is about the document, not the event.
  - June 20: Lychowski's offer to put off building reserves for a year is added.
  - June 23: "There is no record" is dropped from the line. The Check stays.
  - July 21: the agreement is now said to embody the Katz–Kohler recommendations.
  - June 22, second entry: the order sentence is now written out ("That same day", after the meeting).
  - The two UST cites are left unlinked; there is no free text to link.
- **Geneva telegrams 1704, 1714 and 1727** (II doc. 424).
  - The memorandum has Arneson, not Hager, review the proposals; the meeting was in Hager's office. The lines no longer give the review to Hager.
  - Ecuador's line had "fishery advisers", which the page does not bear for that proposal. It is cut to the act, with a link back to Dean's telegram of Apr. 20.
  - Correa's line had "of Ecuador", which is not on the page. It is dropped, with "Check: Correa's country".
  - The follows link from Correa to Ecuador rested on telegram numbers alone. It is removed.
  - Each entry has a Check on the day: by its number, each telegram falls on Apr. 20 (1704 before 1713, 11 a.m.; 1714 just after 1713; 1727 just after 1726, 10 p.m.).
  - The hour of the Washington meeting is out of the notes, and so are the ok:fields-time tags.
- **French fleet** (VII pt. 1, doc. 254).
  - France made "a suggestion", which Norstad's side ("we") could not accept. The page does not say the U.S. and NATO, so the line no longer does.
  - `at` is corrected to `before 1960-02-20`: late February, in a leap year.
  - The forward link is removed.
- **Lansdale and Thuận; the Korean burning and leaflets.** These stand. The tree's Herter–Yang entry summarizes the meeting, but these are separate acts. Doc. 303's other dated items are already in the tree.
- **Mar. 3 EEC edit.**
  - The line now keeps the old claim that the move to the common external tariff would be speeded (doc. 111), and adds doc. 107's three figures and "without consulting the member states".
  - "Made public" is removed: the proposals were public when made.
- **Feb. 9 Thailand edit.**
  - The line holds against pp. 363–64.
  - The note now uses the *Bulletin* card with its archive.org link.
  - The aside about "To check" being settled is dropped.
  - The Feb. 17 and Feb. 18 *Bulletin* entries take the same form. The Feb. 17 entry loses its forward link and an unrelated See. The Feb. 18 entry loses `also: foreign-aid`.
- **Experts report** (pp. 472–77).
  - The Ninth Institute was busy opposing right deviation, not with an "anti-Rightist campaign".
  - The Soviet head's notice and the Moscow Embassy's criticism were split in two (R17); the Moscow entry is new, placed at Moscow.
  - The Fushun banquet now has `time` 7 p.m. Peking time, the hour it was set for, with a Check on the day.
  - The names Dugunov and Gelawen each take a Check.
  - All entries now carry `polity:prc` and `vis:only:prc`, and `polity:ussr` where Soviet.
- **Shanghai report.**
  - "Made public" is corrected to 1996 (the *Jianguo yilai* volume, XIII, 219–237, prints the report), as on the tree's report entry.
  - Electric Machinery Plant: "96 percent mechanization and semi-mechanization".
  - Lianhua: it had relied on hand work; productivity rose 200 percent (提高二倍), not "doubled"; Zhichengxing is named.
  - Huguang: "two months and more".
  - Exhibitions: held by "the city and districts".
  - Yong'an: the line names Mao, so Names and the name tag are added.
- **Shanxi report.**
  - "Made public" is corrected to 1996 (XIII, 238–251).
  - Liwang:
    - dated "Jan. 28, the Spring Festival";
    - with a pig went its trough, the sty's door, 700 jin of chaff and 200 jin of straw;
    - some took only sows already in pig;
    - some took the district office's alarm clock;
    - the chickens were Leghorns.
  - Xincheng: the Xiaodian restaurant plan is split out (R17).
  - The 31-commune entry loses the 102 communes, which are already in the tree's report line.
  - The three conference entries became one, as above.
- **Zhengzhou report.**
  - The Guangdong and Hunan announcements were split (R17). The Hunan entry is new.
  - The meeting's line was expanded with the decisions and is about 130 words long. The record is seven pages of decisions, and the line already held the steel figures.

## New entries (51)

- *Bulletin*, pp. 362–65 (6 entries plus the Rodopoulos visit):
  - Feb. 13: seven scientists named to science posts abroad;
  - Feb. 17: the President's Committee on Information Activities Abroad;
  - Feb. 18: Executive Order 10863 on seizing arms being illegally exported, cited to the Federal Register;
  - the visit of Rodopoulos, President of the Greek Parliament: the announcement of Feb. 19, with the program, and the arrival at New York on Feb. 22, Washington on Feb. 23, San Francisco on Feb. 28, and New York on Mar. 2. Each planned act takes "Check: that it took place as announced".
- Experts report (2): the Moscow Embassy's criticism; the Polish experts' gravel-cement pipe (p. 473).
- Shanghai report (19), each "By Mar. 28" with a Check on the day:
  - the glove trade's two shifts;
  - Pioneer Glove's drum-type machine;
  - the Turbine Plant's brine-sand molding;
  - the Turbine Plant's extruded rivets;
  - Dye Plant No. 2's pipes;
  - the telephone exchange;
  - the new products;
  - the January–February savings;
  - Xintai's cupola;
  - Dafeng's cupola;
  - Zhonghua's gas and recovered chemicals;
  - the Construction Machinery Plant's "ants";
  - the super-draft spinning frame;
  - No. 1 State Cotton Mill;
  - the gearbox;
  - the coil-winding section;
  - the surplus workers;
  - the slogan "learn from, catch up with, surpass Shanghai";
  - "the latecomer comes out ahead", which follows the slogan.
- Shanxi report (21), "By Apr. 6" unless noted:
  - Tian Maze;
  - Xiaodian;
  - Xiaojingyu's hall;
  - Wenxi's halls;
  - the Chengguan slogan;
  - Xugou's neon light;
  - Xigu's beautification;
  - Changzhi's guests, dated Jan. 28, the Spring Festival;
  - Duizhen's fruit;
  - Yuncheng's peanuts;
  - Hou Xianfeng's banquets;
  - the Wucun demolition;
  - the Hucun road;
  - Laiyuan's gates;
  - the staff added at Chaoying, Hucun, Xincheng and Huashan (four entries);
  - Tian Baozi;
  - Zhao Chuntang;
  - the Yanggao rule.
- Zhengzhou report (1): the Hunan committee's order to confess before July 1.
- Pages 457–60 and 523–24 add nothing new. The conference's opening and its 34 trial communes, and the Zhengzhou meeting itself, are in the tree.

## Duplicate flags for the merge

Every flag is a different act on the same day: take `keep` for all of them. None is a true duplicate. The ones worth naming:
- the NSC parts against cal.1960-04-28.indonesia (the Embassy's analysis) and the four Korea entries of the day;
- cal.1960-04-26.trade-2 against cal.1960-04-26.trade (Lychowski's private talk);
- cal.1960-05-23.foreign-aid-2 and cal.1960-05-24.foreign-aid-2 against the entries frus-1960-05-7 has just merged (Willis and Paarlberg; Dillon's estimates);
- cal.1960-07-01.foreign-aid-4 and cal.1960-07-21.foreign-aid-2 against the IDA vote, the National Advisory Council meeting and the Record of Positions;
- cal.1960-02-17.thailand-3 and cal.1960-02-18.thailand-2 against the SEATO and highway entries;
- the Rodopoulos entries against the debt-settlement messages of Feb. 19 and Feb. 23;
- the many Center items of Mar. 28, Apr. 2, Apr. 6 and Apr. 9, each a different factory, commune or person.

## Other notes

- Sprague, C. D. Jackson, Reed, Nielsen, Rodopoulos, Liatis, Vedeler, Katz and the Shanxi cadres have no name entry. Their entries carry `ok:name-untagged`.
- The open patch frus-1960-05-7, merged while this audit ran, tagged Sprague `name:sprague-mansfield-d`. No name entry has that key; the existing `sprague-irvine-h` is another man.
- Under R0, nothing in the brief was disregarded. The brief's page limits were read past to every dated event in each report: p. 362 of the *Bulletin*; pp. 451–56 and 470 of vol. 33. Nothing was passed over under R18 or R18a. Acts of 1959 in the reports fall outside the calendar's span and are not entered: the Thermal Power Plant, the Lanzhou refinery, Baoding, the Kunming Czech expert, the Wanfeng glass workers, the Pingshun districts, and the farewell of Dec. 16 with the gifts destroyed.
