# FRUS entries of July 9–15, 1960: audit of the style redraft

Written for the owner. It follows your request of Nov. 29, 2026: "The style of these entries seems to depart from the calendar norm. Could you assign an agent to audit and redraft these against a prior and/or post-July batch of comparables?" The redraft's own note is `notes/leftovers/frus-1960-07b-style.md`. I corrected the patch in place: `inbox/2026-11-29-frus-1960-07b-style.yaml`. It is not merged.

## The counts

- The list holds 175 entries. I read each one as it stands in the tree, beside the redraft's edit where there was one.
- The redraft had 125 edits. I checked all 125 against the old lines. I checked the lines whose meaning a clipped phrase could change against their FRUS documents (docs. 109, 111, 120, 123 and 127 of volume XIV; doc. 557 of volume VI; the Macmillan letter, doc. 580 of the volume III supplement, and doc. 257 of volume III).
- I kept 113 of the redraft's edits as they were, apart from the form of the FRUS link.
- I changed 12 of the redraft's edits: 8 lines (`c`) and 5 notes, one edit having both. They are described below.
- I struck none of the redraft's edits.
- I added 50 edits, one for each entry the redraft had left alone. 48 of them change only the form of the FRUS link. 2 of them also take a classification or an archive file out of the line.
- The patch now has 175 edits, all `kind: reword`. None is `kind: correct`: no document showed a line wrong.
- Every edit's base is the entry's rev in the tree today. `./bib patch-check` shows 0 errors. Its 99 warnings all say that an edit "sets only n". Those edits reformat the note; they do not add to it, so additive ops do not fit them.

## The FRUS link

- Across the calendar, a cite of one FRUS document is usually linked whole: "[FRUS 1958–60, XIV, doc. 127](…)". I count 2,199 such cites.
- Where one cite names several documents, the cite is plain and each number is linked: "FRUS 1958–60, XII, docs. [297](…), [298](…)".
- The other form, a cite of one document with only its number linked, occurs 805 times. 249 of those were in these 175 notes.
- I put all 249 in the whole-link form. That includes the FRUS cites inside "To check:" and "Check:" sentences, and two bare cites of another document in a parenthetical ("[doc. 566](…)"), which now match the "[doc. 324](…)" form already in `cal.1960-07-11.korea`.
- The comparables are mixed: 46 of the 82 notes link a single cite whole, 25 link the number only, and 16 cite several documents. The redraft's note gave 39 and 28, and left the form alone. The calendar at large is not mixed in the same way, so I followed the larger practice, as the brief asked.

## The norm, where I found it different from the redraft's note

- Points 1 to 4 of the redraft's note hold against the comparables: short lines, the place or the sender and receiver first, articles and verbs dropped, a telegram given by sender, receiver and number.
- Point 6 says no comparable puts an archive file in a parenthetical. One does: `cal.1960-07-10.cuba` gives "the Embassy's reports, Central Files, 737.00/7–1060" in its parenthetical. The general point holds: classification markings appear in no comparable's note.
- Point 7, where "Check:" goes. 23 comparables have a "Check:". In 10 it comes straight after the record, in 9 it comes last, and 4 have one in each place. The redraft followed CLAUDE.md and put it last. I kept that.
- The redraft did not mention one point of order. Two notes had "See" or "To check:" out of order, and one more had "Check:" before "To check:". I fixed those three (below).

## The redraft's lines I changed

