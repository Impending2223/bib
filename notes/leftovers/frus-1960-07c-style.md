# FRUS 1960-07c: style redraft against the comparables

Written for the owner. The audit, `notes/leftovers/frus-1960-07c-style-audit.md`, corrects three points of the account below (marked) and the patch itself. The patch is `inbox/2026-11-29-frus-1960-07c-style.yaml`. `./bib patch-check` shows 0 errors (53 warnings, all "sets only n", which only say a reword of the note is not an addition). It is not merged, built or audited.

## The norm the comparables show

I read all 82 entries of `notes/frus-reading/1960-07-style-comparables.txt` (June, July and August 1960, written before this run), and the 210 entries of this run.

How a line opens: the actor first, then "to" the other party, then a colon and what was said or done: "Eisenhower to Kishi, by message from Manila: ..." (cal.1960-06-16.japan-and-korea-treaty-3); "Herter to Ben Gurion: no Hawks." (cal.1960-08-04.middle-east); "Bonsal, telegram 153 from Havana: ..." (cal.1960-07-11.cuba). Where the place or the hour helps, it is one or two words ahead of the actor: "Vientiane, 8 p.m. Brown, telegram 294: ..." (cal.1960-08-15.laos-6); "Geneva. The five Communist delegations ..." (cal.1960-06-27.testing); "Caracas. ..." (cal.1960-06-24.latin-america); "Mexico City. ..." (cal.1960-06-22.cuba). The place is also in the `place:` field.

How a line clips: fragments, and no article or verb where the line still reads: "Ikeda Prime Minister." (cal.1960-07-19.japan-and-korea); "Tshombe declares Katanga independent." (cal.1960-07-11.congo); "Havana. A mass rally before the Presidential Palace; Castro, ill with pneumonia, absent." (cal.1960-07-10.cuba); "Sarit, in Thailand, expresses irritation with American inaction on Laos." (cal.1960-08-15.laos-3).

How a telegram or memorandum is given: by its number or kind, then a colon, then its content, and nothing about its classification, its drafter or its distribution: cal.1960-08-15.laos-6 (telegram 294), cal.1960-08-15.laos-7 (telegram 176), cal.1960-07-11.cuba (telegram 153), cal.1960-08-05.congo-2. Only one comparable (cal.1960-07-15.congo-lumumba) has such words in its note.

Length of `c`: the median is 195 characters; 74 of the 82 are under 400 characters and one is over 800. Before this redraft the 210 entries had a median of 215, 60 over 400 and 19 over 800.

How the note gives the FRUS document (corrected by the audit): a single document is linked whole, "[FRUS 1958–60, XIV, doc. 157](link)", as in about 2,000 places in the calendar; several documents of one volume as "docs. [570](link), [571](link)", the numbers alone linked (cal.1960-08-06.cuba). A few comparables link only the number of a single document; they depart from the calendar's form. After the cite comes a short parenthetical saying what the document is or what it is cited for: "(MacArthur to Goodpaster)" (cal.1960-06-10.japan-and-korea), "(editorial note: ...)" (cal.1960-08-12.japan-and-korea), "(the synopsis; Sarit a relative of Phoumi's)" (cal.1960-08-15.laos-3). A pinpoint is "n.3" after the number (cal.1960-08-15.laos-7).

Order of the note's parts (corrected by the audit): the record, then the works, then "The order:", then "To check:", then "See [[id]]", then "Names:", then "Check:". Examples: cal.1960-08-14.laos (record, works, To check, See, Names); cal.1960-08-15.laos-2 (record, The order, To check, See, Names); cal.1960-08-15.laos-4 (record, See, Names, Check, Check).

How the unread archival document is given in "To check:": in lower case, without the year, with the archive and file, then "(cited by FRUS 1958–60, XVI, doc. 363 n.3)", the document number not linked: cal.1960-08-15.laos-7, cal.1960-08-14.laos, cal.1960-07-10.cuba, cal.1960-07-11.cuba, cal.1960-07-09.cuba-4. The same unlinked form is used for the repeat of a document in "The order:" (cal.1960-08-15.laos-2). (Added by the audit:) Where a FRUS note or editorial note cites a document FRUS does not print, its file goes behind "To check:" whole; only the file of the printed document itself leaves the note. Where "cited by" names a document not linked earlier in the note, its cite is linked (cal.1960-06-30.congo).

## What I changed

In `c`: I clipped words (articles, "he says", "asks for", "tells"; a colon after the speaker where the comparables use one) and kept every fact, number, date and name. Where a speaker's name stood in the line it stays. The claim-map cuts of cal.1960-07-25.transition-and-staff-nsc ({1}, {2}) are each still after the words they mark.

In `n`: I took out what the comparables leave out: classification marks, drafting and clearing, distribution lines, page counts, and archive files in the first cite (they stay in "To check:" where the document is not read). I put several documents of one volume as "docs.", lower-cased "To check: telegram ...", took the year off 1960 dates there, and unlinked the repeats in "(cited by ...)" and "The order:". Every "Check:", "To check:", "See" and "Names:" is kept.

