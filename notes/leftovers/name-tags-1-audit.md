# Name tags, sweep 1: the audit (calendar entries dated Jan.–Mar. 1960), Dec. 3, 2026

Auditor: Claude (Opus). Brief: `notes/briefs/name-tags-1-audit.md`. Patch audited and corrected in place: `inbox/2026-12-03-name-tags-1.yaml`. Rows corrected in `sources/people.yaml` and `sources/name-forms.yaml`. `./bib patch-check`: 0 errors, 26 warnings (each an `edit` that "sets only n" or "sets only tags": these edits correct words or take out a wrong tag, which no additive op can do).

The owner's words, Dec. 3, 2026 (ruling 130): "Can't we just give everyone with a name tag a name entry?" R0 governed. Disregarded under R0: the reader's own narrowing "applied by analogy" from the reader's brief (a plan named for a person is no act of his), where the plan is his own work (below); and the reader's ground "the record read gives the surname only and I could not say which man" where the record in hand does say (Bot, Hare, Fields, Moe, Brandin, Vorontsov, Rodionov).

## Counts

- Ops: the reader's 158 (151 `names`, 7 `edit`); now 185 (156 `names`, 26 `edit`, 3 `check`).
- The reader's ops kept as written: 115 of 151 `names` ops; 4 of 7 edits (cal.1960-03-10.latin-america-dominican-republic, cal.1960-03-17.european-community, cal.1960-03-25.europe-and-the-alliance-4, cal.1960-01-07.space-2). The bases of all 7 matched the tree.
- The reader's ops corrected: 29 `names` ops and 3 edits; 7 `names` ops dropped (their one change, "Pahlavi" beside "the Shah", is now an edit); 12 `names` ops new (below).
- Persons tagged whom the reader did not tag: 33 tags in 32 entries. Eisenhower in 15 entries; Eric Johnston in 2; Norstad, Mrs. Bonsal, Herter and Couve de Murville, Brandin, Bot, Allen Dulles, Hare, Fields, Pahlavi, Moe, Rodionov, John O. Bell, Figueras, Nugent, Kalonji in 1 each.
- Wrong tags taken out (another person of the surname, already in the tree): 8, by `edit` with `kind: correct` and the base `./bib show` gave.
- Wrong tags the reader added, corrected: 2 (Vorontsov; Franco under a FRUS alias key that does not link).
- Register rows: of the reader's 20, 15 kept, 4 corrected, 1 dropped; 7 added. Name forms: 1 of 2 corrected.

## What changed and why

### Eisenhower (15 entries)

The audit brief: "The President named in a line takes a tag like any other person." The reader had tagged him only where the entry is his own act, and dropped him in two entries the script had filled. Tagged, with "Eisenhower" in "Names:", where the line names him or "the President": cal.1960-01-06.laos-4 (the synopsis "for the President"), cal.1960-01-15.cuba ("let the President adjust foreign quotas"), cal.1960-01-19.testing-3, cal.1960-02-01.middle-east-4 ("Ben Gurion's wish to see Eisenhower"), cal.1960-02-03.testing-2, cal.1960-02-04.cuba-2, cal.1960-02-19.berlin-and-vienna-3 (restored), cal.1960-02-29.foreign-aid, cal.1960-03-09.cuba-2, cal.1960-03-14.middle-east-iran-arms ("Eisenhower's letter"), cal.1960-03-19.cuba ("the President decided the day before"), cal.1960-03-22.middle-east-3, cal.1960-03-22.testing-8 (restored; the entry had no "Names:" line), cal.1960-03-25.europe-and-the-alliance-2, cal.1960-03-26.testing-2.

### Wrong persons in the tree, taken out by edit (8 entries)

The reader found these and added the right person, but left the wrong tag, on the ground that an edit setting the tag list would collide with other patches. An edit's tags merge as a set (merge.py, `_set_merge`): a tag another patch adds survives, and only the tag the edit leaves out goes. Taken out:

