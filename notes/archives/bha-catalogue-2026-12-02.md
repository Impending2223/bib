# The Banned Historical Archives: a catalogue of every book

Dec. 2, 2026. This is queue item 1 of `notes/proposals/banned-historical-archives-queue-2026-12-02.md`. A script made it. No book was read and no calendar entry was written.

The list itself is `notes/archives/bha-catalogue-2026-12-02.tsv`, one row per book. The script is `tools/daybook/bha_catalogue.py`. The famine database's counts by year, and those of the three other Song Yongyi databases, are in `notes/archives/bha-ccrd-by-year-2026-12-02.tsv`.

## Where the book list is

- The Hugging Face copy is out of date. It holds 5,258 config files. The archive's GitHub repos hold 7,163.
- The GitHub repos are `banned-historical-archives/banned-historical-archives0` to `…30`. Each has a branch called `config` that holds only the config files. Those are what the script reads.
- Archives 13 and 26 hold no config files. They hold plain-text files only.
- Two config files carry one id (`fb28741c-…`, archives1, the same speech by Zhang Chunqiao). The catalogue keeps the first. So 7,163 files make 7,162 books.
- The first look said about 2,580 books. That was the Hugging Face copy at that time. The archive has grown, and the first look missed the GitHub branches.

## How many books, and how many in the span

- The archive has 7,162 books.
- 2,316 of them have a list of articles in the config. The other 4,846 have none. Their articles have not been listed yet, so the archive says nothing of their dates.
- 135 books are marked internal (内部). 536 are marked official.
- 979 books have at least one article dated from Jan. 1, 1960 to Jan. 20, 1970. Together they hold 14,374 such articles.
- Three of those 979 are Song Yongyi's databases. Their documents make 9,203 of the 14,374: the Cultural Revolution database, 5,682; the famine database, 3,382; the anti-rightist database, 139.
- The other 976 books hold 5,171 articles in the span.
- The database of the political campaigns of the 1950s has no document in the span. Its latest dated documents are of 1959.
- 60 of the 979 books are marked internal. They hold 6,825 of the articles.
- An article with no month or day counts from the first of the month or the year. A range counts by its first date.
- The two newspaper databases (*Renmin ribao*, *Wenhui bao*) and *Jiefangjun bao* have no article list in the config, so they show no articles. Their articles are in data files that this job did not read.

## The twenty largest by articles in the span

Each line gives the title, the folder, the articles in the span, and the whole book's article count.

1. 中国文化大革命文库（第三版）, the Cultural Revolution database, archives9: 5,682 of 8,291.
2. 中国大跃进-大饥荒数据库, the famine database, archives9: 3,382 of 6,459.
3. 毛泽东思想万岁（1961年-1968年）, archives3, internal: 370 of 380.
4. 中共党史教学参考资料 第25册, archives3, internal: 323 of 350.
5. 毛泽东全集第50卷, archives0: 220 of 233.
6. 毛泽东全集第49卷, archives0: 211 of 211.
7. 无产阶级文化大革命参考资料（1966年）, archives3, internal: 207 of 235.
8. 毛泽东全集第45卷, archives0: 195 of 195.
9. 毛泽东全集第47卷, archives0: 194 of 194.
10. 毛泽东全集第48卷, archives0: 190 of 190.
11. 毛泽东全集第44卷, archives0: 182 of 182.
12. 毛泽东全集第46卷, archives0: 164 of 164.
13. 毛泽东全集第43卷, archives0: 158 of 177.
14. 中共党史教学参考资料 第26册, archives3, internal: 153 of 245.
15. 中国反右运动数据库, the anti-rightist database, archives9: 139 of 11,055.
16. 上海工人革命造反派代表会议文件汇编（上海1967.12）, archives1: 27 of 27.
17. 毛泽东思想万岁（1958.1-1960）, archives3: 27 of 187.
18. 向陈再道讨还血债, archives16: 27 of 27.
19. 红旗一九六九年第八期, archives2: 20 of 20.
20. 文革通讯第16、17期, archives15: 20 of 20.

These twenty hold 11,891 of the 14,374 articles. The two databases and the eight volumes of *Mao Zedong quanji* (vols. 43 to 50, dated 1959 to 1970) are most of it.

## Which are already on our cards