## Counts

Entries on the list: 210. Redrafted: 138 (`c` changed in 85, `n` changed in 114; both in 61, `c` only in 24, `n` only in 53). Left as they were: 72. Corrected (`kind: correct`): 0. Every edit is `kind: reword`.

## What did not change

The comparables are short because most of them report one act in a sentence or two. Many of these 210 lines are summaries of a whole telegram or memorandum, and they hold six to twenty facts. Clipping words cuts the length by about 3 percent over the whole run (67,771 characters against 69,847). Of the 60 lines over 400 characters, 60 are still over, and 15 are over 800. To bring them to the norm, facts would have to go, and the brief says the facts stay. The owner can rule that a telegram summary keeps only its main points, and the long ones would then be cut by rule. The longest are cal.1960-07-19.middle-east-3, cal.1960-07-21.cuba-2, cal.1960-07-21.vietnam, cal.1960-07-19.congo, cal.1960-07-19.soviet-union-2, cal.1960-07-15.middle-east-4.

Left as they were (72), because the line is already one clipped sentence or two and the note already gives the document, a short parenthetical, "See" and "Names:" as the comparables do: cal.1960-07-20.congo, cal.1960-07-19.congo-4, cal.1960-07-17.europe-and-the-alliance, cal.1960-07-19.europe-and-the-alliance-3, cal.1960-09-23.yugoslavia, cal.1960-09-28.yugoslavia, cal.1960-04-18.soviet-union, cal.1960-04-22.soviet-union, cal.1960-05-19.soviet-union, cal.1960-10-05.europe-and-the-alliance, cal.1960-07-20.testing, cal.1960-07-19.testing, cal.1960-09-16.latin-america, cal.1960-09-21.latin-america, cal.1960-07-18.middle-east, cal.1960-07-27.middle-east-2, cal.1960-04-26.philippines, cal.1960-08-08.korea, cal.1960-08-17.korea, cal.1960-08-23.korea, cal.1960-07.vietnam-saigon, cal.1960-07-16.vietnam-saigon-2, cal.1960-07-13.vietnam-saigon-2, cal.1960-07-18.vietnam-saigon-3, cal.1960-07-18.vietnam-saigon-4, cal.1960-07-18.vietnam-saigon-5, cal.1960-07-18.congo-4, cal.1960-07-18.congo-6, cal.1960-07-19.congo-7, cal.1960-07-19.congo-8, cal.1960-07-17.europe-and-the-alliance-2, cal.1960-07-19.europe-and-the-alliance-6, cal.1960-04-06.yugoslavia, cal.1960-08.soviet-union-un, cal.1960-09-01.soviet-union-un, cal.1960-05-10.soviet-union, cal.1960-05-30.soviet-union, cal.1960-05-26.soviet-union, cal.1960-05-28.soviet-union, cal.1960-06-11.soviet-union, cal.1960-07-15.vietnam-hanoi-2, cal.1960-04.burma, cal.1960-07-14.cuba-4, cal.1960-07-15.cuba-5, cal.1960-07-17.cuba, cal.1960-07-18.cuba-5, cal.1960-07-18.cuba-6, cal.1960-07-21.cuba-4, cal.1960-07-21.cuba-5, cal.1960-07-21.cuba-6, cal.1960-07-21.cuba-7, cal.1960-07-21.cuba-8, cal.1960-07-20.latin-america-2, cal.1960-07-21.latin-america-2, cal.1960-07.latin-america-dominican-republic-2, cal.1960-07-21.latin-america-dominican-republic-2, cal.1960-07-21.latin-america-dominican-republic-3, cal.1960-06-28.testing, cal.1960-07-21.testing-3, cal.1960-07-19.europe-and-the-alliance-turkey-3, cal.1960-07-19.europe-and-the-alliance-turkey-4, cal.1960-07-15.middle-east-6, cal.1960-07-18.middle-east-4, cal.1960-07-27.middle-east-4, cal.1960-06-10.africa, cal.1960-06-02.philippines, cal.1960-03-03.philippines, cal.1960-07.philippines, cal.1960-05.philippines, cal.1960-07-28.china, cal.1960-03.china-3, cal.1960-09-02.foreign-aid.

## One wording the document settles

cal.1960-07-21.congo-4 said "the line is no authority over commercial airlines". FRUS 1958–60, XIV, doc. 142, has Herter say "we should take the line that we have no authority to do anything about commercial airlines". The new line reads "the line to take, no authority over commercial airlines." This is the same fact, so I kept `kind: reword`.

## Checked against the documents

I read FRUS doc. 142 (above) and doc. 329 (Guinea did not accept the offer; no release was issued: the editorial bracket says so). I did not re-read the other documents, because the redraft changes words and not facts; the audit may check them.

## Disregarded under R0

Nothing. The brief gave no limit on what is an entry, and I added or removed no entry.
