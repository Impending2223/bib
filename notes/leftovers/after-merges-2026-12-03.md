# After the merges (Dec. 3, 2026)

The patch is `inbox/2026-12-03-after-merges.yaml`: 4 adds, 59 edits, 18 other ops (`follows`, `primary`, `add-words`, `names`, `check`, `tag`). `./bib patch-check` reports 0 errors and 51 warnings: "sets only n" on the See edits (each only adds a pointer, in the line's own `n`) and three "one event?" flags that are answered below.

## Done

- From the June audits: the three ops of list 2 and the ops of list 3 on `cal.1960-05-31.cuba-2` (the doc. 523 To check replaced by read cites of docs. 530 and 523; Brewer's account of doc. 526 added with its text; Barnes named, `name:barnes-c-tracy`; two Checks, on which Barnes and on June 3 against May 31).
- The See links between the June patches, each on the later entry: about 30, from list 1 to 2 and 4, list 3 to 2, list 2 to 1, the Peru, Cambodia, France, testing, Middle East, Vietnam, Japan and defense entries of lists 4 and 5. A link already in the line was not written twice.
- `cal.1960-05-26.indonesia-4` takes "See [[cal.1960-05-19.indonesia-2]]" (list 8).
- `cal.1960-06-20.cuba` takes the `primary` of list 6 (doc. 536 n.4, Rubottom's statement).
- `cal.1960-06-02.thailand` takes the morning band (10:00Z–16:00Z, New York) from doc. 63, and its Check "whether it met, and when" is settled.
- The doubled full stop after ")." is gone from `cal.1960-06-13.cuba` and `cal.1960-06-11.china`.
- The Aug. 16–21 Security Council entry, `cal.1960-08-16.latin-america` (the editorial notes 3 audit, in effect the OAS meeting at San José): cut to the meeting (`kind: correct`), with a pointer to the vote's entry, `cal.1960-08-20.latin-america-dominican-republic`.
- Sept. list 1 audit: `cal.1960-09-07.congo-19` is a part of the 458th NSC meeting's entry and follows `cal.1960-09-07.china`; `cal.1960-09-07.laos` follows congo-19; `cal.1960-09-02.latin-america-2` loses its Check (Frondizi's letter of Aug. 9) by a sentence in the line; the See from `cal.1960-09-02.vietnam` to `cal.1960-09-01.vietnam-2` was already in the line (the message is JCS 982211).
- Sept. list 2 audit: the `primary` ops of list 1 on `cal.1960-09-07.transition-and-staff-nsc`, `-defense` and `-trade` moved to second place; doc. 166 on `cal.1960-09-10.soviet-union-un` trimmed of the part about the Department's statement, which has its `primary` on `cal.1960-09-10.soviet-union-un-4`.
- Sept. list 3 and 4 audits: `cal.1960-09-09.congo-7` is a part of `cal.1960-09-09.defense`, and `cal.1960-09-09.laos-3` follows it; "See [[cal.1960-09-09.middle-east-4]]" on the Sept. 10 Jordan entry. Tweedy's cable of Sept. 19 is its own entry (`cal.1960-09-19.congo-lumumba-2`, FRUS 1964–68, XXIII, doc. 24, 09:19Z); `cal.1960-09-19.congo` is cut to the crocodile remark (`kind: correct`; its claim map unset; Tweedy's and Devlin's name tags removed); a new parent, `cal.1960-09-19.united-nations-4`, holds the Eisenhower–Home talk, with `cal.1960-09-19.united-nations` and the old congo entry as parts.
- Sept. list 5 audit: `cal.1960-09-12.latin-america-6` is a part of `cal.1960-09-12.latin-america-panama`, follows `cal.1960-09-12.united-nations`, and the entry that followed that one now follows it; the Sept. 12 flag item and the King's audience carry their See links; the stale claim map on `cal.1960-09-10.laos` is rebuilt for the line as it stands. Two new parents: `cal.1960-09-13.transition-and-staff` (the Congo and Laos synopses of the President's day, as its parts) and `cal.1960-09-16.transition-and-staff-nsc` (the OCB Board Assistants' sitting of Sept. 16; `comecon-2` and `latin-america` as parts, `comecon-2`'s `follows` on `comecon` removed, since a part follows only its siblings).
- The register: `mamie-eisenhower` (Mamie Eisenhower) and `mrs-walter-p-mcconaughy` (Mrs. Walter P. McConaughy) appended to `sources/people.yaml`; `cal.1960-09-19.korea` and `cal.1960-05-25.japan-and-korea-rhee` retagged by `tag`. The old rows `mrs-eisenhower` and `mrs-mcconaughy` stay, for the session to drop. FRUS (XVIII, docs. 319, 331) gives Mrs. McConaughy no forename; her form is her husband's, from the record.
- Joins in `sources/frus-joins.yaml`: Selwyn Lloyd (three forms), David Ormsby Gore, Giuseppe Pella (three forms), Andrei Andreevich Smirnov, Huydecoper, Saul F. Rae, Vasco Leitão da Cunha. Each carries the roles and years that make one man.

## Commands for the session

- None to combine. Every pair the notes named is already one entry in the tree, or was never two.
- Settle three flags at the merge with `--take keep`, each a different act: `./bib resolve cal.1960-09-19.congo-lumumba-2 --take keep` (Tweedy's cable against the old congo entry and `cal.1960-09-19.congo-lumumba`); `./bib resolve cal.1960-08-25.congo-lumumba-2 --take keep` (09-3's, against ednotes-4's `cal.1960-08-25.congo-lumumba`); and `cal.1960-09-19.united-nations-4` likewise, if it is flagged against `united-nations-2` and `-3`.
- After the merge, drop the rows `mrs-eisenhower` and `mrs-mcconaughy` from `sources/people.yaml` once no entry tags them.

## Items that no longer stand

- `./bib combine cal.1960-09-02.congo-2 cal.1960-09-02.congo-3`: the tree has no `congo-3`; only `congo-2` was merged.
- `./bib combine cal.1960-09-12.latin-america-6 cal.1960-09-12.latin-america-2`: the tree has no `latin-america-2` of that day; `latin-america-6` stands, now as a part.
- The Poland Operations Plan of Feb. 26: `cal.1960-02-26.trade` is not in the tree; `cal.1960-02-26.europe-and-the-alliance-2` is the one entry.
- `cal.1960-09-13.united-nations-3` and `cal.1960-09-08.middle-east`: the entry already has the See and a Check on whether the two reports are one; no op.
- The possible overlap of the port-security entries of June lists 4 and 5 (doc. 255): list 4 struck its duplicate; the two lists' entries are different acts, linked by the See ops on `cal.1960-06-22.defense-2`. The refugees and McGarr (lists 2 and 4): linked from `cal.1960-06-22.middle-east`, `-2`, `cal.1960-06-21.vietnam-2` and `cal.1960-06-21.vietnam-saigon`; no overlap.

## Left, and why

- Mohammad Aziz Naim and Sardar Mohammad Naim are not joined. The key `naim-mohammad-aziz` holds the Foreign Minister of 1955–63 and also a Deputy Director of the Ministry in 1974–78 (FRUS 1969–76, E-8): a join would make the second man the first. The entry in the tree already tags `naim-sardar-mohammad`. Splitting the key is for the session.
- "The Shah": a way for `name-forms.yaml` to take a form written surname first (Pahlavi) is code, not data. Not done.
- `lives.fold` (ł, ø, ß, æ, œ): a script run that renames keys and tags across the tree, with anchors. It cannot ride in a patch. Not done.
- The See links the audits call possible (a day apart, no shared source) were not written where the line already pointed elsewhere or the link would run forward.
- On `cal.1960-09-19.korea` the Check "whether" is unchanged: Mrs. Eisenhower's calling on Mrs. McConaughy is not in the record read.
- FRUS XVIII, doc. 119 against the supplement: the "Made public" year of the one differs from the other's in the tree; not corrected, since no source here gives the year.
