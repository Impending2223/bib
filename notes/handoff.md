# Hand-off: where the work stands and what comes next

Rewritten Dec. 8, 2026, about 5 p.m. Pacific, at the owner's word: "You seem to be tripping over yourself a bit here. Is there an issue with the handoff documents? Can you clean them up". The file it replaces had grown to 322 KB of dated layers, each written over the last without striking it, so that three statements of the queue disagreed. That file is kept whole, word for word, in `notes/handoff-archive/handoff-2026-11-10-to-2026-12-08.md`; look there for the history of a batch or a ruling's first context, never for the current order.

How to keep this file: one statement of the state, one queue. When something changes, edit the line it changes, in place. When an item is done, strike it from the queue and give it one line under "Done since the rewrite". Do not add dated paragraphs that restate the queue. The owner's words go verbatim to `notes/owner-brief.md`; their rulings and the session's defaults to `notes/owner-rulings.md`; this file only points to them.

## Standing rules the session works by

- Working hours (CLAUDE.md): no work 7 a.m.–5 p.m. Pacific, Monday to Friday. The pause task fires at 6:46 a.m.; the resume task ("Weekday resume (working hours)", trig_01CNSYZJZE3mCkiB365sr2SM) at 5:04 p.m., re-enabled Dec. 8 with its prompt pointed at this file's queue (a first attempt on Dec. 7 had been refused by the permission check; the second, the same call, went through).
- Never end a turn in working hours with the queue idle: the next item is running, in the background, before the turn ends (the owner, Nov. 26 and Nov. 28).
- One kind of heavy work at a time. A script job or a build is not run beside a heavy reading (the owner, Dec. 8: "I'm skeptical that your script items can be done concurrently with heavy reading jobs without added cost on the backend").
- Readers on Sonnet, audits on Opus (the owner, Nov. 24), until the owner rules on the audit trial (ruling 138).
- A PR without blocking the owner: the build runs in the background, never in the session's turn (CLAUDE.md, "Publishing"). Disk has been too short for a second checkout (Dec. 3); the build then runs in the main checkout under the tree lock as its own background job, with a two-hour limit.
- Scripts in the scratchpad (`/tmp/claude-0/s/800846240282/scratchpad/`, rebuilt Dec. 7 after the container moved; a new container loses them):
  - `withlock.sh CMD...`: runs a command holding `tree.lock`, so that merges, combines and builds never overlap.
  - `mergeone.sh NAME`: `./bib merge --auto inbox/NAME.yaml` (which exits 1 when conflicts are left; the script then checks the patch reached `inbox/merged/`), then `keepall.py NAME`, then `./bib conflicts`, then a commit.
  - `keepall.py NAME`: settles as distinct every duplicate flag the merged patch left on an entry whose only conflicts are those flags (the audit has judged them). Field conflicts are left for the session.
  - Not rebuilt yet: a build-and-test script for a clean copy (the old `buildwt.sh`: setup, check, fast tests, build, links, pages, readme --check).

## The state now

- The branch is 116 commits ahead of main. Main holds everything through PR #255 (Dec. 3: FRUS October 1960, the Center's November–December 1960). On the branch and not yet on main: FRUS November and December 1960; the Center's January to March 1961; after-merges-3 with its nine combines (`./bib check` 0 errors on Dec. 7); the new threads' definitions in `th.yaml`.
- Stopped by the weekly usage limit on Dec. 8 and to be resumed, each on Opus, each from its brief:
  - the thread audits: `notes/briefs/threads-new-audit-anz-los.md`, `-ind-1.md`, `-ind-2.md`. They had only begun; no TSV mended yet. The readers' TSVs are all in (`notes/threads/new/anz.tsv`, `los.tsv`, `ind-a.tsv` to `ind-h.tsv`).
  - the audit of the Center's documents for April 1961 (`notes/briefs/cc-wenjian-1961-04-audit.md`). It claimed 27 new ids in the ledger and three register rows, committed as WIP; the patch `inbox/2026-12-03-cc-wenjian-1961-04.yaml` is not yet changed by it.
- Unmerged in `inbox/`: `2026-11-29-sequence-h16.yaml`, there since Nov. 29 with no record of why. To confirm: audited or not, and merge or hold.
- Held: `inbox/held/2026-11-25-rerule-printed-c-sweep.yaml` (171 links for a second reader; ruling 56).

## The queue

