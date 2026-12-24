# prez-2b: w.prezidium-tsk-kpss-1954, vol. I (reader, Dec. 23-24, 2026)

Patch: `inbox/2026-12-23-prez-2b-sonnet.yaml`. Witnesses: `inbox/witnesses/2026-12-23-prez-2b-sonnet.yaml` and `-edges.yaml`.

## Copy and pages

- Copy: `scratchpad/copies/a1-prez/v1.pdf`, a scan with OCR text; printed page = PDF page less 1.
- Read: printed pp. 535-699 (from no. 242) and the editors' notes to those sessions, pp. 1094-1130. No pages left.
- Page images were viewed one at a time at 150 dpi. The OCR text drops the foot of some pages (note 10 on p. 1110 is one).
- Cites are given by printed page and note.

## The check before hand-in

- The pages of the text and notes were set again beside the lines written from them: 164 new entries compared, 23 lines mended, 29 entries added.
- Coverage of the notes was then tested by page and note number against the patch and the calendar. Where the calendar or another patch in the tree already tells the matter, the patch cites the note there or adds the missing words.
- That test works from note numbers in the OCR text, so it can miss a note the OCR dropped or a second note of the same number on a page.
- Day's order: ops stand in the volume's printed order. No `follows:` written.
- Not run: `./bib check`, `./bib lives`, build. `./bib patch-check`: 0 errors.

## Cites held up (C29)

The calendar had 66 entries citing this volume at pp. 535-699 or 1094-1130. Their lines were read beside the pages at the first reading, not set beside them a second time at the final check.

| Outcome | Entries |
|---|---|
| Wrong, corrected by edit | cal.1962-10-11.south-asia (the page does not have "back Peking's claims") |
| Source differs, Check added | cal.1962-03-22.soviet-union-leadership (the commission's members, 1097 n.4); cal.1962-10-28.soviet-union (date of the radio reading, 1112 n.7) |
| Supported, completed by words | 1962-03-29.soviet-union-2, 04-17.soviet-union, 04-28.berlin-and-vienna, 06-10.missile-crisis, 06-10.soviet-union-leadership, 06-21.soviet-union-leadership, 07-01.soviet-union-leadership, 07-06.soviet-union-leadership, 07-12.cuba, 07-26.soviet-union-leadership, 08-02.soviet-union-leadership, 09-20.soviet-union-leadership, 10-12.soviet-union, 10-14.soviet-union, 10-23.soviet-union, 10.south-asia, 11-16.soviet-union, 11-21.laos, 1963-01-02.soviet-union, 01-24.europe-and-the-alliance-france-2, 02-15.soviet-union-leadership |
| Supported | the other 42 |

Also given a Check: cal.1962-12-23.cuba (the ransom agreement as $63 million, 1119 n.2).

## People rows added to `sources/people.yaml`

khlebnikov, vlasov, g-g-abramov, grushin, a-a-fomin, shokin, posokhin, zholtovsky, a-a-akhmatova, i-babel, b-l-pasternak, neporozhny, shchusev, mordvinov, ovezov, v-m-gushchin, yastrebov, v-g-lomonosov, e-ye-alekseyevsky. Names as printed.

## Passed over

How the list was made: the dated items in the notes that are not in an entry or a cite, picked out at the check. Notes that only identify a person, place or body and date nothing are not units and have no row. All are outside the span (C10, C3).

| Page | Date as given | Unit | Ground |
|---|---|---|---|
| 1097 n.6 | May 1956 | the Ministry of Motor Transport and Highways abolished | outside the span |
| 1108 n.1 | 17th century | salt mining begins at Sol-Iletsk | outside the span |
| 1108 n.3 | 1951 | Lisichansk chemical works restored | outside the span |
| 1108 n.7 | Mar. 25, 1957 | the Treaty of Rome | outside the span |
| 1108 n.8 | 1954 | Karakum canal begun | outside the span |
| 1108 n.10 | from 1973 | Karshi steppe irrigated | outside the span |
| 1114 n.3 (no. 269) | 1959 | the seven-year plan adopted at the XXI congress | outside the span |
| 1114 n.3 (no. 270) | 1938 | the film *Volga-Volga* | outside the span |
| 1114 n.5 (no. 270) | 1949-50 | the Leningrad case | outside the span |
| 1116 n.1 (no. 273) | 1959 | the agricultural and communal banks abolished | outside the span |
| 1121 n.10 | 1955, Jan. 1956 | Ehrenburg's Hungarian visit and the culture department's report | outside the span |
| 1123 n.13 | 1939-54 | Grechukha chairs the Ukrainian Supreme Soviet's Presidium | outside the span |
| 1124 n.16, n.18 | May 1957, Dec. 1957 | the industry reform; the defense ministry made a committee | outside the span |
| 1125 nn.24-27 | 1934, 1955, 1938-53 | the architecture academies; Khrushchev's posts | outside the span |
| 1126 n.41 | 1943 | Shchusev elected to the Academy of Sciences | outside the span |
| 1127 n.48 | 1972 | the Iron Gates station opened | outside the span |
| 1128 n.3 | spring 1958 | the Yugoslav League's program | outside the span |
| 1129 n.12 | 1950-57 | Gosstroi and the building ministries | outside the span |

## Leads

### Foreign

- cal.1962-10-25.south-asia: the *Pravda* article of Oct. 25, 1962, is known here through the editors (I, 1107 n.3). To check: the paper.
- cal.1963-03-30.soviet-union-culture: "Куда ведет хлестаковщина", *Komsomol'skaya pravda*, Mar. 30, 1963; Yevtushenko's answer. To check: the article; Eggeling, *Politika i kul'tura*, 141-142 (cited at I, 1121 n.8).
- cal.1963-02.soviet-union-culture: B. Runin, *Voprosy literatury*, 1963, no. 2. To check: the article.
- cal.1961-12-02.soviet-union-2: the year of the Stroibank decree (*Vedomosti*, no. 49, st. 495).
- cal.1962.soviet-union-7: the unit of the coal figures (I, 1101 n.2 prints thousands of tons).
