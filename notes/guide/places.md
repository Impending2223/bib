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

A3. Regions: a Land or Bezirk of the two Germanys, a State of India, Việt Bắc are gazetteer rows `kind: region`; a place in one carries `region:` its key (dated where it changed: Bombay). A new place in those nations takes its region in its `place-key` op (`region: bavaria`). The "Places:" line pairs each place with its region, each region with its nation, a semicolon between nations ("Munich, Bavaria, West Germany; Vienna, Austria"); Syria stands under Egypt while the union lasted (to Sept. 28, 1961).

## Parents

R1. Where they are kept. A place's dated parents go in `sources/polities.yaml`, under `places:`, as a list of `{polity, from}` spans, the form the names already use; each span begins the day the parent began to govern, and a contested span lists both. A reader who finds a parent missing or wrong puts it in the patch's report with its source, for the session to write. The build reads the spans for each entry's date: the "Places:" line and the places' pages follow them (`tools/bib/placepages.py`). The spans change no entry's visibility: `tools/bib/vis.py` stays as it is until the owner takes up its design (`notes/proposals/visibility-spec.md`, 11). Until the code job queued for it lands, the cases are kept in the list below; then they move to `sources/polities.yaml` and the list goes. The list's dates were written without a source: each is sourced, or corrected, as it moves.

R2. Settled under C15. Days of fighting that changed control are contested.
- Taiwan, with the Pescadores, Quemoy and Matsu: the Republic of China's; never Mainland China's.
- South Vietnam: itself; ground the NLF held or fought for, South and North Vietnam both (the NLF's acts are the DRV's).
- Syria: Egypt from Feb. 22, 1958; itself from Sept. 28, 1961.
- Tanganyika: the United Kingdom; itself from Dec. 9, 1961. From the union, Apr. 26, 1964, the same place is named Tanzania (the United Republic, so named from Oct. 29, 1964), as the UAR's place is still named Egypt. Zanzibar: the United Kingdom; itself from Dec. 10, 1963; Tanzania's child from Apr. 26, 1964.
- Singapore: the United Kingdom (its self-government from June 3, 1959 covered internal affairs only); Malaysia from Sept. 16, 1963; itself from Aug. 9, 1965. Sabah (North Borneo) and Sarawak: the United Kingdom; Malaysia from Sept. 16, 1963. Malaya's place is named Malaysia from Sept. 16, 1963, by the same logic as Tanzania's.
- Northern Rhodesia, Nyasaland and Southern Rhodesia: under Rhodesia and Nyasaland, the United Kingdom's child, until the Federation was dissolved, Dec. 31, 1963; it has no successor. Then each the United Kingdom's directly until independent: Nyasaland itself, named Malawi, from July 6, 1964; Northern Rhodesia itself, named Zambia, from Oct. 24, 1964; Southern Rhodesia named Rhodesia from Oct. 24, 1964, and itself from its declaration of independence, Nov. 11, 1965.
- The West Indies: the same, the United Kingdom's child and its member islands' parent until the Federation was dissolved, May 31, 1962, with no successor.
- Algeria: France; contested from the war's start, Nov. 1, 1954; itself from July 3, 1962.
- Portugal's colonies: Portugal; contested where and while the wars of liberation were fought on the ground; each itself from its independence.
- Katanga: the Congo (Léopoldville) and Katanga, contested, from July 11, 1960; the Congo alone from Jan. 1963. Biafra: Nigeria and Biafra, contested, from May 30, 1967; Nigeria alone from Jan. 15, 1970.
- North Yemen: itself through the civil war. Aden and its protectorates: the United Kingdom, by way of South Arabia for each member while it was in the Federation of South Arabia; South Yemen from Nov. 30, 1967.
- The exceptions to the visibility defaults (C15): the federations of Rhodesia and Nyasaland, the West Indies and South Arabia. Why these three: each governed some matters under another's sovereignty. A sovereign federation (the United States, India, West Germany) is no exception: its central government can be presumed to know what happens on its territory. A new exception is added on the owner's word only.
- Bangladesh: Pakistan; contested from Mar. 26, 1971; itself from Dec. 16, 1971.
- Sabah and Sarawak, 1963-66, and West New Guinea, 1962: contested, by Indonesia's raids and paratroop drops, in the places the fighting reached, while it lasted.
- The NEFA: India; contested, Mainland China and India, in the war of Oct. 20-Nov. 21, 1962.
- Goa, Daman and Diu: Portugal; contested Dec. 18-19, 1961; India from Dec. 19, 1961.
- West New Guinea: the Netherlands; no parent from Oct. 1, 1962 (the UN has no territory); Indonesia from May 1, 1963.
- Gaza, Sinai, the West Bank with East Jerusalem, the Golan Heights: Egypt, Jordan or Syria; contested June 5-10, 1967; Israel from June 10, 1967.
- Kashmir, partitioned by the ceasefire line of 1949 (the Line of Control from Dec. 1972), which held for most of the span: Jammu and Kashmir (the Valley, Jammu, Ladakh), a region of India; Azad Kashmir and Gilgit and Baltistan (the Northern Areas from 1970), regions of Pakistan; Aksai Chin, and from Mar. 2, 1963 the Shaksgam Valley, Mainland China. Contested, India and Pakistan, in the fighting of Aug. 5-Sept. 23, 1965 and Dec. 3-17, 1971. No place is named "Kashmir": an entry on the dispute takes every part it concerns.
