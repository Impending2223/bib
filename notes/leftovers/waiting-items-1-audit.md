# Waiting items 1: the audit

Audited Dec. 2, 2026, by Opus, under the standing rule of Nov. 28 (a Sonnet reading first, then an Opus audit). Patch `inbox/2026-12-02-waiting-items-1.yaml`, corrected in place. `./bib patch-check` shows 0 errors.

## What was read

- FRUS 1958–60, VI, doc. 440, whole, from `sources/frus-text/1960-01.json.xz`. Also docs. 439 and 444, which turn on it.
- FRUS 1958–60, III, doc. 86, whole. Also doc. 85 and its notes, and the Supplement's docs. 226, 233, 235 and 236.
- FRUS 1958–60, XIX, doc. 346, whole. Also XIV, doc. 180 and XVI, doc. 373, for the meeting's order.
- *Nongye jitihua zhongyao wenjian huibian*, vol. 2, from the Drive copy, page by page as images: Wang Yanchun's report of Sept. 18, 1960, pp. 364–73 whole; the Hubei report of May 8, 1965, p. 830; the Hebei report of May 10, 1965, p. 833. The offset (PDF page less 21) held on every page.
- The tree's and the ledger's entries of every day the patch touches, and the four other open patches. None of the open patches adds any of these events.

Kistiakowsky's diary was not read. The Drive has no copy, and the item waits for one.

## Ops: 11 read in; 4 held with small changes, 7 corrected, 0 struck; 8 entries and 8 other ops added

Held, with small changes:

- `cal.1960-01-28.cuba-4`: "by cable" came out of the line, because how a record was sent goes in the cite. The Embassy's own words are now quoted.
- `cal.1960-08-18.laos-3`, the `follows` op: its basis now quotes doc. 373.
- `cal.1964.china-four-cleanups`: held as it was.
- `cal.1964-11.china-four-cleanups`: the date is now quoted. The 15,000 are "college teachers and students" (大专师生).

Corrected:

- `cal.1960-01-27.cuba-3`: the line said "address". The record says "statement", so it now says that. The Embassy's reading of the statement is now said to be the Embassy's. Its judgment of the delivery, "defiant, intransigent", was the Jan. 28 telegram's, so it went to that entry. "To check:" now comes before "See", as R26 orders.
- `cal.1960-01-26.transportation`: the line had said that the Council took up airlift on Jan. 7 and 21. Those are other acts, so the sentence came out and the line points back to the Jan. 21 entry. The plans are now said to be what the approval was meant to do, not what had happened. The place came off: the record does not give it. The reader's Check on "NSC 5519" is settled. Doc. 86's own file cite ("NSC 5919 Series") and Supplement doc. 226 (NSC 5919, the same title) show that "NSC 5519" is a misprint, and the note now says so.
- `cal.1960-08-18.china-moscow`: cut from 130 to about 105 words. Khrushchev's visit to North Korea without Peking and the helicopters offered to India went in; Eisenhower's wish to show the Council a film came out. Gates's question is now in the line. Khrushchev and Gates had been named and tagged without being in the line; both are in it now. The See link to the Mao–Hồ entry of Aug. 10 came off, because it is another matter.
- `cal.1960-09-04.china-twelve-articles`: the line now says who ran the trial. It is Wang Yanchun, who signed the report ("we, with the county committee"), so he is named and tagged.
- `cal.1960-09-16.china-twelve-articles`: p. 373 says who came to the meeting, and they are now in the line: the secretaries of the Jingzhou prefectural committee's secretariat and the secretaries of the neighboring counties. The masses' demand was "carry out the policies"; it is now "make good on the policies" (政策兑现). The stir reached the whole county as well as nearby counties.
- `cal.1965-02.china-four-cleanups`: the totals are the totals of both batches (先后共铺开), so the line no longer says "By May".
- `cal.1965-05-10.china-four-cleanups-2`: 粗线条四清 means a rough, broad-brush four clean-ups. The reader had written "a rough clean-up of the line".

Added:

- `cal.1960-01-21.transportation`: the 433d NSC took up MATS as item 1 (FRUS III, doc. 85, its heading; Supplement doc. 235, who was present). Doc. 86 dates a discussion to that day, and the reader had left it out because the pages are not printed. Doc. 85 n.5 makes item 2's action NSC Action No. 2182, so No. 2181, the action that changed the recommendations, is item 1's. A Check asks to confirm that, and asks what the changes were. The entry takes the meeting's hours, as the other 433d entries do. A `follows` op puts `cal.1960-01-21.soviet-union-2` (item 2) after it.
- `cal.1960-05-01.china-agriculture`: Hubei's six-level cadres' conference. Wang Yanchun's report dates it to May 1, 1960 (p. 370). A Check notes the report's other count, sixteen months from "last year's" conference (p. 368).
- `cal.1960-09-05.china-twelve-articles`: at the Xinghong brigade, on the second day of the work, the 550 mu, the boats and the private plots are taken back (pp. 369, 364).
- `cal.1960-09-15.china-twelve-articles`: Tonghaikou's first rest day (p. 371).
- `cal.1960-09-18.china-twelve-articles`: the Mianyang county committee decides to spread the trial (p. 373). Dated "By Sept. 18".
- `cal.1960-09-18.china-twelve-articles-2`: the Jingzhou prefectural committee decides that every county will do the same (p. 373). Dated "By Sept. 18". A `follows` op puts the report, `cal.1960-09-18.china-leadership-5`, after both decisions.
- A `place-key` for Xiantao, and a `place` op that puts the Sept. 18 report there ("于仙桃", p. 373).
- `cal.1965-04.china-four-cleanups`: in April, the Hubei committee's plans and the debate on them (p. 830).
- `cal.1965-05-08.china-four-cleanups-2`: Hubei's enlarged standing committee meeting, dated "By May 8" (p. 830). A `follows` op puts the report after it.
- A `follows` op puts the Hebei report of May 10 after `cal.1965-05-10.china-four-cleanups-2`.
- An `edit` (base 7f385a54) and a `tag` op on `cal.1960-01-26.cuba`. Doc. 440's cite now points to the new reply ("Reply: [[cal.1960-01-27.cuba-3]]"). The `name:` tag for Dorticós came off, because the line does not name him.

## Duplicates

None of the adds is a true duplicate. When the merge flags them, settle every flag with `--take keep`. The flags fall on:

- the Jan. 27 and Jan. 28 Cuba entries (Washburn, Alekseyev, Dreier, Eastland, Roa);
- the Sept. 18, 1960 report and the two decisions it records;
- the Four Cleanups entries of 1964 (Taoyuan, Guizhou, Silver Plant and others), Nov. 1964 (Guangdong) and Feb. 1965 (Chen Village);
- the Niujiao entries of May 8, 1965, and the Hubei report of the same day;
- the Luo Ruiqing broadcast, the Peng Zhen talk and the Hebei report of May 10, 1965.

None of these is the same act as the entry it is flagged against.

## What waits, and on what

- Kistiakowsky, pp. 222–23 and 226: waits for a copy on the Drive.
- Boggs's memorandum of the 433d meeting, item 1 (pages 2–11, not printed): waits for the Eisenhower Library's copy.
- The text of Dorticós's statement (telegram 1790): waits for the State Department's Central Files.
- Hubei's "twenty articles" on levelling and transfers (p. 370): the report gives no date. This is a lead.
- In the trial's ten days, the women and part-time workers cleared 3,800 mu (p. 372). This is part of what the report says the trial achieved, not an act of its own, so it is left to `cal.1960-09-18.china-leadership-5`. That line already runs past 100 words.
