# FRUS, September 1961: the 23 documents against the calendar (frus-1961-09-3-haiku, Haiku reader, Dec. 22, 2026)

Patch: `inbox/2026-12-22-frus-1961-09-3-haiku.yaml` (`./bib patch-check`: 0 errors, 21 warnings: 14 same-day "one event?" pairs and 7 "a duplicate of" notices at merge, each checked and judged a distinct unit; `./bib fields --patch`: 0 findings). Witnesses: `inbox/witnesses/frus-1961-09-3-haiku.yaml`.

## Copy and offset

The copy is `sources/frus-text/1961-09.json.xz`: the FRUS documents of September 1961 as history.state.gov prints them. No PDF was used, so there is no offset. The documents are the series' FRUS 1961–63 volumes V, VII, IX, X, XII, XIII, XIV, XX, XXI, XXII, XXIII and XXIV, and the X–XII microfiche supplement.

## Pages read

All 23 documents of the assignment (`notes/frus-reading/1961-09-3.tsv`): V 116; VII 69, 70; IX 188, 189, 343; X 260, 261; X–XII supplement 273; XII 214, 256; XIII 112; XIV 144, 145, 146; XX 104; XXI 48, 274, 323; XXII 343; XXIII 186, 187; XXIV 177. Each document's source note and its cited items were read. The papers the notes cite but do not print are witness rows with `read: false`.

## Cites held up

Every cite in the 49 new entries was checked against its document text and source note in this run. The check corrected these drafts before the patch was written:

- Telegram 577 from Léopoldville (doc 104) is Gullion's report of Linner's account, not Linner's telegram.
- The Sept. 9 Miro Cardona record (doc 260) is by J.D. Esterline; the secretary present is Ernesto de Aragon.
- SNIE 11-11-61 was approved Sept. 7; the brief (doc 69) is dated Sept. 8.
- NSAM 92 (doc 144) is Kennedy to Rusk and McNamara, with ten questions.
- The Stikker conversation (doc 112) is in FRUS XIII, not XIV.
- The Japanese understanding (doc 343, telegram 823) was reached on Sept. 8; the detailed terms ended at 3:45 a.m. on Sept. 9.

The cites of existing entries were not re-checked, except as the Leads below say.

## New entries

49 entries, from Aug. 7 to Jan. 1, 1962. The chief ones: the Sept. 8 Ball meeting on the Cuban Revolutionary Council (k15) and the Sept. 9 Miro Cardona meeting and Goodwin outline (k33, k34); the Japanese textile talks of Sept. 8–9 and the Oct. 16 and Jan. 1 entries (k24–k28); the Soviet embassy fire (k29–k31); the Katanga report of Sept. 8 (k19, k19b); the Algeria approaches (k09, k37, k45, k46); the NATO conversation of Sept. 9 (k42); the Berlin pieces of Sept. 8–9 (NSAM 92, telegrams 299 and 848); British Guiana (k40, k41); the Sulzberger letter and the Salinger memorandum (k43, k44); NSAM 101 (k49).

Threads proposed in the patch: `somalia` (parent africa), `brazil` and `british-guiana` (parent latin-america).

The claim for `cal.1961-09-25.united-nations` was released (`./bib ledger drop`): the address is already told at `cal.1961-09-25.testing`.

## People

Rows appended to `sources/people.yaml`: burnstan, donald-sham, seki, paul-vallen, david-s-burgess, don-d-humphrey, saad-dahlab, ernesto-de-aragon.

Tagged to rows the register already holds, the identities taken from the context of each document: Linner to `linner-sture-c`, Khiari to `khiari-mahmoud`, Ushiba to `ushiba-nobuhiko`. The FRUS texts give only the surnames; the merger should confirm them. The Somali Prime Minister is `abdirashid-ali-shermarke` (FRUS prints "Abdirascid").

## Witnesses

The 23 documents are rows with `read: true`, each with its `copies` line. Eighteen papers the notes name but do not print are rows with `read: false`.

## Passed over (C10 grounds only)

Every item of the 23 documents is entered, named in Leads, or left out on a C10 ground. The items left out on C10 grounds:

- Johnson's postscript to doc 256, enclosing two papers on French Guiana and Surinam: covering papers (C10).
- The file title of doc 187 ("Sukarno–Keita Visit, 9/13/61"): a source description, not an event (C10, covering papers).

## Leads

- `cal.1961-09-25.testing` tells the Sept. 25 address. Doc 189 adds the proposal for a Decade of Development and NSAM 101's item D; a `primary` or `add-words` on that entry is for the merger to decide.
- `cal.1961-09-24.berlin-and-vienna` tells the Sept. 23 Salinger–Kharlamov meeting by Salinger's account; `cal.1961-09-24.berlin-and-vienna-10` is the memorandum of Sept. 24. Check that they are not one unit.
- Rio: despatch 140 (Aug. 22), telegram 1499 (Apr. 27), Embtels 696 and 702 (Sept. 6): To check on `cal.1961-09-08.brazil`.
- London telegrams 956 (Sept. 5) and 1093 (Aug. 31), and telegram 283 to Bangkok (Sept. 2): To check, in the Laos entries.
- Schlesinger's memorandum of Sept. 7 on British Guiana, and the Aug. 31 Burnstan memorandum: not printed.
- The April 1961 proposal of the Humphrey team to Sukarno (doc 186 n.1): a lead for an April 1961 entry.
- Williams's visit to Northern Rhodesia (doc 323): the date is not in these documents; a lead for a dated entry.
- Doc 189 gives the initial report on item D as doc. 191, which is not in this reading.
- For the merger: the Tyler of doc 116 (`tyler-william-r` is tentative); Kosaka and Johnson (doc 177) are given by surname only.

## The press

`cal.1961-09-05.press-and-broadcasting` (Sulzberger's interview with Khrushchev) says he mailed the message on Sept. 10, which agrees with the letter of Sept. 10 in doc 146. Nothing else here touches the press.

## Follows

`follows:` is set where a chain of the patch's own entries runs in one thread (the Japanese textile talks, the Cuba and Soviet pieces, Algeria, Congo, Berlin, Indonesia, trade). It is not set against the existing entries on the same days, and the day order against them was not checked in full. The merger should place each new entry by its time within its day.

## Days the patch touches

Aug. 7, 23, 27, 30; Sept. 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 13, 15, 24; Oct. 6, 16; Nov. 3; Jan. 1, 1962.
