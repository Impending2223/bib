# FRUS run 1960-06-5: the audit

The Opus audit of `inbox/2026-12-02-frus-1960-06-5.yaml`, under the audit brief `notes/briefs/frus-1960-06-5-audit.md`. The patch was corrected in place. It now passes `./bib patch-check` with 0 errors and 210 warnings.

## Counts

- The reader's patch: 83 adds, 2 `primary`, 1 `check`, 1 `edit`, 1 `place-key`.
- Kept: 81 adds. Of these, 58 were rewritten or corrected and 23 stand as the reader wrote them.
- Struck: 2 adds (`cal.1960-06-01.africa` and `cal.1960-06-24.testing-2`). A third add, the audit's own `cal.1960-06-23.cuba-2`, was struck as a duplicate of the tree's `cal.1960-06-22.cuba`. All three ledger claims were dropped.
- Added by the audit: 64 entries, 1 `check`, 2 `add-words`, 1 `follows` and 1 `primary`. The audited patch holds 145 adds.
- The one `edit` (`cal.1960-06-24.testing`) has its base checked against the tree: rev 10c24dd7, current.

## What was read

All 26 documents on `notes/frus-reading/1960-06-5.tsv` were read whole, with their source notes and footnotes, from `sources/frus-text/` and history.state.gov:

- XIX 338;
- II 140, 141 and 327;
- III microfiche supplement 572–576, with supplement doc. 255, the record of the 448th meeting's actions;
- V microfiche supplement EC-16 and NI-22;
- VI 532, 533 and 535;
- I 176 and 177;
- VII pt. 2 185 and 186;
- X pt. 2 158 and 159;
- X pt. 1 353;
- XIII 155;
- XIV 104 and 328;
- XVI 140;
- XVIII 191;
- IX 198.

The calendar's entries for each day the patch's entries fall on were also read, along with the ledger and the open patches of lists 1, 2, 3, 4 and 6.

## Rules applied to every line

R8a and ruling 114 governed every line. The lines were cut to the substance in the record's own terms, about 100 words where the record is rich. A document's form and number moved out of the line and into the note's parenthesis. Sittings were not split by speaker. Forward links in notes were removed, so notes point back only.

Ruling 128 was applied to FRUS. Every act or happening a document reports became an entry dated "By" the report's day, with "Check: the day". Every meeting a document says was set became an entry, with "Check: whether it met, and when".

## Changes, document by document

XIX 338 and III supplement 255, the 448th NSC meeting:
- The parent entry `cal.1960-06-22.transition-and-staff-nsc` was kept. It now names Nixon as presiding and those present, from doc. 255. The two editorial notes (X pt. 2 doc. 104; III doc. 105) went under "To check".
- Item 1, port security, became a part of the parent: the new `cal.1960-06-22.defense-2`, `part_of` the parent, at 18:30Z. List 4's audit has its own `cal.1960-06-22.defense` to strike.
- The China and Soviet Union parts were trimmed, each with an order sentence.

VI 532:
- The special meeting on Cuba was trimmed.
- Gray's memorandum to Lay of June 29, correcting Esterline's notes, is the new `cal.1960-06-29.cuba-3`.

II 140:
- The instruction to posts in Africa was trimmed.
- Lodge's telegram of March 17, which the document's note names, is the new `cal.1960-03-17.united-nations-5`.

III supplement 573:
- The principals' meeting was rewritten. Douglas and Amory were added, and "at the State Department", which the page does not give, was struck.
- Nixon's word to Gates and McCone that Plowshare should go forward is the new `cal.1960-06-22.testing-2`.
- A `check` was put on `cal.1960-06-20.testing` for the source the reader left off it.

III supplement 572:
- The Caccia and Lloyd lines were rewritten.
- The French paper given to the Department is the new `cal.1960-06-21.testing-4`.
- Alphand's call to the Department is the new `cal.1960-06-23.testing-9`.
- The plan sent to London, Paris, Rome and Ottawa is the new `cal.1960-06-23.testing-10`.

VI 533:
- The Frente's pronouncement is already in the tree as `cal.1960-06-22.cuba`. Doc. 533 is now a `primary` op on that entry, and `cal.1960-06-23.cuba` links back to it.

V supplement EC-16:
- Velasco Ibarra's reply on the same day was added to the line.

XVI 140:
- The Cambodia line was trimmed.

I 176:
- The Diệm talk was rewritten.
- Its time is now a single `time` (the record gives 4 p.m. Saigon), in place of a band.
- The names were corrected to "Thuận, Ngô Đình Diệm".
- New entries:
  - the March 19 meeting on a single security communications net, `cal.1960-03-19.vietnam-saigon`;
  - Trinh stopping the Civil Guard reports, By June 24, `cal.1960-06-24.vietnam-saigon-2`;
  - Phat's commandos, By June 24, `cal.1960-06-24.vietnam-saigon-3`;
  - Williams's note of Diệm's account, `cal.1960-06.vietnam-saigon`, set after June 24.

