# Audit of the new threads: Australia and New Zealand, Law of the sea

The audit of `anz.tsv` (Australia and New Zealand, `australia-new-zealand`) and `los.tsv` (Law of the sea, `law-of-the-sea`), against the readers' briefs (`notes/briefs/threads-new-anz.md`, `notes/briefs/threads-new-los.md`), rulings 58–62, 132 and 137, and the reader's brief's R0. Opus, Dec. 8, 2026.

## What I read

- `anz.tsv`: all 9 rows placed in the thread as primary; all rows the reader named as undecided or close; a random sample of 40 secondary rows (seed 31407); a random sample of 40 out rows (seed 58233). The sample showed a habit of the reader's (below), so I then read the other 113 out rows as well. Every one of the 153 out rows has been read.
- `los.tsv`: all 104 rows placed in the thread as primary; all 40 secondary rows; a random sample of 40 out rows (seed 80612), and 4 close calls the reader named.
- For each entry I read the line and the note, from the calendar as it stands today.
- For entries the lists missed, I searched the calendar with my own words. For Australia and New Zealand: the names of their ministers, envoys and party leaders (Menzies, Holyoake, Holt, Gorton, McEwen, Hasluck, Barwick, Casey, Beale, Plimsoll, Nash, Sharkey, Hill, Wilcox, Dixon, Bacon, Rewi Alley, Calwell, Whitlam, Waller, McMahon), their cities, ANZUS and Anzac, and the Chinese forms of the countries' and leaders' names. For Law of the sea: China's "serious warnings" and 领海, "Chinese waters", "territorial", "fishing" and "fisher", the Strait of Tiran, "free passage", "innocent passage", and the three-, six- and twelve-mile limits. I read every hit that was not already in a list, and I read the 1960 conference's entries under `united-nations` one by one.

## The script checks over the whole tsv

- Both files: one row for every id of the list (`anz-ids.tsv` 377, `los-ids.tsv` 248), no row twice, every id found in the calendar.
- Every slug is one `th.yaml` has.
- No row's `also` holds its own primary.
- One row puts a thread beside its own parent: `cal.1965-04-25.china-leadership-3` (in `anz.tsv`, out), with `vietnam-hanoi` beside `vietnam`. The entry already holds both threads, so the apply script allows it. I left it as it is.
- Four entries are in both files. Their rows are now the same in both, so the apply script gets one answer for each: `cal.1960-03-19.united-nations-3` (Law of the sea primary, United Nations in also); `cal.1960-04-28.united-nations-2` (Law of the sea primary, United Nations and Australia and New Zealand in also); `cal.1960-06-16.united-nations-3` (Law of the sea primary, Australia and New Zealand in also); `cal.1967-06-04.middle-east-six-day-war` (its primary stays, Law of the sea in also; Australia and New Zealand out, as two of eight governments).

## The counts

| | rows | primary | secondary | out |
|---|---|---|---|---|
| `anz.tsv`, as the reader left it | 377 | 9 | 215 | 153 |
| `anz.tsv`, after the audit | 389 | 8 | 261 | 120 |
| `los.tsv`, as the reader left it | 248 | 104 | 40 | 104 |
| `los.tsv`, after the audit | 310 | 139 | 68 | 103 |

`anz.tsv` has 51 rows marked `AUDIT:`, 12 of them entries found. `los.tsv` has 151 rows marked `AUDIT:`, 62 of them entries found.

## What I found right

- Law of the sea: all 104 primary rows are rightly placed in the thread. All 40 secondary rows are sound. The out sample is sound but for one entry.
- Australia and New Zealand: the six entries of the Operations Coordinating Board's review the reader found are rightly primary. The secondary sample is sound.

## The mends to `los.tsv` (89 rows)

- The old United Nations thread. Where the reader made Law of the sea the primary thread of an entry filed under `united-nations`, it did not keep `united-nations` in also, so the apply would drop it. I judged each entry. The 1960 Geneva conference was a United Nations conference, and its preparation, delegations, votes and outcome are the United Nations' business too. So every entry on the conference, Jan. 9 to Apr. 28, 1960, keeps `united-nations` in also: 84 rows. One exception: `cal.1960-02-01.united-nations-4`, on the good offices of Spaak and Lange between Britain and Iceland, which is NATO business and keeps its present also. The talks on a convention and on fishing after the conference (May to July 1960) are between governments, not at the United Nations, so they do not take it.
- `cal.1960-05-10.europe-and-the-alliance-britain`: the British approach. The reader dropped its old thread, Britain. Mended to keep `europe-and-the-alliance-britain` and `united-nations` in also.
- `cal.1960-01-09.soviet-union-9`: Truman on closing a stretch of the high seas without talks. Out before; now secondary, as the reader placed the Mansfield and State Department entries on the same Soviet rocket zone.
- The three rows shared with `anz.tsv`, above.

