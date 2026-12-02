# Audit: *Cankao xiaoxi*, Jan. 14, 1960

The patch audited: `inbox/2026-11-29-cn-press-19600114.yaml`. The reader's note: `notes/nyt/read-cn-press-19600114.md`. The dating rows: `notes/nyt/dating-2026-11-29-cn-press-19600114.tsv`.

## What was read

I fetched the four pages of *Cankao xiaoxi* of Jan. 14, 1960 from cn.govopendata.com with curl and read all 41 items, each one whole: 8 on page 1, 7 on page 2, 10 on page 3, 16 on page 4.

The owner's word of Dec. 1, 2026 limits this audit to *Cankao xiaoxi*. I read nothing of *Renmin ribao*. The brief's points about the Lê Đức Thọ article, the Hanoi rally of Jan. 5, the counties 屯长县 and 西礼县, the "one-dragon" entries and the paper's own editorials concern *Renmin ribao*, so I passed them over. The brief's counts (17 new entries, 7 cites, 1 variant, 1 check) do not match this patch, which held 48 new entries and 4 cites; I audited the patch as it stands.

I also read the *Congressional Record* for Jan. 11, 1960, Senate, pages 188 to 221 (govinfo, the bound edition), and the Daily Digest for that day, to settle which Senator Case spoke.

## The reader's rulings

The reader entered every item but four. Each of the four reports events before Jan. 1, 1960: the *Asahi* piece of Nov. 29, 1959 on the Liberal Democratic Party's succession, the Afghan editor dismissed by Dec. 31, 1959, the *Observateur* article of Dec. 17, 1959, and the *Financial Times* report of Dec. 30, 1959. I agree with all four. One more event is out of the span: the *Daily Telegraph* says the *George Washington* was commissioned "last week"; the tree already dates that to Dec. 30, 1959 (`cal.1960-01-04.defense`).

The reader passed nothing over under R18a. Nothing in this copy is cut short.

## Events the reader missed, now added (7 entries and 1 thread)

- `cal.1960-01-12.south-asia-2`: the Congress's 65th session formally opens at Bangalore. The reader had put this opening in the same line as the Working Committee's afternoon vote, so the afternoon time also covered the opening. R25b says to split them, so the opening is now its own entry.
- `cal.1960-01-12.european-community-3`: the Six meet at the French Foreign Ministry right after the evening session. It follows the conference entry.
- `cal.1960-01-13.european-community`: the Seven's ministers meet at the British Embassy on the morning of Jan. 13. The paper reports this meeting only in advance, so the entry has a Check that it was held.
- `cal.1960-01-11.japan-4`: Foreign Ministry experts speak at Tokyo about the African market. This is AFP's Tokyo report. The reader had put it in the same line as the London session.
- `cal.1960-01-10.africa-4`: the Kenya authorities bar Mboya and Marshall from a political meeting. Mboya's statement (`cal.1960-01-10.africa-3`) now follows it.
- `cal.1960-01-08.africa-4`: Nkrumah lunches with Macmillan. UPI mentions it in its rally report. The entry has a Check on whether this lunch is where the talks of `cal.1960-01-08.africa` took place.
- `cal.1960-01-11.soviet-union-10`: Mansfield answers Case on the Senate floor (106 Cong. Rec. 214–15). I found this in the Record while checking Case. It follows Case's entry.
- `cal.thread.cambodia`: a new thread. My ruling on it is below.

## Mends to the patch

