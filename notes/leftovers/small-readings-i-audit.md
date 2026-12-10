# Small readings, part i: the audit (Dec. 9, 2026)

The Opus audit of the Sonnet reader's patch `inbox/2026-12-09-small-readings-i.yaml` and its note `notes/leftovers/small-readings-i.md`: Pfeiffer, *Official History of the Bay of Pigs Operation*, vol. III (`w.pfeiffer-official-history-of-the`), pp. 80–203, with the cites the reader carried onto pp. 212–14, 259–62, 269–70, 273–74 and App. B. Pages are printed pages, read again in the owner's Drive copy (text layer, and the page images where the text layer failed), which is now deleted. The patch, corrected in place, passes `./bib patch-check` with 0 errors and 89 warnings; every warning is a "one event?" or "duplicate of?" flag, and the one note that the App. B edit sets only `n` (it settles a Check, so it must be an edit). Rulings touched: R0 and R59 of the reader's brief, R17 and ruling 114 (one act an entry, one sitting one entry), R19b (later commentary to the gloss), R22 (the settling record), R25a, R25c, R27.

## What I checked

- Every add, against its pages: the act, its date and "By" form, the place, the wording, the persons and tags, the note's pinpoints.
- Every cite, add-words and check, against the page it names and the tree entry it lands on.
- App. B, 300–302: the paper of Mar. 16, 1960, as the program approved.
- Pp. 212–14 (Swan Island), 259–62 (the NSC meeting of June 22, 1960), 269–70 (Dulles's briefings of Kennedy), 273–74 (Dulles to McCone, Mar. 20, 1962): read for the cites only, not for entries. They lie in ranges other readers take or in no reader's range.

## What I changed, and why

The session's message: vol. III was released in 1998 (CIA Historical Review Program, "Release as Sanitized"; the JFK Act release of Sept. 26, 1998; the cover carries the first of these). All 91 "Made public: ... III (declassified 2011)" now read "III (released 1998, under the JFK Act)". The entries cite no earlier printing, so 1998 is the earliest (R27).

App. B and the Check on `cal.1960-03-16.cuba-bay-of-pigs`:
- The reader read the paper as giving 30 days for the opposition. It does not.
- The paper says the council is hoped for "within one month" (301), the radio station's target date is two months, and the network in Cuba "within 60 days" (302).
- The edit (base `deb75c85`, `settles: ['Check: the two months.']`) puts Pfeiffer, III, 300–302 among the sources read and takes it out of "To check".
- It replaces the Check with a plain sentence: two months is not the paper's time for the opposition. The paper's times are given, with FRUS's two months for air resupply and Dulles's one month at the meeting of Mar. 17.
- Fursenko and Naftali's line in `c` stays, attributed.

Entries folded into the tree (claims released with `./bib ledger drop`):
- `cal.1960-11-03.cuba-bay-of-pigs` and `-2` are the Special Group of Nov. 3, already `cal.1960-11-03.cuba`. Pfeiffer cites Esterline's record "Meeting with DDCI" of Nov. 3 for both (117 n.103, 147 n.4). Their matter goes onto the tree entry as additions:
  - add-words: Cabell's proposals to move the bases and to go to 3,000; Defense for, State against; the plan rejected; Gray's fake attack on Guantánamo;
  - a to-check: Esterline's record;
  - a Check: Pfeiffer gives no day for the proposal to move the bases;
  - a names op: Douglas, who is in the line without his tag.
- The two entries that pointed to the dropped ones (`cal.1960-11-07.cuba-bay-of-pigs`, `cal.1960-11-15.cuba-bay-of-pigs`) now point to `cal.1960-11-03.cuba`.
- `cal.1961-01-11.cuba-bay-of-pigs` (King's record of Jan. 11) is the White House meeting of the afternoon of Jan. 10, `cal.1961-01-10.cuba-2`: same subject and same people, King among them. Its matter goes onto that entry:
  - add-words: Eisenhower on a committee's right to question;
  - a to-check: King's record;
  - a Check: Pfeiffer has the Foreign Relations Committee ask for someone on Jan. 12; FRUS has Dulles go the next day.
- The reader's cite of Pfeiffer, 196 (Eisenhower's decision to say nothing) moves from the *Times* story's entry to that meeting.
- `cal.1960-12-08.cuba-bay-of-pigs` (Scott's transmittal of Dec. 8) is the paper already entered as `cal.1960-12-06.cuba-3`. The reader's own cite on that entry carries it. Dropped.
- `cal.1960-12-23.cuba-bay-of-pigs-2`, `-3` and `-4` were the Willauer meeting of Dec. 23 split by topic. One sitting is one entry (ruling 114). They are joined into `cal.1960-12-23.cuba-bay-of-pigs`, its tags and Names the union. Rusk and Bowles are not in the joined line.

Splits (R17, one act an entry; new claims in the ledger):
- `cal.1960-10-05.cuba-bay-of-pigs-2`: the State Working Group's proposal on Guantánamo and the Inter-American Defense Board, reported by Mallard, by Oct. 5. Stanulis's memorandum answering it stays in `cal.1960-10-05.cuba-bay-of-pigs`, with `follows:`.
- `cal.1960-06.cuba-bay-of-pigs-4`: the DDP's ceiling of 158 (June, after the 14th), apart from King's request of June 14.
- `cal.1960-08.cuba-bay-of-pigs-2`: Egan and Imler's request to the Maritime Branch, apart from the briefing of Chapman and Evans.
- `cal.1960-11-23.cuba-bay-of-pigs-3`: Esterline's visit to the Guatemala bases (place `retalhuleu`), apart from his memorandum of Nov. 23, which `follows:` it.
- `cal.1960-12.cuba-bay-of-pigs-3`: Barnes to Douglas, 600 men or 3,000 (Dec., early), apart from Barnes's note to Lansdale of Dec. 7.
- `cal.1961-01-03.cuba-bay-of-pigs-2`: Havana, Jan. 3–6: the Ambassador keeps the Agency's communicator; the gear packed or destroyed.
- `cal.1961-01-07.cuba-bay-of-pigs-2`: Headquarters sets 0300Z for the station's shutdown.
- `cal.1961-01-07.cuba-bay-of-pigs` keeps the last message alone. It is timed (`time: 1961-01-07T16:38Z`, place `havana`) and `follows:` the shutdown order. Dulles was not in it; his tag and Names are gone.

Redated:
- The WH/4/FI findings are "as of June 1960". The entry is now `cal.1960-06.cuba-bay-of-pigs-5` (June); the claim on `cal.1960-09-12.cuba-bay-of-pigs-2` is released. A Check now names the conflict between Pfeiffer's text (a memorandum of November 1959) and his note (a field memorandum of Feb. 19, 1960).
- `cal.1960-11-02.cuba-bay-of-pigs-2` is back to "By Nov. 2" and `1960-11-02`. The papers Pfeiffer cites are dated Nov. 2; someone had changed it to Nov. 3 against its own id.

Later commentary moved to the gloss (R19b), as "Pfeiffer (1979)":
- Oberst's memorandum (87–88 n.*).
- Burke as "the principal 'hawk'" (91); the words are out of the line.
- The LSTs (94 n.*).
- Rubottom (95–96).
- Eisemann's explanation of the reserve funds (104 n.*).
- The policy approval for Defense personnel (117–18); it is out of the line.
- Barnes's note to Lansdale (174).
- Lansdale's paper to Bissell (185).
- Barnes's memorandum of Dec. 28 (188 n.*).
- The memoranda of Jan. 5 and Jan. 9 (193–94).
- The reader's check on `cal.1960-07-23.elections-1960` was Pfeiffer's finding that Dulles went into no specifics. It is now a gloss, by an edit (base `77254d15`).

Wording put right to the page:
- Oberst: "democratic," not "civilian," government (87).
- The DCI briefing of Apr. 14: all present held the equipment should be on memorandum receipt, and the matter was to go to the Comptroller (89).
- Cox's memorandum: its title only. The page says State stopped the plan for foreign volunteers, and that is Collins's entry (118–19).
- The staff meeting of Nov. 15: the Agency cannot staff the base and lift, "nor otherwise timely create" them (149).
- Esterline to Devine: the four to stay on the embassy's staff, before the break is decided (189 n.*).
- Cabell's NSC briefing: the "foreign legion" of troops "drawn from Communist nations, mainly the eastern satellites," not "Bloc troops" (261–62).

Pinpoints:
- Swan Island's first signals: 214 and 214 n.11, not 217.
- The transmitters, Seabees, cost under $225,000 and the Gibraltar cover: 212–13, not 213–16.
- The NSC meeting's notes: 260 n.17, 261 n.18, 262 nn.18a, 19.
- Dulles to McCone: 273–74.
- The doubled "(cited by ...)" on Mar. 24 is set right.

Cites narrowed or added on tree entries:
- `cal.1961-01-03.cuba`: one cite for the break (189). One cite, with `on:`, for "none trained on American soil" and the Guantánamo clause (190, 190 n.28). A Check: Pfeiffer has the increase in trainees ruled out until the sites can take more, against Barnes's notes' 1,500.
- `cal.1961-01-04.cuba-bay-of-pigs`: the parenthetical says what Pfeiffer gives; the force of 750 is not in it. Add-words give what the memorandum adds: abandon without adequate air support; contract pilots; Puerto Cabezas; U.S. air bases (192–93).
- `cal.1960-12-08.cuba`: add-words for the flights over Cuba and Egan (173).
- `cal.1960-12-08.cuba-2`: add-words for the estimate's militia, army and air force (176).
- `cal.1962-03-20.cuba-bay-of-pigs`: Dulles's memorandum to McCone is not his statement. The cite now stands only for its mention of the White House statement of that day, on the first part of the line.
- `cal.1960-10-20.cuba-bay-of-pigs-2`: a Check. Pfeiffer draws the account from two records, the briefing's and Esterline's of Oct. 24.

Fields and tags:
- `place: miami` on the report from Miami.
- `place: new-york-city` on the businessmen's meeting.
- `ok:fields-place` where the place named is a subject, not the scene (13 entries).
- `name:alejos-roberto` for `name:alejos-carlos` on the two Guatemala station cables: Roberto Alejos, not his brother the Ambassador.
- R59, 6 and 7, searched against the series' persons (lives, with the FRUS names): Phillips is `phillips-david-atlee` (two entries) and Collins is `collins-j-foster` (one entry). Both are now tagged and named.

## The warnings, pair by pair

Every flagged pair was read against its page. All are distinct events, except the folds above.
- Within the patch, the days with two or more entries hold separate acts: a memorandum and a meeting, a request and its answer, two cables. The splits above add flags of their own, all distinct by construction.
- Against the tree:
  - `cal.1960-03-17.cuba` (Eisenhower's approval) against the reader's record of the same day: distinct.
  - `cal.1960-04.cuba-bay-of-pigs` and `cal.1960-05.cuba-bay-of-pigs` against the new April and May entries: distinct (Dennison and Swan Island; the base at Coral Gables).
  - `cal.1960-10-20.cuba-bay-of-pigs` (Nixon) and `cal.1960-10-31.cuba-bay-of-pigs` (the cable): distinct.
  - `cal.1960-11-07.cuba` (Herter's agenda) against Berle's dinner: distinct.
  - `cal.1960-11-16.cuba`, `cal.1960-11-18.cuba` (the briefing of the President-elect) against the WH/4 records: distinct. The reader's cite on Nov. 18 says it gives the concept planned, not the briefing.
  - `cal.1960-11-29.cuba` and `-2` against King's memorandum: distinct.
  - `cal.1961-05-01.cuba-3`, `cal.1961-05-01.cuba-bay-of-pigs`, `cal.1961-05-02.cuba-bay-of-pigs`: distinct.
  - `cal.1962-03-20.cuba-bay-of-pigs`: the White House statement, against Dulles's memorandum: distinct.
- Against part h, whose patch I did not touch:
  - H's claim `cal.1960-12-06.cuba-bay-of-pigs` (JMARC becomes JMATE) against i's `-2` (Esterline's memorandum of Dec. 6): distinct.
  - H's `cal.1960-05-17.cuba-bay-of-pigs` (Lansdale and Swan Island) beside i's additions to `cal.1960-05-17.cuba`: distinct acts.
  - No i entry and h entry are the same event.
- Against part j, which claimed while I worked: `cal.1960-06-23`, `07-21`, `09-12`, `11-01`, `11-18` and `11-29` each have a j claim on sabotage and action squads. All are distinct from i's.

## For the merger

- Settle every "duplicate of?" flag with `./bib resolve ID --take keep`; none is a duplicate.
- The edit on `cal.1960-03-16.cuba-bay-of-pigs` lists the Check it settles. The reader's note asked the merger to rewrite that Check; the edit now does it.
- The edit on `cal.1960-07-23.elections-1960` sets a gloss only.
- The ledger: eight claims released (the folds, the dropped transmittal, the redated id) and eight new claims (the splits and the redated id), all under `2026-12-09-small-readings-i`.

## Waiting for a Sonnet reader (pp. 80–203, unentered; an audit makes no first reading)

- 83 n.* and n.58: the WH/4 finance officer's proposals to King, Mar. 18, 1960, and the per diem memorandum of Mar. 22.
- 90 n.68: King to the DCI, Apr. 6, 1960, preparing the briefing of the Joint Chiefs.
- 104 n.86: Amendments No. 2 (July 12) and No. 3 (Aug. 19) to the project; King to Reingruber, July 19, 1960.
- 109 n.* and n.92: Gray's Special Group papers of June 30, 1960, on the small nations.
- 112 n.*: the hurried airdrop of September 1960 that failed, the aircraft landing in Mexico.
- 120 n.107: the agreement that Cubans on overflights be told Guantánamo is no safe haven (progress report of Sept. 12–16, 1960).
- 126: Dulles's pledge to the staff on recalling personnel (Apr. 14, 1960); it may belong in the DCI briefing's entry.
- 127: Drain brought into the operation by Bissell; Droller and Hunt chosen (Esterline's account of 1975).
- 131 n.*: the Office of Research and Reports' study of Cuban telecommunications, fall 1960, and Bissell's commendation.
- 133 n.121: Egan's entry on duty, June 27, 1960; Hawkins's, Aug. 29, 1960.
- 136 n.125: the WH field memorandum of Feb. 19, 1960, and dispatch 1881 of Apr. 22, 1960.
- 137–38: the revised staffing guide of August 1960, 274 positions, 40 more staff after Aug. 15.
- 138 n.* and n.128: Mallard's record of Sept. 6, 1960, on a forward command post.
- 139 n.* and n.130: the directed assignments of Aug. 19, 1960.
- 176 n.*: Eisenhower and Kennedy, Dec. 6, 1960, by Eisenhower's account (a cite for the tree's entry of that day).
- 184: Haider's memorandum to King, early January 1961, on the "leftist" group in Miami.
- 198–99: Castro's two-week alert at the change of administration; Eisenhower's suggestion of a "front" in December 1960. Castro's television speech of Apr. 23, 1961 may already be in the tree; search first.
- 200: Eisenhower's interview in *Newsday*, Sept. 10, 1965.
- 201: Gray's interview of July 19, 1967.
- 203 n.*: the oral histories that put the subject off limits.
- The reader made no witness rows (R35) for the records Pfeiffer quotes; a reader may add them.

## Persons with no name entry (no rows added)

Oberst, Stanulis, Papich, Spore, Eisemann, Woolnough, Mallard, Droller, Imler, Juul, Cox (Alfred T.), Garcia Kohly, Diggs, Pulley, Lemon, Savilion Chapman, Frank Egan (`egan-william-a` is another man), Evans, Thomas and Anderson (Navy and Marine officers).

Persons with a key of the same surname that I could not match, so left untagged:
- Holcomb (`holcomb-m-staser`)
- Millard (`millard-guy-e`, `millard-hugh`)
- Baird (`baird-james-c-jr`; Pfeiffer's is the Director of Training)
- Sparks (`sparks-joseph-s`)
- Haider (`haider-erich`)

Drain (`drain-richard-d`) and Hunt (`hunt-e-howard`) have keys but are named only in notes, not in any line.

## Works with no card

- Savilion Chapman, "The Cuban Invasion: Maritime Aspects, 1961" (CIA historical paper CSHP 86, November 1966).
- *Newsday*, Sept. 10, 1965 (Eisenhower's interview).
- Gordon Gray's interview of July 19, 1967 (Columbia oral history).
- Office of Logistics, Engineering Staff, *Agency Engineering Activity, 1947–1966* (cited 153 n.*).

The reader listed "the Taylor Committee reports" and the Church Committee report. They have cards: `w.operation-zapata` and `w.sen-church-alleged-assassination-plots`. *Waging Peace* is `w.eisenhower-white-house-years`, and Phillips's *The Night Watch* has a card.
