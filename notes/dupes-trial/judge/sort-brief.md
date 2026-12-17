You are sorting the pairs on which two judges of the 1968 series' duplicate trial disagreed. You do not judge the pairs again and you change no file in the repository. Work in /home/user/bib; read nothing there but `rules/content.md` (C7 and C8) and `notes/dupes-trial/README.md` (measure 1), and do not open the judges' files, the screen's files or the key.

The judges had five verdicts: `same` (one act recorded twice), `part` (the two not linked by a See or an order, and either one an item of a sitting, meeting, talk, call or news conference that the other records, or the two items of one such sitting each entered on its own), `told` (one line states, in a clause, an act the other entry records), `heard` (one entry an act done elsewhere or earlier that someone reports at a sitting, the other that sitting or an item of it), `distinct`. Linked pairs (a See or an order between them) are `distinct` by the brief, and so are a report made afterwards and the act it reports, where the report's entry gives what the report said.

Each pair on your sheet gives the two entries, then "Judge 1" and "Judge 2" with each judge's verdict and reason. For each pair, name the one question whose answer would settle the disagreement, from this list:

- `link`: a See or an order (or a "Parts:" list) joins the two entries, so the brief already makes it distinct, and one judge missed it.
- `two-reported`: both entries are acts done elsewhere or earlier, both reported or told at one sitting, talk or call, and neither entry is that sitting or a remark made at it. One judge counts them items of the sitting (`part`), the other two acts.
- `heard-or-part`: one entry is an act reported at a sitting and the other is the sitting or an item of it; the judges split between `heard` and `part` (or `told`), often because the entry also holds a remark made at the sitting.
- `heard-unrelated`: as above, but the other entry is an item of the sitting that has nothing to do with the reported act, and the judges split between `heard` and `distinct`.
- `told-clause`: the split turns on whether a clause in one line states the other entry's act (a passing mention, a name of the act, the act as expected or planned).
- `report`: the split turns on whether one entry is a report made afterwards (a telegram, memorandum or letter giving what it said) or the record of the sitting itself.
- `paper-pieces`: the two entries are pieces of one paper (paragraphs, enclosures or items of one memorandum or telegram), with no sitting; one judge says `same` or `part`, the other `distinct`.
- `memo-sitting`: the split turns on whether a memorandum (McGhee's of Mar. 3 and the like) records a meeting's decisions, so its items are items of one sitting.
- `visit`: one entry is a visit or trip, the other one talk or remark during it.
- `fact`: the split turns on a fact the two entries leave open (whether a remark was made at that meeting, whether two reports are one), which only the source would settle.
- `other`: none of these; say what in a few words.

Write one row per pair to your output, tab-separated, header `pair	question	why`: the pair number, the question's word, and in `why` a few plain words (for `other`, what the question is). Append as you go, and after every 25 pairs a line `# done PAIR n`. Report: the count by question, and any question you think the list lacks.