- `cal.1960-07-09.testing-2`. The redraft wrote "If they do, an offer to open its seismic research devices ...". "Its" no longer had a subject. It now reads "If they reject it, the United States to offer to open its seismic research devices ...". The redraft's "essential to an agreement on stopping tests, and a moratorium" now reads "essential to an agreement on stopping tests and to a moratorium", as the letter puts it.
- `cal.1960-07-09.testing-2` keeps its last sentence, on who drafted and approved the letter. The comparables keep drafting out of the line. Here the sentence records Herter's and Goodpaster's approval, which is their act, and they are tagged for it. It also carries its own cut, `{2}`, in the claim map. So I left it.
- `cal.1960-07-09.congo`. The redraft wrote "fast, strong action risks making matters boil over". Timberlake's telegram puts it as a condition ("would be likely"). It is back to "would risk".
- `cal.1960-07-14.congo-16`. The redraft wrote "boo them violently coming down the ramp", which reads as if the crowd came down the ramp. It is back to "as they come down the ramp".
- `cal.1960-07-12.cuba-4`. The redraft wrote "not remitted to the Cubans, who face a fine". The document does not say the Cubans face the fine; its "they" is unclear. The line now keeps the document's "they".
- `cal.1960-07-09.latin-america`. The redraft dropped "with" from "with Chilean reconstruction ... a separate piece", which made the sentence a list. "With" is back.
- `cal.1960-07-15.congo-5`. The redraft dropped "He" from "He hands over the text", so the sentence followed "First UN groups begin to arrive" with no subject. "He" is back.
- `cal.1960-07-11.cuba-2`. "Week's cut" is back to "The week's cut".
- `cal.1960-07-13.cuba-3`. "Motive may be" is back to "A motive may be": the telegram offers it as one motive among others.

## The redraft's notes I changed, besides the link

- `cal.1960-07-12.congo-7`: a stray space before a semicolon.
- `cal.1960-07-14.congo-16`: the redraft had moved "See" after "Check:". It is back before "Names:".
- `cal.1960-07-15.cuba`: "Top Secret" was still in the parenthetical. It is out.
- `cal.1960-07-13.south-asia`: "To check:" stood after "See". It now comes before it.
- `cal.1960-06-13.south-asia`: "Check:" stood before "To check:". The archive file was in the parenthetical, and the "To check:" sentence lacked it. The file is now in "To check:", and "Check:" comes last.

## The entries the redraft left alone that I changed

- `cal.1960-07-15.latin-america`: the line named the archive file ("Department of State Central Files"). The file is in the note already, so it is out of the line.
- `cal.1960-07-15.europe-and-the-alliance-britain`: the line gave the classification ("Top Secret, Presidential Handling"). It is out of the line. It now stands in the note's parenthetical, because the text is not declassified, and the marking is the only thing the volume tells of the telegram. This is the one note in the 175 that keeps a classification.
- The other 48 change only the FRUS link.

## Checked and kept

- I compared every redrafted line with its old line for numbers, dates and capitalized names. Nothing is lost beyond articles and pronouns, apart from the places listed above.
- The two lines with cuts, `cal.1960-07-09.testing-2` and `cal.1960-07-06.cuba-3`, keep their cuts on the same parts, and their claim maps still match their notes.
- The redraft's three checks against the documents hold: `cal.1960-07-13.congo-11` (doc. 120: Brussels, with Bunche, is making the estimate), `cal.1960-07-12.congo-3` (doc. 118) and `cal.1960-07-14.congo` (doc. 124). So do `cal.1960-07-10.congo-3` (doc. 111) and `cal.1960-07-13.congo-14` (doc. 123).
- Four edits list in `settles:` the "Check:" sentence they reword. The words of each Check are unchanged, except that a FRUS cite inside it now has the whole-link form, or the sentence has moved. They are `cal.1960-07-12.congo-3`, `cal.1960-07-14.congo-4`, `cal.1960-07-14.congo-16` and `cal.1960-06-13.south-asia`.

## Left as they were, for you to see

- `cal.1960-07-14.congo-4` has a "Check:" that names a later entry, `cal.1960-07-15.congo-2`. A note points back, not forward. The Check is about the day, so I left it.
- `cal.1960-07-13.south-asia` names Menon under "Names:", but its line does not name him. This is older than the redraft, and it is a naming question, not a style one.
- I did not check the date, time and place fields. The brief did not ask for that.

## Disregarded under R0

Nothing in the brief narrowed what is an entry. I added no entries and struck none.
