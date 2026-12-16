# Small readings, part X10: the audit (Dec. 16, 2026; Opus)

Patch `inbox/2026-12-10-small-readings-x10.yaml` and held file `inbox/held/2026-12-10-small-readings-x10-held.yaml`, checked against their pages and mended in place; book-check file `notes/leftovers/small-readings-x10.md`, which now has its C30 and C31 sections (on C9 or outside the span; leads). The patch passes `./bib patch-check` with 0 errors; its warnings are the one-event and duplicate warnings against entries of the same day and thread, each a distinct act (the merger resolves them with `keep`). The held file's 28 errors are all of one kind: parents and followed entries that only X7 adds (`cal.1960-06-24.testing-2`, `cal.1960-06-24.japan-and-korea-far-east`, `cal.1960-06-24.japan-and-korea-treaty`). `tools/daybook/leaveouts.py` prints nothing on either note. I did not merge, build or commit.

## What I read again

U.N. doc. A/AC.73/3, pp. 54–68, 81–91, 112–134, 168–187 and 248 (as page images where the text layer was poor: petition 44's date, petition 47's date, the letter of June 28, the *Advertiser* of June 28); A/4427 and A/4467; S/4482/Add.3, p. 4; A/4502; A/4521; S/3865; the *Department of State Bulletin*, July 11, 1960, pp. 39–45, from the page images of the archive.org volume.

## Faults, by kind, with op and page

C22, pinpoint wrong or wanting (16):

- `cal.1960-01-03.africa-2`, `cal.1960-01-19.africa-3`: 125–131 for one fact on p. 127.
- `cal.1960-01-13.africa-4`: 112–113; the speech is on 113.
- `cal.1960-02-06.africa`: 125–131; the report is on 128.
- `cal.1960-06-06.africa`: 180–187; Jones's report is at 186–187.
- `cal.1960-06-24.africa-2`: 131–134; the aircraft are on 134.
- `cal.1960-07-07.africa`: 131–134; the letter is on 131.
- `cal.1960-07-25.africa-3`: 118; petition 43 begins on 117.
- `cal.1960-07-28.africa-3`: 119; the report runs 119–122.
- `cal.1960-05-16.africa-2`: 168–179; the letter is 170–179.
- `cal.1960-05-23.africa-3`: 81–82; the letter is on 81, the enclosure 81–82.
- `cal.1960-03-28.united-nations-2`, `cal.1960-06-20.united-nations-6`, `cal.1960-07-02.united-nations`, `cal.1960-09-03.united-nations`: A/4427 and A/4467 cited without a page (now A/4427, 9, paras. 8 and 9; 5–6 and 100–108; A/4467, 1–5).
- `cal.1960-06-21.congress`: the Bulletin cited 43–44; the statement begins on 44 and its figures are on 45.
- Held: `cal.1960-06-24.japan-and-korea-treaty-2` cited 39 for an answer on 40; the add-words on `cal.1960-09-23.soviet-union-un-5` cited A/4502, 1–14, for the declaration at 11–12.

C24, a line the page does not bear (6):

- `cal.1960-06-28.africa-2` (p. 90): petition 19 says the Government is to reopen the beerhall, buses and cinema on July 1 against the Africans' wishes, not that the boycott is to end.
- `cal.1960-07-02.united-nations` (A/4427, 5–6): $750 is the floor for widows' benefits, not the minimum pension; the 1 per cent rise runs from Oct. 1, 1961.
- `cal.1960-05-23.africa-3` (pp. 81–82): the request that Hammarskjöld be invited is in Beukes's enclosure to the Rehoboth Captain, not his letter to the U.N.
- `cal.1960-01-19.africa-3` (p. 127): told as fact; it is the OPO's account.
- `cal.1960-06-21.congress` (pp. 44–45): the sums and their purpose restated from the page.
- Held `cal.1960-06-24.cuba-3` (pp. 40–42): joined the answer on p. 40 to a follow-up asked after Camp David (pp. 41–42), with words the page does not give.

C7, two acts in one entry (4, all split):

- `cal.1960-06-24.africa-2` (p. 134): the aircraft of June 24 and Grobler's statement of June 27, now `cal.1960-06-27.africa`.
- `cal.1960-06-06.africa` (pp. 186–187): Jones's press conference, his visit, and Greeff's answer, now `cal.1960-06-06.africa-2` and `-3`.
- `cal.1960-02-06.africa` (p. 128): the beating and the hospital, now `cal.1960-02.africa-2`.
- `cal.1960-05-23.africa-3` (pp. 81–82): Beukes's two letters, now `cal.1960-05-23.africa-4`.
- Held: the follow-up question on the OAS is now its own part, `cal.1960-06-24.cuba-5` (pp. 41–42); the question on the cancelled visit, `cal.1960-06-24.japan-and-korea-treaty-5` (p. 43).

