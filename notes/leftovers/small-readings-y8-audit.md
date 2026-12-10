# Small readings, part Y8: the audit

Audited by Claude (Opus), Dec. 10, 2026. The patch is `inbox/2026-12-10-small-readings-y8.yaml`. The reader's note is `notes/leftovers/small-readings-y8.md`; its dating file is `notes/nyt/dating-2026-12-10-small-readings-y8.tsv`.

Disregarded under R0: the reader left out annex I of 7000015 (the Lao request) and two Xinhua headings as before the span or without text. Neither is a ground R18 gives for these items. Annex I is already an entry of about Jan. 5, and the headings are reports dated Jan. 27 (below). The audit brief says to change nothing in `sources/`; R20 lets a reader or an auditor add rows to `sources/people.yaml`. I added none. The reader's two rows stand (below).

## What I checked

- Every op of the patch and of the held file, against the page images of the Royal Library's files HS L 179:88, 7000002 (pp. 3–4), 7000005 (pp. 3–14), 7000006 (pp. 3–6), 7000011 (pp. 15–16), 7000015 (annexes I, III and IV, both copies), 7000018 (pp. 11–14), 7000019 (pp. 13–18) and 7000020 (pp. 7–10). I read the clippings as images, enlarged where the type was faint, and the typed copies from their text layer checked against the image.
- Every author against the signature or heading on the page.
- The reader's French, every date, time and place.
- One act per entry (R17), and the day by report where the paper gives none (R15a).
- Duplicates: the tree (Y5 is merged), Y6's patch as its audit corrected it, and the ledger, Jan. 1–6 and Jan. 18–27, 1960, in the Laos, United Nations, China foreign-affairs, Africa and South Asia threads.
- The day's order (R25c) on each day the patch touches.
- The patch passes `./bib patch-check` with 0 errors. The 25 warnings are the "one event?" and "a duplicate?" notices for crowded days. I read each pair: none is one event. The merger answers each duplicate flag with `--take keep`.

## Signatures and sources

- 7000005 p. 3 and 7000006 p. 3 are interoffice memoranda from "J.F. Engers" to the Secretary-General, of Jan. 5 and Jan. 7, 1960.
- Most of the *Le Monde*, *Washington Post* and Xinhua pieces in 7000005 and 7000006 are typed copies ("Copied from ..."), not clippings. The cites now say "typed copy" where that is so.
- 7000005 p. 7 is *Le Monde* dated Jan. 3–4, not Jan. 3. The cites are corrected.
- 7000005 p. 14 is the London *Times* of Jan. 6, not the *New York Times*.
- 7000005 p. 4 (*Le Monde*, Dec. 30, 1959: Phoui offers his resignation on Dec. 29) is not in the reader's note. All its acts are of December 1959, before the span.

## The overlap with part Y6

The coordinator asked me to test Y8 against Y6's corrected patch. Y6 merges first.

