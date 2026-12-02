# FRUS January 19–20, 1960 (list 4): the audit

The patch is `inbox/2026-12-02-frus-1960-01-4.yaml`, corrected in place. The audit ran on Opus, Dec. 2, 2026. It read all 26 documents of `notes/frus-reading/1960-01-4.tsv` again, whole, with their source notes and footnotes, from `sources/frus-text/1960-01.json.xz`. It also read the four documents of the same talks the reader added (FRUS 1958–60, XVIII, docs. 132, 134, 139, 146), doc. 135 (the tree's entry for the morning talk), and the scan of 11 U.S.T. 1361–64 at the Library of Congress for the F–104 notes. Nothing in the brief narrowed what is an entry, so nothing was disregarded under R0.

## Counts

- The reader's patch: 43 adds and 1 `follows` op.
- Held as written, or with only a pointer, a "To check" or the quotation marks changed: 12 (`cal.1960-01-06.testing-6`, `cal.1960-01-16.cyprus`, `cal.1960-01-18.cyprus`, `cal.1960-01-18.middle-east`, `cal.1960-01-19.testing-3`, `cal.1960-01-19.soviet-union-3`, `cal.1960-01-19.soviet-union-4`, `cal.1960-01-19.japan-3`, `cal.1960-01-19.space`, `cal.1960-01-20.cyprus`, `cal.1960-01-20.soviet-union-2`, `cal.1960-01-20.japan`), and the `follows` op.
- Corrected: 30 adds (below).
- Struck: none for want of support. One add, `cal.1960-01-11.soviet-union-11`, was a duplicate of the tree's `cal.1960-01-11.soviet-union-3` (the *Cankao xiaoxi* entry on the same opening of the lend-lease talks); it became a `primary`, an `add-words`, a `to-check` and a `check` on the tree's entry, and its ledger claim was released.
- Added: 14 new entries, 1 `edit` (`kind: expand`) on the tree's `cal.1960-01-19.soviet-union`, and 1 `primary` on the tree's `cal.1960-09-24.foreign-aid`.
- The patch now holds 63 ops: 56 adds, 1 edit, 1 follows, 2 primary, 1 add-words, 1 to-check, 1 check. `./bib patch-check` shows 0 errors and 60 warnings, all of them "one event?" or "a duplicate of" flags on entries of the same day and thread.

## The two Kishi talks

The reader made the afternoon talk's memoranda (docs. 139–146) parts of the tree's parent entry for it, `cal.1960-01-19.japan-and-korea-treaty-2`, and left the morning talk's (docs. 132–138) standalone, because the tree's entry for doc. 135 stood alone. The audit judged that the two sittings should take the same form. Each was one sitting of about two hours, recorded in several memoranda by subject. The reader's brief (assignment 2) says that a meeting of several items is one entry with each item a part, and `notes/guide/entries.md` (subentries) says the same. Ruling 114 forbids splitting a sitting by speaker, not by subject, and these parts are by subject. So the audit added a parent for the morning talk, `cal.1960-01-19.japan-and-korea-treaty-5` (who, where, the hour, the subjects, the memoranda's common source). It made docs. 132–134 and 136–138 its parts, and by an `edit` made the tree's doc. 135 entry a part as well. The `edit` also gives that entry the substance of doc. 135 (Berlin, the test ban, disarmament, the exchanges and the Voice of America), which its line lacked. The parts keep the reader's chain of `follows` on the printed order, which now runs within the parent, as the subentry rule requires. The tree's luncheon and signing entries keep their links to doc. 135's entry, which are still true.

## The main corrections