## The mends to `anz.tsv` (39 rows)

- Two primaries moved. `cal.1960-12-16.foreign-aid-14`, the atomic agreement with New Zealand: its present thread, Foreign aid, fits, as it does for the like agreements with Canada, Thailand and Venezuela the same day. So Foreign aid stays primary and Australia and New Zealand go in also. `cal.1967-12-21.vietnam`, Johnson briefing the Australian cabinet: Vietnam is its business, as the reader found for Dec. 19. Vietnam stays primary. Holt's death, Dec. 17, stays primary in the new thread.
- The reader's habit. The reader left out entries where Australia or New Zealand acts in "one clause of an entry on another matter", or is "only told" what the United States means to do. The brief gives no such ground. The brief's own limits are that a country only named among many, or only a place, is out. I read all 153 out rows and moved 33 to secondary, each by the same rule: in, where an act by or with Australia or New Zealand is recorded, or where Australia or New Zealand is told directly as one of two to four named governments; out, where it is one of a long list, only a place, a source, or a post a telegram was repeated to. The 33 include the Australian amendment at the Assembly in October 1960 (four entries, as the reader itself placed two others), the Laos démarches of 1960 told to the British, French and Australians (eleven entries), the Dutch appeals on New Guinea (two), Mao receiving Ted Hill, New Zealand's rifle company, the first Australian killed at Nam Đông, Macmillan's messages to Menzies and Holyoake, and the Manila conference of Oct. 24, 1966.
- Two undecided rows moved in: `cal.1966-06-29.vietnam` (Holt at the White House) and `cal.1960-05-26.laos` (the United States advises with Britain, France and Australia).
- The four rows shared with `los.tsv`, above.

## The entries found

- The seventh entry of the Board's review (ruling 132; FRUS 1958–60, XVI, doc. 66 and its notes): `cal.1960-10-24.transition-and-staff-nsc-2`, the Board Assistants leaving open whether to treat the two countries apart. Added to `anz.tsv`, primary `australia-new-zealand`, also `transition-and-staff-nsc`, as ruling 137(1) directs.
- Eleven more for `anz.tsv`, all secondary. Their lines name a person, not the country, so the reader's search missed them: Nash on SEATO planning for Laos (Jan. 7, 1960), the SEATO Council's session answering Nash (June 1, 1960), Nash's wish for a separate Formosa (Oct. 4, 1960), Sharkey in Moscow and at Peking (Oct. 6, 1960; Dec. 6, 1961), Deng with Wilcox (May 21 and 25, 1963), E. F. Hill at Peking (Apr. 15, 18 and 21, 1964), and Johnson at Brisbane (Oct. 22, 1966).
- 35 for `los.tsv` as primary. 26 are conference entries filed under `united-nations` the list missed (Mar. 18 to Apr. 28, 1960), each with `united-nations` kept in also. 8 are talks after the conference filed under `united-nations` (May 18 to July 23, 1960). One is the British–Norwegian fishing pact of May 10, 1960, filed under Europe and the alliance, a holding place.
- 27 for `los.tsv` as secondary: Diefenbaker sounded on a six-plus-six convention and the Grimsby trawler strike (May 1960); nine of China's "serious warnings" on warships in waters it claims, like the yearly rows the reader placed in (the 1960, 1963, 1967, 1968 and 1969 runs and four single warnings); the Arab League calling the Gulf of Aqaba an internal Arab waterway (Feb. 29, 1960); the Japanese salmon talks at Moscow (May 1960); the Sino-Japanese fishery agreement and the delegation that came for it (Jan. 23 and Nov. 9, 1963, three entries); the Japan–Korea fishery agreement (June 22, 1965); the Cuban fishing boats seized inside American waters (Feb. 2 and 7, 1964, five entries); and the Strait of Tiran: its closing, the maritime declaration, free passage, and the Gulf of Aqaba at Glassboro (May 22 to June 23, 1967, five entries).
- Read and left out: naval patrols and actions that only name a distance from shore (the Desoto patrols, the Tonkin entries, the Chinese navy guarding fisheries), the Puyallup fishing cases, the yacht held for entering Chinese waters (an entry on its release), the military plans for the Strait, and passing mentions.

## Fit to apply

- `anz.tsv` is fit to apply.
- `los.tsv` is fit to apply.
- The four entries in both files have the same row in each.

## Under R0

The Australia and New Zealand reader's rules that an act in "one clause" of an entry, or a government "only told", is out narrowed beyond its brief. I disregarded them and mended every row they decided. I kept the brief's own limits (a country one of many, or only a place), since they decide which thread an entry joins, not what is an entry.
