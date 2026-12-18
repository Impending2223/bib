Reader report, FRUS Sept. 26-28, 1961 (`notes/frus-reading/1961-09-8.tsv`, 31 documents). I did not merge, commit or push, and left `lists/cal/*.yaml` alone.

**Files, all in /home/user/trials/c-8**
- Patch: `inbox/2026-12-16-frus-1961-09-8-c.yaml`. `./bib patch-check` gives 0 errors and 234 warnings. The warnings are "also holds" or "duplicate?" flags between distinct acts of the same telegram or sitting. I kept them as distinct.
- Note: `notes/book-checks/frus-1961-09-8-c.md`. `leaveouts.py` finds 0 lines.
- Witnesses: `inbox/witnesses/2026-12-16-frus-1961-09-8-c.yaml`. 48 rows. `fold.py --dry-run` accepts them.
- `sources/people.yaml`: 10 rows added. They are constantine-dovas, general-frontistis, ejvoda, de-la-torre, general-wood, colonel-ewell, lieutenant-commander-bagley, cecilio-morales, del-carril and edgar-sengier.
- Ledger: `inbox/new-entries.tsv` holds the claims for the patch's ids.

**Copy and offset:** `sources/frus-text/1961-09.json.xz`. All 31 documents read whole, with every footnote. No page offset: cited by volume and document.

**Cites held up:** none held up and none made. The tsv's candidate entries (cal.1961-09-26.laos, -09-22.laos, -09-28.middle-east, the berlin-and-vienna entries, and the soviet-union and china-leadership ones) do not record these documents' acts.

**Entries:** 182 new, plus 2 `primary` ops on entries already in the tree.
- Vienna IMF/IBRD meetings and the IFC/IDA/IBRD acts.
- Kennedy and Frondizi: the private talk, the meeting with advisers, the joint statement.
- Rusk and Gromyko on Sept. 27, with parts.
- Clay on access to East Berlin, and Steinstücken.
- Norstad in Athens, and Belgrade.
- The Congo (Williams, Canup, Tshombe).
- Rusk and Mokaddem on Bizerte, with parts.
- Laos and SEATO planning.
- Jorden in Vietnam.
- Volta, South Africa, the law of the sea.
- Bundy's "Washington News".
- Syria.

The two `primary` ops are on cal.1961-09-04.foreign-aid and cal.1961-05-04.intelligence, which already recorded the Foreign Assistance Act and the Foreign Intelligence Advisory Board. I searched for De Gaulle's Sept. 5 press conference, Bourguiba's Sept. 8 announcement, Ulbricht's June 15 press conference, Rusk and Scheyven, the July 5 IMF stand-by and the Canadian aide-memoire. None is in the tree, so they are entered.

**Witnesses:** 31 documents read, registered as 30 rows. XXV doc. 497 is an editorial note, so I registered the two letters it describes instead. 18 records the documents cite are registered unread, with "To check:" in the entries and "closed archive" as the reason. The prints (Bulletin, Public Papers, Current Documents, Dokumente) are not registered.

**Passed over:** nothing on a C9 or C10 ground. Doubtful items are entered with "Check:", as the trial instruction required.

**Disregarded under C1:** nothing.

**Fields and order**
- Place is left unset where the record gives none.
- `time` is set where the source gives an hour.
- 16 entries carry `ok:fields-place` because the place is a subject, not the scene.
- `follows` is used only within a day, where the words or the record show the order. Cross-day links were an error, so I dropped them.

**Day order:** I did not run the day-order tool. It reads the merged tree, not a patch. Same-day order beyond the `follows` links is unset.

**Leads**
- Brussels telegram 453, and XX docs. 123, 184, 185 and 44, which are not in this batch.
- The Cuban Embassy defector in Buenos Aires, and Goodwin's memorandum of unknown day.
- The Public Papers page for the joint statement. I read the text at the American Presidency Project, not the Papers' page.
- The day of Tito's speech, and the Colombian Ambassador's name (Turbay, from the daybook).

**For memory:** nothing new beyond the task's own files.
