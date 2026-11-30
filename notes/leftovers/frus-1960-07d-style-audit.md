# FRUS entries of July 22–31, 1960: audit of the style redraft

Written for the owner. It follows your request of Nov. 29, 2026: "The style of these entries seems to depart from the calendar norm. Could you assign an agent to audit and redraft these against a prior and/or post-July batch of comparables?" The redraft's own note is `notes/leftovers/frus-1960-07d-style.md`. I corrected its patch in place: `inbox/2026-11-29-frus-1960-07d-style.yaml`. It is not merged.

## The counts

- The list holds 220 entries. I read each one as it stands in the tree, beside the redraft's edit where there was one.
- The redraft had 136 edits: 120 with a new line (`c`) and 16 with a new note (`n`) only. I compared every one with the line or note it replaces.
- I kept the wording of 114 of the redraft's 120 new lines. I changed 6 of them, because the new wording shifted a fact. They are listed below.
- I gave 2 of the redraft's note-only edits a clipped line as well (`cal.1960-07-28.defense`, `cal.1960-07-27.soviet-union`).
- I changed the note of all 136 of the redraft's edits. Every one needed the FRUS link in the calendar's form. Some also needed an archive file moved, or a fact put back.
- I struck none of the redraft's edits.
- I added 84 edits, one for each entry the redraft had left alone. All 84 put the FRUS link in the calendar's form. 2 of them also change the line (`cal.1960-07-27.congo-2`, `cal.1960-03-30.china-moscow-1960`).
- The patch now has 220 edits. 219 are `kind: reword`. 1 is `kind: correct`, the redraft's correction of `cal.1960-07-25.malaya-2`, which the document bears out.
- Every edit's base is the entry's rev in the tree today, after the merge with main and the ten notes settled by hand. `./bib patch-check` shows 0 errors. Its 96 warnings all say that an edit "sets only n". Those edits reformat the note; they add nothing, so additive ops do not fit them.
- No entry on the list has a cut (`{n}`) in its line or a claim map (`src`). None was added.

## The norm, where I found it different from the redraft's note

- The FRUS link. The redraft left the link as it found it, the number alone linked. Across the calendar a cite of one document is linked whole, "[FRUS 1958–60, XIV, doc. 127](…)", in about 2,200 places. The number alone is linked where one cite names several documents, "FRUS 1958–60, XII, docs. [297](…), [298](…)". The comparables look mixed because many of them cite several documents at once. I put 237 single cites in the whole form and 2 pairs in the several-documents form (`cal.1960-07-25.middle-east-2`, `cal.1960-07-29.europe-and-the-alliance-france`).
- The "cited by" form. Where the same document is already linked earlier in the note, "cited by" names it without a link: "(cited by FRUS 1958–60, XII, doc. 339 n.3)". This is ruling 111's form and the form of `cal.1960-08-15.laos-7` and `cal.1960-07-11.cuba`. 66 notes have it now. The July 9–15 audit linked these whole; I followed the ruling.
- A paragraph sign after a cite takes a comma: "doc. 30, ¶9", as in `cal.1960-07-04.soviet-union`. I added it in 3 notes.
- Archive files. The redraft said they stay in the note's parentheses. Ruling 111 puts a file that a FRUS footnote cites behind "To check:", with the record it holds: "To check: Telegram 51 from Jidda, July 25, 1960, Department of State, Central Files, 786A.00/7–2560 (cited by FRUS 1958–60, XII, doc. 339 n.3)." I moved the file in 47 notes. Where no "To check:" sentence named the record, I wrote one from the footnote (14 notes). In 3 notes the file was the source of the printed document itself, so I took it out: FRUS prints that document, and the comparables never give its file (`cal.1960-07-28.cuba`, `cal.1960-07-26.cuba`, `cal.1960-07-25.testing`).
- The order of the note's parts. The redraft gave it as the record, the works, "Check:" and "To check:", "Made public:", "See", "Names:". Ruling 111 and CLAUDE.md put "Check:" last. The 220 notes already put it last. In the comparables "To check:" always comes before "See", and "Made public:" comes before "To check:" in 3 of the 4 that have both. One note had "Names:" before "To check:" (`cal.1960-06-30.berlin-and-vienna`). I put it in order.
- Telegram numbers in the line. The redraft said a telegram's number stays out of the line. Only 5 of the 82 comparables give one. But the July 1–15 audits found the calendar gives a telegram by its sender and number, and a reword may not drop a number (R22). So the 48 lines that give a number keep it.
- Quotation marks. The redraft was right: the comparables quote with double marks. 21 comparables quote, none with single marks. One line the redraft left still had single marks (`cal.1960-07-27.congo-2`). It now has double marks.
- Drafting chains. The redraft took out who drafted, cleared and approved a telegram. That is right where the chain names no one the entry tags. In 4 notes it named the tagged person whose act the telegram is, and nothing else in the entry did. I put that much back: "(signed for Herter by Sisco)" in `cal.1960-07-22.middle-east-2`, "(approved by Herter)" in `cal.1960-07-23.berlin-and-vienna`, "(initialed by Herter)" in `cal.1960-07-28.middle-east`, "(approved by Parsons for Herter)" in `cal.1960-07-25.malaya-2`.
- The place at the head of a line. The redraft took the place word off the head of 89 lines. In 35 the place now stands inside the line. In the other 54 only the `place:` field names it, and the dateline prints it, so no fact is lost. About a dozen of the 82 comparables open with a place, mostly scenes. I left the redraft's choice.
- Length. 41 lines still run over 400 characters, against 5 of the 82 comparables. Most are records of a meeting or a long telegram, already clipped. A reword cannot drop facts to shorten them. I clipped two more lines that were still in full sentences.

