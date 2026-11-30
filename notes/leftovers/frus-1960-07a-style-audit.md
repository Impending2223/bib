# The July 1–8, 1960 FRUS entries (first half): audit of the style redraft

The owner asked (Nov. 29, 2026) for these entries to be audited and redrafted against comparable entries. A first agent wrote the redraft, `inbox/2026-11-29-frus-1960-07a-style.yaml`, and its note, `notes/leftovers/frus-1960-07a-style.md`. This note reports the audit of that work. I corrected the patch in place. It was not merged.

## Counts

The redraft had 96 edits. I checked each one against the line it replaces. I kept 81 as written. I changed 14. I struck 1. I added 33 edits to entries the redraft had left alone. The patch now has 128 edits. The other 66 of the 194 entries are unchanged.

Every edit has a fresh base from the tree. `./bib patch-check` shows 0 errors and 36 warnings. Each warning says only that an edit sets the note alone. Those edits move a file locator or change a citation's form, so they cannot be written as additions.

## The norm, where it differs from the redraft's account

I read the 82 comparables again and counted the calendar as a whole.

The FRUS citation. The redraft said two link forms stand side by side. Across the calendar they do not. A single document's citation is linked whole, "[FRUS 1958–60, XIV, doc. 127](…)", in about 2,200 places. Only the numbers are linked where one citation names several documents, "FRUS 1958–60, XII, docs. [297](…), [298](…)", in about 490 citations. The comparables look split because many of them cite several documents at once. A few comparables link only the number of a single document (`cal.1960-06-11.europe-and-the-alliance-turkey`, `cal.1960-08-04.middle-east`, `cal.1960-08-16.laos`). Those depart from the calendar's form; they are not a second norm.

The "cited by" form. When the document is already linked earlier in the note, "cited by" names it without a link and without a comma before the footnote: "(cited by FRUS 1958–60, XVI, doc. 366 n.3)" (`cal.1960-08-15.laos-7`, `cal.1960-07-11.cuba`). When the document is not linked elsewhere in the note, its number is linked (`cal.1960-06-30.congo`).

A section of a document. A comma comes before a section or paragraph sign: "doc. 327, §4" (`cal.1960-07-04.soviet-union`), "doc. 231, par. 4" (`cal.1960-06-22.cuba`, `cal.1960-08-18.cuba`). A footnote takes no comma: "doc. 366 n.3".

The place at the head of a line. The redraft said an event outside Washington opens with its place. About a dozen of the 82 comparables do so. They are mostly scenes: a riot, a rally, a conference, a meeting abroad (`cal.1960-06-15.japan-and-korea`, `cal.1960-06-27.testing`, `cal.1960-07-10.cuba`, `cal.1960-08-28.cuba`). Many other comparables abroad name the place inside the line ("Eisenhower in Taipei", "Khrushchev, in Moscow"). So it is a common way to open, not a rule.

The hour at the head of a line. The redraft said a line opens with the hour where the document gives one. Only one comparable does that (`cal.1960-08-15.laos-6`, "Vientiane, 8 p.m."), and one opens "The afternoon." (`cal.1960-08-13.laos-2`). Most comparables with an hour keep it in the `time` field and in the note's description of the document (`cal.1960-06-16.japan-and-korea-treaty`, `cal.1960-07-06.defense`, `cal.1960-08-18.cuba`). Some give it inside the line (`cal.1960-07-13.congo`, `cal.1960-08-14.laos`). I added no hours to lines.

Length. The median line in the batch, 29 words, matches the comparables' 29.5. The long lines are the difference. In the batch 36 of 194 lines run over 80 words. In the comparables 3 of 82 do. The long comparables are meeting records written as the speaker's name, a colon, and short points (`cal.1960-07-15.congo-lumumba`, `cal.1960-07-06.defense`). I did not cut facts to make lines shorter. I took out verbs and articles where the line still reads.

The redraft was right on the other points: who acts first, then "to" whom, then a colon; a telegram given by its sender and number; the order of the note's parts; and a record cited in a FRUS footnote put behind "To check:" with "(cited by ...)".

## The redraft's edits I changed

