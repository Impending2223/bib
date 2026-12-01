# The FRUS entries of July 16–21, 1960: audit of the style redraft

Written for the owner. It answers your request of Nov. 29, 2026: "The style of these entries seems to depart from the calendar norm. Could you assign an agent to audit and redraft these against a prior and/or post-July batch of comparables?" The redraft's own note is `notes/leftovers/frus-1960-07c-style.md`. I corrected three points of its account there, marked "corrected by the audit" or "added by the audit". I corrected the patch in place: `inbox/2026-11-29-frus-1960-07c-style.yaml`. It is not merged, built or committed.

## The counts

- The list holds 210 entries. I read each one as it stands in the tree, beside the redraft's edit where there was one.
- The redraft had 138 edits. I checked every one against the line it replaces.
- I kept 103 of the redraft's edits as they were, apart from the form of the FRUS link.
- I changed 35 of the redraft's edits: 6 lines (`c`) and 30 notes, one edit having both. They are listed below.
- I struck none of the redraft's edits.
- I added 72 edits, one for each entry the redraft had left alone. Each changes only the form of the FRUS link. Their lines already met the norm.
- The patch now has 210 edits, all `kind: reword`. None is `kind: correct`: no document showed a line wrong.
- Every base is the entry's rev in the tree today. The redraft was written after the merge with main and after the ten notes were settled by hand, and none of those ten entries is on this list, so no base had gone stale. I wrote each base again from the tree all the same.
- `./bib patch-check` shows 0 errors. Its 125 warnings all say that an edit "sets only n". Those edits change the form of a citation, so they cannot be written as additions.

## The norm, where I found it different from the redraft's note

- The FRUS link. The redraft's note said the link goes on the number. Across the calendar a cite of one document is linked whole, "[FRUS 1958–60, XIV, doc. 127](…)": I count 2,022 such cites in the tree, against 1,024 cites that link only the number of one document. Only the numbers are linked where one cite names several documents, "FRUS 1958–60, XII, docs. [297](…), [298](…)". I put all 210 notes in that form. That includes the cites inside "To check:" and "Check:" sentences.
- "Cited by" and "The order:". The comparables name a document again without a link when the note has linked it already (`cal.1960-08-15.laos-7`, `cal.1960-08-15.laos-2`). The calendar does the same in most places (106 against 53). Where the document is not linked earlier in the note, its cite is linked (`cal.1960-06-30.congo`). The redraft unlinked two cites of FRUS III, doc. 108 in "The order:" sentences where nothing earlier in the note linked it (`cal.1960-07-19.congo-5`, `cal.1960-07-19.latin-america`). Both are linked again.
- "To check: telegram …" in lower case and without the year. Four of the five comparables that give an unread telegram write it so (`cal.1960-08-15.laos-7`, `cal.1960-08-14.laos`, `cal.1960-07-11.cuba`, `cal.1960-07-09.cuba-4`). The July 1–8 audit used the same form in 32 places. The July 9–15 audit used the other form ("Telegram 81 from Saigon, July 9, 1960") in 29 places, and ruling 111 does not settle the point. I kept the redraft's form, because the comparables show it. The redraft had applied it only to telegrams. I applied it to the other unread papers too ("despatch", "memorandum", "memoranda") and to the two entries of January 1961, whose year is the entry's own.
- Archive files. Ruling 111 takes a file out of the first cite and puts it behind "To check:" when a FRUS note cites a document that FRUS does not print. Only the file of the printed document itself leaves the note. The redraft dropped the file of an unprinted document in ten notes without putting it behind "To check:". In four more it kept the file but dropped its folder. All fourteen are restored (below).
- The order of the note's parts. The redraft's note gave "See" before "To check:". The comparables, CLAUDE.md and the reader's brief (R26) put "To check:" first. The redraft's patch already followed that order; only its note was wrong. I corrected the note.
- The place and the hour at the head of a line. About a dozen of the 82 comparables open with a place, and one with an hour. The redraft added none, and I added none. Lines that already opened so were left as they were.
- Length. The lines now have a median of 214 characters. 60 are over 400 characters and 15 over 800. The comparables' median is about 195. Ruling 112 keeps every fact, so I cut no facts to shorten them.
- The redraft's other points hold: the actor first, then "to" the other party, then a colon; articles and verbs dropped; a telegram given by its sender and number; no classification, drafting or distribution in the note.

## The redraft's lines I changed

- `cal.1960-07-16.vietnam-saigon`. The redraft wrote that Durbrow "will study the plan". Telegram 156 (FRUS I, doc. 180) says he agreed to study it. The line again says "agrees to study".
- `cal.1960-07-18.vietnam-saigon`. The redraft wrote that the Thuận talk "changes his recommendation". The telegram says the talk requires some change in it. The line again says "calls for a change in".
- `cal.1960-07-19.congo-3`. The redraft wrote that the fate of the bases "is settled later". It was still to be settled. The line again says "is to be settled later".
- `cal.1960-07-21.cuba-2`. The redraft wrote "Raúl Castro reached Moscow July 17, to Cairo July 22". That could be read as his reaching Cairo. FRUS V, doc. 131 says he was due to go there. The line now says "is to go to Cairo July 22". The redraft also wrote "Bonsal:", as if Bonsal spoke at the meeting. FRUS VI, doc. 561 has Dulles give Bonsal's view. The line again says "Bonsal thinks".
- `cal.1960-07-19.europe-and-the-alliance-turkey`. The redraft dropped "will be" from the estimate's forecast of Gürsel, so the line read as a present fact. "Will be" is back.
- `cal.1960-07-19.congo`. "Herter: wants" is now "Herter wants".

