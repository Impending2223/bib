Reader report, 1961-09-8 (FRUS 1961-63, Sept. 26-28, 1961). The patch passes `./bib patch-check` with 0 errors and 126 warnings.

**Copy and offset:** `sources/frus-text/1961-09.json.xz`, no page offset, cited by document number. All 31 documents read whole with notes.

**Cites held up (C29):**
- Distinct acts, no change: d188 (the existing Laos entry cites doc. 187, another memo), d189, d160 and d111.
- Noise in the tsv: the listings for d190 (v09), d319 and d99 pointed at other subjects.
- Already in the tree: `cal.1961-01-05.latin-america` (Colombia aid), which got an `add-words` op citing FRUS X-XII microfiche supplement doc. 54. `cal.1961-09-04.foreign-aid` (Foreign Assistance Act signed) was not re-entered.

**New entries:** 129 in `inbox/2026-12-16-frus-1961-09-8-q.yaml`, plus a `place-key` op for Steinstücken. The chief groups are:
- IMF/IBRD Vienna
- Frondizi talks
- Berlin: Clay telegrams, Steinstücken, Rusk–Gromyko
- Greece/Norstad
- Congo/Belgium/Tshombe
- Tunisia/Bizerte
- Thailand
- SE Asia and Laos/Geneva
- Vietnam
- JCS/Lemnitzer
- Colombia
- Law of the sea
- Bundy "Washington News"
- Goodwin
- Syria/UAR
- South Africa
- Ghana/Volta

I added `follows:` ops for same-day order only; links to earlier days failed day-order, so I dropped them.

**People rows added** to `sources/people.yaml`: `ejvoda`, `frontistis`, `sengier`. Wood (Laos draft) is left untagged with "Check: name".

**Witnesses:** no witness file written. No document's footnotes gave me a witness to register, and none are open.

**Passed over (all C9/C10):**
- The Kaiser/Volta consortium finance passage.
- Bundy docs. 43, 75 and 91, which are excerpts of doc. 245.
- Battle's Geneva summary items.
- The Goodwin defector memo, folded into the Leddy entry.
- The Norstad force-level remarks.

**Leads (C32):** telegrams 161 and 190 (Aug. 29, South Africa), Deptel 284, circular 580 and telegram 768 texts, docs. 87, 433 and 435, AFP Current Documents 1961 p. 748, Public Papers 627–29, and Bulletin Oct. 9, 1961, pp. 579–88.

**Scores:** every entry and passed-over passage is scored in the "## Scores" section of `notes/book-checks/frus-1961-09-8-q.md`. Entries below 4 are:
- Loose-dated fiscal-year and survey entries.
- The Ulbricht June 15 place.
- Planned events.
- The Sept. 26 vs 10:15 p.m. time conflict in FRUS XII doc. 173 n.3.
- Wood's name.
- The Steinstücken place key.

`leaveouts.py` on the note prints 0 lines.

**C1:** nothing disregarded.

**For memory:** none about the user. `./bib find` is slow (10 s or more). Patch-check warns "duplicate of / one event?" for many same-day, same-thread entries of mine; resolve them with `--take keep` at the merge. The generator is in the scratchpad `q8gen/`, not in the tree.