- Case: the Record shows the speaker was Francis Case of South Dakota, not Clifford Case. I changed the tag to `name:case-francis-h`, cited 106 Cong. Rec. 214 first (for Case's words), and quoted his words from the Record.
- `cal.1960-01-14.africa-algeria-morocco`: the series ran in *Le Figaro* on Dec. 22–25, 1959, which the Jan. 13 entry shows, so the article itself is out of the span. I rewrote the entry as *Cankao xiaoxi*'s printing of the second part on Jan. 14, with the paper's own heading. It is placed at Peking, has `press-and-broadcasting` in `also`, and points back with "See [[cal.1960-01-13.africa-algeria-morocco]]", as the Jan. 13 audit asked.
- Newsweek: the AP says *Newsweek* reported "Monday". Under a dispatch of the 12th, Monday is Jan. 11. The entry is now dated Jan. 11 and its id is now `cal.1960-01-11.europe-and-the-alliance-britain-2`. The ledger claim for the old id was dropped.
- Sihanouk's article: it is now filed under the new `cambodia` thread, with `yugoslavia` in `also`. Its id is now `cal.1960-01-09.cambodia`.
- Dated "By" the report, under R15a: *U.S. News & World Report* (By Jan. 12), the Iraqi parties committee (By Jan. 11), the Dahomey conference (By Jan. 10) and the car output figures (By Jan. 5). Each has "Check: the day".
- Congo: the congress the Chinese calls 基桑图 is at Kisantu. The patch said Kisangani.
- The *Washington Post* writer's name came out of the line and into a Check.
- The London session of Jan. 11 now has its afternoon time, from 今天下午.
- I took out two Checks that the item itself answers: the day of the *Times of India* report (the item says "today") and the Sunday start of the Japanese conference (the dispatch of the 11th confirms it).
- The UPI line on Western diplomats was reworded so that it says plainly who called the speech "a slap in the face".
- Bombay: White's statement and the New Delhi embassy's denial now follow the Chinese consulate's press conference. Both lines say they answer it.
- In the dating rows, the Bizri row had the time words 今晚, which the item does not contain. I fixed it. I also added rows for the new entries and changed the rows for the ids that moved.

## The cites on other entries (R32, R34)

- `cal.1960-01-08.south-asia-3` (Nehru's press conference): the added words now give Nehru's own points and then the *New York Times*'s reading of them, with the paper's name in the line. Words the line already had were not repeated.
- `cal.1960-01-12.european-community`: the added words now hold only the conference itself (Luns as chairman, Dillon's three proposals). The Six's and the Seven's meetings are now separate entries.
- Adenauer: the Jan. 13 audit split the old entry. The speech to the West Berlin assembly is now `cal.1960-01-11.europe-and-the-alliance-federal-republic-2`, and the reader's ops now point to that id. The reader's `primary` op had no `on:`, so it claimed the whole line. It now names the one sentence the Reuters item bears out ("With the Geneva foreign ministers' conference ended ... where it stopped."). The added words are now only "He warns against compromise on Berlin." (from UPI). The dateline clause was taken out.
- `cal.1960-01-11.indonesia-2`: the item does not bear out any whole sentence of the line, so I struck the reader's `primary` op. The added words, which carry their own cite, now give Antara's two facts and the correspondents.

## Follows for the replies to Adenauer

The brief asked for `follows` on the three replies. R25c says a `follows` link runs only within one day, and that across days the dates give the order. Only the British officials' remark of Jan. 11 shares a day with the speech. It takes `follows` naming `cal.1960-01-11.europe-and-the-alliance-federal-republic-2`. The Foreign Office spokesman and the UPI report are both of Jan. 12, so they take no link. Under R0 the reader's brief wins here over the batch brief. I found nothing on the page that puts those two Jan. 12 items in order.

The Jan. 13 patch was merged into the working tree while this audit ran, so patch-check has now tested the Adenauer ops and the See link to `cal.1960-01-13.africa-algeria-morocco`. Both pass. If that merge is undone, patch-check cannot test them until the Jan. 13 patch is merged again.

## The same-day duplicate flags

I compared every flagged pair with the tree and the ledger. All of them are distinct events, and none should be combined. The new entries are distinct too: the session's opening from the Working Committee; the Six and the Seven from the conference; the Tokyo experts from the Kawashima and China-specialist entries; the barring from Mboya's statement; the lunch from the rally and the talks; Mansfield from Case; and Newsweek from the British officials. At the merge, `resolve --take keep` applies to each.

## The Cambodia thread

My ruling: make it. No thread for Cambodia exists. The tree holds about 400 entries tagged `polity:kh`, filed under China's foreign affairs, Zhou's foreign affairs, Laos and Vietnam diplomacy. R2 tells a reader to propose a new thread where no thread fits, and ruling 34 (Canada, Mongolia, Singapore) made threads for countries in the same position. The patch adds `cal.thread.cambodia` ("Cambodia: Sihanouk, the government, its neutrality and its neighbors."). It is placed after Burma. This patch moves no entries already in the tree. The session should record this ruling in `notes/owner-rulings.md` and decide whether the older entries move, as ruling 34 did.

## Fields and names

I checked the time, place and date fields on every entry. Each `time_range` matches `band_range`. The time on the Quemoy shelling is the start of the twelve hours, and its note says so. The names follow the tree's forms: Qasim, Xiamen, Quemoy (Jinmen). The names the Chinese gives only by surname keep their Checks. Kelly (Edna F. Kelly is the probable match) and the agency names are not settled.

## Is the patch fit to merge?

Yes. `./bib patch-check` shows 0 errors and 83 warnings. The warnings are the duplicate prompts discussed above and the polity tags.