- `cal.1960-06-04.europe-and-the-alliance`: the redraft turned Topol 2401 into an order ("keep ... drop it"). The footnote says the Department preferred to keep the reference and would agree to drop it. The line now reads "would keep ..., but drop it if France still strongly objects."
- `cal.1960-07-07.latin-america-5`: "have felt" put back to "have come to feel". The first is a different claim.
- `cal.1960-07-03.middle-east-3`: the document says the Bloc pressed Yemen to accept offers "including takeover of the entire U.S. program." Both the old line and the redraft left it unclear whose program was offered. The line now says "including a takeover of the whole U.S. program."
- `cal.1960-06-20.latin-america`: the redraft named the record behind "To check:" as the record of a talk. The footnote gives only a file number. The note now names only the file.
- `cal.1960-06-24.middle-east-2`: the record behind "To check:" is Lay's memorandum sending the Joint Chiefs' views, not the Chiefs' own memorandum. Corrected from doc. 291 n.4.
- `cal.1960-07-03.middle-east-2`: "telegram 24" made "telegram 24 from Tehran". The Department's telegram to Tehran has the same number.
- `cal.1960-07-05.soviet-union-7`, `cal.1960-06-30.middle-east-2`, `cal.1960-07-04.middle-east-3`: two citations to one FRUS volume put into the "docs." form.
- `cal.1960-07-06.soviet-union`, `cal.1960-07-08.soviet-union-2`: the comma before "§" put back.
- `cal.1960-07-06.testing-6`, `cal.1960-07-01.latin-america-5`, `cal.1960-07-04.europe-and-the-alliance-4`: "cited by" put in the calendar's form.

## The redraft's edit I struck

- `cal.1960-07-02.congo-3`: the redraft made the line "Nkrumah to Hare: ...". The entry records Nkrumah's sending of his people to Léopoldville, by July 2. His telling Hare of it is the conversation of July 2, which is its own entry (`cal.1960-07-02.africa-7`). The line stays as it was.

## The edits I added

- Citation form only, in 15 notes: "cited by" without a link or comma where the document is linked earlier; two citations to one volume put into the "docs." form (`cal.1960-06-27.middle-east-2`, `cal.1960-07-08.berlin-and-vienna`); ", and n." made " and n." (`cal.1960-07-13.soviet-union-3`).
- A file locator moved behind "To check:" in 2 notes, where a FRUS footnote cites a memorandum that is not the printed document: `cal.1960-07-05.latin-america-3` (Achilles to Smith, doc. ETA–34 n.3) and `cal.1960-07-06.latin-america-2` (Rubottom to Smith, doc. ETA–33 n.5).
- `cal.1960-07-15.europe-and-the-alliance`: the *Department of State Bulletin* written as its card.
- Lines clipped, in 15 long entries: verbs and articles dropped, "he says" clauses turned into the speaker's name and a colon. No number, name or month changed; `patch-check` holds them to that. They are `cal.1960-07-01.foreign-aid-2`, `cal.1960-07-01.europe-and-the-alliance-france-2`, `cal.1960-07-01.middle-east-2`, `cal.1960-07-01.middle-east-3`, `cal.1960-07-01.foreign-aid-3`, `cal.1960-07-03.south-asia-2`, `cal.1960-07-03.korea`, `cal.1960-07-03.congo`, `cal.1960-07-05.cuba-10`, `cal.1960-07-06.indonesia`, `cal.1960-07-06.latin-america`, `cal.1960-07-06.middle-east`, `cal.1960-07-06.comecon`, `cal.1960-07-07.latin-america-2`, `cal.1960-07-07.south-asia`. I checked the wording of the ones whose sense could shift against their documents (doc. 188 on de Gaulle; doc. 96 on the Indus talks).

## How I checked

I read the footnotes of 27 of the 55 FRUS documents the entries cite, and the passages of others that bear on edits whose sense could change (docs. 96, 188, 259, 297, 373). Every record the redraft put behind "To check:" in those 27 documents I matched to its footnote. I did not read every document whole.

## Left for a later pass

- Three works are written as text in notes, not as cards: Murphy's *Diplomat Among Warriors* (`cal.1960-07-03.congo`), Mayrzedt and Hummer's *20 Jahre* (`cal.1960-07-08.soviet-union`, `cal.1960-07-10.soviet-union`) and the *Current Digest of the Soviet Press* (`cal.1960-07-08.berlin-and-vienna`). None has a card yet. The reader's brief asks for cards (R53). Making them was outside this audit.
- `cal.1960-07-08.cuba` has cuts and a claim map. Its line is unchanged. Only its note's citation form changed, and the map's rows still name what the note prints.

## Disregarded under R0

Nothing in my brief narrowed what is an entry or let anything wait. I disregarded nothing.
