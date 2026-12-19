Report: FRUS 1961-09-2-n (docs. VII-IX supp. 57, VII 68, XVII 105, XII 214, XXIV 177)

Copy: `sources/frus-text/1961-09.json.xz`, cited by document number, no page offset. All five documents read whole with their source notes and footnotes. Doc. 57 is dated Oct. 7, 1961, not Sept. 7. The earlier patch (-c) already enters it on Oct. 7.

Patch: `/home/user/trials/n-2/inbox/2026-12-16-frus-1961-09-2-n.yaml`, with the `by:` line as assigned. It holds 44 new entries and 9 additive ops. The -c patch was not touched.
- patch-check shows 44 errors and 68 warnings. All 44 errors are "points to no entry". They are my "See [[...]]" links to ids the unmerged -c patch adds, such as `cal.1961-09-07.middle-east`. Checking the two patches together does not clear them. They should clear once -c is merged first, but I could not test that.
- The warnings are same-day, same-thread "one event?" flags. `./bib dupes` found no duplicate of an earlier entry.

Cites held up (C29): none of these documents was cited before -c.
- Primaries added where a document supports part of an entry: `cal.1961-09-05.testing`, `cal.1961-09-03.testing`, `cal.1961-09-03.testing-2`, `cal.1961-04-18.testing`, `cal.1961-08-30.testing-2`, `cal.1961-08-25.latin-america`, `cal.1961-08-17.latin-america`.
- Checks added: doc. 57 gives Sept. 2 for the Soviet resumption of tests, where `cal.1961-09-01.testing` has Sept. 1. Doc. 68 n.3 gives a joint statement of Sept. 9, where `cal.1961-09-03.testing` has Sept. 3.

New entries: 44.
- Iran (33), Sept. 7: acts and states in doc. 105 that -c lacks, entered in separate entries.
  - Shah and Army pressing for military funds.
  - Shah's leave to Amini on the Court officials in the corruption trials.
  - Budget Bureau.
  - Amini's view of early elections.
  - "Guided democracy".
  - Attitudes of the military, the rightists and the National Front.
  - Land and tax reform.
  - The joint budget task force at Tehran.
  - The Ambassador's pressure on the German aid protocol and on fiscal control.
  - The NSC instructions "positively but discreetly".
  - The National Intelligence Estimate on Iran.
  - The State draft memorandum to the White House, the NEA memorandum, and the distribution of the Embassy's reply.
  - The next meeting called.
  - The previous Ambassador who pressed the Shah.
  - Separate remarks by Talbot, Komer, Hansen, Lardner, Thurston and the undeclassified speaker.
- Brazil (4): the Communist thesis, Goulart's record as the Embassy states it, despatch 140 of Aug. 22, telegram 1499 of Apr. 27.
- Laos (3): French and British misgivings, telegram 956 from London of Sept. 5, the forecast of a Geneva stalemate.
- Testing and Berlin (4): the Soviet detonations by Oct. 7, the American consideration of the Security Council, Caccia's covering note, Kennedy on the Belgrade conference.

Witnesses: `inbox/witnesses/2026-12-16-frus-1961-09-2-n.yaml` has 6 rows, none read, all not held or in a closed archive. They are Meyer's letter, Holmes's reply, the White House memorandum of Aug. 7, the draft State memorandum, the NEA memorandum and the Sept. 6 Bowling memorandum. The five documents and the footnote records of docs. 68, 177 and 214 are already -c's rows. No rows were added to `sources/people.yaml`. Hansen, Spain, Thurston, Bennett and Polk have no first names in the documents, so they are untagged with a Check.

Passed over: one row, the Geneva conference's 1958-59 years, as outside the span. Nothing was left for want of room.

Leads: the previous Ambassador's name and date; the Iran NIE's number; the days of the earlier test-ban offers and the Soviet rejection; the contents of telegram 956, despatch 140 and telegram 1499; Documents on Disarmament, 1961.

Not set:
- No place on Iran acts the record does not place.
- No `follows` links.
- No times.
- The Check on the "within three weeks" entry says it must be confirmed that the meeting took place.

Disregarded under C1: nothing in the assignment limited what is an entry. I took the instruction not to repeat -c as a rule against duplicates, not as a limit on the kinds of act entered.

Anomaly in -c: its paragraph numbers for doc. 105 do not match a count of the printed paragraphs. For example, "para. 34" is cited for the Central Bank remark, which I count as paragraph 42. I cited by speaker instead. I did not touch -c.

Book-check file: `/home/user/trials/n-2/notes/book-checks/frus-1961-09-2-n.md`. `leaveouts.py` prints 6 lines on it. They are headings and my own "nothing is passed over" sentences, not leave-outs.
