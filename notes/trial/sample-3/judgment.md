# Sample 3: the judgment

The source is *Cankao xiaoxi* of Jan. 14, 1960, pages 1 to 4, read whole on cn.govopendata.com. For two differences I also read the Congressional Record of Jan. 11, 1960, pages 214 and 215, on govinfo. For four I read entries already in the tree (`./bib show`). Each row of `judgment.tsv` gives the page read and the reason in one sentence.

## Counts

There are 73 differences.

By ruling:

- A right and B wrong: 19
- B right and A wrong: 5
- both right: 49
- neither: 0
- the reader right against both: 0

By kind:

- a fault of the reader found by A and missed by B: 17 rows
- a fault of the reader found by B and missed by A: 5 rows (3 faults; one fault takes three ops)
- a wrong change made by A: 0
- a wrong change made by B: 1
- form or wording, with no fault on either side: 30
- the same change made both ways: 20

Of the 30 rows of form, 21 differ only in the form of the title in the cite. B writes the English title first and the Chinese after it in brackets. The reader and A keep the Chinese title first and the English after it. The tree uses both forms, and no rule or ruling of the owner settles which. B made the same change in most other rows too.

Of the 20 rows of the same change, most are entries both audits added that the reader had missed or had folded into another entry, under two different ids. These are: Nkrumah's lunch with Macmillan (nn. 6, 7); Sihanouk's article on Tito (nn. 11, 12); the barring of Mboya and Marshall (nn. 16, 17); the *Newsweek* item on Macmillan and Peking (nn. 28, 29); the Japanese Foreign Ministry experts at Tokyo (nn. 33, 34); the Six's evening meeting at Paris (nn. 54, 55); the opening of the Congress session at Bangalore (nn. 57 to 59); the Seven's morning meeting of Jan. 13 (nn. 61, 62).

## Faults of the reader that A found and B missed

1. The motor output figures of 1959 are dated by the dispatch, so "By Jan. 5", with "the Chinese reports" taken out of the line (n. 1).
2. The Dahomey conference announcement is dated by the dispatch, "By Jan. 10" (n. 14).
3. Mboya's statement follows the barring of the meeting, and A records the order with `follows` (n. 15).
4. The barring of Mboya and Marshall has no day of its own, so "By Jan. 10" (n. 16).
5. The Japanese diplomats' London meeting opened on Sunday, Jan. 10, as the dispatch of the 11th shows, so the reader's Check on the day was not needed (n. 21).
6. The Iraqi committee on party applications is dated by the weekly's report, "By Jan. 11" (n. 36).
7. Mansfield's reply to Case in the Senate on Jan. 11 is a dated act, read from the Congressional Record (n. 37).
8. The day of the *Times of India* report is given by the page ("today"), so its Check was not needed (n. 39).
9. The Congressional Record is cited first for Case's remarks and quoted from (n. 42). Both audits corrected Case to Francis Case of South Dakota.
10. The London meeting's second day ended in the afternoon, and A sets the time range (n. 45).
11. White's denial follows the Bombay consulate's statement (n. 46).
12. The Embassy's evening denial in New Delhi follows the same statement (n. 47).
13. The *U.S. News & World Report* item is dated by the AP report, "By Jan. 12" (n. 60).
14. The second part of Jaquet-Francillon's article, as the paper's own printing, takes `place: peking` and the press thread, as the first part does in the tree (n. 63).
15. The reader's words on Nehru's talk of Jan. 8 made his own statements part of the *Times*'s reading; A puts the statements first and the *Times*'s reading after (n. 65).
16. The reader's words for Adenauer's speech repeated a clause the line already held and put "reported by Reuters and UPI" into the line; A adds only the new claim and cites the Reuters item for the old one (n. 66, with n. 73).
17. The British officials' remark of Jan. 11 follows Adenauer's speech of that day (n. 71).

## Faults of the reader that B found and A missed

1. The *New York Post* column: the reader wrote that the Titan plans came after two tests blew up on the pad, which the page does not say, and gave Allen a middle initial the page does not give (n. 3).
2. Kalonji, named in the Congo line, was not tagged or named; B tags him as Albert Kalonji (n. 13).
3. The Bombay consulate's statement of Jan. 12 was already in the tree as `cal.1960-01-12.china`, from FRUS. The reader made a second entry for it. B struck the new entry and added its words and its Check to the old one (nn. 48, 68, 70). A kept the second entry.

## Wrong changes

A made none.

B made one. On the shelling of Quemoy, B replaced the hour the record gives (8:30 a.m.) with a twelve-hour `time_range`. The calendar-by-day guide keeps a range for a span of the day where no hour is given, never beside a `time` (n. 23).

Smaller faults inside rows ruled for the other audit, not counted as wrong changes: B's line on Jaquet-Francillon names *Le Figaro* and the dates Dec. 22 to 25, 1959, which this page does not give (n. 63); B puts Chinese characters after two American names in the *Post* entry (n. 3); A's entry for the Six's evening meeting leaves Dillon untagged, and B's leaves out "The words:" (nn. 54, 55); A's follows links in nn. 46 and 47 point to the entry B rightly struck as a duplicate, which would resolve once the two are joined.

## What I could not rule on fully

1. The new thread `cal.thread.cambodia` (n. 64). A proposes it and B only uses it. The thread is in the tree now; it was merged on Dec. 3. Whether it had to be proposed depends on the tree each audit worked from, which I cannot see without knowing which audit ran when. I ruled it as form.
2. B's names op adding Dillon to `cal.1960-01-12.european-community` (n. 72). The line already named Dillon from its FRUS reading, so the tag was most likely there before. The tree's history here does not go back far enough to show the entry's tags before the patch. I ruled it as form.

## A note on what I saw

Several entries this patch touches are already merged into the tree, and `./bib show` printed them. Their wording matches one audit's in some places. I did not open any of the files the brief forbids, and I ruled each difference on the source's page, not on what the tree holds.
