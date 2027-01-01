# The place field: what a place is, and the gazetteer

How to set `place:` on a calendar entry (rule C15 of `rules/content.md`). The field's form: `notes/guide/entries.md`, "The place". The gazetteer: `sources/places.yaml` (`tools/bib/places.py`, its STYLE). Missing places are added by script where a script can find them; a reader sets the field from the record and never guesses.

## What a place is

P1. **Where the act was done**: where the actor was when acting. A meeting where it sat; a speech where it was given; a signature where the pen was; a vote where the body sat; a statement or communiqué where it was issued; a decision of a court where the court sat; an attack, a battle or an incident where it happened; an arrest where made; a publication (a newspaper's editorial, a magazine's article) the city it was printed in; a broadcast where it went out from.

P2. **Two places** where the act joined them: a telephone call (the caller's place first), an exchange of messages counted as one act (the sender's first), a summit held across a line. `place: [washington, moscow]`. A cable or letter alone: the sender's place only. A trip: the place the entry's act is done in (an arrival: where he arrived; a departure: where he left from; "flies from Peking to Hangzhou": `[peking, hangzhou]`, the departure first).

P3. **Only on the record.** The place must be stated or fixed by what the entry contains: its `c`; its note (a Public Papers title, "Remarks in Seattle"; "Hyannis Port"; a FRUS heading, "Moscow, March 3"; a cable's dateline; a source's parenthetical, "(at Lushan)"); its tags (`city:`, `state:`, `place:`), read as evidence, not as proof (a city tag can name the subject, not the scene: "Kennedy, at the White House, on Birmingham" is Washington). Or by **the seat** (P4). Never from what you know but the entry does not say; never from the thread alone; never a guess. An entry you cannot place stays without one: no op.

P4. **The seat.** An act a body does only where it sits takes the seat, basis `seat`:
- the Congress's floor acts (passage, votes, adoption, confirmation, a bill's introduction, a session convened or adjourned) and its committees' hearings and votes: Washington, unless the entry says a field hearing elsewhere;
- the Supreme Court's decisions and orders: Washington;
- the White House, the Oval Office, the Cabinet Room, the State Department, the Pentagon, named in the entry: Washington; Camp David: `camp-david`; the LBJ Ranch: `lbj-ranch`; Hyannis Port, Palm Beach, Newport, Key Biscayne, San Clemente: themselves;
- a foreign legislature's sitting (the Bundestag: Bonn; the Commons: London; the National Assembly: Paris; the Supreme Soviet: Moscow; the NPC: Peking);
- the Presidium of the CPSU Central Committee and the plenums of the Central Committee: Moscow, unless the entry says otherwise (Pitsunda, the Crimea);
- the French Council of Ministers: Paris; the Federal Cabinet: Bonn; the British Cabinet: London;
- the DRV's Politburo and National Assembly: Hanoi, unless the entry says otherwise; the RVN's government (the Palace, the National Assembly, a Saigon junta's meeting): Saigon;
- A paper of a government or a ministry (a report, a directive, a notice) that gives no place: the government's capital (Peking for China's Center and ministries), with "Check: the place" in the note.
- NOT the Chinese leadership's meetings (Mao and the Standing Committee met in Peking, Hangzhou, Wuhan, Shanghai, Lushan, Beidaihe, on trains): only where the entry names the place, or the note's source does ("at Hangzhou", "in the Yinian Tang", "Huairen Tang", "Zhongnanhai", "Diaoyutai", "the Great Hall of the People" are Peking);
- NOT a President's acts in general: a press conference, a signing, a statement, a message have no seat; place them where the entry or the Public Papers title says ("The President's News Conference" without a place: Washington only if the note's link or text says the State Department auditorium or the White House).
- NOT an election: a State's election (its returns) is the State (`state` places in the gazetteer, `kind: state`); a national election has no place (no op).