C8, a line too thin for its page (12): `cal.1960-06-06.africa` (186–187), `cal.1960-03-28.united-nations-2` and `cal.1960-06-20.united-nations-6` (A/4427, 9), `cal.1960-05-16.africa-2` (170–179), `cal.1960-07-08.africa-2` (54: the youths' names), `cal.1960-07-29.africa` (66–68: Thompson's answer), `cal.1960-07-13.africa-2` (118: the poll-tax card); held `japan-and-korea-treaty-2` (40), `europe-and-the-alliance-2` (40–41), `cuba-4` (41), `japan-and-korea-treaty-3` (42–43: the security officers), the add-words on `cal.1960-08-11.africa-4` (55: the appeal to stop the deportations).

C12, a named person untagged (9): Beukes (`cal.1960-05-23.africa-3`); Marquand, Thompson, Castle (`cal.1960-07-28.africa-4`, `cal.1960-07-29.africa`); Kutako and Witbooi on the five lines from petition 19. New rows in `sources/people.yaml` (23, among them `thompson`, kept apart from the series' other Thompsons, and `winifred-f-courtney`).

C14, place unset where the page gives it (15): `cal.1960-01-03.africa-2`, `-01-19.africa-3`, `-01-13.africa-4`, `-02-06.africa`, `-06-24.africa-2`, `-06-28.africa-2`, `-07-07.africa`, `-07-08.africa-2`, `-07-13.africa-2`, `-07-25.africa-3`, `-07-28.africa-3`, `-05-16.africa-2`, `-05-23.africa-3`, `-01-10.africa-5`, and `cal.1960-06-21.congress`. Nine place keys added (windhoek, walvis-bay, luderitz, rehoboth, hoachanas, swakopmund, serowe, bristol-uk, manchester-uk).

C6, a day the page does not give (3): `cal.1960-07-28.africa-3` (p. 119: the paper of July 28 puts the hearing "during the past two days"; now "By July 28" with a Check); `cal.1960-01-10.africa-5` (p. 248: the telegram's day; now "By Jan. 10"); held Check on `cal.1960-06.africa-3`, which gave the hearing as July 28.

C30, the book-check file wanted its section of items not entered on C9 or outside the span (1), and gave "lack of time", which is no ground: the section is written, and the items are entered below.

Held file, form (1): the Check on `cal.1960-09-24.middle-east` cited "Ruling 121", a retired ruling; rewritten on the page.

Counts: C22 16, C24 6, C7 4 (and two held parts), C8 12, C12 9, C14 15, C6 3, C30 1, form 1.

## Entries now added from the pages read (53, all in the patch)

From petition 47 (pp. 125–131): `cal.1960-02.africa-2`, `cal.1960-02-22.africa-3` to `-6`, `cal.1960-03-03.africa-3` to `-7`, `cal.1960-02-29.africa-3`. From petition 51 (pp. 170–179): `cal.1960-03-08.africa`, `cal.1960-04-11.africa-2`, `-3`, `cal.1960-05-11.africa`, `cal.1960-05-16.africa-3` to `-5`. From petition 16 (pp. 83–84): `cal.1960-05-20.africa`, `cal.1960-06-01.africa-3` to `-5`. Petition 17 (p. 85): `cal.1960-06-13.africa`. Petition 19 (pp. 88–90): `cal.1960-06-28.africa-3` to `-6`, `cal.1961.africa-7`, `cal.1960-07-01.africa-5`. Petition 20 (p. 91): `cal.1960-07-17.africa`. Petition 48 (pp. 132–134): `cal.1960-06-26.africa-4`, `-5`, `cal.1960-06.africa-4`, `-5`, `cal.1960-06-27.africa`, `cal.1960-06-28.africa-7`, `-8`. Petitions 44, 45 (pp. 118–119): `cal.1960-07-23.africa-2`, `cal.1960-08-02.africa-2`. Pp. 53–54: `cal.1960-07-07.africa-2`, `cal.1960-07-31.africa-2`, `cal.1960-07-31.africa-rhodesia`. Pp. 66–68: `cal.1960-06-30.africa-13`, `cal.1960-07-05.africa-9`, `cal.1960-08-03.africa-4`, `-5`, `cal.1960-08-08.africa`. The Committee's meetings: `cal.1960-06-02.united-nations`, `cal.1960-07-25.united-nations-8`. Petition 57 (p. 187): `cal.1960-06-06.africa-2`, `-3`. Petition 15 (pp. 81–82): `cal.1960-05-23.africa-4`. Bulletin, pp. 42–43: `cal.1960-06-24.japan-and-korea-treaty-4`. Held: `cal.1960-06-24.cuba-5`, `cal.1960-06-24.japan-and-korea-treaty-5`.

Each later entry of a chain across days names the earlier with "See"; a `follows` holds only within a day.

## For the merger

Merge after X7 (the held file needs X7's parent). Resolve the patch's duplicate flags with `keep`: each is a different act of the same day and thread. The ledger claims are made, under the patch's name and the held file's.

## Waiting for a Sonnet reader (an audit makes no first reading)

A/AC.73/SR.132, 133, 155; A/AC.73/3, pp. 95–110, 135–166, 188–198, 204–219, 236–239 (Scott's letters), 241–246; the Bulletin, July 11, 1960, p. 46 on (the rest of the June 21 statement); and the reader's other unread items in the book-check file's "Left".

## Disregarded under C1

Nothing in the assignment narrowed what is an entry.