II 327, the Antarctic:
- Owen's briefing was rewritten.
- The Senate hearing was given the workday-daytime band and Phleger's name tag.
- `cal.1960-06-24.testing-2` was struck: the page does not bear it as a separate act.
- New entries:
  - the four interim meetings in May, `cal.1960-05.testing-4`;
  - Belgium's ratification, `cal.1960-06-24.testing-4`;
  - the embassy talks, the advisers' meetings, the talks with the National Science Foundation and the Navy on Ellsworth Station, and the review of the hearings transcript, `cal.1960-06-24.testing-5` to `-8`.

V supplement NI-22, Nicaragua:
- The *La Prensa* line and the Sevilla-Sacasa call were cleaned.
- New entries, By June 24:
  - the rebels' crossing from Honduras, `cal.1960-06-24.latin-america-4`;
  - Honduras's action against the rebels, `-5`;
  - the Managua bomb, `-6`;
  - Nicaragua ousting Cuba's Ambassador, `-7`;
  - Castro's charge, `cal.1960-06-24.cuba-2`.

VII pt. 2 185, Alphand with Herter:
- The parent's guessed 3 p.m. was tested and dropped. The record says only "afternoon", so the entry carries the R25a band for an afternoon in Eastern time, with the record as the basis.
- The parts were rewritten; Algeria was added to `-3`.
- `-4` now follows the parent, on Herter's words.
- The reader's `cal.1960-06-01.africa` was struck. It is the tripartite talks already added by list 1. Its words ("On Africa, the Belgian Congo and the Horn.") went onto list 1's `cal.1960-06-01.europe-and-the-alliance-2`, the after-dinner sitting into which list 1's audit folded its `-4`, as an `add-words` op, and the link to it was taken out of `cal.1960-06-09.africa-2`.

VII pt. 2 186, Houghton on tripartitism:
- The line was rewritten.
- New entries:
  - de Gaulle's May 31 speech, `cal.1960-05-31.europe-and-the-alliance-france`;
  - the Assembly debate of June 14–15, `cal.1960-06-14.europe-and-the-alliance-france-2`;
  - the NATO mission's answer of June 19, `cal.1960-06-19.europe-and-the-alliance-france`;
  - London's answer of June 20, `cal.1960-06-20.europe-and-the-alliance-france-3`.

X pt. 2 158 and 159, Yugoslavia:
- The operations plan was trimmed.
- New entries:
  - the CIA annex of June 27, `cal.1960-06-27.yugoslavia`;
  - *Kommunist*'s attack, at Moscow, `-2`;
  - the CEMA refusal, `-3`;
  - Vukmanović-Tempo with Khrushchev on Jan. 26, `cal.1960-01-26.yugoslavia`;
  - the nuclear officials' visit from Feb. 28, `cal.1960-02-28.yugoslavia`;
  - the Eastman Quartet's tour in March, `cal.1960-03.yugoslavia`.
- The Nikezić call was rewritten.
- Rankin was named and tagged on `cal.1960-05-17.yugoslavia-2`.

XIV 328, the Konkouré dam:
- The Dillon–Alphand talk was rewritten.
- A forward link was taken out of `cal.1960-06-09.africa`.
- The reader's check on `cal.1960-06-10.africa` was shortened.

X pt. 1 353, Cyprus:
- Heck's telegram was rewritten as a June 25 entry.
- New By-entries `cal.1960-06-25.cyprus-2` to `-7`: the *Observer* report; the Commons discussion; the Greek Cypriot press protests; the trade unions' statements; the Communists' planned rallies; Makarios's statement.
- From the note's telegram of June 28: Gates's denial and Watkinson's denial in the Commons, `cal.1960-06-28.cyprus-2` and `-3`.

XVIII 191:
- The Tokyo line was reworded.

I 177, Durbrow's review of North Vietnam:
- The line was rewritten.
- The two earlier despatches the review cites became `cal.1960-02-12.vietnam-hanoi-2` and `cal.1960-04-26.vietnam-hanoi`.
- Its reports became By June 27 entries:
  - the new constitution, `cal.1960-06-27.vietnam-hanoi-4`;
  - the repatriation from Thailand, over 5,000, `-5`, pointing back to the tree's sailings of Jan. 4 and Jan. 10;
  - the three-year plan's goals cut back, `-6`;
  - the call to finish the plan three months early, `-7`;
  - the Party's tighter control of the army, `-8`.
- The May elections are already in the tree as `cal.1960-05.vietnam-hanoi`, the Third Congress as `cal.1960-03-27.vietnam-hanoi`, and the military service law as `cal.1960-04.vietnam-hanoi`.

III supplement 574, the Geneva walkout:
- Both Eaton calls were rewritten, with order sentences.
- New entries:
  - Eaton with Zorin before the session, `cal.1960-06-27.testing-8`;
  - the five Western representatives at 5 p.m. Geneva time, `-9`;
  - Herter's 3 p.m. session, `-10`;
  - Khrushchev's letters, By June 27, `-11`.
