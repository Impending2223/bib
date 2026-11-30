# The 220 FRUS entries of July 22–31, 1960: style redraft

For the owner. The patch is `inbox/2026-11-29-frus-1960-07d-style.yaml`. It is checked (`./bib patch-check`: 0 errors) and not merged.

## The norm, as the 82 older entries show it

I read all 82 comparables (`notes/frus-reading/1960-07-style-comparables.txt`) and measured them against the 220 new ones. The older entries are the norm.

- Quoted words take double quotation marks, never single ones. Older: cal.1960-06-06.vietnam, cal.1960-07-09.cuba, cal.1960-08-18.congo-lumumba, cal.1960-08-26.congo. The 220 had 36 lines with single marks and 1 with double.
- A line opens with the actor, usually in the form "X to Y: ...". Older: cal.1960-08-04.middle-east ("Herter to Ben Gurion: no Hawks."), cal.1960-08-23.vietnam, cal.1960-07-11.cuba. A place word alone opens a line in 14 of 82 older entries (17 percent), only where the place is the news: cal.1960-06-15.japan-and-korea, cal.1960-06-24.latin-america, cal.1960-06-27.testing, cal.1960-08-02.congo. The 220 had 102 such openers (46 percent), though most carry a `place:` field that already shows it.
- The line is clipped. Fragments and colons, articles and verbs dropped: cal.1960-07-11.cuba ("the rally comparatively unsuccessful, its crowd the smallest"), cal.1960-08-26.congo, cal.1960-08-15.laos-3.
- A telegram's number stays out of the line unless the telegram is the event: cal.1960-07-11.cuba, cal.1960-08-15.laos-6, cal.1960-08-15.laos-7. Only 5 of 82 older lines carry one; 50 of the 220 did.
- Length: median 194 characters, about 1.7 sentences, 90 percent under 400. Longer only for a meeting's full record: cal.1960-08-18.congo-2, cal.1960-08-11.defense, cal.1960-07-15.congo-lumumba. In the 220 the median was 175, but 20 percent ran over 400 (45 lines), with every point of a document set out.
- The note gives the record first, as "FRUS 1958–60, XIV, doc. [N](link)" or "[FRUS 1958–60, XIV, doc. N](link)", with "n.1" for a footnote. A short parenthesis says what the document is or what it gives: cal.1960-08-15.laos-7, cal.1960-07-10.cuba, cal.1960-08-05.congo-2. No older note prints a classification mark (none has "Top Secret" or "Confidential") or a chain of who drafted, cleared and approved. The 220 had 25 notes with classification marks and 14 with drafting chains.
- The order of the note's parts: the record; the works read, with pages; "Check:" and "To check:"; "Made public:"; "See"; "Names:". Older: cal.1960-08-18.congo-lumumba (works, Made public, See, Names), cal.1960-08-01.defense-soviet-forces (See, Made public, Names), cal.1960-06-29.cuba (Check and To check among the works). The 220 already follow this order.
- "To check: telegram N from X, date (cited by FRUS ...)" is in the older notes too (cal.1960-07-10.cuba, cal.1960-07-11.cuba, cal.1960-08-15.laos-7), so I left those lines as they stood.

## What I did

- 136 entries edited, all `kind: reword` but one: 120 have a new `c` (of these, 38 also lose classification marks or drafting chains in `n`), and 16 changed in `n` only.
- In `c`: double quotation marks; the place opener dropped where the `place:` field shows it, or put inside the line where the town matters ("at Oslo", "New Rochelle, N.Y."); "X to Y:" and fragments in place of full sentences; a few articles, "is" and "has" dropped.
- In `n`: classification marks ("Top Secret", "Secret", "Confidential", "Priority", "Niact", "Eyes Only", "Limit Distribution", "Noforn", "Official Use Only") and the "drafted by ... cleared by ... approved by" and "repeated to" chains taken out of the parentheses. Archive files and other details stay.
- Every number, month and tagged name in a changed sentence is kept the same number of times, as the reword check requires. That is why 50 lines still carry a telegram number: the check bars dropping a number, so they stay. This is the one departure I could not close.
- No `{n}` cut or claim-map row changed. None of the 220 has a cut, and the changes move no source from one part of a line to another.
- The words were checked against the FRUS text only for the two entries below. The other redrafts change wording, not facts, and were not read against their documents again.

## Corrected

- cal.1960-07-25.malaya-2 (`kind: correct`): the line said India "has not yet asked the Chinese representation item". Telegram 94 (FRUS 1958–60, II, doc. 142) says India has "not so far proposed" the item. The line now says "proposed", and the note names the telegram's words.
- cal.1960-07-26.cuba: "crossed one Rubicon" is now in quotation marks, since doc. 567 has the words ("Since we have crossed one Rubicon"). Same facts.

## Left as they were: 84 entries (no change to `c` or `n`)

- 77 have a short line (260 characters or fewer) already in the norm: one or two sentences naming actor and act, double quotation marks where they quote. Examples: cal.1960-07-22.congo-2, cal.1960-07-25.laos, cal.1960-07-05.laos, cal.1960-07-27.japan-2, the Guatemala and Malaya follow-ups. Where such a line opens with a place word, it is because the place is the news (cal.1960-07-16.latin-america, cal.1960-07-18.latin-america, cal.1960-08-29.middle-east-2, cal.1960-03-14.comecon-2, cal.1960-11-29.europe-and-the-alliance), or because the line is an undated "by" or month entry with no `place:` to show it.
- 7 are long (over 260 characters) and already clipped, like the older entries of a meeting or a memorandum: cal.1960-07-25.defense-2, cal.1960-07-24.cuba-2, cal.1960-07-23.latin-america, cal.1960-07-28.latin-america, cal.1960-07-25.latin-america, cal.1960-07-25.malaya, cal.1960-04.latin-america. Their notes carried no classification mark or drafting chain.
- 16 more keep their lines but lose classification marks and drafting chains in the note (`n` only): cal.1960-07-21.congo-6, cal.1960-07-23.congo-6, cal.1960-07-25.congo-3, cal.1960-07-25.congo-4, cal.1960-07-25.congo-5, cal.1960-07-23.berlin-and-vienna, cal.1960-07-25.cuba-2, cal.1960-07-25.soviet-union-u2, cal.1960-07-25.transition-and-staff-nsc-2, cal.1960-07-26.latin-america-3, cal.1960-07-27.middle-east-3, cal.1960-07-27.mongolia, cal.1960-07-27.soviet-union, cal.1960-07-28.defense, cal.1960-07-28.south-asia-2, cal.1960-07-30.europe-and-the-alliance-britain. These are counted among the 136, not the 84.

## Disregarded under R0

Nothing in the brief limited an entry, so nothing was disregarded. No entry was added or dropped.