## The redraft's lines I changed

- `cal.1960-07-25.middle-east-2`. The redraft dropped "he agrees" (Heath agreed that others should warn Faisal) and made Heath the one who holds Faisal's reforms window dressing. Doc. 339 n.3 gives that view to the contact. The line now keeps "he agrees" and gives the view to the contact.
- `cal.1960-07-29.middle-east`. The redraft made it unclear who was told to keep watch. Doc. 160 n.4 says Hammarskjöld told Cordier. The line now reads "Barco on the Arab-Israeli situation with Cordier, whom Hammarskjöld has told to keep a close watch on it."
- `cal.1960-07-23.congo-2`. The redraft turned "discourages an address to the Security Council" into "no address". Doc. 147 says Hammarskjöld discouraged it. The verbs are back.
- `cal.1960-07-23.united-nations-2`. "Will not talk" is back to "is not prepared to talk", as doc. 435 has it.
- `cal.1960-07-25.malaya-2`. After the corrected sentence about India, the next sentence began "It asks", which read as India asking. It now begins "The Department asks".
- `cal.1960-07-29.europe-and-the-alliance-france`. "Offers a council" is back to "offers a plan for a council", as doc. 120 has it.

## The redraft's notes I changed, besides the link and the files

- `cal.1960-07-24.europe-and-the-alliance-turkey-2`: "Limit Distribution" was still in the parenthesis. It is out.
- `cal.1960-07-25.transition-and-staff-nsc-2`: "drafted by Boggs July 28" is now "Boggs's memorandum of discussion, July 28", the form of `cal.1960-07-25.congo-6`.
- The 4 notes where a tagged person's act was put back, listed above.

## The edits I added, besides the link

- `cal.1960-07-27.congo-2`: double quotation marks.
- `cal.1960-03-30.china-moscow-1960`: the journal's name in italics, *Hongqi*.
- `cal.1960-06-29.latin-america`, `cal.1960-07-13.laos`, `cal.1960-07-23.congo-6`: the note lacked its closing full stop.
- Files moved behind "To check:" in the entries the redraft had left alone, as above.

## How I checked

- I compared every new line with its old line word by word. `patch-check` holds each reword to the same numbers, months and tagged names.
- I read the documents, or the footnotes, behind every edit whose sense a clipped phrase could change: FRUS 1958–60, XII, docs. 339 and 340; XIII, docs. 160 and 161; XIV, docs. 147, 148 and 151; II, docs. 142 and 435; VII, pt. 1, doc. 120; VII, pt. 2, doc. 381; VI, docs. 567 and 568; III, docs. 109 and 258; XV, doc. 263; I, doc. 182; and the supplement's DR–26, ETA–40, ETA–42, GT–29 and CR–24.
- The redraft's correction of `cal.1960-07-25.malaya-2` holds: telegram 94 says India has "not so far proposed" the item. So does its quotation in `cal.1960-07-26.cuba`: doc. 567 has "crossed one Rubicon".
- Every record I put behind "To check:" I took from its footnote, with the file the footnote gives.

## Left as they were, for you to see

- Some notes list under "Names:" a person the line does not name (`cal.1960-07-26.middle-east`, Herter; `cal.1960-07-25.middle-east-2`, Saud, who is "the King"). This is older than the redraft, and it is a naming question, not a style one.
- I did not check the date, time and place fields. The brief did not ask for that.

## Disregarded under R0

Nothing in the brief narrowed what is an entry or let anything wait. I disregarded nothing. I added no entries and struck none.