- The session's acts went onto `cal.1960-06-27.testing` as an `add-words` op. A `follows` op puts it after testing-8. The reader's `primary` text was shortened.

III supplement 575 and 576:
- McCone's talk with Eisenhower and his talk with the Joint Committee were trimmed.
- His memorandum of June 28 is the new `cal.1960-06-28.testing-3`.
- The Lodge–Herter call was trimmed.
- Lodge's meeting with the allies, set for June 29, is `cal.1960-06-29.testing-3`.
- Macomber's word to Lyndon Johnson, By June 28, is `cal.1960-06-28.congress-2`.

VI 535, Rubottom on Cuba:
- The line was trimmed.
- New entries:
  - the *New York Times* of June 26, `cal.1960-06-26.cuba`;
  - Dreier's comments, `cal.1960-06-27.cuba-18`;
  - Mann's recommendations, `cal.1960-06-27.cuba-19`.
- These two ids were renamed from `-15` and `-16`, which list 6 had already claimed.

XIII 155, Meir:
- The parent line was rewritten.
- The briefing memorandum for Herter is the new `cal.1960-06-24.middle-east-3`.

XIV 104, Katanga:
- The Conakat leaders' plan is the new `cal.1960-06-23.congo-2`.
- The Provincial Assembly's sitting is the new `cal.1960-06-28.congo`.

II 141, Iceland:
- Thors was named in the lines.
- The answer of July 6 is now dated "By July 6".
- New entries:
  - Iceland putting Thors forward, `cal.1960-06-24.united-nations-2`;
  - Boland's campaign, `cal.1960-06-28.united-nations-2`;
  - the Icelanders' boast about the Law of the Sea Conference, `cal.1960-06-28.united-nations-3`.

IX 198, Berlin:
- A forward link was taken out, and de Leusse was named.
- Two lines were rewritten.
- The water management law case is the new `cal.1960-06-28.berlin-and-vienna-3`.

## Duplicate warnings

There are 94 warnings that an entry "is a duplicate of" another. Every one is a pair of entries in the same thread on the same day. The audit read each pair and found each to be a distinct event. The merge should settle each with `--take keep`.

The one true duplicate was the Frente entry. It is settled above as a `primary` op on `cal.1960-06-22.cuba`.

## For the merger

The `add-words` op on `cal.1960-06-01.europe-and-the-alliance-2` touches an entry that only list 1's patch adds, so list 1 merges first.

Links to entries that only other open patches add were kept out of this patch. The merger can add them after the merge:
- list 1's `cal.1960-06-01.europe-and-the-alliance-2`;
- list 4's `cal.1960-06-11.defense`, `cal.1960-06-17.europe-and-the-alliance-france` and `cal.1960-06-20.europe-and-the-alliance-france-2`;
- list 3's `cal.1960-06-15.testing-2`;
- list 6's `cal.1960-06-29.cuba-2`.

List 6's `cal.1960-06-27.cuba-16` (Nicaro) may be the same event as this patch's `cal.1960-06-27.cuba-7`, the Cuban delegation's arrival. The merger should compare the two.

The Council's action on port security in doc. 255 also bears on list 4's `cal.1960-06-22.defense`, which list 4's audit strikes in favour of `cal.1960-06-22.defense-2`.

## Items with no entry of their own, and the ground for each

- Telegram 1000 to Tel Aviv, telegram 5529 to Paris, and Esterline's covering memorandum to Gray of June 25: transmittals, under R18.
- Telegram 5548 to Paris, the record of the Dillon–Alphand talk: the talk it reports is entered as `cal.1960-06-24.africa`.
- Pakistan's draft resolution of Dec. 12, 1959; Diệm's cable of July 1954; the DRV–Thailand repatriation agreement of August 1959; Vukmanović-Tempo's acts of 1952; Lacayo's letter of Dec. 15, 1959: all before Jan. 1, 1960, outside the span under R1.
- The oil companies' refusal to refine Soviet crude: already entered by list 2 (`cal.1960-06-08.cuba-5` and the entries that follow it).
- Gray informing the President about the special meeting: already entered by list 6 as `cal.1960-06-29.cuba-2`.

## Waiting for a Sonnet reader

These are pages no reader has read, so they wait for a Sonnet reader and then an Opus audit:
- the two editorial notes on the 448th meeting (X pt. 2 doc. 104; III doc. 105);
- Central Files 1686;
- the Saigon despatches 246 of Feb. 12 and 366 of Apr. 26;
- Parts I–IV of Durbrow's despatch 463;
- the papers the documents mark "not printed";
- the Herter Papers memorandum named in VI 535.

## Under R0

The audit brief narrows nothing beyond the reader's brief and the owner's words. Nothing was disregarded under R0.

The reader's note, line 49, is flagged by `tools/daybook/leaveouts.py` only for a phrase in a sentence that says every item got an entry. It names no item without an entry.
