# FRUS documents of July 23-26, 1966 (`notes/frus-reading/1966-07-5.tsv`): reading note

Sonnet reader, Dec. 23, 2026, the source's only reader. Patch `inbox/2026-12-23-frus-1966-07-5-sonnet.yaml`: new entries (the SIG meeting of July 26 split under the entry already in), one expanding edit, words added to `cal.1965-04-29.africa`, one place key (`caspian-coast`). Witnesses `inbox/witnesses/2026-12-23-frus-1966-07-5-sonnet.yaml` (36 rows, unprinted records, not held). New rows in `sources/people.yaml`: mai-tho-truyen, hoang-quynh, sung, nghe, mrs-nguyen-cao-ky, khatemi, qarib, benz, sanusi-hardjadinata, dian.

## The copy

The text of the 26 documents with their footnotes, from `sources/frus-text/` (online edition; no scan, no page offset). Cites are by volume, document and footnote.

## The pages read

All 26 documents, each with its footnotes: IV docs. 187, 188, 189, 190, 192; IX doc. 124; XI docs. 141, 142; XIII doc. 189; XXI doc. 404; XXII docs. 160, 161, 162; XXIV docs. 163, 623; XXV docs. 359, 360, 361, 362, 536; XXVI doc. 214; XXX doc. 170; XXXI doc. 431; XXXIII docs. 82, 84; XXXIV doc. 51. Nothing left.

## Cites held up (C29)

None of the 26 documents was cited in the calendar before this patch. Two records were added that the documents do not print: the President's message to the DAC (1966 Pub. Papers 756) and the April 15 remarks in Mexico City (1966 Pub. Papers 417), both read in `sources/ppp-text/`.

| entry | before | outcome |
|---|---|---|
| `cal.1966-07-26.transition-and-staff` | cited doc. 63 n.2; "To check:" doc. 82; "Check: the decisions" | doc. 82 read; line expanded; the Check settled; the annex split into four parts |

## Passed over

The list was made by going through each document and its footnotes against the lines written from it.

| page | date | unit | ground |
|---|---|---|---|
| XXV doc. 360 | 1952 | Bowles persuades Truman to veto arming Pakistan | outside the span (recalled in `v3`'s line) |
| XXV doc. 360 | 1953, fall | Bowles writes Dulles against arming Pakistan | outside the span (recalled in the same line) |
| drafting, clearance and transmission lines of every telegram | various | who drafted, cleared and signed | C10, covering matter that adds nothing (given in the cite where it bears) |
| XI doc. 141 | (withheld) | passages not declassified | nothing to tell |

## Leads (C32)

### Records not reached
- Embassy telegram 274 from Kabul, July 18 (AID (US)): cited "see also" in FRUS XXV doc. 536 para 5 and n.5, its matter not given (`cal.1966-07-13.afghanistan-3`).
- NSAM 162 and NSAM 283: FRUS XXXIII doc. 82 cites them without their days; read them where its footnotes send (FRUS 1961-63, VIII doc. 91 for NSAM 162).
- SNIE 84-66 on Panama (FRUS XXXI doc. 430): not on this list.
- The NIE on a threshold test ban (FRUS XI doc. 130) and the CIA comments of June 17 (doc. 139): not on this list.
- Telegram 1631 from Saigon (FRUS IV doc. 183) and doc. 179 (Johnson's earlier talk with Khánh): another run's documents.
- *United States-Vietnam Relations*, book 12, VI-A, 22-25: the press on peace talks, June-July (`cal.1966-07-24.vietnam-marigold-3`).

### Checks left open
- Whether Johnson saw Locke on July 26 (FRUS XXV doc. 361 n.1).
- Whether Rostow saw Khosrovani on July 26 or 27 (XXII doc. 162).
- The day of Topaloglu's talk with Cleveland: doc. 189 says July 24 and gives telegram 1153, which n.2 dates June 23.
- Lewandowski's July 9 questions (IV doc. 189 para 4): the July 9 meeting's own record.
- The identities of "Sung" and "Nghe" (IV doc. 188) and of "Suu" (taken for Phan Khắc Sửu).
- Diacritics of Le Van Truong, Quynh, Mai Tho Truyen.

## Check against the page (Dec. 23, 2026)

After the import into the main tree, each of the 26 documents was printed again beside its lines and compared point by point. The patch was mended where a line missed substance, a qualifier or a reason, or told it wrongly; three long lines were split (`cal.1966-07-23.vietnam-diplomacy-8`, `cal.1966-07-24.vietnam-marigold-7`, `cal.1966-07-25.india-3`).

## Merger's preparation (Dec. 23, 2026)

Done in the patch: six long lines split (new parts `vietnam-diplomacy-9`, `china-5`, `foreign-aid-5`, `middle-east-iran-arms-11` of July 23, `middle-east-iran-arms-4` of July 26; the party test of `vietnam-saigon-3` moved into `-4`); `cal.1966-07-24.india` refiled as `cal.1966-07-24.south-asia`; keys `dang-van-sung`, `la-thanh-nghe` (on FRUS IV doc. 193, read by frus-1966-07-6), `khatami-mohammad`, `birgi-m-nuri`.

Rows of `sources/people.yaml` to take out: `sung`, `nghe`, `khatemi`.

To do once the earlier patches are in the tree (same unit, so words and a cite on the entry there, the `add` taken out, its ledger row dropped, links repointed):
- `cal.1966-07-09.vietnam-marigold-3` into `cal.1966-07-09.vietnam-marigold` (07-1): D'Orlandi present, the channel's first meeting, FRUS IV doc. 189; Check: doc. 189 gives three questions, doc. 173 four points. Repoint the `follows` of `cal.1966-07-24.vietnam-marigold`.
- `cal.1966-06-17.testing-5` into `cal.1966-06-17.testing` (06-4): the agency's suggestion of a presidential treaty proposal, no consensus, FRUS XI doc. 141. Repoint `follows` of `cal.1966-06-29.testing`.
- `cal.1966-06-16.testing-2`: both comments told by `cal.1966-06-16.testing` and `cal.1966-06-17.testing-4` (06-4); cite doc. 141 n.3 on each. Repoint `follows` of `cal.1966-06-29.testing`.
- DAC: `cal.1966-07-20.foreign-aid-4` and `cal.1966-07-21.foreign-aid`, `-2`, `-4` become `part_of: cal.1966-07-20.foreign-aid` (07-4), which tells the meeting.
- `cal.1966-07-22.china-2` is the lunch of `cal.1966-07-22.law-of-the-sea` (07-4), another subject: both stand.

For the mergers of later lists (their `add`s, same unit as one here):
- 07-6: `vietnam-elections-2` of July 22 (slates approved; `vietnam-elections-3` here); `latin-america-panama` July 25 and `-`, `-2` July 26 (`-2` of July 25 and `-3` of July 26 here); `space` July 24 (FRUS XXXIV docs. 51, 52; `space-2` here).
- 08-1: `indonesia-3` of July 25 (`indonesia` here); `testing` of July 25 (`india` July 25 here).
- 08-3: `south-africa-2` of July 27 (`south-africa` here).
