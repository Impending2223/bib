# FRUS 1964–68, June 17–22, 1966 (frus-1966-06-4, Haiku reader, Dec. 23, 2026)

Patch: `inbox/2026-12-23-frus-1966-06-4-haiku.yaml` (105 ops, 0 errors from patch-check; 77 warnings, mostly untagged surnames and "one event?" pairs within a day).

## Copy and offset

The copy is the FRUS text in `texts/1966-06-4.txt` (scratchpad), 749 lines, one header line per document. No scan, so no page offset: each document is cited by volume, document number and footnote, as in the note. The copy carries the bracketed "not declassified" passages of the published volumes; none were guessed at.

## Pages read

All 28 documents of `notes/frus-reading/1966-06-4.tsv`, read in full:

FRUS XI docs 138, 139; XVIII docs 301, 302, 303, 304; XXVI doc 211; XXIX pt. 2 doc 71 (a heading only: the copy has no text under it); XXXII doc 179; XII doc 199; XIV doc 161; XXI docs 272, 273, 274, 275, 277, 278, 402; XXXIII doc 81; XVII doc 122; VIII doc 99; IX docs 320, 321; X doc 132; XIII doc 178; XXIV doc 620; XXVII doc 73; XXIX pt. 1 doc 87.

Not read: the documents and telegrams the notes cite and the copy does not contain (listed under Leads).

## Cites held up

None. No calendar entry cites these 28 documents yet, so there was nothing to check against them. The new entries are the first to cite them.

## Passed over

Each ground is one of the C31 kinds; the `leaveouts.py` check on the note reports no line without a ground C1 allows.

- Doc 71 (XXIX pt. 2): a heading with no text in the copy. Nothing to tell.
- Doc 176, cited by doc 132 n.2 for Ramparts' later revelation: not in this reading; the later revelation is noted in cal.1966-06-22.intelligence-2 as a pointer only.
- Docs 171 and 173 (the Acheson group reports, cited by doc 178 n.2): not in this reading; cal.1966-06-22.europe-and-the-alliance-3 says so.
- Doc 276 (the second half of the June 21 President–Faisal record) and doc 279: not in this reading. The existing entry cal.1966-06-21.middle-east cites 276 and 279 for the "luncheon" and "dinner"; the copy's doc 275 is Part I of a record, and the note for doc 275 gives no other part. Not changed (lead below).
- Acheson, Rusk and Ball at the June 23 President meeting: the note says no record was found; the entry says so and keeps the meeting as planned, not held.
- Doc 320 and 321 footnote telegrams (5320, June 17; 5496, June 28; 1111, April 5; 3129 Cairo; 3144 Cairo; 1930, 2226, 2230, 2181, 1971 Warsaw and Department; 6581, 6653 Department): cited in the entries' n fields, not entered as events.
- Bator, Ball, Solomon and Stoessel memoranda cited but not printed (docs 620 n.2, 99 n.2, 304 n.2): cited in the entries, not read.

## Leads

- Doc 275 and doc 276: the Part II record (doc 276, the luncheon) and doc 279 are not in this reading; the existing middle-east entry cites them; check their content and whether the cites are right.
- Doc 402: the Saudi letter's date is not given (the memorandum gives none).
- Doc 179: "Bell" (Rostow's addressee) has no full name in the copy; "Frankel" in doc 122 is not identified; "Engbretson" and "Ochs" have no full names; "Kaissouni" (doc 303 telegram) and "Al-Khouli" (doc 402 n.2) have no rows.
- Doc 122 n.8 and n.10: Polish telegrams 2181 and 1971 and the Department's telegram of June 24 are cited only; the Polish reply to the June 24 draft is not in the copy.
- Doc 122: the Winiewicz and Rapacki reactions are undated in the copy.
- Doc 99: the date of the decision to stop selling gold to France is not in the copy; the July 19 Solomon and Stoessel paper calls it "A Proposal" and so is not the decision.
- Doc 99: Fowler's memorandum gives no place; the entry's place (Washington) is inferred.
- Doc 320: the June 18–19 weekend is inferred from the telegram's "over weekend", not stated; the arrangements the conference made on Thursday (June 23) are expected in the telegram but not given.
- Doc 132: the Ramparts revelation later (doc 176 n.2) is outside this reading.
- Doc 87: the grant-aid answer from McNamara is cut off in the copy; the June 25 memorandum (FRC 70 A 6648) and telegram 5496 (June 28) are not in the copy.
- Doc 620: the approval box checked is "Go via Rio" (n.3); the Ball memorandum is not printed.
- Doc 73: the decision on the Tab C scope paper and whether Rusk decided is not indicated (n.3); the Canberra communique is not in the copy.
- Doc 277 and 278: the Faisal meeting times come from the Daily Diary and Rusk's Appointment Book; the lunch between Rusk and the King (doc 274 n.2) is reported by Rusk, not recorded.
- Unmerged inbox entry cal.1966-03-22.egypt (another run's patch) may overlap the March 1966 PL 480 request entered as cal.1966-03.egypt-2; check at merge.
- SEATO has no thread: the foreign-aid entries carry the SEATO matter; a "seato" thread may be wanted (not added).
- Dominican Republic: the OAS steps of May and June (Inter-American Peace Force; Ad Hoc Committee) are named in doc 179 and are not yet entered; the claims for them were released.
- The people rows added: james-c-falcon, kim-sung-eun, julian-perez (sources/people.yaml).

## Merger, Dec. 23, 2026

This note is as the second reader wrote it; the ids it names were mostly taken out at the pairing (see the Sonnet note, "Merger"). Doc 71's heading is told (cal.1966-06-17.japan). The released OAS claims are covered: May 6, May 23 and June 2, 1965 are in the tree, cited. The lead on docs 276 and 279 is settled for the cite; their units are still to be told.
