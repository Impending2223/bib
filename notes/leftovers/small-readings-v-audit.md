# Small readings, part v: the audit

Patch `inbox/2026-12-09-small-readings-v.yaml`, corrected in place. `./bib patch-check`: 0 errors, 18 warnings (all "one event?" or "a duplicate?" flags among entries of one day and thread; each is a distinct act). Ledger claims added: `cal.1961-04-14.cuba-bay-of-pigs-4`, `cal.1961-04-15.cuba-bay-of-pigs-7` to `-11`, `cal.1961-04-17.africa-2`, `cal.1961-04-17.korea-2`. The reader's three claims stand.

## What I checked

I read again the reader's own pages, in the U.N. copies fetched by symbol from documents.un.org and read as page images: A/C.1/SR.1149, p. 56 (paras. 8–17); A/C.1/SR.1152, pp. 67–68 (paras. 1–15); A/C.1/SR.1162, p. 1. Each op was held to the page, and each name to `sources/people.yaml` and the FRUS persons list (`sources/frus-names/`). I read no record the reader had not read.

## Changes, and why

- `cal.1961-04-15.cuba-2`, the add-words (SR.1149, 56, paras. 8–17). The reader's line ended "The meeting rises at 4:30 p.m." The record prints "The meeting rose at 4.5 p.m.", which is 4:05 p.m. The hour is moved out of the line into the cite's parenthetical, in the record's words, as the house does for the hour a meeting rose.
- The same add-words, its length. The reader's words ran to about 95. They repeated what the line already says (Stevenson denies the charge; defectors landed in Florida), and they carried the pilot's story, which is an act of its own (below). Cut to about 60 words: Stevenson's further points, Santiso Gálvez, Roa on Retalhuleu, Zorin on the *Times*, Ben Aboud. With part q's add-words, the line comes to about 125 words. That is over the 100 of ruling 114, for a sitting of five speakers; a sitting is not split by speaker (R8a). The merger may trim it.
- Ben Aboud tagged (`name:ben-aboud-el-mehdi`, the FRUS persons list) by a `names` op. The reader had said he had no name entry.
- Acts within paras. 8–17 that are entries of their own (R5, R17; an act the record reports without a day of its own is dated by the report, R15a). This is the same practice part q used for the acts Stevenson and Roa report in the same meetings (q's Jacksonville landing, from para. 6 of this record):
  - `cal.1961-04-15.cuba-bay-of-pigs-7`: the Miami pilot's story (para. 9), by Stevenson's account; follows `cal.1961-04-15.cuba`, where he landed.
  - `cal.1961-04-15.cuba-bay-of-pigs-8`: the steps taken to impound the two B-26s (para. 10), by Stevenson's account; follows `cal.1961-04-15.cuba`.
  - `cal.1961-04-15.cuba-bay-of-pigs-9`, by Apr. 15: the U.S. watch on the Southeast's airfields (para. 8), by Stevenson's account.
  - `cal.1961-04-15.cuba-bay-of-pigs-10`, by Apr. 15: B-26s in Cuban markings at Retalhuleu (para. 12), by Roa's account; place `retalhuleu`.
  - `cal.1961-04-15.cuba-bay-of-pigs-11`, by Apr. 15: the press and radio reports that Guatemala is a bridgehead (para. 12), by Roa's account.
  - `cal.1961-04-14.cuba-bay-of-pigs-4`: Szulc in the *New York Times* of Apr. 14 (para. 14), by Zorin's account; the article itself behind "To check:".
- The landing itself is already in the tree: `cal.1961-04-15.cuba`, "A B-26 lands at Key West, another at Miami, its pilot a defector by the cover story." The record now cited there by a `primary` op on those words (paras. 8–9).
- `cal.1961-04-17.africa` (SR.1152, 67–68, paras. 8–13). The line rewritten closer to the page. The reader's "aid must not bring political doctrines or the fall of other systems" was looser than the record, which has aid motivated by "the downfall of alien economic and political systems" and goals not reached by "the imposition of predetermined political systems". Para. 10 (aid through an international body, of no use unless commodity prices are stabilized) was missing; added. Time: the record gives the item no hour, so the range is the sitting's, 8:30 to 9:35 p.m. EST (`time_range` 01:30Z to 02:35Z, Apr. 18; `range_basis: record`), said in the note. New York kept standard time until Apr. 30, 1961; part q's 01:30Z for the 8:30 p.m. opening agrees.
- `cal.1961-04-17.africa-2`, by Apr. 17: the first issue of the *Economic Bulletin for Africa* with the details of Portuguese Africa's second plan (para. 11). Pinto Bull's figures for 1953–58 are outside the span (R1) and stay only as words of his speech.
- `cal.1961-04-17.korea` (68, paras. 14–15). The Chairman named from the record's heading: Czechoslovakia's Karel Kurka. The rise hour moved to the note. The same record range as the Africa item. `follows: cal.1961-04-17.africa` written in the entry (paras. 14–15 after 8–13); patch-check takes it, the two ids being in one patch. Yil Hyung Chyung has a name entry (`yil-hyung-chyung`, the FRUS persons list), so he is tagged and named; the reader had said he had none. The tree's register also holds `chyung-il-hyung`, "Chyung Il Hyung", Foreign Minister in Oct.–Nov. 1960 (`cal.1960-10-25.korea`). The two are probably one man. A Check asks it; whoever keeps the register may join them in `sources/name-forms.yaml`.
- `cal.1961-04-17.korea-2`, by Apr. 17: the North Korean Foreign Minister's statement circulated as A/C.1/838 (para. 15). The document itself behind "To check:".
- `cal.1961-09-20.united-nations` (SR.1162, 1). The time is right: "at 11.50 a.m.", New York daylight time (to Oct. 29, 1961), 15:50Z. Place `nyc`, on the record's heading. The rise hour ("12.5 p.m.", 12:05 p.m.) moved from the line to the note. Slim and Amadeo tagged (`slim-mongi`, `amadeo-mario`, both already in the tree); the reader had said they had no name entry. "Urquía" written "Urquia", as the record prints it; the record's capitals give no accent.
- The `follows` the reader left to the merger: `cal.1961-04-17.africa` after part q's `cal.1961-04-17.cuba-bay-of-pigs-8` is now an op in the patch (paras. 8–13 after 1–7); patch-check accepts it against q's claim.

## What the merger must do

- Merge part q before part v. Part q's `edit` of `cal.1961-04-15.cuba-2` (base 2c4499a3) sets the note with the linked SR.1149 cite at p. 55, "read to Stevenson's reply, para. 7". Part v's add-words then finds that link in the note: it adds the map row but does not print its own cite text. So after both merge, edit the note by hand: the SR.1149 cite becomes "55–56 (Saturday, Apr. 15, 1961, "at 3 p.m."; "The meeting rose at 4.5 p.m.")", and "read to Stevenson's reply, para. 7" goes. If v merges first, v's cite is printed at the head of the note and q's edit then conflicts on `n`: take q's note and make the same change.
- The duplicate flags on the new entries of Apr. 14, 15 and 17: each is a distinct act; `./bib resolve ID --take keep`.
- Nothing to combine.

## Names

Already held, and tagged: Adeel (`omar-abdel-hamid-adeel`), Ben Aboud (`ben-aboud-el-mehdi`), Slim (`slim-mongi`), Amadeo (`amadeo-mario`), Yil Hyung Chyung (`yil-hyung-chyung`), Szulc, Zorin, Roa, Stevenson, Kennedy.

No name entry. The rows below are the form the register uses, given here for whoever may edit `sources/people.yaml`; this audit adds none. The entries carry `ok:name-untagged` meanwhile.

- `mr-pinto-bull: {name: Mr. Pinto Bull, polity: pt}` (the record: "Mr. PINTO BULL (Portugal)"; no given name).
- `mr-santiso-galvez: {name: Mr. Santiso Gálvez, polity: gt}` (no given name).
- `mr-urquia: {name: Mr. Urquia, polity: sv}` (no given name).
- `juan-arreglado: {name: Juan Arreglado}` (the record gives his name in full; chairman of UNCURK; no country given).
- `karel-kurka: {name: Karel Kurka, polity: cs}` (the record's heading: "Mr. Karel KURKA (Czechoslovakia)").
- Diop, of Senegal: the register's row `diop` is a bare surname, tagged on Senegal's Ambassador Diop (Dec. 13, 1960) and on a Diop of Guinea (1965). It may be the same man as Senegal's in 1961, or not. Left untagged until a record gives his given name; a row would be `mr-diop: {name: Mr. Diop, polity: sn}`.
- Benhima, of Morocco: the FRUS persons list holds two (`benhima-ahmed-taibi`, `benhima-mohammed`) and the record gives no given name. Left untagged.
- Díaz Lanz, in the pilot's story: the tree holds two (`marcos-diaz-lanz`, `diaz-lanz-pedro-luis`) and the record gives no given name. Left untagged, with a Check.

## What waits for a Sonnet reader

- A/C.1/SR.1157, pp. 90–92 (Apr. 20, 1961): the U.N.'s online copy lacks them; the bound *Official Records*, First Committee, Fifteenth Session, has them. The Check on part s's `cal.1961-04-20.cuba-bay-of-pigs-3` stands.
- Castro's broadcasts of Apr. 17–30, 1961: LANIC's Castro database, in its archived copy (wayback.archive-it.org), to be tried again; the gaps in part q's translation of Apr. 23 stand.
- The *Yearbook of the United Nations* 1960, pp. 154–64 (the April 1961 debate). It has no card; a card first.
- A/C.1/838, the North Korean statement (online at documents.un.org by symbol), for `cal.1961-04-17.korea-2`.
- A/C.1/SR.1148, the meeting whose decisions seated the Korean delegates, and A/C.1/SR.1147, where the Africa debate began: each a dated act of the Committee, by its own record.
- The *New York Times* of Apr. 14, 1961, Szulc's article, for `cal.1961-04-14.cuba-bay-of-pigs-4`.
- The first issue of the *Economic Bulletin for Africa*, for `cal.1961-04-17.africa-2`.

## Passed over

Nothing. Only R18 takes an item out, and no item on these pages falls under it. Zorin's charges of an economic blockade and a press campaign (para. 13) are words spoken in the sitting, which is one entry (`cal.1961-04-15.cuba-2`; R8a: a sitting is not split by speaker). Kennedy's statement that Stevenson and Zorin recall (paras. 10, 13) is his press conference of Apr. 12, already in the tree (`cal.1961-04-12.cuba`).
