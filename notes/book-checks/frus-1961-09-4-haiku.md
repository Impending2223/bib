# Book check: FRUS 1961–63, September 1961 (frus-1961-09-4, Haiku reader)

Patch: `inbox/2026-12-22-frus-1961-09-4-haiku.yaml` (by: frus-1961-09-4 (Haiku reader), Dec. 22, 2026). Assignment: the 32 documents listed in `notes/frus-reading/1961-09-4.tsv`.

## Copy and offset

- Source: *Foreign Relations of the United States, 1961–1963*, volumes I, V, VII–IX (microfiche supplement), IX, XII, XIV, XVI, XVII, XIX, XX, XXI, XXII, XXIII, XXIV, XXV, from history.state.gov (the text in `sources/frus-text/1961-09.json.xz`, dict key `docs`).
- Offset: the text's document numbers match the printed doc. numbers (doc. 82 is RFK's memorandum, XII; doc. 180 Harriman, XXIV). The 32 documents were extracted to plain text and read whole.
- Copies were extracted into a scratch directory and not run.

## Pages read

All 32 documents of the assignment, read whole with their notes: XII docs. 82, 83, 215; I doc. 130; V doc. 117; IX docs. 49, 50, 51, 224; XIV doc. 147 (checked against the existing entry, below); XVI docs. 316, 317; XVII docs. 40–42, 107, 108; XIX docs. 40–42; XX docs. 105–107; XXI doc. 230; XXII docs. 60, 344; XXIII docs. 8, 188, 189; XXIV docs. 178, 179, 180; XXV docs. 42, 368; VII–IX microfiche supplement doc. 51. Also the footnotes and their cited sources, where the note names them.

## Cites held up

- `cal.1961-09-11.intelligence`: FRUS XII doc. 82 is the Robert Kennedy memorandum, Sept. 11. Primary cite added (ops `primary`); Made public: XII (1996).
- `cal.1961-09-12.berlin-and-vienna`: FRUS XIV doc. 147 is Kennedy's memorandum to Rusk of Sept. 12. Primary cite added. Check added: the words "Acheson and Johnson out," "the Pentagon not told," and "A free city of West Berlin ... NATO to protect it" are not on the printed page; the cite to Fursenko, 391, may have them from another paper. The existing To check for FRUS XIV 402–3 stands and is for the audit.
- `cal.1961-09-13.middle-east`: FRUS XVII doc. 108 (Komer, on Iran) is the source of the words in the line. Primary cite added.
- `cal.1961-09-14.laos`: FRUS XXIV doc. 180 (Harriman telegram, Sept. 13) gives the talk as "last night," Sept. 12, at Geneva, against the entry's Sept. 14 date. Primary cite added; check added on the day.
- `cal.1961-09-07.soviet-union`: FRUS V doc. 117 n.3 (Moscow telegrams 807 and 811, Sept. 7) on the transcript changes. Primary cite added.
- `cal.1961-09-12.africa`: already tells Kennedy's written reply to the Belgrade appeal (Sept. 13, released Sept. 14); the new Khrushchev-reply entry (`cal.1961-09-16.berlin-and-vienna-4`) links to it.

## Dropped as duplicates of existing entries

- Thompson telegrams 807/811 (Sept. 7): the existing `cal.1961-09-07.soviet-union` tells the change; claim dropped, cite added to the existing entry.
- Kennedy's written reply (Sept. 13): the existing `cal.1961-09-12.africa` tells it; claim dropped.

## Lists of new entries

47 new entries, all on the claimed ids. New persons are in `sources/people.yaml`: `don-humphrey`, `allen-pope`, `seki`, `constantine-dovas`, `king-paul`. Existing keys used for Linner (`linner-sture-c`), Roberts (`roberts-ralph-s`), Zolotas (`zolotas-xenophon`), Humelsine (`humelsine-carlisle-h`), Chang/Zhang Hanfu (`zhang-hanfu`).

## Checks left for the owner

- Doc. 224 (telegram 662, Bonn): the US payments deficit is printed as "approach $3 million" in the telegram; the entry carries a Check on the figure, not corrected.
- Doc. 51 footnote 3 is self-contradictory on Gizenga's Sept. 3 movement; the entry carries a Check on the departure day.
- Belgrade appeal and Khrushchev's reply: the texts in American Foreign Policy: Current Documents, 1961 (pp. 647–648, 656–658, as cited by doc. 117 n.1 and n.4) were not in the copy read; To check.
- Woodward (doc. 60, Inter-American Affairs): the roster shows only Robert F. Woodward (Chile, Costa Rica missions); not tagged, and the 1961 role is not verified.
- Doc. 188 n.2 (Battle memorandum) and doc. 8 Bangkok telegrams: cited by the notes, not read.
- Advisory warnings from patch-check: same-day sibling units in one thread ("one event?") and "a duplicate of" warnings against units from other threads on the same day; these are for the merge.

## Passed over

No document unit was left out. Two units were dropped as duplicates of existing entries (see above); the footnote-dated August items are told in-line in their own entries, with their own dates. Undated items are in Leads.

## Leads

- Pote Sarasin telegram 2371 (doc. 8; undated in the copy; footnote-dated).
- Johnson undated note to Komer (doc. 2 n.1).
- Khrushchev's Feb. 1960 Indonesia visit (doc. 117 n.2): a lead unless told elsewhere.
- Galbraith's undated view (doc. 51) and Wiesner's Pakistan trip (undated): leads.
- Telegram 376 (Sept. 12, Zolotas on the Greek economy): To check.
- Ed Rice's paper and the Sept. 1961 Battle note: leads.
- Day order: not set with `follows:` in this patch; the same-day units need an order before the merge.
