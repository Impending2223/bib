# Audit of run waiting-qian (Opus, Dec. 10, 2026)

The patch is `inbox/2026-12-09-cuhk-waiting-qian.yaml`. The reader's section is "## Run waiting-qian" in `notes/book-checks/qian-xiangli-lishi-de-bianju.md`. The brief is `notes/briefs/cuhk-history-audit.md`. After the corrections, `./bib patch-check` shows 0 errors and 4 warnings. All edit bases matched the tree when the audit ended.

## What I read again

- Qian Xiangli, pp. 156 (with n.8), 205 (nn.24–25), 208 (n.26), 245, 417, 491 and 492, as page images. The offset PDF = printed + 10 holds on all of them.
- Bo Yibo, *Ruogan zhongda juece*, II, 927 and 1047–49, as page images (PDF = printed − 566). I read 927 again at 400 dpi for the hall's name.
- *Liu Shaoqi zhuan*, II, 902, as a page image (PDF = printed + 37).
- *Chen Yun zhuan*, the epub the reader used: chapters 30 and 32, the passages at each note the reader cited, and the notes themselves.
- *Mao Zedong zhuan*, the epub, chapter 70, the passage of July 8–10, 1962.
- The tree's entries for every day and month the patch touches, and the ledger.

I read no record or page the reader did not read.

## What I found and changed

**The card for the *Chen Yun zhuan*.** The reader cited `w.chen-yun-zhuan` and wrote "2015 ed., no page numbers" in each parenthetical. That card is the 2005 edition. The epub is the 2015 edition in four volumes (陈云传（一）–（四）), and the series has a card for it: `w.jin-chongji-chen-yun-zhuan`. Every cite now uses that card. Chapters 24–35 are in its third volume, so each cite reads "III, ch. 30 …" in the form the tree uses for the *Mao Zedong zhuan* epub ("V, ch. 69 n.25"). I took the words about the copy ("2015 ed., no page numbers") out of every parenthetical, since a note says nothing about a copy. With the right card, the 2005 pages behind "To check:" (II, 1233, 1243, 1311) stay there, unread, as they should. With the wrong card, the merge would have taken them out of "To check:" as if read.

**Note numbers in the *Chen Yun zhuan* cites.**
- `cal.1961-01-18.china-leadership-5`: the reader gave nn.7, 22, 23. Note 23 is the sugar reckoning from the speech of Jan. 19 (the *Wenxuan* pages the book gives for that speech). Changed to nn.7, 22.
- `cal.1961-01-19.china-leadership-8`: the reader gave nn.12, 18, 22, 23. Note 22 is the plenum speech of Jan. 18. Changed to nn.12, 18, 23.
- `cal.1962-04-16.china-leadership-2` (add-words, cited "ch. 32 nn.40, 42"): note 42 is about the Canton conference of March 1961 and household contracting, not about the compilation. The fifteen pieces are in the text after Liu's letter of Apr. 16, which has no note of its own. The title change is in Deng Liqun's recollection (n.40), and it was He Jun 何均 who objected to the first title. The reader left him out and wrote the first title's romanization wrong ("jine nianlai"). See the next item for where these words went.