- cal.1960-01-07.cambodia, `trimble-james-w` (the Ambassador is William C. Trimble).
- cal.1960-01-29.cyprus-3, `ross-michael` (FRUS's list for doc. 345 gives Archibald D. M. Ross of the Foreign Office).
- cal.1960-02-12.defense-3, -4, -5 and cal.1960-02.defense, `hickey-john-j` (FRUS: Thomas F. Hickey, Director of the Net Evaluation Subcommittee Staff).
- cal.1960-02-19.indonesia-7, `cameron-ben-f` (FRUS: "WE—Mr. Cameron", Turner C. Cameron Jr.).
- cal.1960-02-03.foreign-aid, `bell-david-e` (FRUS's index for the document gives John O. Bell; `bell-john-o` added). The reader had not found this one.

### The reader's tags corrected

- cal.1960-03-14.berlin-and-vienna-6: `vorontsov-yuli-m` (a diplomat of the 1970s) for the Vorontsov of the line, whom FRUS calls "Lt. Gen. Vorontsov, Chief of Staff" of the Soviet forces in Germany. A register row `vorontsov`, with `apart:` the three FRUS Vorontsovs.
- cal.1960-03-23.europe-and-the-alliance-3: `franco-y-bahamonde-francisco` is a FRUS alias of `francisco-franco`, and "Franco" in "Names:" did not link under it; the canonical key put in its place. The same for Pillai in cal.1960-01-19.south-asia (the tree's `pillai-narayana-raghavan` is an alias; `pillai-narayana-ragnavan` added, and "Pillai", which the reader had missed, put in the line).

### Persons the reader left untagged, now tagged

- Eric Johnston: cal.1960-01-20.middle-east-2 ("the Johnston mission's engineer", "the Johnston proposals") and cal.1960-01-28.middle-east ("the Johnston Plan"). The reader dropped them as a thing named for a person; but the plan and the mission are his own work, and the reader kept the same tag in cal.1960-01-08.middle-east-4 and kept Coolidge for "the Coolidge disarmament study". Norstad in cal.1960-03-17.berlin-and-vienna ("the Norstad Plan") on the same ground. A law called after its sponsor (the Mansfield and Morse Amendments, the Johnson Act) is the law's name, as a case's title is, and stays untagged, as the reader had it.
- cal.1960-01-22.cuba: Mrs. Bonsal, who leaves with the Ambassador (FRUS doc. 432: "Mrs. Bonsal"). Register row `mrs-bonsal`, after `mrs-eisenhower`.
- cal.1960-01-26.united-nations-5: Herter and Couve de Murville ("Herter gives the French time to report on Couve's démarche").
- cal.1960-02-01.europe-and-the-alliance: Brandin. FRUS's text of the letter gives "Bob Brandin of BNA"; `brandin-robert-m`, whom FRUS 1961–63 lists in the Office of German Affairs, the same office's man.
- cal.1960-02-19.indonesia-7: Bot. FRUS doc. 240: "Mr. Theo Bot, State Secretary for Netherlands New Guinea Affairs". Register row `theo-bot`.
- cal.1960-03-19.cuba-4: Allen Dulles. The reader's note says the entry already had a Dulles tag; it had none.
- cal.1960-03-19.united-nations-2: "Hare of Britain" is John Hare, the Agriculture Minister who headed the British delegation to the conference on the law of the sea (FRUS 1958–60, II, list of persons): `hare-john`.
- cal.1960-03-22.middle-east: Fields. FRUS doc. 80: "Brigadier General L. J. Fields, USMC—Joint Staff". Register row `l-j-fields`, `apart:` the three FRUS Fieldses of the State Department.
- cal.1960-03-24.middle-east: the Shah ("the Shah's son-in-law"): `pahlavi-mohammed-reza`, "Pahlavi".
- cal.1960-03-24.middle-east-5: Moe. FRUS writes "Mr. Sherwood Moe of the UN Secretariat"; FRUS 1961–63, XVII, lists Sherrington G. Moe, Senior Adviser on the Palestine refugees. Tagged `moe-sherrington-g`, with a `check` op on the forename.
- cal.1960-03-25.cuba-3: Figueras. FRUS doc. 494: "Federico Figueras Larrazabal, General Secretary of the Guantanamo Naval Base Cuban workers union". Register row `federico-figueras-larrazabal`, the full name in "Names:" (the register's natural-order names link only so).
- cal.1960-01-07.soviet-union-leadership: Rodionov. The reader's ground (a row `rodionov` would join another man) was right about the key: the physician of cal.1968-08-25 now holds `rodionov` (sweep 5). The work cited, *Prezidium TsK KPSS*, I, 1068 n., names him "Н.Н. Родионов", second secretary in Kazakhstan from the plenum of Jan. 1960 (read from the owner's copy, the page and the copy deleted after). Register row `n-n-rodionov`, `apart: [rodionov-georgiyi]`; "Rodionov" in "Names:" links to it.
- cal.1960-02-27.latin-america-trip: Nugent. FRUS docs. 206–08 give only "Mr. Nugent, Counselor of Embassy" (and "Drafted by Nugent"); no record read gives his forename, and the FRUS person of the name, `nugent-julian-l`, is listed only for 1955–57. Register row `mr-nugent`, as the record writes him (after `mr-wright`, `mr-brewer`).
- cal.1960-01-09.congo: Kalonji, the delegation's head. The only person of the name the series holds is Albert Kalonji (`kalonji-albert`); tagged, with a `check` op that the report gives the surname only.

### "Names:" lines corrected (edits, `kind: correct`)

- "the Shah" in 9 entries: the reader added "Pahlavi" and left "the Shah", so the line named him twice. "The Shah" replaced by "Pahlavi" (the series writes "Pahlavi" in 34 lines, "the Shah" in 19), by edit, and the reader's `add` taken out: cal.1960-01-07.middle-east-iran-arms, cal.1960-03-03.south-asia, cal.1960-03-10.middle-east-10, cal.1960-03-12.middle-east-iran-arms, cal.1960-03-14.middle-east-iran-arms, cal.1960-03-14.south-asia, cal.1960-03-15.middle-east-2, cal.1960-03-22.middle-east-3, cal.1960-03-30.middle-east-iran-arms.
- cal.1960-01-09.congo: "Kasa-Vubu" made "Kasavubu" (the series' form, in 96 lines) instead of both standing; "Kalonji" added.
- cal.1960-01-07.south-asia-2: "U Ba Swe" made "Ba Swe" (his tag's form, the series' form), "John Griffin" folded into the same edit.
- Fernández Font: the reader edited "Fernández Font" and "Fernández" to "Font" in three entries, because the FRUS key `font-marcelo-fernandez` reads "Font" as his surname. Font is his mother's name; "Font" alone is wrong. "Marcelo Fernández Font" links to the FRUS entry (build.py, `_token_fits`: the given names before the surname agree), so the three edits now write that: cal.1960-01-22.cuba (with "Mrs. Bonsal" folded in), cal.1960-03-25.cuba-3 (with Figueras), cal.1960-03-25.cuba-4; and the reader's `add` of "Font" in cal.1960-01-11.cuba-3 made "Marcelo Fernández Font".

### Register rows and forms

- `brohi` made `a-k-brohi` ("A. K. Brohi", FRUS doc. 91: "A.K. Brohi").
- `amoedo` made `julio-amoedo` ("Julio Amoedo", FRUS doc. 478), in cal.1960-03-11.cuba-2 and cal.1960-03-13.cuba.
- `taboada` dropped: the register already holds `diogenes-taboada`, the Argentine Foreign Minister of the same months; cal.1960-02-27.latin-america-trip tags him.
- `james-e-walsh` made `james-edward-walsh`: the calendar writes "James Edward Walsh" (cal.1960-03.china); no record gives "James E.". The form line made `James Edward Walsh: [Bishop Walsh]`. In cal.1960-03-18.china the line writes "Walsh", which links.
- `d-hers` made `dhers` (the key check requires for "D'Hers").
- Added: `mrs-bonsal`, `theo-bot`, `l-j-fields`, `federico-figueras-larrazabal`, `vorontsov`, `n-n-rodionov`, `mr-nugent`.
- Kept as the reader wrote them: `sounthone`, `weary-wilson`, `fred-clarke`, `monireth`, `john-griffin`, `zhao-yuan`, `marcos-diaz-lanz`, `eugenia-alvarez-martinez`, `vilma-espin`, `israel-castellanos`, `wollmar`, `ruda`, `norman-armour-jr`, `molly-flynn`, `bruskin`; the form `Germán Vergara Donoso: [Vergara Donoso]`.

### `check` ops added

- cal.1960-01-19.middle-east: FRUS 1958–60, XIII, doc. 256 lists Yusuf Haikal, the Jordanian Ambassador; the article, reported from Cairo, is taken as Mohamed Hassanein Heikal's, as the reader tagged it.
- cal.1960-03-24.middle-east-5: Moe's forename.
- cal.1960-01-09.congo: which Kalonji.

### Tested and found right

Jones in cal.1960-01-19.africa-wheelus (John W. Jones, Ambassador to Libya); Packard (Robert F., the author of doc. 421); Brand (Vance Brand of the DLF); Bell and Martin in the entries of Feb. 24 (FRUS's index); Hill (John C. Hill Jr., doc. 459); White in cal.1960-03-22.middle-east (Thomas D., FRUS's participants); Rae (Saul F.); Naim and Pella as the reader corrected them; the reader's drops of "anti-Castro", "Cuba, Castro, and Communism" (a title), Raúl Castro for Fidel, Black and White where the line does not name them.

## For a later reader

- FRUS alias keys: an entry tagged only by a FRUS alias key does not link its "Names:" token (Linker.names_resolved), so the reader added the canonical key beside the alias in 9 entries (Sarraj, Beale, Huang Zhen, Roa, Grewe, Yeh, Mossadeq, Gomułka, and Pillai here): two tags of one man. The linker could resolve through `frus-alias`; then one tag would do. Gomułka's canonical key is the broken `gomu-ka-w-adys-aw`.
- One man in two sources, wanting a join: Sékou Touré (`sekou-toure` in the register, `toure-ahmed-sekou` in FRUS; both tagged in cal.1960-01-08.china-foreign-3 and cal.1960-03-10.africa); and the second FRUS entries the reader listed (Lloyd, Ormsby-Gore, Naim, Pella, Smirnov, Huydecoper, Rae, Leitão da Cunha).
- Bishop Walsh is named, untagged, in other entries of Mar. 1960 outside this list (cal.1960-03.china and two of Mar. 18); `james-edward-walsh` is theirs.
- cal.1960-02-02.testing carries `goodpaster-andrew-j`, whom the line does not name (he may be the memorandum's author: the note, not the line).
- Titles standing for a person ("the Secretary", "the Legal Adviser", "the U.S. delegate") were not tagged: the line does not name the man. Whether such a title is a person named for the tag rule is a question for the owner's rulings.
- cal.1960-03-18.china: "Wang Bingnans word" lacks its apostrophe.
- Register rows with a surname alone (`monireth`, `wollmar`, `bruskin`, `sounthone`, `ruda`, `dhers`, `vorontsov`, `mr-nugent`): a reader with the forename can fill them.
- `./bib check` (Dec. 3, after these changes): 0 errors; `lives.register_problems` reports nothing on the register.