- The script compared each title with every card's title and characters, as toneless pinyin. This lets simplified and traditional characters, and the cards' romanization, meet.
- 38 books match a card outright. 140 more match doubtfully; the TSV marks these "?". Most doubtful ones are volumes of a series, or a title that sits inside a card's title.
- In the span, only three books match outright: *Xuexi wenjian* (two volumes) and the Cultural Revolution database. Thirty-one more match doubtfully.
- The Cultural Revolution database is on the card `w.song-yongyi-zhongguo-wenhua-dageming-wenku`. The archive's copy is a second copy of a work we have.
- The famine and anti-rightist databases have no card.
- *Mao Zedong quanji* has no card. A search for the title finds none. Its volumes 43 to 50 (1959 to 1970) hold 1,494 articles in the span.
- *Zhonggong dangshi jiaoxue cankao ziliao* has a card (`w.zhonggong-dangshi-jiaoxue-cankao`, "24 vols."). The archive holds volumes 25 and 26. The card is the same series, but it counts 24 volumes, so these two volumes may not be on it.
- *Wuchanjieji wenhua dageming cankao ziliao* (1966) has doubtful matches to cards `w.wuchanjieji-wenhua-dageming-cankao` and its 1967 sibling. The years and the volume have not been compared.

## The 1961–68 *Mao Zedong sixiang wansui*

- It is not one of the seven *wansui* cards in `works/m.yaml`, as far as titles and dates can tell. The seven are `w.mao-zedong-sixiang-wan` (1960–1967), `-1967` (*xu er*), `-1969`, `-2` (1958–59), `-3` (July 1967), `-n-d` ([Shanghai?], [1968?]) and `w.mao-zedong-sixiang-wansui-beijing-1967`. The script lists the first six, plus the Beijing card, as doubtful matches because they share the title.
- It is, very likely, volume 5 of the five-volume Wuhan edition of 1968. Our own note on the Drive additions (`notes/drive-additions-2026-11.md`) already describes that edition, and says none of the seven cards is it.
- Three facts support this. The archive's other *wansui* volumes are titled 1913–1943 and 1943–1949 with "1968年武汉版", 1949.10–1957.12, and 1958.1–1960. That is the set's five spans. Its dates run Jan. 13, 1961 to Apr. 16, 1968, and our note gives vol. 5 as 1961.1–1968.5. And the archive's scan has 360 pages, as the note gives for vol. 5, and it carries the same mark, "internal study, not to be passed on" (内部学习·不得外传).
- I did not compare the pages. The first look said no publisher shows on the cover. The Wuhan reading comes from the titles of the sister volumes, the dates and the page count.
- The archive lists 380 articles in this volume. 370 fall in the span. The other ten are undated.
- A card for the Wuhan set is still to be made. That is the Drive note's finding, and the archive does not change it. The archive's copy is a second copy of a volume we already hold.
- The archive's volume of 1958.1–1960 (vol. 4 of the same set) holds 27 articles in the span, all of 1960.

## The famine database by year

The archive's copy holds 6,459 documents. Each is counted by the year in its date field. Where a document gives no month or day, its year counts all the same.

- 1949: 4. 1950: 1. 1953: 16. 1954: 60. 1955: 94. 1956: 136. 1957: 287.
- 1958: 1,320.
- 1959: 1,133.
- 1960: 1,110.
- 1961: 954.
- 1962: 570.
- 1963: 394.
- 1964: 251.
- 1965: 78.
- 1966: 4. 1967: 19. 1968: 1. 1970: 1.
- 1979 to 2004: 26 in all (1979, 8; 1980, 6; 1981, 1; 1982, 2; 1983, 1; 1985, 2; 1987, 1; 1988, 1; 1996, 1; 1999, 1; 2004, 2).

- In the span (Jan. 1, 1960 to Jan. 20, 1970): 3,382 documents. Before it: 3,051. After it: 26.
- The years 1959 to 1962 hold 3,767 documents.
- The first look sampled 60 documents. In that sample 1961 had the most. In the whole database 1958 does, then 1959 and 1960.
- 1960 and 1961 together hold 2,064. That is the weight of the database for the calendar, beside *Renmin ribao*.

The other three Song Yongyi databases, by year, are in the by-year TSV. The Cultural Revolution database has 8,291 documents; its peak years are 1967 (2,708) and 1966 (1,300). The anti-rightist database has 11,055; 1957 alone has 8,665. The campaigns database has 9,781; 1950 to 1956 hold most.

## What the catalogue does not do

- It reads no article's text and no scan.
- It does not count the articles of the 4,846 books that have no list, or of the newspaper databases.
- The matching to cards is by title only, as a first pass. A "?" means look before relying on it.
- The anti-rightist and campaign databases' first dates run back to 1929 and 1938. Those are the documents' own dates.