**A duplicate new entry.** The reader's new entry `cal.1962-03.china-retreat-1962-5` (Liu, back from Wuhan, has Deng Liqun collect Chen Yun's talks) is already in the tree as `cal.1962-03.china-economy`, with the same `at: after 1962-03-18`. I dropped the add and released its ledger claim (`./bib ledger drop`). The reader's sources now go on the tree's entry:
- a cite of *Liu Shaoqi zhuan*, II, 902;
- add-words, from that page, saying Liu held Chen's talk of Feb. 26 a guide to present work;
- a cite of the *Chen Yun zhuan*, III, ch. 32 n.40 (Deng Liqun's recollection);
- add-words for the title change on He Jun's objection and for the fifteen pieces (Jan. 25, 1956, to the Qingpu report of Aug. 8, 1961). These moved here from the reader's add-words on `cal.1962-04-16.china-leadership-2`, which already gives the title;
- a names op for He Jun (`name:he-jun`, already in the register);
- "To check:" for Deng Liqun's interview of Mar. 25, 1998.

**Qian 245.** All six entries the reader cited already cite Qian 245. Run v5-1962c added those cites, bare, and claimed the page for every part of each line. The reader's six cites, each with a new parenthetical, would have printed the page a second time on each entry. Most of what the parentheticals held was the author's judgment. I replaced them:
- Each bare cite is narrowed by `on:` to the part the page bears out. On `cal.1960-04-16.china-leadership`, part 1 (the article printed). On `cal.1960-06.china`, part 1 (the WFTU council clash). On `cal.1960-06-24.soviet-union`, part 2 (the talks turn on China). On `cal.1960-07.china`, part 1 (the recall). On `cal.1960-11-05.soviet-union`, part 1 (Peking, then Moscow). The page is a chapter opening and gives none of the other parts.
- `cal.1960-02-04.soviet-union`: add-words, cited to the page's existing item: China declares at the meeting that no disarmament agreement made without China's part and signature binds China, and Khrushchev is much displeased. The page gives this, and the line lacked it.
- Qian's judgments now go in the gloss, as R19b says, each dated 2008 and cited to 245. On "Long Live Leninism": the Chinese party turned its point against modern revisionism, and the dispute sharpened. On Bucharest: after the WFTU clash and Bucharest, the parties were near an open break. On the recall: great harm to the economy and to people's state of mind. On Liu's November visit: China made some concessions afterward, and the open polemic paused from 1961 to mid-1962.

**Qian 417.**
- New entry `cal.1965-11.china-mao-2` (Mao goes on to Hangzhou, the Liu Zhuang villa). The page bears it out. Its date was "after the 19th". The tree has Mao still at Shanghai on Nov. 24 and 25 (`cal.1965-11-24.china-leadership`, `cal.1965-11-25.china-leadership-4`). So `when` is now "Nov., after the 25th" and `at: after 1965-11-25`, and the Check says why.
- Qian prints traditional characters, so the characters follow the page: 毛澤東, 劉莊別墅, and West Lake as 西子湖.
- Qian's sentence that during the tour the whole country was turned upside down goes in the entry's gloss.
- The reader's add-words on `cal.1965-11-13.china-leadership-5` ("out of Peking for more than half a year") repeated a fact already in `cal.1965-11.china-leadership-4` ("will not set foot in Peking again until mid-July", Li Zhisui). In its place, Qian 417 is cited on that sentence of `-4`, with the half year in its parenthetical.

**Bo Yibo 927 (new entry `cal.1961-05.china-sixty-articles`).**
- The hall's name: at 400 dpi the second character is still not legible, and it does not look like 垺. I took the characters out of the line. The Check gives the name as printed, 大□滩, and says that the reading 垺 is not confirmed.
- I added "Made public:" with Bo's volume II (1993). The survey was an internal report.
- I dropped the "See" to the letter of May 9, which pointed forward. The letter is named in words in the parenthetical instead.
- The letter's entry, `cal.1961-05-09.china-leadership`, already reports the survey as part 6 of its line. The survey is still a separate act from the letter that reports it (R17; R59 point 4), so I kept the new entry.

**Bo Yibo 1047–49.**
- `cal.1962-02-21.china-leadership`: the parenthetical holds what the line already has. The rest of the page went into the line by add-words, citing II, 1048: steel 7.5 million tons, capital construction 5.95 billion yuan, the 1958–61 revenue inflated, and Zhou proposing a broad readjustment that all agree to.
- The same entry: the cite of Bo would have taken "Bo, II, 1051–1052 (cited by Yang Jisheng, I, 72 n.72)" out of "To check:", though those pages are unread. A Check now keeps them in view.
- The same entry: Bo's own verdict (1993) on the meeting goes in its gloss: a continuation of the Seven Thousand Cadres Conference, which gave a fairly complete answer.
- `cal.1962-02-23.china-leadership-5`: add-words, citing II, 1049: of the five points, the first two are basic and the other three follow from them.

**The other *Chen Yun zhuan* cites (R33b: what the parenthetical holds goes into the line).**
- `cal.1961-01-19.china-leadership-8`: the conference sits in Huairentang, Mao presiding. Added by add-words, with Mao's name and tag and `place: peking`.
- `cal.1961-05-31.china-leadership`: Liu Shaoqi presides at Huairentang, and his own words that day on the swollen non-farm population. Added by add-words, with Liu's name and tag. This is one sitting, so it is not split by speaker (ruling 114).
- `cal.1961-06-28.china-leadership-2`: city-born workers are in general not cut; all leave their posts, and none go down on wages. Added by add-words. The cite is narrowed to the part on who goes home.
- `cal.1961-01.china-leadership`: the parenthetical had Yao Yilin's recollection that sales began the same day in four cities. It is now in the line as his account, with his name and tag; the entry also gets a Names line for Chen Yun. The parenthetical's "the book gives no forty cities or 1961 sales" is now a Check. Xue Muqiao's (1991) and Yao Yilin's (1995) totals of money drawn back, and Chen Yun's own later figure (ch. 32 n.28), go in an *Estimates* gloss.
- `cal.1962-03-07.china-leadership-3`: the reader's parenthetical said Chen's heart trouble came back "within days" after the meeting. The book says it came back a few days after the State Council meeting of Feb. 26, and that he went to the meeting of Mar. 7 and 8 ill. Corrected. The pinpoint is now ch. 32 n.31, the note on his talk.

**Notes the book cites, put behind "To check:"** (R35a; the reader had added none).
- The record of Chen Yun's plenum speech, Jan. 18, 1961.
- The record of Liu Shaoqi's speech, May 31, 1961.
- The record of Chen Yun's speech to the bureaus' first secretaries, Nov. 10, 1961.
- Deng Liqun's book of 1981, p. 6, on `cal.1962-03.china-retreat-1962`.
- Deng Liqun's interview of Mar. 25, 1998, on two entries.
- *Chen Yun yu xin Zhongguo jingji jianshe*, 41.
- *Xue Muqiao huiyilu*, 273.

**The *Mao Zedong zhuan* cite** on `cal.1962-07-09.china-leadership-2`. The talks of July 9 and 10 are in the text after n.28, not in the note. The pinpoint is now "V, ch. 70", and the parenthetical says where the passage is. I took out "the 2010 ed.": the card is the edition the copy is cited as.

**The reader's statements in the section that do not hold under R35a.** The reader wrote that the *Chen Yun wenxuan*, III, 161, behind Qian 156 n.8, "is read, as quoted" because the *Chen Yun zhuan* quotes it. The reader wrote the same of Deng Liqun's 1981 book, p. 6. A quotation in another work is not a reading of the record. Both stay behind "To check:", and the patch does not take them out.

## The pages, and the reader's list of items after the span

- The reader's "Passed over" list names only the items after the span on 491–92: Yang Zhenning learns of Deng Jiaxian's work in 1971, they meet again in 1971, and the decision of Sept. 18, 1999. All three fall outside R1's span, and the pages bear that out. The list is right.
- I checked each dated event on 245, 417 and 491–92 against the tree. Apart from the changes above, each is in the tree and cites its page.

## What the merger must do

- `./bib resolve cal.1961-05.china-sixty-articles --take keep`. The flag names `cal.1961-05.china-leadership-12` (Chen Yun at the May–June work conference), a different event.
- `./bib resolve cal.1965-11.china-mao-2 --take keep`. The flag names `cal.1965-11.china-leadership-4` (Mao leaves Peking, by Li Zhisui) and `cal.1965-11.china-mao` (the sleeping pills), both different events.
- No duplicates to combine. The reader's third "keep" (`cal.1962-03.china-retreat-1962-5`) no longer applies: that add is gone, folded into `cal.1962-03.china-economy`.
- The Check on "Deng Xiaoqun" in `cal.1962-04-16.china-leadership-2` stays for patch m's merger, as the reader said.

## Persons and works for the session

- Persons with no name key: none. He Jun (`he-jun`), Yao Yilin (`yao-yilin`), Liu Shaoqi, Mao Zedong and Chen Yun all have keys.
- A work the *Chen Yun zhuan* cites with no card: Yao Yilin, *Yao Yilin baixi tan* 姚依林百夕谈, ed. Yao Jin 姚锦, in *Zhuanji wenxue* 传记文学, 1995 no. 12 (ch. 30 nn.21, 24). Once it has a card, it goes behind "To check:" on `cal.1961-01.china-leadership`.
- The *Chen Yun wenxuan* of 1995, vol. 3, has no card of its own. The tree files it under `w.chen-yun-wenxuan-1956` (the 1986 edition).

## What waits for a Sonnet reader, then an Opus audit

- *Chen Yun zhuan*, III, ch. 32 n.30: Xue Muqiao's recollection that after the Xilou meeting Liu told Chen Yun to make the Finance and Economic Group a body that decides policy, not one that advises. This is a dated act ("after Xilou"), and a reader is to enter it. The reader left it in a parenthetical on `cal.1962-04-19.china-leadership`.
- *Chen Yun zhuan*, III, chs. 30–32: the dated events the reader left (the reader's own "Leads and left"). Also the author's judgments, for the gloss. Examples: the dear sweets "a measure effective without moving the whole"; Chen's import decision called "decisive"; the Finance Group's revival "the organizational guarantee" of the readjustment.
- The four volumes of the 2015 *Chen Yun zhuan* are on the Drive as PDFs with printed pages. A reader can pin each chapter-and-note cite of this patch to its printed page in vol. III.
- Bo Yibo, II, 1051–52 (cited by Yang Jisheng, *Tiandi fanfu*, I, 72 n.72), on `cal.1962-02-21.china-leadership`.
- Still unread and behind "To check:", as the reader reported: *Chen Yun wenxuan*, III (1995), 161; Deng Liqun (1981), 4–6; *Chen Yun nianpu* (2000), II, 120; *Mao Zedong zhuan* (2003), II, 1232; *Zhou Enlai zhuan*, II, 685; *Li Xiannian lun caizheng*, II, 7–8; Jia Wenping, *Zhenli yu mingyun*, 143–97; Tan Qilong's paper (2002); *Nanda bainian shilu*, II, 128; Ponomarev (Shanghai, 1974); *Wang Jiaxiang xuanji*; Chervonenko's diary (1996 no. 3). The reader searched the Drive for each and did not find it.

## For the session (outside this patch)

- `cal.1970.china-bomb` (Yang Zhenning asks many times after Deng Jiaxian) is dated 1970. Qian 491 gives no year for the asking. A year-dated 1970 entry also falls outside R1's span, unless it falls in November 1970. An earlier run made this entry, not this one.
- `cal.1965-11-13.china-leadership-5` (Mao tours East China from Nov. 13) and `cal.1965-11.china-leadership-4` (Mao leaves Peking by train for Shanghai, after the 10th, by Li Zhisui) may be the same departure.
