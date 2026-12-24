# FRUS 1964–68, documents of Feb. 4–6, 1965 (second batch): book check

Reader: frus-1965-02-2 (Sonnet), Dec. 24, 2026. Patch: `inbox/2026-12-24-frus-1965-02-2-sonnet.yaml` (101 adds, 2 edits).

## Copy

The FRUS text as given to this run, checked against the series' own text in `sources/frus-text/`. The documents are electronic, so there is no page offset. Read whole, with footnotes and persons lists: 28 documents (vol. II, docs. 64, 65, 67, 68, 69, 70, 71, 73, 74; VIII, 37; IX, 101; XIII, 73; XV, 93; XVI, 175; XVIII, 134–139; XXI, 359; XXIII, 395; XXVIII, 165, 166, 167; XXXIII, 333–335).

## Cites held up (C29)

The patch is the first to cite these documents; two existing entries are edited: `cal.1965-02-06.vietnam-2` (its day corrected to Feb. 5, noon Saigon, from doc. II, 73; its "Check:" settled) and `cal.1965-02-04.soviet-union-un` (Johnson's meeting with Stevenson added from XXXIII, doc. 334, n.3).

## Check against the documents

All 103 entries were compared with the documents after writing (`tools/daybook/frus_beside.py`). Missing substance was added and wording mended in the entries of II, 64, 68 and 69; XV, 93; XVI, 175; XVIII, 134, 135, 137 and 139; IX, 101; XIII, 73; XXVIII, 165; XXIII, 395; XXXIII, 334; and the edit from II, 73.

## People rows added (`sources/people.yaml`)

alex-lachman, john-miller, frank-e-figgures, nguyen-van-binh, tran-quang-vinh, luong-trong-tuong, tran-quang-thuan, robert-anderson. (Admiral Cang is Chung Tấn Cang, `chung-tan-cang`, the merger.)

## Notes for the merger

- The warnings on same-day parts ("one event?", "a duplicate of") are among this patch's own entries, which are distinct.
- The Laos entries of Jan. 31 and Feb. 3 (XXVIII, doc. 167) may duplicate entries from the reader of the first batch.
- Places are left unset where no document gives one (the entries say "Check: the place").
- The day order was checked from the tree plus the patch's entries in memory, since `day_order.py` reads only the merged tree.

## At the merge (Dec. 24, 2026)

- Laos, Jan. 31 and Feb. 3: the two entries that repeated the first batch's were made parts of Sullivan's telegram (`cal.1965-02-06.laos-4`, `-5`), as his reading.
- Kohler and Gromyko, Jan. 15: already told (`cal.1965-01-15.soviet-union-un-2`); joined there.
- "Jack" Owen is Oanh (FRUS 1964-68, I, doc. 336); "Cong" (II, 68) is not identified.
- 45 flagged duplicates, all distinct units, kept.

## Passed over

Made by reading each document once against the lines under it. Events of the span that a document looks back on are told in the lines that recall them.

| Page | Date | Unit | Ground |
|---|---|---|---|
| the documents' headings and source notes | Feb. 1965 | drafting, clearance, approval, transmission and filing of the papers, and the routing of copies | C10, covering matter; drafting given in the cites where it bears |
| XXXIII, doc. 333 | 1944–45 | the drafting of the Charter's budget provisions (League precedent, Dumbarton Oaks, San Francisco, the South African amendment, the Canadian statement) | outside the span |
| XXXIII, doc. 333 | about 1951 | Dulles before Foreign Relations on spreading the cost of Korea | outside the span |
| II, doc. 69 | 1954–63 | the French departure and the rise of Diem's elite | outside the span |
| XVIII, doc. 134 | 1950s | the Arabs' talk then, which Meyer says they repeat now | outside the span |

## Leads

### Sources not reached

- The U.S. Intelligence Board memorandum D-24.7/1 of Jan. 26, 1965 (XXVIII, doc. 165, n.2; "not found"): `cal.1965-01-26.vietnam-7`.
- The request of the Acting Secretary of Dec. 18, 1964, on IAEA safeguards (XVIII, doc. 136, n.3; "not found"): `cal.1964-12-18.middle-east-dimona`.
- Talbot's talking points (XVIII, doc. 139, n.3; not found).
- The New York Times international edition of Jan. 20, 1965, on the U.S.–EFTA "alliance" (XIII, doc. 73): `cal.1965-01-20.european-community`.
- Telegram 304 from Taiz, Feb. 1, 1965 (XXI, doc. 359, n.2): `cal.1965-02-01.middle-east-yemen`.
- The unread records the footnotes cite are registered in the witnesses file (31 rows, `read: false`).
