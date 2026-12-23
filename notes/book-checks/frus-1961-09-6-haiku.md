# Book check: frus-1961-09-6-haiku

Reader: frus-1961-09-6 (Haiku reader). Patch: `inbox/2026-12-22-frus-1961-09-6-haiku.yaml` (by: frus-1961-09-6 (Haiku reader), Dec. 22, 2026).

## Copy and offset

The copy is the FRUS text for September 1961 extracted from `sources/frus-text/1961-09.json.xz` (the history.state.gov HTML text, footnotes included), read from a private extraction in the reader's scratchpad. No scan, no Drive copy and no page offset: FRUS cites are by volume and document number, and the cite gives the link.

## Pages read

All 35 documents listed for this assignment in `notes/frus-reading/1961-09-6.tsv`, whole with their notes: FRUS I doc. 133, 134; VII doc. 73; VII–IX microfiche supplement docs. 53, 54, 241; IX docs. 51, 115, 116, 117, 302; XII doc. 370; XIII doc. 113; XIV doc. 153; XVI doc. 98; XIX docs. 43–46; XX docs. 113–117, 119; XXI doc. 385; XXII doc. 61; XXIII docs. 9, 191, 192, 193, 361; XXIV doc. 184; XXV docs. 182, 183.

## Cites held up

Checked against the text in hand: the Congressional Record pages (17433–44) and Bloomfield on p. 17444 (IX doc. 302); H. Rept. 1182; the Hodges memoranda of Aug. 15, Sept. 18, Sept. 20 (Vedeler) and Sept. 22; the Chiang letter of Sept. 10 and telegrams 236, 237 (XXII doc. 61); the aide-memoire of Sept. 15 (XVI doc. 98 n.1); Sukarno's Aug. 17 speech and Sept. 14 meeting (XXIII doc. 191); Luns's lunch of Sept. 16 (XXIII doc. 192); the Congo telegrams 661, 663, 683, 438 and 721 and the Ndola editorial note (XX docs. 113–119); the Peters memorandum and the SEATO majority proposal (XXIII doc. 9); the Haiti guidelines (XII doc. 370); the Komer memorandum and the Zahir and Ayub telegrams (XIX docs. 43–46).

Corrections found against the existing tree:
- `cal.1961-09-18.congo` dates the death to Sept. 18. The editorial note (XX doc. 116) puts the crash on the evening of Sept. 17; Sept. 18 is when the loss was reported. Add-words with a Check made.
- `cal.1961-09-20.testing` and `cal.1961-09-25.testing`: the agreed text and the release of the plan are in the note to VII doc. 73 (nn.2–4), not in its telegram; the cite is to the note.
- `cal.1961-09-30.foreign-aid`: the appropriation of $3,914,600,000 (P.L. 87-329) is in the note to IX doc. 116, citing the CQ Almanac, which is not in hand.

## Entries

72 new entries, 5 add-words (congo-2 airlift and congo death on Sept. 18; testing on Sept. 20 and Sept. 25; foreign-aid on Sept. 30). New people rows in `sources/people.yaml`: `lord-lansdowne`, `sir-derek-riches`. Sture Linner is tagged `linner-sture-c` (existing).

Patch-check: 0 errors, 54 warnings (surname-only names in the text, "one event?" on same-day units, duplicate warnings on same-day units). Time fields: the record gives telegram and memorandum times, not the act's time, so the telegram-stamped units carry `ok:fields-time`. Day order printed with `python3 -I tools/times/day_order.py 1961 --from 1961-09 --until 1961-10`; the tool only prints.

## Passed over

Not told in this patch, with the ground:
- The rest of the House debate on H. Res. 403 beyond the vote and Bloomfield's remark (Congressional Record, pp. 17433–44). Ground: not in the text in hand; the Record is not in the series' copies.

No unit was taken out under C10 or C11. The reader took no instruction to narrow scope.

Units missing from the first pass were re-read at the coordinator's direction and are now told: Harriman's Sept. 17 departure from Rangoon; the Kabul amendments (Sept. 18); Williams's message to Slim (Sept. 21); the Dutch draft of Oct. 9; the aid-bill hearings (May 31–July 6) and the June closed-session testimony; the NAC session of Sept. 18 (with a Check, since the Council record is not in hand); Rusk's talk with Thanat (Sept. 18, 12:30 p.m.).

## Witnesses

30 new rows in `inbox/witnesses/frus-1961-09-6-haiku.yaml`, one per FRUS document read as a primary record (telegrams and memoranda as printed; copy: the history.state.gov print). The five editorial notes (IX docs. 116, 117; XX doc. 116; XXIII doc. 193; XXV doc. 183) are the work, not witnesses.

## Leads

- Haiti: the contingency paper of May 29, 1961, is cited in the note to XII doc. 370 (not read in full).
- Sept. 13 Four-Power Working Group report and the Sept. 16 3 p.m. foreign ministers' communique (WFMMC-15): in the Berlin notes to XIV doc. 153.
- BER-3 decisions of Sept. 18: Berlin notes to XIV doc. 153.
- Harriman and King Savang, Sept. 19 (Vientiane 486): in the notes to XXIV doc. 184.
- Senate Internal Security Subcommittee hearings on export trade: IX doc. 302.
- Chen Cheng's return and the GRC record of U.S. representations: XXII doc. 61.
- Bowles letters of May 22–23: in the notes to XXIII doc. 9.
- Labouisse farewell text (Oct. 6): RG 286 cited in IX doc. 117 note.
- John S. Hoghland 2d letter to Kitchin, Oct. 9: IX doc. 302 n.1.
- Dutch Sept. 13 telegram 323 outline: XVI doc. 98 n.1.
