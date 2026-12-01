# Audit of the patch for FRUS 1958–60, XII, doc. 89 (NSC 6011)

Patch `inbox/2026-11-29-frus-1960-07c-nsc6011.yaml`, corrected in place. `patch-check` shows 0 errors and 8 warnings; the warnings are duplicate flags against other middle-east entries of the same days.

## What was read

- Doc. 89 (NSC 6011, July 19, 1960) whole, from `sources/frus-text/1960-07.json.xz`: the references, Lay's note of approval, the enclosure's printed paragraphs (1–37, 48–50, 52–57), the source note and notes 1–4.
- Doc. 88 (the 451st NSC meeting, July 15) whole, with its source note and notes 1–9, since doc. 89 n.1 and n.2 send the reader there.
- Doc. 87 (Jones to Dillon, July 6), for the date of the draft NSC 6011.
- FRUS 1958–60, VI, doc. 558 n.8 and XIV, doc. 126 n.9, for the order of the day on July 19.
- The tree's entries of Apr. 26, June 17, June 27, July 1, July 6, July 15 and July 19, 1960, and Jan. 10, 1961; the ledger for the same days; and the other open patch, `inbox/2026-11-29-frus-1960-07d.yaml`, which holds nothing on NSC 6011, NSC 5820/1, NIE 36–60 or NSC 6106.

## Ops checked and changed

- `cal.1960-04-26.middle-east` (NIE 36–60): holds on doc. 88 n.4. The parenthetical on doc. 89 cut to "reference C"; the reader's words about the papers "behind the statement" were not the page's.
- `cal.1960-06-27.middle-east-3` and `cal.1960-07-01.middle-east-7` (Lay's memoranda to holders of NSC 6011): hold on doc. 88 n.6. The cite to doc. 89 n.1 struck from both: n.1 is a pointer to doc. 88's notes, and doc. 89 itself does not name these memoranda. Each now points back to the new June 17 entry.
- `cal.1960-07-06.middle-east-3`: rewritten. Doc. 88 n.7 says Lay's memorandum of July 6 transmitted the Joint Chiefs' views on the draft to the Secretary of Defense. Lay's memorandum is a transmittal (R18), so the entry is now the Chiefs' views themselves, dated by the report, "By July 6" (R15a), with Lay's sending in a short second sentence. The reader's parenthetical had the memorandum "sent to the Secretary of Defense"; corrected. The "To check:" now names the memorandum by its FRUS title. Tags Gates and Lay; Names: Gates, Lay. The id stays as claimed.
- `cal.1960-07-19.middle-east-3` (the statement of policy as approved), checked against each paragraph and corrected: par. 25a is "aspects", not "ends"; par. 14 is a settlement "as early as possible", not "early"; par. 25d gives aid to prevent sole dependence on Soviet arms as an example, not the only case; par. 22 is sympathy for Arab unity, not "favored"; par. 49 is aid "up to" the present level; par. 53c is that limited military aid will be considered on request. Added from the page: par. 33 (force should peaceful countermeasures no longer suffice against Soviet dominance, the change Jones's memorandum of July 6 names), par. 30 (the British position in the Persian Gulf), and the Lebanon and Yemen paragraphs (54, 55). The note's paragraph list and quotations now include par. 33. It now points back to the June 17 entry. No name tags: the line names no person.

## Ops added

- New entry `cal.1960-06-17.middle-east`: the draft NSC 6011 of June 17 (reference D in doc. 89; dated by doc. 87). Claimed in the ledger. It now carries the event's first entry; the later entries point back to it.
- `follows` on `cal.1960-07-19.middle-east-3` after `cal.1960-07-19.transition-and-staff-nsc` (the President's approval), on the basis of Lay's note in doc. 89, which records the approval "on this date".
- `primary` on `cal.1960-07-06.middle-east` (NSC 6010 approved): doc. 89 n.4 gives its title and date, on the first sentence.

## Duplicates

None of the adds is a true duplicate. Each flag is for another act of the same day in the middle-east thread (the NSC 6010 papers of June 27 and July 6, the Iranian talks, Jones to Dillon, Gray's briefing at Newport, the Soviet note in Tehran). The merge should settle all four with `--take keep`. No add duplicates an entry in the 07d patch or the ledger.

## Entries in the tree held against the page

- `cal.1961-01-10.africa` (NSC 6106 supersedes paragraph 42 of NSC 5820/1), made by the July 16–21 audit: holds on doc. 89 n.3. No change.
- `cal.1960-07-15.middle-east-2` (the 451st meeting, Action No. 2264), `cal.1960-07-19.transition-and-staff-nsc` (the approval) and `cal.1960-07-19.middle-east` (Gray's briefing, 5:30 p.m.): hold on docs. 88 and 89. No change.

## Passed over, and what waits

- Lay's note of transmittal of July 19 and the understanding on paragraph 42 sent to holders of NSC 5820/1: a covering note (R18); the approval it reports is in the tree.
- NSC 5820/1 (November 1958), NIE 30–59, NSC Action No. 2080, NSC 5708/2 and NSC 5909/1 (Aug. 21, 1959): before the calendar's span.
- Johnson's drafting of the memorandum of discussion (July 18) and Gray's memorandum of July 26: the records of the July 15 meeting and the July 19 briefing, not acts of their own.
- The order on July 19 between Gray's briefing at 5:30 p.m. and the President's approval is left open: doc. 88's source note, doc. 89, VI doc. 558 n.8 and XIV doc. 126 n.9 were read, and none says which came first.
- Waits: the memoranda of June 27, July 1 and July 6, the draft of June 17 and NIE 36–60 are in the State Department's files and not in hand; each stands behind "To check:".