- Y8's cal.1960-01-18.laos-6 (the U.S. official quoted by UPI) is the same act as Y6's cal.1960-01-18.laos-5, from the same page (7000020 p. 9). I struck Y8's add and released its ledger claim. Y8's note added nothing Y6's lacks: its other pointer, the FBIS editor's note on p. 10, says only that the home service dropped the paragraph. That is in Y6's cal.1960-01-20.china-foreign-3.
- The page says UPI quoted the official on Jan. 18, so his statement is "By Jan. 18" (R15a). Y6's entry says "Jan. 18". After the Y6 merge I set `when` to "By Jan. 18" by an edit (below).
- Y8's held add-words on cal.1960-01-20.china-foreign-2 (the home service's "surprise attack" sentence) repeated Y6's cal.1960-01-20.china-foreign-3. Struck.
- Y6's cal.1960-01-31.laos is the *New York Times* of Feb. 1 (7000020 p. 15). Y8 had no op on that page. Nothing to do.
- Y6's cal.1960-01-23.laos-9 is gone, folded into Y5's cal.1960-01-19.laos-8. Y8 had no op on either.
- Y6's add-words on cal.1960-01-27.laos-4 (paras. 54–79 of Engers's Note) and on cal.1960-01-28.laos-5 (the roads, the credits, the officials' visits, the language) overlap Y8's held ops on those entries. I cut Y8's ops back to what Y6's lack (below).

## The new entries, each against its page

- cal.1960-01-03.laos-11 (Phoumi's interview, *New York Times*, Jan. 4, file p. 4 of 7000002). The dispatch is dated Jan. 3 but gives no day for the interview. It is now "By Jan. 3", with a Check on the day. The line now has what the page says he called Communist propaganda (the coup charge, and the charge that Phoui's supporters are in danger), "an unconstitutional attitude toward the electoral law", and his words "more than willing". He is "one of the leaders" of the CDIN, as the page says. Phoui is tagged.
- cal.1960-01-02.laos-18 (censorship). Split under R17. The censorship is "By Jan. 2": the dispatches handed in on Saturday, Jan. 2, were already censored. The Information Ministry official's statement of its purpose is a separate act, now cal.1960-01-03.laos-14, "By Jan. 3". The page says "the filing of" such reports; the line now says so.
- New, cal.1960-01-03.laos-15: troops patrol Vientiane and guard all major installations, the cable and wireless offices among them, from the same dispatch. The reader passed this over without a word. It is a condition the paper reports on its day, so it opens "As the *New York Times* reports it".
- cal.1960-01-03.laos-12 (*Nhan Dan*). Holds. The *Washington Post*'s words are "will expand and prolong the civil war", not "widen". The *Post*'s account is now in the line as the *Post*'s, and its cite names the last sentence. The Check now asks whether the two papers report one article.
- cal.1960-01-03.laos-13 (*Le Monde*'s "Bulletin de l'étranger", Jan. 3–4, file p. 6 of 7000005). Holds in substance. The reader had Khamphan Panya as "the CDIN's chief driver" beside Phoumi. The page makes Phoumi, with Khamphan Panya, the chief mover. Corrected. The underlined close is added: the same policy under Khamphan, August 1958 to December 1959, chiefly strengthened the Pathet Lao and drew pressure from Hanoi and Peking. The issue is dated Jan. 3–4 and carries the dispatch of Jan. 2 that says "ce matin", so it may have come out on Jan. 2. The Check says so, and the date stays Jan. 3, the issue's first day.
- cal.1960-01-02.laos-19 (the AFP and AP dispatch of Jan. 2, *Le Monde*, Jan. 3–4, file p. 7). Split under R17. The four generals' communiqué of "vendredi" is a separate act, now cal.1960-01-01.laos-10. That entry carries the reader's Check against *Le Monde* of Jan. 2 (file p. 5), which gives a communiqué signed Phoumi on the evening of Thursday, Dec. 31. If they are one, it is of Dec. 31 and falls out of the span. The dispatch's line keeps the calm, the soldiers, the expected government and the turn back to militant anticommunism. Phoumi is no longer in that line, so his tag moves to laos-10.
- cal.1960-01-05.laos-15 (Engers's memorandum of Jan. 5). See "The memorandum of Jan. 5" below.
- cal.1960-01-06.laos-13 (the *New York Times* editorial, file p. 4 of 7000006). Holds. "Further" Communist assaults, and the Communist bloc's support "through North Vietnam", as the page has them.
- cal.1960-01-18.laos-6. Struck as Y6's duplicate (above).
- New, cal.1960-01-27.africa-2 and cal.1960-01-27.south-asia-2: the headings "Soviet Article Hails African Conference" (item 012658, file p. 7 of 7000020) and "India Celebrates National Day" (item 012654, file p. 8), in Xinhua's bulletin of Jan. 27. Their text is on pages not in the file. The reader left them out for that reason. It is not a ground under R18: each heading reports a dated event. Each line says it rests on the heading alone, and a Check asks for the text. R18a does not apply: these pages are an archive's copy, not the owner's clipping.

## The other ops

- The `check` on cal.1960-01-01.laos-2 holds. The page reads "ce matin" in a dispatch of Jan. 2. The cite is now *Le Monde* of Jan. 3–4, and the general is named Sounthone Pathammavong, as the page gives him.
- The `check` on cal.1960-01-01.laos-5 holds. The *Lao Presse* of Dec. 30, at A-3 (file p. 11), gives the plenary meeting of the Plan's Permanent Committee on Dec. 26, 1959, under Somsanith, and says Heurtematte answered Somsanith with the U.N.'s aims and means. The reader called the paper an enclosure of the Jan. 1 letter; it is in Engers's file of Jan. 5. Corrected. The Check now says the meeting was before the span.
- The `edit` of cal.1960-01-07.laos-15 (base 9ad1f8ae) holds. The FBIS item is of Dec. 31, 1959, and the spokesman condemns the CDIN's acts as well as urging respect for the constitution, the King and the Assembly; that is added. The note now links the new entries for the editorial and for *Nhan Dan*. It settles the Check that the clippings wait for a reader.
- The add-words on cal.1960-01-21.china holds against the page (NCNA, Jan. 21, 1151 GMT, file p. 10). The page says Chen Yi "today reiterated" the Government's support. It does not say where he spoke. A `check` op now says so.
- New `check` on cal.1960-01-19.laos-2 (*U.S. News*): Xinhua quotes the article on Parsons's conferences in London and Paris and on the planning for an Anglo-American police force. That entry's line has neither. A reader should look at the article itself (file p. 7 of 7000014), which I did not read.
- New `names` ops: Engers is now tagged (`name:j-f-engers`) on the eleven tree entries whose line names him (Jan. 4, 7, 15 (two), 21, 22, 27, 29 (two); Feb. 2 (two)). Four of them still carry "Check: Engers has no name entry". An additive op cannot take a Check out; the session should take those out by an edit.

## The memorandum of Jan. 5

The brief asks whether it is an entry, or belongs in the gloss of an entry it comments on (R19b). It is an entry. R19b is for what a source says of an event later. This memorandum was written at the time, so it is the day's record (R19b, last sentence). It is not a bare covering note under R18: it picks out two items and calls Lacouture's article "excellent". The Y5 audit held Engers's memoranda of Jan. 7 and Jan. 21 the same way. The two items it names are acts of December 1959. Ruling 121 keeps them out and asks that each be named in the entry that recounts it. This memorandum is that entry, so the line now names the Xinhua dispatch of Dec. 25 and Heurtematte's disclosure. The note gives each item's substance. Heurtematte is tagged.

## The items left out as before the span

- The footnote on the two Chinas (7000019 p. 14, the note to para. 56): Souvanna Phouma's visit to Peking in August 1956, and the Phoui government's agreement late in 1958 to a Consulate General of the Republic of China. These are acts before the span (R1, ruling 121). Ruling 121 asks that each be named in the entry that recounts it. That entry is Engers's Note, cal.1960-01-27.laos-4, so the held add-words names both.
- Annex I of 7000015, the Lao request no. 326/PC, dated Dec. 30, 1959. The reader called it a December act. The tree already holds it as cal.1960-01-05.laos-13, "By Jan. 5". Heurtematte's report says the negotiations ended about Jan. 5 and the request was antedated to Dec. 30. So it is no December act, and R43 puts it in that entry. An add-words now cites the clean copy (file pp. 55–59) for what the line lacks: the thirty experts listed post by post, and the request that Heurtematte press it on U.N. Technical Assistance and the agencies.
- The Xinhua dispatch of Dec. 25, 1959 (7000005 p. 9) and Lacouture's article of Dec. 31, 1959 (p. 8). These are acts of December, so R1 and ruling 121 keep them out. Each is now named in the Jan. 5 memorandum's entry (above).
- The *New York Times* of Jan. 1 (7000002 p. 3), *Le Monde* of Dec. 30 and Jan. 2 (7000005 pp. 4–5), the *Lao Presse* of Dec. 21 and Dec. 30 (pp. 10–13), and the FBIS item of Dec. 31 (7000006 p. 5). Every act in them is of December 1959 or earlier. They stay out.

## The people rows

The reader added `j-f-engers: {name: J. F. Engers}` and `jean-lacouture: {name: Jean Lacouture}` at the end of `sources/people.yaml`. Both follow R20 and the register's form. Each is a name in full as the record writes it, in its own order. Each key is that name, lowercased and joined with hyphens. Neither name is held by another source. The memorandum is signed "J.F. Engers". The Y6 audit's list of cards owed calls him "G. Engers"; that is a slip, and the cards should read J. F. Engers. Lacouture is cited on several works' cards (*Vietnam: Between Two Truces*, *Ho Chi Minh*), but he has no name entry, so the new key is the first. Neither row needs `apart:`.

## The held ops

Y6 had not merged when the rest of this audit was done, so these waited in the held file. They are now in the patch (see "Merge"). I tested each against its page:

- cal.1960-01-20.china-foreign-2: replaces two of the reader's held ops. The reader's op on Y5's U.S. News entry (cal.1960-01-19.laos-2) put Xinhua's account into the line of the magazine's own entry. That account is Xinhua's report, so it now goes on Xinhua's entry: the police-force planning, the Commonwealth consultation and the French offer, which Y6's line lacks. Parsons is already in Y6's line. A `check` on the U.S. News entry flags the gap (above).
- cal.1960-01-27.laos-4: two ops in place of one. Paras. 52–55 and the footnote go after Y5's last sentence, before Y6's paras. 54–79. Paras. 75–78 go at the end. The reader's para. 56 is Y6's, so it is out. Added from the page: the party system "in its infancy", the rise of de Gaulle, "Laos is too important to leave to the Laotians", and para. 77–78's call for moderation and for restraint on SEATO.
- cal.1960-01-28.laos-5: the reader had "the isolation of provincial chiefs" as the worst ill. The page names boredom ("l'ennui"), born of solitude. Corrected. The four arguments for Route 9 check against file pp. 12–13. Added: the political current against infiltration near the demarcation line, and the road from Paksé to Muong Phine. Y6 already has the credits, the visits to Vientiane and the roads' list, so those are out.
- cal.1960-01-23.laos-11: the page says a session lasts "4 mois minimum" and no more than twice that, not "three to four months". Trainees come to the centre every week or fortnight for half a week or a week. Corrected. The cite now gives both copies (file pp. 36–39 and 62–65).
- cal.1960-01-23.laos-12: the two-year plan is the work plan of each provincial centre, a first stage, not the whole programme. Corrected. The rest checks against paras. 32–49 (file pp. 51–53).
- cal.1960-01-18.laos-5 (Y6's): an edit, `kind: correct`, sets `when` to "By Jan. 18" (R15a), the note naming the page.

## The day's order (R25c)

I read each day the patch touches. Jan. 1: the communiqué signed Phoumi (laos-10) and the tree's communiqué no. 3 (laos-3): the pages give no order. Jan. 2: the censorship and the dispatch of Jan. 2: no order. Jan. 3: Phoumi's interview, the Information official, the troops, *Nhan Dan* and *Le Monde*'s bulletin: the pages give no order. Jan. 5 and Jan. 6: no pair the pages order. Jan. 27: the two headings: none. No `follows` link is written.

## Waiting for a Sonnet reader

I made no first reading of these.

- The *Lao Presse* of Jan. 12, page A-3, the end of "Échos sportifs". No file the reader read holds it: 7000011 stops at A-2 (file p. 16), which ends "Suite page A-3". Files 7000022 to 7000053 were not searched for it.
- The text of the Xinhua items 012658 and 012654 of Jan. 27 (the pages after file pp. 7 and 8 of 7000020 are not in the file).
- *U.S. News & World Report*, Jan. 25, 1960 (file p. 7 of 7000014): whether it has Parsons's conferences and the police-force planning.
- Files 7000022 to 7000053, and boxes 552–554 and 559, as the Y5 and Y6 audits list them.

## Cards owed

Each is cited as a plain link. One card each:

- J. F. Engers to Dag Hammarskjöld, interoffice memorandum, "Laos," Jan. 5, 1960, with clippings and typed copies (Hammarskjöld papers, HS L 179:88, Royal Library, Stockholm) (7000005).
- J. F. Engers to Dag Hammarskjöld, interoffice memorandum, "Laos," Jan. 7, 1960, with clippings (Hammarskjöld papers, HS L 179:88, Royal Library, Stockholm) (7000006).
- Clippings of the *New York Times*, Jan. 1 and Jan. 4, 1960 (Hammarskjöld papers, HS L 179:88, Royal Library, Stockholm) (7000002).

## Merge

- Y5 is merged. Y6 merges next, then Y8.
- Y6 merged at b6ab5af9 ("Merge 2026-12-10-small-readings-y6"). After it, I moved the held ops into the patch, with the base of the one edit fresh from `./bib show`. I deleted `inbox/held/2026-12-10-small-readings-y8-held.yaml`. `./bib patch-check` then gave 0 errors.
- Ops with a base: the edit of cal.1960-01-07.laos-15, base 9ad1f8ae, and the edit of cal.1960-01-18.laos-5, base 50fc8d6a. That edit keeps the note's "Check: the official's name", adds a sentence giving the day from the NCNA text, and adds "Check: the day he spoke."
- One warning is left besides the day notices: the edit of cal.1960-01-07.laos-15 sets only `n`. It rewrites the clippings' sentence and drops a Check it settles, so it must be an edit.
- The ledger: the claim on cal.1960-01-18.laos-6 is released. New claims: cal.1960-01-01.laos-10, cal.1960-01-03.laos-14, cal.1960-01-03.laos-15, cal.1960-01-27.africa-2, cal.1960-01-27.south-asia-2.
- The duplicate flags at the merge are all distinct acts: `--take keep`.