## The redraft's notes I changed, besides the link

- File of an unprinted document restored behind "To check:", from the FRUS note that cites it: `cal.1960-07-19.yugoslavia-2` (O'Shaughnessy's memorandum, FRUS X, pt. 2, doc. 164 n.1), `cal.1960-09-19.yugoslavia` (the Tito visit's papers, X, pt. 2, doc. 169), `cal.1960-10-04.europe-and-the-alliance-2` (the briefing memoranda, IX, doc. 329), `cal.1960-07-25.middle-east` (the NSC record of July 25, XII, doc. 295), `cal.1960-07-25.philippines` (Areeda to Mann, XV, doc. 453 n.5), `cal.1960-06-28.china-2` (the Policy Planning memorandum and its other copy, XIX, doc. 341 n.1), `cal.1960-07-01.china` (Bowles's letter, XIX, doc. 342 n.1; the note's Check names its file number, which the redraft had dropped), `cal.1960-07-22.korea` (McConaughy's letter, XVIII, doc. 326 n.1), `cal.1960-06.malaya` (XIX, doc. 341 n.2), `cal.1960-09-12.korea` (telegram 327, XVIII, doc. 327).
- A file's folder restored: `cal.1960-09-01.korea` ("K1.5 The House of Representatives"), `cal.1960-07-20.congo-8` ("OCB Preliminary Notes"), `cal.1960-07-11.transition-and-staff-nsc` ("NSC 5809 Series"), `cal.1961-01-10.africa` ("NSC 6106").
- `cal.1960-07-21.congo-5`. The redraft took out "approved by Merchant". That was the only place the entry named Merchant, who stays in "Names:" and the tags. The note keeps "(approved by Merchant)".
- `cal.1960-07-15.testing` and `cal.1960-07-19.europe-and-the-alliance-turkey`. The redraft left part of the printed document's own file in the parenthetical ("NARA, RG 59"; "INR–NIE Files"). Both are out, as in the other notes.
- `cal.1960-07-21.europe-and-the-alliance`. "The source text of" names doc. 189 again without a link, as "cited by" does.
- `cal.1960-07-19.defense` and `cal.1960-07-21.testing-2`. Two bare references to other documents ("doc. 108"; "doc. XIV/142", that is, FRUS XIV, doc. 142) are now linked cites. The second is inside a "Check:", so the edit lists that Check in `settles:`. The Check's words are otherwise the same.
- The "To check:" form made the same, as set out above, in twelve notes: `cal.1960-06-17.middle-east`, `cal.1960-07-06.middle-east-3`, `cal.1960-07-21.europe-and-the-alliance`, `cal.1960-10-04.europe-and-the-alliance-2`, `cal.1960-10-04.europe-and-the-alliance-3`, `cal.1960-07-19.congo-6`, `cal.1960-07-20.congo-9`, `cal.1960-07-11.transition-and-staff-nsc`, `cal.1960-07-18.transition-and-staff-nsc`, `cal.1960-07-14.latin-america-peru-2`, `cal.1961-01-10.africa`, `cal.1961-01-09.philippines`.

## Checked and kept

- The one wording the redraft settled from a document holds: FRUS XIV, doc. 142 has Herter say the line to take is that the United States has no authority over commercial airlines (`cal.1960-07-21.congo-4`). So does its reading of doc. 329: Guinea did not accept, and no release was issued (`cal.1960-07-21.africa`).
- I read the passages of FRUS I, doc. 180; III, doc. 108; V, doc. 131; VI, doc. 561; and the notes of X, pt. 2, docs. 164 and 169; IX, doc. 329; XII, doc. 295; XV, doc. 453; XVIII, docs. 326 and 327; and XIX, docs. 341 and 342, where an edit's sense or a dropped file turned on them. Doc. 108 bears the redraft's "might ask … and say so before Congress returns".
- I compared every redrafted line with its old line for numbers, dates, names and quotations. Beyond the six lines above, nothing is lost but articles, pronouns and verbs the line does without.
- I checked every person in "Names:" against the line. Only `cal.1960-07-21.congo-5` had lost its basis (above). The other names not spelled out in their lines were so before the redraft (a short form, as "Diệm", or a title, as "the Secretary-General").
- One entry has cuts and a claim map, `cal.1960-07-25.transition-and-staff-nsc`. Its cuts {1} and {2} still close the same two parts, and its four rows name links the note still prints.
- Ruling 112 holds: no fact is cut to shorten a line.

## Left as they were, for you to see

- `cal.1960-07-19.congo-8` names Herter in "Names:" though its line does not name him. This is older than the redraft.
- `cal.1960-07-27.middle-east-2` and `cal.1960-08-08.korea` cite telegrams whose files FRUS gives, with no "To check:". This is older than the redraft, which did not touch them.
- I did not check the date, time and place fields. The brief did not ask for that.

## Disregarded under R0

Nothing. Neither the brief nor the instructions that came with it narrowed what is an entry. I added no entries and struck none.
