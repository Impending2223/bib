# Script jobs 4, 5 and 6 (Dec. 8–9, 2026)

These are items 4, 5 and 6 of the queue in `notes/handoff.md`, section B. Ruling 92 says they are done by script, with no readers. Each script has a dry run. A sample of each script's changes was read before it wrote anything. `./bib check` ends "0 errors". The fast tests pass (1,542).

Two of the three jobs are patches in `inbox/`. They pass `./bib patch-check` with no errors and no warnings. They are not merged yet; the session merges them.

## Item 4: transliterated names in italics

The script is `tools/cjk/italic_names.py`, run again with new rules. It reads every italic phrase that has Chinese or other characters with it and no name dot. It decides whether the phrase is a title or a person's name. A name takes the form of Nov. 25: roman type, in quotes, with the characters.

New rules this time:

- A phrase whose characters end in a word for a paper or a periodical (报, 周刊, 月刊, 杂志, 通讯, 评论, 新闻) is a title.
- A phrase followed by "weekly", "monthly", "quarterly", "review" or "gazette" is a title.
- A phrase with a title just before it ("Dr.", "Col.", "Mme.") is a name.
- A phrase with an office and a comma just before it ("the director, ...") is a name.

Counts: 1,304 phrases read. 1,260 are titles and stay as they are. 9 are terms and 7 are ships, and stay as they are. 4 are names, in 3 entries, and become quoted. 24 the script could not settle.

The four names:

- "Xigedi" and "Weihaxi" (`cal.1960-01-06.china-foreign-2`).
- "Baqijin" 巴齐金, "the director of the Moscow Planetarium, Dr. Baqijin" (`cal.1960-01-08.space-8`).
- "Fu Ming" 符明, head of the Soviet experts (`cal.1960-03-21.china-economy`).

Each of the three edits states `kind: reword`, as R22 asks. The patch is `inbox/2026-12-08-cjk-names-script.yaml`.

Titles the new rules settled include *Pyongyang Sinmun*, *Yugantar*, *Xinwen tiandi* (three times), *Xin jianshe* (twice), *Yangzijiang pinglun* (twice) and *Kakumei senshi*.

What is left: the 24 unsettled phrases are listed in `notes/cjk/names-hand-2026-12-08.tsv`, with the entry and the evidence. Most are titles of books or films with nothing in the line to say so: the classics (*Huainanzi*, *Shiji*, *Daodejing*, *Sanguozhi*), and films such as *Eryue* and *Nuchao*. Two are watch brands (*Luoma* 罗马, *Yingnage* 英纳格). *Hongqi* 紅旗 appears twice with evidence both ways. A person can settle the list in a few minutes.

## Item 5: "Mrs." and "Col."

The archive shows what this item is. The code that cuts a calendar line into sentences took the period in "Mrs.", "Col." and similar titles as a sentence end. So "Johnson to Mrs. Kennedy." was read as two sentences. Where a stored cut mark (`{3}`) sat after such a title, the line was split in the middle of a name.

Two changes fix it:

- `tools/bib/notemerge.py` now treats 23 titles as never ending a sentence: Mrs., Ms., Mme., Mlle., Messrs., Col., Lt., Maj., Capt., Brig., Gens., Adm., Cmdr., Cdr., Sgt., Gov., Govs., Sen., Sens., Reps., Rev., Msgr., Prof.
- A new script, `tools/claims/abbr_remap.py`, finds each stored cut that falls after a title. It removes the cut and moves every reference to the parts after it (claim maps, variants, visibility tags) to the new numbers.

Counts: 918 entries have parts that now join. 1,231 parts joined in all. Only 53 entries had a stored cut in the wrong place. The script removed those 53 cuts. These were written to `lists/cal/` directly, in 28 files, because no patch can move a cut. No words of any line changed.

Example: `cal.1964-08-25.elections-1964-2` read "... Mrs.{3} Johnson against it ...". It now reads "... Mrs. Johnson against it.{4}". The source that pointed to parts 3 and 4 now points to part 4.

The test goldens changed a little: the count of claims went from 2,348 to 2,346, and of claim spans from 9,270 to 9,261.

What is left: other abbreviations can still end a sentence or not ("Mass." for the State, "Inc."). The script cannot tell those cases apart, so they are left as they are.

## Item 6: time of day, tier 1

The script is `tools/times/from_lines.py`. It reads each day-dated entry that has no time yet. It also reads entries whose time range is only the kind's default range (`range_basis: kind`). It fills the time fields from what the entry's own line and note say. It changes no words.

What it reads:

- An hour in the line's first sentence, when the hour belongs to the act: "at 10 a.m.", "about noon", or a span's start ("10:40 to 11:06 a.m.").
- The part of the day in the line: "morning", "afternoon", "evening", "night", "midnight".
- The first item in a note's parenthetical for the same day: "(Feb. 11, 1960; morning)" or "10:30 a.m.". Chinese hours and parts of the day are read too: 下午5时45分 is 5:45 p.m.
- The zone, from the entry's `place:` field through the gazetteer. With no place field, it uses the place that opens the line.

What it refuses:

- An hour after a word for a message or report ("to Merchant", "says"), or after "until", "by", "before", "after", "since".
- An hour inside a plan ("to close at midnight", "for a meeting at 6 p.m.").
- An hour that appears only after the first sentence; ruling 52 says it is another act's.
- A part of the day tied to another act ("having killed ... in the night").
- Two hours that disagree, or an hour outside the part of the day the words give.
- A time that would put an entry before one it is set to follow.
- A place in two zones, or a State whose clock in that year is in doubt.

Counts: 408 entries get time fields.

- 64 get an exact time; 1 of those is marked approximate.
- 117 get a part of the day (`time_band`) with its range.
- 227 get a range with no part of the day: "night" as a whole, "midnight", and the like.
- 24 of the 408 replace a default range.

By year: 1960, 77; 1961, 52; 1962, 34; 1963, 47; 1964, 31; 1965, 48; 1966, 38; 1967, 25; 1968, 49; 1969, 7.

Examples:

- `cal.1960-02-17.elections-1960-primaries`: "Milwaukee. Kennedy has breakfast with seventy-five Wisconsin labor leaders." It gets the morning, Central time.
- `cal.1960-01-01.china`: "New Year's eve at Peking ...: at midnight crowds stream home." It gets midnight, Peking time.
- `cal.1960-02-11.china-leadership`: "Zhou Enlai to Guangzhou." The note cites Yang Shangkun's diary: "Zhou flies back from Zhanjiang, 10:30 a.m." It gets 10:30 a.m., Peking time.

The patch is `inbox/2026-12-08-times-from-lines.yaml`.

What is left:

- 377 entries have a time in their words that the script would not set. They are listed, with the reason, in `notes/times/from-lines-left-2026-12-08.tsv`. 288 of them have nothing that places the act, so the zone is unknown. 46 have an hour only after the first sentence. 11 have the hour after a message or report word. 10 have a part of the day tied to another act. 8 have a place in two zones. The rest are a few each.
- 143 entries that the clock-time pass of Nov. 25 had already read were skipped, so the script would not undo that work.
- In the samples read, about 1 change in 14 was wrong before the last rules were added. The rules were then tightened. Some errors may remain.
- Tier 2, the time from the sources themselves, is not done. It needs the sources read, so it is work for readers.