P5. **A span or a series** (a week's hearings, a run of raids): the place of the entry's acts if one; a run across places, or a campaign day across several cities: every place, in the entry's `c` order, no cap, basis `c`.

P6. **Basis**, on each op: `c` (the entry's text names it), `n` (its note does), `tag` (a tag, read with the text, is the only evidence and the text does not contradict it), `seat` (P4). Give `note:` a few words where the basis is not plain (`note: 'the PPP title, "Remarks at Fort Worth"'`).

## The gazetteer

G1. A place the gazetteer (`sources/places.yaml`) lacks takes a `place-key` op in your patch, before the ops that use it: `- place-key: {key: anniston-al, name: 'Anniston, Ala.', zone: America/Chicago, st: AL}`; abroad `- place-key: {key: hangzhou, ...}` with `in:` the polity key of `sources/polities.yaml` (`prc`, `ussr`, `rvn`, `drv`, `laos`, `frg` ...). Check the gazetteer first (`grep -n "key: hang" sources/places.yaml`, by name too), and your own earlier `place-key` ops; never two keys for one place (Peking is `peking`, not `beijing`).

G2. **Keys**: the place's name folded, lowercase, hyphens (`st-augustine`, `ho-chi-minh-trail`); a U.S. town that shares its name with another: its State's code after (`albany-ga`, `oxford-ms`). **Names** as the calendar writes them (the house style, `notes/guide/entries.md`, "Places"): Peking, Guangzhou, Saigon, Hanoi, Huế, Đà Nẵng (Vietnamese with diacritics but for the English names the guide lists); Hangzhou, Wuhan, Beidaihe, Lushan, Tianjin (Pinyin as the calendar has it); a U.S. city or town of under 75,000 by the Census Bureau's 2020 base with its State's Bluebook abbreviation ("Anniston, Ala."); a military base with its State ("Fort Benning, Ga."). The seeded rows from the Vietnam `place:` tags carry names without diacritics where the seed had none (`phu-bai` "Phu Bai"): give the right form in a `place-key` op with the same key and `fix: true`, and it replaces the row's name.

G3. **Zones**: the IANA zone of the place's clock (`zone:`), the series' usage for its own places: `Asia/Shanghai` for all of China; `Asia/Ho_Chi_Minh` for the RVN (Saigon kept UTC+8 in the span; the zone database has it); `Asia/Bangkok` for the DRV (Hanoi, UTC+7); `Asia/Vientiane`, `Asia/Phnom_Penh`; `Europe/Moscow` for Moscow and Leningrad; a U.S. place its State's zone (`sources/daylight-time.yaml`, `states:`, `zones:`; in a State of two zones, the zone of that county, `zones_split:` gives the line). A ship at sea or an aircraft: no place, unless the entry names the waters (`gulf-of-tonkin`) or the base.

## About: the places a line names

A1. The place field is where the act was done (C15): the place's "In". A place the line names is its "About": a hidden tag, `a:place:<gazetteer key>` (a city, a State, a province, a region) or `a:polity:<code>` (a nation named by name), never shown on the site. `python3 -I tools/places/about.py` writes them for every calendar entry from its `c`, by script (tools/bib/about.py, its STYLE); the build reads them for the "Places:" line and the places' pages. Run it again after a merge that adds or changes lines; a second run changes nothing. Do not write these tags by hand, but for the second pass below.

A2. Exempt names: a name that may name no place here (a person's name, a name of fewer than four letters, "Germany", "Jordan", "Congo" beside Brazzaville, a common word at a sentence's head or in a quotation) is tagged only where the entry's place field or place tags give that place. The rest are listed in `notes/places/about-exempt-<date>.tsv` for a second pass by eye: where the name is the place, `./bib tag ID +a:place:KEY` (or `+a:polity:CODE`); else nothing. The script keeps a tag the eye added.

A3. Regions: a Land or Bezirk of the two Germanys, a State of India, Việt Bắc are gazetteer rows `kind: region`; a place in one carries `region:` its key (dated where it changed: Bombay). A new place in those nations takes its region in its `place-key` op (`region: bavaria`). The "Places:" line pairs each place with its region, each region with the region it lies in, if any (a township's county), and the last with its State or nation, a semicolon between nations ("Munich, Bavaria, West Germany; Vienna, Austria"). A nation under another on the entry's date stands under it ("Damascus, Syria, Egypt" in 1960): "Parents", below.

## Parents

The rules: `rules/territory.md` (T1 to T4). This section says how to carry them out.

R1. Where they are kept. A place's dated parents are in `sources/polities.yaml`, under `places:`, a row for each place and in it a list of spans (`tools/bib/parents.py`, its STYLE, gives the form). Each span begins the day the parent began to govern, and a contested span lists both. Every date has its source beside it (`src:`), or `unsourced:` and what was looked for. To see a place's row: `grep -n "^  zanzibar:" -A6 sources/polities.yaml`. A nation's row goes by its polity's id (`tz`, `rh`, `ke`), any other place's by its gazetteer key.

R2. What the build does with them. The "Places:" line and the places' pages read the spans for each entry's date (`tools/bib/placepages.py`, STYLE 13). An entry at Nairobi in 1960 reads "Nairobi, Kenya, United Kingdom", and is on Kenya's page and the United Kingdom's. A nation under another has its own part of the line, and the parent's own places another: "Nairobi, Kenya, United Kingdom; London, United Kingdom". Places with the same parents share one. The name is the name of the date: Tanganyika, then Tanzania; Malaya, then Malaysia; East Pakistan, then Bangladesh. You write only the place where the act was done; never add its parent by hand. The spans change no entry's visibility: `tools/bib/vis.py` stays as it is until the owner takes up its design (`notes/proposals/visibility-spec.md`, 11).

R3. A parent missing or wrong. Put it in your patch's report, with its source, for the session to write. `./bib check` holds the form of every row.

R4. What a row cannot say, and a reader must.
- Taiwan, with the Pescadores, Quemoy and Matsu, is the Republic of China's; never Mainland China's.
- South Vietnam is itself. Ground the NLF held or fought for is South and North Vietnam both (the NLF's acts are the DRV's).
- Sabah and Sarawak, 1963-66, and West New Guinea, 1962, are contested by Indonesia's raids and paratroop drops only in the places the fighting reached, while it lasted. Their rows give the government alone. Portugal's colonies are the other way: their rows give both parents for the whole of each war, though it was fought in a part of the country.
- A town in one of Portugal's colonies that the war never reached is Portugal's alone (the owner, Dec. 21, 2026). It takes a row of its own when an entry first places something there: `{polity: pt}`, with the source that says the war did not reach it. Without such a source the town keeps both parents: its row names the colony (`{polity: angola}`), and you list the town in your patch's report. No entry is placed in such a town yet.
- Okinawa, the Canal Zone and Guantánamo are listed under two nations in the gazetteer, and Kadena, on Okinawa, under Japan. The "Places:" line gives the United States alone for all four (Okinawa and Kadena: Japan from May 15, 1972). Where a line also concerns Cuba, Panama or Japan, that nation needs its own tag.
- No place is named "Kashmir". An entry on the dispute takes every part it concerns: `jammu-and-kashmir` (the Valley, Jammu, Ladakh), `azad-kashmir`, `gilgit-and-baltistan`, `aksai-chin`, `shaksgam-valley`.
- The federations of Rhodesia and Nyasaland, the West Indies and South Arabia are exceptions to the visibility defaults (T4). Why these three: each governed some matters under another's sovereignty. A sovereign federation (the United States, India, West Germany) is no exception: its central government can be presumed to know what happens on its territory. A new exception is added on the owner's word only.

## Implied, addressed and misread places; recalled rows

- `i:place:KEY`, `i:polity:CODE`: a place the line does not name but concerns: implied (Capitol Hill, a body's seat) or addressed (the state a note is sent to). `x:place:KEY`, `x:polity:CODE`: a name in the line that is no place of the entry's. A reader sets them; no run of `tools/places/about.py` undoes them (`tools/bib/about.py`, STYLE 6). A list of them goes in with `tools/places/by_eye.py LIST.tsv`.
- Towns of one name (Oxford, Philadelphia, Birmingham, Portland): the line's own State settles it ("Cleveland, Miss."; the State alone is tagged where that town has no row), then the entry's place field, then its thread's State or nation (`tools/bib/about.py`, STYLE 11). Where none does and the script takes the wrong one, write `x:place:oxford` and `i:place:oxford-ms`.
- A sitting, vote or bill of Congress with no place of its own takes Washington (STYLE 7); an agreement or conference called by a city ("the Geneva Agreements") is no naming of it (STYLE 5).
- A gazetteer row's `authority`: a gazetteer's id (`geonames:`, `wikidata:`) or an address; `recalled` where an agent knew it and nothing has confirmed it. Any source outweighs a recalled row: correct it.
- The "Places:" line: China's localities stand with their provinces, a semicolon after each, "Mainland China" at the end; London is "London, United Kingdom" where the entry is of the British state's external affairs, colonies, Northern Ireland or the European Community, else "London, Great Britain" (`_uk_abroad` in `tools/bib/placepages.py`).
- A nation is implied by an entry's own thread ("Burma", "China: Agriculture") and by its adjective in the line ("Soviet missiles", "the Congolese negotiators"): `tools/places/about.py` tags it `a:polity:` where the entry's place and tags do not give it already (`tools/bib/about.py`, STYLE 9, has the adjectives and the uses left out). "German", "Korean", "Indian" and the other adjectives two nations share imply none. Where one is wrong for an entry, `x:polity:CODE`.
