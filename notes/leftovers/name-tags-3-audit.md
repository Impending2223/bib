# name-tags-3 audit: July–Dec. 1960

The Opus audit of the Sonnet reader's patch `inbox/2026-12-03-name-tags-3.yaml`, its note `notes/leftovers/name-tags-3.md`, its rows in `sources/people.yaml`, and its line in `sources/name-forms.yaml`. I tested every op and every row of `notes/names/sweep-3.tsv` against the entry's line and the record it cites. I applied ruling 130 as it now reads: a title that stands for a person names that person; where the record does not say who held the office, the entry gets a "Check: who". `./bib patch-check` ends with 0 errors and 16 warnings. Each warning is "sets only n, tags", which is what a `kind: correct` edit of a Names line and a tag list does.

## Counts

- The reader's patch: 17 edits and 216 `names` ops on 233 entries, with 319 tags and 282 Names tokens. The patch now: 16 edits, 219 `names` ops and 12 `check` ops on 236 entries, with 352 tags and 311 Names tokens.
- Tags added: 34 on 29 entries. Tags taken out: 1 (Munro). Tags moved to another key: 10 (2 wrong persons, 8 renamed register rows).
- Names tokens added: 33. Tokens corrected: 10. Tokens taken out: 4, each a second form of a name the line already had.
- Edits: 1 taken out (a wrong person), 1 rebased on the entry's current rev, 2 with typos fixed. The other 14 have bases that match the entries' current revs, and `kind: correct` fits each, since each sets a Names line or a tag list.
- New `check` ops: 12.
- Register rows: 17 of the reader's rows changed (6 renamed to the fuller form the record gives, 11 given the country), and 4 rows added. `lives.register_problems` reports nothing on any of them.
- `sources/name-forms.yaml`: the reader's one line, "Thakin Ba Thein Tin: [Ba Thein Tin]", kept as it is.

## Persons the line names by title, now tagged (ruling 130)

All entries below are cal.1960-.

- **Nixon**, 07-06.testing: "the Vice President".
- **Rogers**, 07-07.cuba: "the Attorney General".
- **Shoaib**, 07-07.south-asia: "its Finance Minister". FRUS XV gives Mohammed Shoaib as Pakistan's Minister of Finance from Nov. 1958.
- **Aziz Ahmed**, 07-07.south-asia-2: "the Ambassador".
- **Dillon**, 07-08.united-nations: "the Acting Secretary".
- **Gizenga**, 07-12.congo-4: "the Vice Premier". **Nyembo**, the same entry: "the Defense Minister". FRUS XIV, doc. 116 n.3 gives Albert Nyembo, and he has a new row, `albert-nyembo`.
- **Home**, 08-11.berlin-and-vienna-2, 08-12.europe-and-the-alliance-britain and 08-26.middle-east-2: "the Foreign Secretary". Lord Home held the office from July 27, 1960.
- **Pahlavi**, 08-15.middle-east: "the Shah".
- **Savang Vatthana**, in six Laos entries (08-16.laos-7, 08-17.laos-4, 08-17.laos-6, 08-17.laos-7, 08-19.laos-2, 08-19.laos-4): "the King".
- **Herter**, 08-18.middle-east-2: "the Secretary".
- **Gates** and **Watkinson**, 09-27.europe-and-the-alliance-britain: the two defense ministers.
- **Calhoun**, 08-04.berlin-and-vienna: FRUS IX, doc. 205 gives "Calhoun" of S/S. The Executive Branch roster (`executive/state.yaml`) has John A. Calhoun as Director of the Executive Secretariat from Sept. 1958 to Sept. 1960, so the tag is `calhoun-john-a`.
- **Aidit**, 11-08.china-leadership-5: the line has "the general secretary" of the Indonesian party. The entry's own source, the Peng Zhen nianpu, IV, 71, names him: "Aidit, general secretary, of the PKI".

## Other persons the line names, now tagged

- **Sir Michael Wright**, 07-06.testing. The reader dropped the prefilled op, but the line names him.
- **Mrs. Thompson**, 07-06.berlin-and-vienna: a new row, `mrs-thompson`. The record gives no given name.
- **Walsh** and **Randall**, 07-15.trade.
- **Owen W. Roberts**, 07-24.congo: a new row, `owen-w-roberts`, from FRUS XIV, doc. 147 n.2.
- **Wailes**, 07-27.middle-east-2.
- **Ben Aboud** and **El Goulli**, 08-01.congo-7: FRUS XIV, doc. 158 n.2.
- **Lange**, 08-29.united-nations.
- **Khrushchev**, 11-18.china-leadership-3.
- **Hoxha**, 11-20.china-leadership-3 and 11-30.soviet-union-3.

## Wrong persons, taken out or replaced

- cal.1960-08-11.europe-and-the-alliance-turkey: the reader's edit replaced `jones-g-lewis` with `jones-owen-t`. FRUS X, pt. 2, doc. 376 is Warren's letter to "the Assistant Secretary ... NEA (Jones)", which begins "Dear Lewis". That is G. Lewis Jones, so the entry's tag was right. I took the edit out.
- cal.1960-08-11.europe-and-the-alliance: the reader tagged Leslie Knox Munro, New Zealand's ambassador. The Munro of the record (FRUS X, pt. 2, docs. 290, 295, 297 n.2) is of the Foreign Bondholders Protective Council, and the record gives no given name. I took the tag out and added a Check.
- cal.1960-07-21.foreign-aid-2: `katz-milton` replaced by `katz-julius-l`. The record gives "Mr. J. L. Katz, EE".
- cal.1960-12-16.soviet-union-leadership: `novikov-k-v` replaced by a new row, `v-n-novikov`. This Novikov is the Gosplan chairman, and the book-check file of [[w.prezidium-tsk-kpss-1954]] gives "V. N.". The row carries `apart: [novikov-k-v]`.