- Lines held to about 100 words (ruling 114). Nineteen lines ran from 106 to 129 words. All were cut, keeping the decisions and figures, and most now run to about 100. Four still run to 109–114 words, because their records will not bear less without losing decisions: the threshold meeting (`cal.1960-01-19.testing`, a sitting that settled seven points), the two MATS papers of Jan. 19 and 20, and the Coolidge report.
- Two lines held two acts each, and each was split into two entries (R17, ruling 114). Castro's broadcast of Jan. 18 (`cal.1960-01-18.cuba`) had Bonsal's judgment of it from his telegram of the next day; the telegram is now its own entry, `cal.1960-01-19.cuba`, at 3 p.m. Havana. Doc. 143 (`cal.1960-01-19.china-2`) had Parsons's later instruction to Asakai; that is now `cal.1960-01-19.china-4`, which follows the afternoon talk ("subsequently").
- Lloyd's letter of Jan. 19 also told of his morning session with Makarios and Kutchuk. That session is now its own entry, `cal.1960-01-19.cyprus-2`, morning, London, and the letter's line no longer needs the tag `ok:fields-time`.
- Who said what. In doc. 139, MacArthur, not Herter, raised the price-fixing condition on Adachi's committee; the line now says so. In doc. 142, Parsons's answer is now in the line, so his name tag has a basis. In doc. 146, the line said Japan's "stake" might be greater; the record says Japan's position was perhaps "even stronger", and the line now says that. Dean's preparatory work is now named.
- Names and tags were held to the line. Tags for people named only in the note, or only as the reporter, came off: Bonsal on `cal.1960-01-15.cuba-2`; Parsons on `cal.1960-01-15.trade`; Parsons and Kishi on `cal.1960-01-20.japan-2`; Herter on doc. 140's part; Eisenhower and Parsons on docs. 143 and 145. McConaughy, Ishibashi, Matsumura and Dean were added where the line names them.
- The record's form or number taken out of the line (R8a): "telegram 2474" in the démarche entry of Jan. 16 is now "authorized Jan. 14". Cites with a number remain in the notes only.
- The MATS briefing note: "passing converted passenger aircraft" was unclear. The line now says that the Chiefs would drop the clause that counts the DC–7F and L–1049H. It also adds the Defense report's release and the calls on the five officials, whose names had stood only in the note.
- The Coolidge report: its goal is quoted as the report writes it ("world peace under enforceable law"), and its UN measures are given. A Check notes that the handwritten notes of Jan. 6 suggest the report was in hand by then.
- The UN telegram of Jan. 20 now says that it went in Herter's name, approved and signed by Wallner. That is the ground for its Herter tag.

## Entries added

- `cal.1960-01-19.japan-and-korea-treaty-5`: the morning talk's parent (above). FRUS VII, pt. 1, doc. 100 n.3 puts that meeting at 11 a.m., against XVIII's 10–11:40 a.m.; a Check says so.
- `cal.1960-01-18.japan-and-korea-treaty`: Herter with Eisenhower on the topics for the talk with Kishi (doc. 132 n.0; Goodpaster's memorandum, in "To check").
- `cal.1960-01-17.japan-and-korea-treaty`: Kishi in Washington, Jan. 17–21 (VII, pt. 1, doc. 100 n.1).
- `cal.1960-01-19.china-4`: Parsons to Asakai (above).
- `cal.1960-01-15.soviet-union`: the second lend-lease meeting (doc. 142 and n.4).
- `cal.1960-01-17.cuba`: Nixon's Miami press conference on Cuba and the sugar quota (doc. 424). Only Castro's account of it is in the record; a Check says so.
- `cal.1960-01-18.cuba-2`: the Havana Embassy's telegram 1677. Its note in doc. 424 does give content (*Revolución*'s Jan. 11 issue; the newsreel applause for Bonsal). The reader had called it a telegram without content.
- `cal.1960-01-19.cuba`: Bonsal's telegram (above).
- `cal.1960-01-19.cyprus-2`: Lloyd's morning session (above).
- `cal.1960-01-18.united-nations-2`: the U.S. Mission's telegram 612 on France's request for a Council meeting on Cameroon (doc. 124 n.2), which the reader had left in a note.
- `cal.1960-01-19.middle-east`: Haikal's article on the decision on the High Dam (doc. 256 n.3, and the Embassy's judgment of it). R13 makes an article an entry where the citation dates it and says what it holds, so the reader's ground for leaving it out does not hold.
- `cal.1960-01-19.transportation-2`: the three-hour meeting that drafted the MATS paper (doc. 234), dated "By Jan. 19". The paper of Jan. 19 follows it.
- `cal.1960-01-15.testing-2`: the British delegate at Geneva on agreed criteria for inspection (doc. 240, General Loper citing the delegation's telegram of Jan. 15, n.3).
- `cal.1960-04-15.japan`: the F–104 exchange of notes at Tokyo (doc. 140 n.1). The figures (180 F–104J and 20 F–104DJ, the U.S. share $75 million) and the signers (MacArthur and Fujiyama) were read in the Library of Congress scan, 11 U.S.T. 1361–64, linked at the PDF's page 69.
- On the tree's `cal.1960-09-24.foreign-aid` (IDA's Articles in force): a `primary`, VII, pt. 1, doc. 100 n.5.

