# The July 1–8, 1960 FRUS entries (first half): style audit and redraft

The owner asked (Nov. 29, 2026) for an audit of these entries against comparable entries, and a redraft. The patch is `inbox/2026-11-29-frus-1960-07a-style.yaml`. It edits 96 of the 194 entries and leaves 98 as they were. It has no errors under `./bib patch-check`. It was not merged.

## The norm, as the comparables show it

The comparables are the 82 entries of June, July and August 1960 in `notes/frus-reading/1960-07-style-comparables.txt`. Where a point has several examples, I name a few.

A line opens with the one who acts, then "to" the one addressed, then a colon, then the gist. Examples: `cal.1960-08-04.middle-east` ("Herter to Ben Gurion: no Hawks."), `cal.1960-08-26.congo` ("Lodge from the UN: ..."), `cal.1960-08-18.congo` ("Twining for the Joint Chiefs to Gates: ...").

A telegram is given as its sender, the number, then a colon and its content. Examples: `cal.1960-07-11.cuba` ("Bonsal, telegram 153 from Havana: ..."), `cal.1960-08-15.laos-6` ("Vientiane, 8 p.m. Brown, telegram 294: ..."), `cal.1960-08-18.congo-lumumba`, `cal.1960-08-19.congo-lumumba`. Only one comparable opens with "The Department, telegram N, approves ..." (`cal.1960-08-15.laos-7`). In this batch 18 lines open that way, and 31 give a telegram or despatch.

An event outside Washington opens with its place, and with the hour where the document gives one. Examples: `cal.1960-06-24.latin-america` ("Caracas."), `cal.1960-06-27.testing` ("Geneva."), `cal.1960-06-22.cuba` ("Mexico City."), `cal.1960-08-15.laos-6` ("Vientiane, 8 p.m.").

The prose is clipped. After the colon come fragments joined by semicolons, with articles and verbs dropped. Examples: `cal.1960-08-04.middle-east`, `cal.1960-08-12.congo`, `cal.1960-08-25.congo`, `cal.1960-08-16.europe-and-the-alliance-2`. The median line is 29.5 words and the mean 35. The median of this batch was also 29.5 words, but its mean was 44, because a few long summaries ran in whole sentences.

The note opens with the FRUS document, with the document number linked. Two link forms occur in the comparables: the whole cite linked (42 of 82, for example `cal.1960-08-16.laos`) and only the number linked (37 of 82, for example `cal.1960-07-10.congo`). Both stand. A footnote is cited as "doc. 366 n.3", with no comma and no "and" before the note (`cal.1960-08-15.laos-7`; `cal.1960-07-13.congo-2`; `cal.1960-07-11.congo`). A parenthesis after the cite says what the document is, in a few words: "(Lodge's account to Herter, July 14, 9:05 a.m.)" in `cal.1960-07-13.congo`; "(the synopsis)" in `cal.1960-08-15.laos-3`.

A record in an archive that a FRUS footnote cites, and that nobody has read, goes behind "To check:" and ends "(cited by FRUS 1958–60, XVI, doc. 363)". Examples: `cal.1960-08-14.laos`, `cal.1960-08-15.laos-2`, `cal.1960-08-15.laos-7`, `cal.1960-07-09.cuba-3`, `cal.1960-07-09.cuba-4`, `cal.1960-07-10.cuba`, `cal.1960-07-11.cuba`. Twenty-one comparables carry a "(cited by" of this kind. Only one puts a file locator in the first parenthesis, and that one gives the document's own source line (`cal.1960-07-06.defense`: "Whitman File, Eisenhower Library"). In this batch 55 notes put a file locator in the first parenthesis.

The parts of the note come in one order: the record; the works read, with pinpoints; "Made public:"; "To check:"; "The order:" or "See"; "Names:"; "Check:". Examples: `cal.1960-08-26.congo-lumumba`, `cal.1960-08-25.congo`, `cal.1960-07-13.congo`, `cal.1960-07-10.congo`.

## What I changed

Fifty notes had a file locator in the first parenthesis, where a footnote of the document cites it. I moved each behind "To check:", with the form "(cited by FRUS ..., doc. N n.M)". I read the footnote text of about fifteen of these documents to name each record correctly (for example doc. 260 nn.2–3; doc. 373 nn.1–2; doc. 357; doc. 268 n.2). Where the document is itself the telegram or memorandum, its own source line stays in the parenthesis, as in `cal.1960-07-06.defense`. That is 16 of the 98 entries left as they were.

I changed ", and n.2" to " and n.2" wherever it occurred.

I rewrote 78 lines. Most of them are telegrams and despatches of the Department, the Embassies and the Legation that opened "The Department, telegram N, authorizes X to tell Y that ...". They now open with the sender, the number and a colon, and the content follows in fragments. The longer summaries had "he asks", "he says" and "has said" clauses, now joined by colons and semicolons. In all, the 78 lines lost 161 words (2,871 to 2,710). Every number, month and tagged name is unchanged; `patch-check` enforces that for `kind: reword`.

Counts: 96 entries edited. Of these, 44 have both line and note changed, 34 have the line only, and 18 have the note only. `patch-check` warns on those 18 that an edit setting only the note might be written as an additive op. They are not additions: each moves a locator.

## What I left as it was, and why

Ninety-eight entries are left. Most are one-sentence lines that already follow the norm: actor first, short, the document and its pinpoint, no locator in the first parenthesis ("Dillon lunches with Todorović."; "Tambroni resigns."; "Raab asks to see Matthews on July 9, presumably on the U.S. protest."). Most of the long meeting summaries that are left (the NSC meeting of July 7 on Cuba, the Iran, Latin America and Indus talks) are already in the form of the comparables `cal.1960-07-15.congo-lumumba` and `cal.1960-08-18.congo-2`: speaker, colon, clipped points. I did not clip them further.

`cal.1960-07-08.cuba` has two cuts in its line and a claim map. I left its line and note whole, so the cuts and rows stay true.

The "Check:" sentences are all kept as written, including the 45 "Check: the day" ones. They mark days the documents do not give. Dropping or rewording them would need a record that settles the day, and none is in hand.

## Not done, and why

The comparables open with place and hour more often than these entries do. I did not add a place or an hour to a line. An hour is a new number, and a `kind: reword` edit may not add a number. A reader pass can add them with `add-words`, from the documents. Many of these entries already hold `place` and `time` as fields, so the dateline shows them.

I did not read each of the 194 documents through. No fact in a line was changed, so there was nothing to correct against a document. No edit is `kind: correct`. I read the footnotes only where I named a record behind "To check:".

Names: I compared each entry's `name:` tags with its "Names:" sentence. They agree in every entry. I changed no tags.

## Disregarded under R0

Nothing in the brief narrowed what is an entry or passed any item over, so nothing was disregarded.