## Names tokens corrected

- "Castro Ruz" to "Castro", in five Cuba entries. "Castro" is the form the Names lines already use.
- "Ben Gurion" to "Ben-Gurion", in 07-20.middle-east.
- "Telli" to "Diallo", in 08-08.congo and 07-20.africa-2, the surname the name entry is filed under. In 08-01.congo-6, "Telli" was taken out, because Names already had "Diallo".
- "Kamil" to "Kamel", in 08-12.middle-east-2 and 08-15.middle-east.
- Taken out: "Djuanda Kartawidjaja" in 08-10.indonesia, and "Láfer" in 08-17.latin-america-2 and 08-18.latin-america. In each, Names already had the person under the form the name entry uses.

## Edits

- cal.1960-08-18.congo-2: the reader's base, 21d27578, was stale. The entry is now at b33cd596, and its note begins with the cite of FRUS 1964–68, XXIII, doc. 11, which the reader's note had dropped. I rebased the edit on the current note, with only the Names line moved to the end.
- cal.1960-08-18.congo-2 and 08-18.africa-2: "doc. 180s" corrected to "doc. 180's", and "Eisenhowers" to "Eisenhower's". The reader's YAML had lost the apostrophes.

## Register rows: key and form

Renamed to the form the record gives, so that the row names one person:

| Old key | New key | From the record |
| --- | --- | --- |
| ganshof | walter-j-ganshof | Walter J. Ganshof (07-10.congo-7) |
| ratnagar | h-s-ratnagar | H. S. Ratnagar (07-13.south-asia-2) |
| gheysen | roger-a-gheysen | Roger A. Gheysen (07-17.congo-3) |
| halm | william-m-q-halm | William M. Q. Halm (08-01.congo-7) |
| brouillet | rene-brouillet | René Brouillet (08-13.europe-and-the-alliance-france) |
| cassels | general-cassels | General Cassels (three entries) |

Each tag in the patch now uses the new key.

Eleven rows that keep a bare surname, because the record gives nothing more, were given the country, so that each names one person: Okasha (UAR), Ledward (UK, with its `apart` kept), Mueenuddin (Pakistan), Gulhati (India), Marrero (Cuba), Van Den Bosch (Belgium), Marof (Guinea), Harada (Japan), Gazis (Greece), Alfa (Tunisia), Monje (Bolivia).

Added: `owen-w-roberts`, `albert-nyembo`, `mrs-thompson`, `v-n-novikov`.

Checked and kept as the reader made them: Dempster McIntosh (FRUS XIV, doc. 37 n.5), Higgins and Click (doc. 36 n.5), Takia Oda (doc. 275), Thomas F. Hickey, Thor Thors, and the two Escalantes (the Costa Rican on 07-26 and 08-01; Aníbal Escalante in the Moscow entries). Sweep 2's audit asked whether Sylla's row should read "Lamine Sylla". FRUS XIV writes the name both ways: "Sylla Lamine" in doc. 166, the record of this sweep's entry, and "Lamine Sylla" in docs. 326 and 327. I left the row as it is (see the last section).

## Persons left untagged, with the ground

Each of these now has a `check` op:

- Titles the record does not fill: the new Ceylonese Ambassador in Moscow (07-06.berlin-and-vienna); the Icelandic Foreign Minister (07-06.united-nations); Pakistan's Defense Secretary (07-04.south-asia-5); the King of Norway and the Danish King (07-29.europe-and-the-alliance); the Polish chairman of the Ten-Nation Committee (08-02.united-nations); the Chief, MAAG Vietnam (09-01.vietnam-2); the Kitona base's commander (09-04.congo-2).
- A surname the record gives alone, which more than one man could fit: Munro (08-11.europe-and-the-alliance); General Johnson of JUSMAG (08-10.laos-3; FRUS 1961–63 has Briard P. Johnson in the post from March 1961, but not earlier); Hedayat (07-01.middle-east-2); Rodríguez (07-15.cuba); Mathews of Britain (10-06.china-leadership-6). The ground is R4: no identification from memory.

Not tagged and given no Check: Woodrow Wilson in "since Wilson", which names a period and records no act of his.

`python3 tools/daybook/leaveouts.py` prints 0 lines on the reader's note.

## For a later reader

- Hedayat (07-01.middle-east-2): FRUS XII, doc. 305 n.1 has Khosro Hedayat, Deputy Prime Minister, leading Iran's financial talks in Washington in Dec. 1960. FRUS's index files both him and Gen. Abdollah Hedayat under `hedayat-abdollah`. A record of the June–July delegation would settle which man it was.
- Munro and Mathews stay in their entries' Names lines but fit no name entry. A record that gives their full names would let each have a row.
- Several persons have two keys, and the reader tagged both: Gomułka (`gomulka-wladyslaw`, `gomu-ka-w-adys-aw`), B. K. Nehru, Huang Zhen, Sékou Touré, Roeslan Abdulgani, Ormsby-Gore and Lloyd. So do `savang-vathana` and `savang-vatthana`. The names tools should join each pair. I kept the double tags, so that the token resolves under either key.
- The row `sylla-lamine` writes "Sylla Lamine". Docs. 326 and 327 give "Lamine Sylla" with his post, and doc. 166 gives "Sylla Lamine" without it. The order of his names is still open.
- Some entries already carry tags for persons that `c` does not name, for example Khrushchev on cal.1960-07-15.middle-east-4. I did not take these out.