## Not entered, and why

- Telegram 3598 from London (Jan. 20), telegram 1918 from Moscow (Jan. 19) and the Department's telegram 1499 (Jan. 12) give no content of their own beyond the event each reports. They stand as "To check" items on the entries of those events (R8a).
- Caccia's covering letter to Herter, Jan. 19: a transmittal (R18).
- Senator Humphrey's call for a threshold of 5 kilotons, and Macmillan's word to McCone on safeguards (doc. 240): the record gives no dates, so these are leads under R50, not entries.
- Out of the span (R1; ruling 121 opens only Jan. 1–5, 1960): the notes' acts of 1957–59 (the Calcutta Agreement, the December trip, the notes of Dec. 7 and 22, the P2V notes of 1958, and others).

## Duplicates and the merge

- True duplicate found: the reader's Jan. 11 lend-lease add and the tree's `cal.1960-01-11.soviet-union-3`. It has been folded in (above). No entry of this patch duplicates one in patches 1, 2, 3 or 5, or in patch 6's ledger claims (the patch 6 file was not yet written).
- Every "a duplicate of" flag patch-check prints for this patch is a distinct event on a shared day and thread. The merge should settle each with `--take keep`. They are: `cal.1960-01-06.testing-6`; `cal.1960-01-18.cuba`; `cal.1960-01-19.china-2` and `china-4`; `cal.1960-01-19.cyprus-2`; `cal.1960-01-19.defense-2`; `cal.1960-01-19.foreign-aid-2`; `cal.1960-01-19.japan-2` and `japan-3`; `cal.1960-01-19.japan-and-korea-treaty-3`, `-4` and `-5`; `cal.1960-01-19.soviet-union-2`, `-3` and `-4`; `cal.1960-01-19.testing-2` and `-3`; `cal.1960-01-19.trade-2`; `cal.1960-01-19.transportation`; `cal.1960-01-20.japan-2`; `cal.1960-01-20.middle-east-2`; `cal.1960-01-20.soviet-union-2` and `-3`.
- No op in this patch touches an entry that only another open patch adds. The patch does refresh its one `edit`'s base (`cal.1960-01-19.soviet-union`, rev 3fcbc890).

## What waits, and on what

- After patch 3 merges, add "See" pointers to the entries of patch 3 that come before these: from `cal.1960-01-19.testing` to `cal.1960-01-14.testing` (Lloyd's letter of Jan. 14, doc. 240 n.2) and to `cal.1960-01-15.testing`; from `cal.1960-01-16.middle-east` to `cal.1960-01-14.middle-east-2` (the Jan. 14 authorization); and from `cal.1960-01-19.africa` to `cal.1960-01-14.africa` (NSC 5920).
- After patch 1 merges, add pointers from `cal.1960-01-19.transportation-2` and `cal.1960-01-20.transportation` to `cal.1960-01-07.defense-7` and `cal.1960-01-07.transportation-2`. Patch 1 names Gray as the writer of the earlier briefing note. FRUS does not name the writer of the Jan. 20 note, so its Check stays.
- After patch 5 merges: its `cal.1960-01-21.soviet-union-3` (Eisenhower approves Herter's memorandum on Jan. 21) probably answers the Check "the day it was initialed" on `cal.1960-01-20.soviet-union-2`. Its `cal.1960-01-22.soviet-union` answers Thompson's telegram of Jan. 20. Pointers both ways should wait for that merge.
- Patch 2 enters Bonsal's return to Havana on Jan. 10. Doc. 424 seems to speak of his "arrival January 12", but its punctuation leaves this unclear, so the Castro line names no day; the merger should compare the two.
- The day's order. The audit read each day the patch touches. The new links are: the MATS paper after its drafting meeting; Parsons to Asakai after the afternoon talk; and the morning parts within their parent. Two pairs stay without a link, because their records give no order: on Jan. 19, Thompson with Gromyko and the Department's telegram 1563; on Jan. 20, Herter's memorandum and Thompson's 1 p.m. telegram (doc. 142 does not cite doc. 143).