The order below is the owner's of Dec. 8 ("Please do put items 1, 2, and 3 first. The layout items and queued requests do, in fact, take priority over current reading. They also take priority over the trial. The trial should be done before future reading batches, but there's no reason to put it ahead of the layout changes or script jobs."), with the two choices the words left settled by the owner's confirmation of the session's defaults (Dec. 8). "Items 1, 2 and 3" are ruling 115's: the script jobs, the small readings, the regional threads re-filed.

**A. Finish what is half done.**
1. ~~The three thread audits, then the placings applied by `tools/threads/apply_new.py`.~~ Done Dec. 8: 4,270 entries read, 1,099 primary threads and 1,029 `also:` lists changed, 2,128 entries written in 121 files.
1a. The inventory of the files added to the shared Drive folder since Dec. 1 (ruling 142): brief `notes/briefs/drive-inventory.md`, a Sonnet agent (done Dec. 8: 616 files, 96 new cards, proposed batch S2 for 375 Wilson Center documents); then the check, `notes/briefs/drive-inventory-check.md`, an Opus agent. The rows to `notes/drive-inventory.tsv` and `notes/drive-cards.tsv`; the note `notes/proposals/drive-additions.md`, sent to the owner.
1b. ~~The 24 entries dated 1960–65 that the e–h audit names as missed by batches a–d (`notes/threads/new/ind-2-audit.md`): a Sonnet reader, then an Opus audit, then their rows applied.~~ Done Dec. 9: Sonnet reader (`notes/threads/new/ind-i.tsv`, `.md`), Opus audit (`ind-i-audit.md`, one row mended), applied (16 entries). The two man-made fiber works of 1964 that `ind-f.tsv` put in Chemicals (`cal.1964-01-11.china-leadership-8`, `cal.1964-04-06.china-leadership-8`) moved to Light industry by hand, on the audit's finding: synthetic fibers in Chemicals, man-made (rayon) in Light industry, as the Center divided them (`cal.1960-08-23.china-economy`).
2. ~~The audit of the Center's April 1961, then its merge.~~ Done (below).
3. `./bib check`, a background build, a PR to main, and its merge: running in the background from Dec. 8, 6:15 p.m. (ruling 143; the session's `shipit.sh`, in a worktree at the branch head). Item 7, the read flags, next (ruling 143), then items 4–6.

**B. Ruling 115's item 1: the script jobs** (no readers; nothing else heavy running beside them).
4. Transliterated names in italics with no dot in their characters (about 832 phrases): mark the names a script can tell from titles. Items 4–6 done Dec. 8 by script (`notes/proposals/script-jobs-4-6.md`): 4 names marked, 24 left for hand work; 53 misplaced cuts after titles removed; 408 entries given times from their own lines, tier 2 (from the sources) left for readers.
5. "Mrs." and "Col." with a remap.
6. The time-of-day pass.

**C. Layout** (the owner, Dec. 8: the layout items and queued requests take priority over current reading and over the trial).
7. ~~Read flags.~~ Done Dec. 8: approved by the owner with alternative A and the permalink box (ruling 146); to the site with the PR of that evening.
8. ~~A *Renmin ribao* and a *Cankao xiaoxi* link for each day, as for the *Times* (the owner, Dec. 3).~~ Skipped Dec. 9 at the owner's word ("Just skip it for now. I'd rather you not get on the site's shit list."): the code is kept in `notes/wip/cn-papers-links/`; no crawl of cn.govopendata.com's month pages.

**D. The queued requests, in the order received** (all in `notes/owner-brief.md`, Dec. 3–6). Six of them need a reading pass (12, 16, 21, 22, 23, 30, each marked *reading after the trial*): their scripted and cataloguing parts are done here, their reading pass in F.
9. Give `cal.1960-04.china-leadership-6` (Wu Lengxi, the Standing Committee at Mao's house) its `follows:` after the Secretariat entry, and answer whether an intercalary-day follows fits. Held: `inbox/held/2026-12-08-requests-09.yaml` waits on a fix to the day-order rule (`tools/bib/dayorder.py`), which treats an entry without a full date as one of another day.
10. ~~Move "FRUS has not found it" from `c` to `n` in `cal.1960-04-01.congo-5`; find every line holding a source's finding about the record ("not found", "not printed") and move each.~~ Done Dec. 8–9: merged (`notes/proposals/requests-dec-3-6.md`).
11. ~~A semicolon, not a period, between two primary-record cites (`cal.1960-04-01.europe-and-the-alliance-4`); find the house form and every other case; the default taken into the rulings.~~ Done Dec. 8–9: merged (`notes/proposals/requests-dec-3-6.md`).
12. ~~Every name entry checked against the persons lists of FRUS 1958–60 (every volume); Arthur H. Dean's post at the Law of the Sea conferences first; the missing posts to a Sonnet reader and an audit. *Reading after the trial.*~~ Done Dec. 9 by code, not a reading: a held person's Names page now shows the descriptions FRUS 1958–60's lists give him (`tools/bib/lives.py`, `frus_roles(name, "frus1958-60")`), as a person the lists alone give already showed all of his; 657 persons. Dean's Law of the Sea post shows so. The other volumes' descriptions are not added to held persons' pages (8,342 lines on 2,416 pages); the owner may want them.
13. ~~Bob Moses (SNCC, COFO) and Robert Moses (New York's parks and public works, the World's Fair) told apart: every entry and tag; a proposal if the Names pages need a new form.~~ Done Dec. 9 (`notes/proposals/requests-dec-3-6.md`); the Names pages were the fault, item 51.
14. ~~The NSC meetings: drop "Item 1", "Item 2"; drop the repeated "The NSC, 439th meeting," from its items, by rule for every meeting.~~ Done Dec. 8–9: merged (`notes/proposals/requests-dec-3-6.md`).
15. ~~`cal.1960-04-02.china-leadership-2`: its thread, and split into its meetings by Yang Shangkun's diary (I, 495–496).~~ Done Dec. 8–9: merged (`notes/proposals/requests-dec-3-6.md`).
16. Whether the Peng Zhen chronology's numbers for the Secretariat's meetings can be trusted, tested against the other chronologies and Yang's diary; a proposal on giving the numbers and on a full run of the Secretariat's meetings. Dec. 9: the three readers of every meeting were stopped at the owner's question ("Isn't this just a simple yes/no question? What are they reading?"); a narrow check of the numbers alone (Peng Zhen and Deng chronologies, Yang's diary) runs instead, no entries. The full run of meetings is not queued. Answer (Dec. 9, Sonnet check): probably yes, not proven. In Peng vol. IV the numbers run 168th (Jan. 21, 1960) to 402nd (Oct. 26, 1965), 183 of them, always rising with the dates, none repeated; 52 numbers missing, some matched by meetings Peng gives unnumbered; about 25 unnumbered meetings in all, and none after Oct. 1965. No other chronology or Yang's diary numbers any meeting, so nothing confirms or contradicts them; Deng lists more sittings than the numbers allow (June 1960). Peng names no archive for them. Not reached: Peng vol. III (1956–59, not on the Drive).
16a. Li Zhisui, *The Private Life of Chairman Mao*, for the calendar's whole span (the owner, Dec. 9: "Could you start someone on Li Zhisui's Private Life of Chairman Mao? For the whole span?"). Started Dec. 9: three Sonnet readers (brief `notes/briefs/li-zhisui.md`; pp. 300–430; 431–530; 531–638 and 1–30), the Chinese edition carded beside it; then an Opus audit and the merge. Reader 1 entered pp. 332–353 only (5 added, 6 cited, 4 variants); pp. 353–430 went to reader 1b. Characters: the Chinese edition (Taipei, 1994) prints traditional characters, and `notes/guide/entries.md` ("Characters") wants the source's script; the readers and audits of parts 1–3b wrote simplified. Owed once every Li patch is merged: put the characters read from the Chinese edition into traditional on the Li entries (a scripted pass, each change checked against the page's form; names whose characters come from a name entry or another source stay as they are). Reader 1e and later are told to write traditional. For the merge: persons named in its lines with no register row (Xue Bangqi, Su Zonghua, Zhang Yufeng, Wu Xujun, He Zizhen, Li Min, Ge Man, Liao Mosha, Wang Shengrong, Pu Rongqing): add them to `sources/people.yaml` and tag.
16b. The Chinese University of Hong Kong history, vols. 4 (Lin Yunhui, 1958–61) and 5 (Qian Xiangli, 1962–65), brought forward from item 39 (the owner, Dec. 9: "Weren't we going to bring forward the CUHK histories? That sounded like a good idea to me."). Brief `notes/briefs/cuhk-history.md`; started Dec. 9, vol. 4 first. Paused Dec. 9, 6:46 a.m., with no agent running. To resume at 5 p.m., in order: (1) vol. 5 run 1962d was refused at its merge: one error, a cite on `cal.1961.china-famine-4` whose `on:` ("61.75 million hectares") does not start at a sentence or a clause; mend the `on:`, then merge 1962d, then 1962e, 1962i, 1962f (after e), 1962h (after e), 1962j (after i and e), 1962k, 1962l, 1962m (after f). All are audited; their waiting jobs did not survive. (2) The post-merge edits, combines and people rows for every run, and the items waiting for a Sonnet reader, are listed run by run in `notes/wip/merge-order-2026-12-09.md` and `notes/wip/people-owed-2026-12-09.md` (copies of the scratchpad files, which a new container loses); the audit notes in `notes/leftovers/*-audit.md` hold the same. (3) `./bib check` showed 0 errors at 6:40 a.m. after the four combine conflicts were settled. (4) Li Zhisui, at the owner's question (Dec. 9, 7 a.m.: "do these items from Li Zhisui remain 'passed over'?"), ahead of (1): reader 2's "Passed over" (book-check file, line 46) gave two grounds R18 does not hold. The dancing parties and companions of pp. 478–81 were since entered by reader 2b; those of pp. 516–17 have no entry and were never listed as waiting. Li's judgments of persons on pp. 431–530 go in glosses (R19b), as runs 1 and 2c did; the run-2 audit wrongly let them stand as "not events". A Sonnet reader for pp. 516–17 and for Li's judgments across pp. 431–530, then an Opus audit; strike the two grounds from line 46 when it reports.
17. ~~Mali (and Senegal while the Federation stood) on `cal.1960-04-02.africa`; every entry on a new African state that lacks its tag.~~ Done Dec. 8–9: merged (`notes/proposals/requests-dec-3-6.md`).
18. The Liu Shaoqi *wengao*: card vols. 10–12 and confirm vol. 11's span from its pages.
19. The Zhou materials, the Deng *wenji* (3 vols.) and Zhong Yanlin's *Wenge qian de Deng Xiaoping*: inventory and card.
20. *Hongqi* (bannedthought.net) and *Peking Review* (massline.org): card, and place in the reading.
21. Moved to the bottom, item 50 (rulings 141, 142).
22. Moved to the bottom, item 53 (ruling 155).
23. Moved into item 41, ahead of the reading that waits on it (ruling 155).
24. The list of most-cited works not on hand made a step of every build (`./bib works unprocured`, writing `notes/proposals/most-cited-unprocured.csv`; a test).
25. The 2012 *Wuchanjieji wenhua dageming ziliao huibian*: card as one work in parts; its copy recorded in its book-check file. Read later in its turn (ruling 133's order).
26. *Zhongguo gongchandang zuzhishi ziliao*, vol. 6: catalogue.
27. The Cultural Revolution book list (`notes/proposals/cultural-revolution-booklist.md`; ruling 135): card the list's books on the Drive; list those not on it for the owner. The reading of each comes at its years (G below).
28. The *Far Eastern Economic Review* and the Radio Free Europe research reports: card; place them with *China News Analysis* and the *Current Digest of the Soviet Press*.
29. The records of record abroad (`notes/proposals/periodicals-of-record-abroad.md`): card and place, each title checked in a catalogue first; access as `sources/access.yaml` records it.
30. Moved to the bottom, item 52 (the owner, Dec. 9).
31. The after-merges-3 audit's leftovers: whether `cal.1960-12.laos-3` is a covering note; a first reading of `cal.1960-10-05.africa-4`'s record; the spelling of Nguyễn Đình Thuận across names and lines; Naim and "the Shah" (code); `lives.fold`; the Wilson Center's Romanian transcripts (the host was not reachable).
32. `tools/vis/seed.py`: fix it to keep hand rows and the header before it is run again (Dec. 3).
33a. The *Renmin ribao* and *Cankao xiaoxi* citations in one form (the owner, Dec. 9, morning; `notes/owner-brief.md`): "Pinyin" 〈CJK〉 ("English"), *Renmin ribao* 《人民日报》, date, page; a true author first as "preferred transliteration, else pinyin" and CJK; a dispatch's "Xinhua," dropped, but a pseudonymous or institutional byline (Observer 观察家, Commentator 评论员, an editorial department) kept as the author. Defaults taken, for the owner to overrule: 〈〉 for the item, 《》 for the paper and for a paper or book named inside a headline; the source's script kept (simplified or traditional); straight quotes in the YAML, which the build curls. About 1,126 linked cites (632 *Renmin ribao*, 494 *Cankao xiaoxi*) plus the unlinked ones in Check and To check sentences. By script: the parsing and re-rendering, the authors, the pinyin by a dictionary with word division. For a Sonnet reader, then an Opus audit: the English for the roughly 300 cites with none, and the pinyin the script flags (characters read more than one way, word division, capitals for proper names).

33. ~~To confirm, from the Dec. 2 follow-ups: a frus-joins row for amery-julian; Watson claim rows on `cal.1960-04-01.defense`; the Check on `cal.1960-03-23.latin-america`; "To check: the memoranda." on `cal.1960-04-11.transition-and-staff-nsc`; See links from the Macmillan and de Gaulle replies.~~ Done Dec. 8–9: merged (`notes/proposals/requests-dec-3-6.md`).

**E. The audit trial, before any new reading batch.**
34. ~~The audit trial (ruling 138; `notes/proposals/audit-model-trial.md`).~~ Done Dec. 9: `notes/proposals/audit-trial-results.md`, sent to the owner. Opus found 159 faults Sonnet missed, Sonnet 34; wrong changes 9 against 29. The standing rule holds until the owner rules.

**F. Ruling 115's items 2 and 3, then the reading passes of the queued requests**.
35. Item 2, the small readings: the claims leftovers (18 entries not converted, 12 stale maps, a waiting list of 7); about a dozen persons named only in characters; about 70 entries holding more than one event; the sequence pairs waiting on a page (Aug. 14, 1960, O'Donnell) and the five entries the h20 audit flagged. Dec. 9: the about 70 multi-event entries were done Nov. 25 by the two time-splits passes (`notes/times/audit-time-splits*.md`); the rest started Dec. 9, three Sonnet readers (brief `notes/briefs/small-readings.md`, parts a, b, c). Part a reported Dec. 9: the listed stale maps were already settled; 11 other maps are stale and on no list (`notes/leftovers/small-readings-a.md`), for a Sonnet reader and an audit; the by-work witness edges (Drea, Miller, Branch 278) are for the session, in `sources/`.
36. Item 3, the regional threads re-filed, Europe and the Alliance first (`notes/proposals/regional-threads-2026-11-28.md`; ruling 102).
37. The reading passes of the queued requests marked *reading after the trial* in D, in D's order.

**G. The current reading, a month at a time** (rulings 116, 117, 133, 134, 135).
38. FRUS's uncited documents from January 1961 (1960 is done; R8a, ruling 114).
39. The Center's documents from May 1961, with the Liu *wengao* vol. 10 a month at a time beside them (then vols. 11 and 12), and the CUHK history vol. 4 beside 1960–61 (vol. 5 at 1962).
40. *Cankao xiaoxi* day by day from Jan. 15, 1960 (Jan. 13 and 14 are done). Where the usage limit forces a choice: FRUS, then *Cankao xiaoxi*. *Renmin ribao* and *Hongqi* are not read whole first (ruling 134); how they are read is to be proposed.
41. After the official chronologies (ruling 133): Wang Jiaxiang's and Kang Sheng's; Yu Ruxin's Chen Boda and Jiang Qing; the 2012 compilation; the Cultural Revolution list's books, each read whole at its years (ruling 135, amended). Before Yu Ruxin's Chen Boda and Jiang Qing (was item 23, the session's own suggestion of Dec. 3, which those two wait on by ruling 133): the source notes of the two chronologies, 1960–65, counted from the page images, and the Kang Sheng count re-checked; Sonnet, then an Opus check.

**H. Ruling 115's items 4 to 10.**
42. The Fursenko and Naftali quotation re-check.
43. The reading plan for the Drive's unread works, for the owner's approval (`notes/proposals/drive-reading-plan.md`), holding the China reading order, Pollack, King and the FBI, and the French and German pilots.
44. The re-read of rows passed over on the grounds struck Nov. 15.
45. Batch 18: Nixon, 1968, California, Agnew, *Freedom of Communications*.
46. The foreign indicators and the 1969 foundations.
47. The sequence pass's 56 unread months.
48. The notes pass by reading, about 18,440 entries, last of the reading.

**I. Last, by the owner's word (Dec. 3).**
49. The Chinese industry tables: inputs, outputs, prices and targets; allocation, shortfalls and surfeits; each at the highest level a decision was taken (MacFarquhar, *Origins* III). They wait until G covers the span.

**J. At the bottom (ruling 142).**
50. The collections inventory (was 21, then 1a; brief `notes/briefs/collections-inventory.md`). Its Sonnet pass reported Dec. 8: `notes/proposals/document-collections-inventory.md` and `.tsv`, 97 rows, 11 corrections to the Dec. 3 answers, 7 titles not found. Left for here: the Opus check; the Rossiia XX vek list from the foundation's own catalogue (alexanderyakovlev.org answered 521; the list came from ru.wikipedia); the catalogues not reached (CiNii, WorldCat, loc.gov, RSL, BnF, CNSAS, the 1956 Institute, IPN's list, the Finnish national library); the PRC titles given one NDL query only; two rows with no record link. Not yet sent to the owner. The Opus check started Dec. 8, evening, at the owner's word (brief `notes/briefs/collections-inventory-check.md`). The check reported Dec. 9: 179 rows (the whole Rossiia. XX vek list, 73 titles; 23 other new rows; 17 corrected); four not rechecked; hosts still not reached listed in the proposal. To send to the owner.
51. Names pages joined namesakes (the owner, Dec. 9, on Bob Moses). Fixed Dec. 9 in `tools/bib/lives.py`; `./bib check` warns `[names-joined]`. Left: the Part III pointers the fix moved (`notes/names-joined-pointers.tsv`, 108) include men held twice (Carter, Jimmy; Gravel, Mike; others): joined Dec. 9 by `sources/frus-joins.yaml`: Carter, Gravel, Knappstein, Malinovsky, Eleanor Roosevelt. Left: three pairs both held as name entries, to settle by hand (Hall, Dave and David; Martin, Joe and Joseph W., Jr.; White, H. Lee and Lee C.), and whether FRUS's `Kirilenko, Andrei S.` is the Presidium member.
52. The bibliography reading for the 10,606 entries of the 1960 FRUS pass (`notes/proposals/frus-1960-literature.md`; ruling 136). At the bottom by the owner's word, Dec. 9: "put this all the bottom of the queue."
53. The Note Crisis of 1961 (Finland): check whether the calendar has it; if not, a reading. The session's own suggestion (Dec. 3), so at the bottom (ruling 155). The calendar has none of it; the brief and the list of 58 documents are ready (`notes/briefs/frus-finland-1961-63.md`, `notes/frus-reading/finland-1961-63.tsv`). A Sonnet reader started Dec. 9 was stopped before it wrote anything.

**Not queued (the owner, Nov. 16):** Operation SOLO's visibility leads; tidying (book copies, claim maps); the Near East skeletons; the JFK, RFK and LBJ oral histories. **Shelved:** the notes sweep (`tools/works/endnotes.py`), until the witness trees (Nov. 13). **Cut** (Dec. 1): *Wenxian* run 2, the register's leftovers, the *Văn kiện Đảng* page cites, the claims display previews, the atomic-claims trial, R27's remainder.

## For the owner to procure

- For R27's dates (`notes/r27/copyright-pages.md`): the first edition of *Yang Shangkun riji* (2001); the 1997 *Zhou Enlai nianpu, 1949–1976*, vols. 上 and 下 with their copyright pages; the 2013 *Mao Zedong nianpu* with its copyright page; the front matter of Bo Yibo's *Ruogan zhongda juece* and Zhang Yunsheng's *Maojiawan jishi*; *Zhonggong dangshi renwu zhuan*, vol. 46.
- The Pike hearings (1975, six parts), *CIA: The Pike Report* (1977), H. Rep. 94-833; the foreign plan's "P" list (Pikhoya, Schattenberg, Lacouture, de Gaulle's *Discours et messages* and *Lettres, notes et carnets*, the *Văn kiện Đảng* after 1964, the DDF tomes not held, the JPRS *wansui*); the DDF 1962 tome II.
- From the Cultural Revolution list: Guo Dehong, *Siqing yundong shilu*; Ma Shexiang, *Qianzou*; the CUHK history vol. 8; the Tang Pingzhu book; Bettelheim; a check of our copy of Song Yongyi's database for the Guangxi archives.
- The full list of the most-cited works not on hand: `notes/proposals/most-cited-unprocured.csv`.
- Sources the container cannot reach, which the owner fetches: `sources/access.yaml`.
- Still unfound: the *Amsterdam News*'s release day.

## Questions for the owner

None open. The owner confirmed the defaults on items 2 and 3 and on the queued requests' reading passes (Dec. 8: "Your default answers to questions 1 and 2 are correct."); the resume task is running again.

## Done since the rewrite

- Dec. 8: the Center's April 1961 audited (90 new entries, 16 claims dropped, figures corrected) and merged (65665f16); 68 duplicate flags settled as distinct. To look at after the build: the claim map on `cal.1961-04.china-leadership-15`, whose line the audit corrected.
