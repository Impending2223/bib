# Run waiting-other-12 (Sonnet reader): *Renmin ribao*, the issue of Oct. 7, 1963

R0 governs this note. Nothing was set aside on a ground of scope, kind of event or importance, and nothing in the brief or the message was disregarded. Patch `inbox/2026-12-10-cuhk-waiting-other-12.yaml` (patch-check result under "For the merger"). Held ops `inbox/held/2026-12-10-cuhk-waiting-other-12-held.yaml`. Dating file `notes/nyt/dating-2026-12-10-cuhk-waiting-other-12.tsv`. Copy for every page: cn.govopendata.com, cited with date and page. Nothing merged, built or committed.

Of runs waiting-other-4 to -11, only run 4 had merged when this patch was written. So the patch takes no `edit` base and writes no op on an entry that runs 5 to 11 add or edit. Its ops on tree entries are `cite`, `add-words`, `names` and `check` on `cal.1963-10-06.china-leadership` and `-2` to `-6`, and a `cite` on `cal.1963-09.china-2`; none of these is touched by a patch of runs 5 to 11. The one op on an entry that an unmerged run adds (run 8's `cal.1963-10-04.africa`, the Gambia item) is in the held file.

## Read

- *Renmin ribao*, Oct. 7, 1963, pp. 1 to 4: the whole issue, every article and caption, read from the page text. It reports Oct. 6 (and Oct. 5, and Aug. 31 to Oct. 4 in the foreign dispatches). Four pages.
- *Renmin ribao*, Oct. 8, 1963: the pages were fetched and only skimmed, with the paragraphs cut short. They were not read whole and nothing of them is entered.
- The tree's entries of Aug. 31 to Oct. 7, 1963 (by date range, name and thread), the ledger for those days, and the patches of runs 4 to 11, for each item before it was written.

## What the patch holds

- 71 new entries; 19 ops on tree entries (7 `cite`, 5 `add-words`, 4 `names`, 3 `check`); 27 rows added to `sources/people.yaml` (ruling 172). 21 of the entries are parts of a sitting (ruling 114) and 24 carry a `follows`.
- Oct. 6, Peking, p. 1: the CPPCC's reception for the minority delegations and the evening party; the Defense Ministry's banquet and Yang Chengwu's speech (a part); Zhou Enlai at the Algiers exhibition's Peking showing, with the Warabiza reception, its dance and the handshakes afterward; Tan Zhenlin's talk with the three news-agency heads; the telegrams to the GDR; the surgery report from the red-soil dispatch.
- Oct. 6, Peking and elsewhere, p. 2: the Cambodian table-tennis players and Zhou; the Pakistan reception with its two speeches (parts); the Algerian delegation at Shanghai (morning, museum, union, afternoon) and Ke Qingshi's banquet with the two speeches (parts of the tree's banquet entry); the Lukman delegation at Shanghai (the banquet with Ke's and Lukman's speeches, the factories, the chamber of commerce, the evening); the Japan Democratic Youth League rally and speeches; Hirano's banquet; the small-business party and speeches; Shenyang: the Albanian banquet and the rally, with speeches; the press party; the Algerian military delegation; Zhou Yang's dinner; the Korean Buddhists' arrival; the Finnish trade delegation; the Reuters manager.
- Foreign dispatches, p. 3: Castro's speech of Oct. 2 and the Cuban farmers' association; the Cuban union and *Hoy*; the Algiers exhibition (the opening of Aug. 31, the reception of Sept. 27, the closing of Sept. 28); the DRV Fatherland Front's sixth meeting; Ishibashi's article; Njoto; the Burma arrests of Oct. 3 and 4; Hoxha's reception of the Chinese; Uganda; the Nepal exhibition of Oct. 5 with three speeches (parts).
- P. 4: Li Xifan's article on Cao Xueqin.
- The Gambia item (Oct. 3 to 5), held.

## Dates taken from reports (R15a)

- Items dated "the 6th", "today" or "this evening" in a dispatch of the 6th are Oct. 6. The Shenyang banquet is "the 5th, evening" and is Oct. 5; the rally of the next evening is Oct. 6. The Nepal exhibition is "this afternoon" in a dispatch of the 5th, so Oct. 5, with the time given in Kathmandu's zone.
- The Burma arrests are Oct. 3 and Oct. 4 ("the 3rd and the 4th"; "the evening of the 4th"). Castro's speech is Oct. 2, the DRV Fatherland Front's meeting Oct. 2, Njoto's statement Oct. 2.
- A report with the day missing is dated "By Oct. 6".

## Disagreements and checks

- Zhou's visit to the exhibition: the paper has him there in the afternoon; Yang Shangkun's diary, cited in the tree's entry, has him going round it in the evening with the Premier's visit. A `check` op on `cal.1963-10-06.china-leadership` says so.
- Foreign names the paper gives in characters only are written as quoted pinyin with a Check asking for the Latin form (R59.5; ruling 77 as amended Dec. 10). That includes the Warabiza troupe's head, "Yuantailang" 原太郎, in three entries and a Check on the tree's `-2`. A reading worked out from the characters is no authority, so the row for Hara Taro that this run had added was taken out again; the name is untagged with `ok:name-untagged`. Run 10 writes the same man as Hara Taro and adds a row for him; the merger may bring that into line.
- Ruling 77 (a later word of Dec. 10): an authority may give a Japanese or Korean reading in kana or hangul; none was found for the Warabiza head, so his name stays quoted pinyin with a Check.
- Suzuki Kazuo, Shukuya Eiichi, Hirano Yoshitaro and Saionji Kinkazu are in `sources/people.yaml` already; they are used as the rows give them.
- Wang Zhaohua 王照华, Qian Liren 钱李仁 and Yang Haibo 杨海波 (the Communist Youth League and the Chinese hosts) are written in pinyin and keyed; the characters are the paper's.

## Held until runs 5 to 11 merge

- The Gambia item on p. 3 (Jawara's midnight celebration at Bathurst and radio address; Britain's refusal to date independence): a `cite` and an `add-words` on run 8's `cal.1963-10-04.africa`, in the held file.

## Names with no key, now in `sources/people.yaml`

Zhang Zhiyi 张执一, Lu Han 卢汉, Xie Fumin 谢扶民, Xie Hechou 谢鹤筹, Yu Xinqing 余心清, Dan Tong 丹彤, Liu Jiannong 刘鉴农, Mu Qing 穆青, Qin Jialin 秦加林, Fang Shishan 方石珊, Chen Wangdao 陈望道, Zhang Qi 张祺, Hu Juewen 胡厥文, Liu Jingji 刘靖基, Zhang Su 张苏, Zhao Zukang 赵祖康, Zhang Zhirang 张志让, Zhang Youyu 张友渔, Zhou Huan 周桓, Hu Yimin 胡亦民, Wu Tieming 吴铁鸣, Li Gaofeng 李高峰, Zhang Zhengde 张正德, Zhu Jianbai 朱剑白, Wang Yutian 王雨田, Zhang Shijie 张世杰, He Ying 何英. Other keys the patch uses were in the file already, or were added by other runs.

Names written untagged, with `ok:name-untagged`: the foreign persons the paper gives in characters only (the Cambodian players, the Pakistani and Albanian speakers, the Nepalese ministers, the Burma leaders' factions, the Korean Buddhists' head, the Japanese delegation heads' speakers).

## Works with no card

None. The patch cites `w.renmin-ribao`. *Hoy*, *Harian Rakjat* and the other papers named in the dispatches are entered from *Renmin ribao*'s account, which the lines say.

## Defaults taken (for `notes/minor-rulings.md`)

- Ruling 114 as amended (Dec. 10): the CPPCC reception, the Defense Ministry banquet, the Pakistan reception, Ke Qingshi's banquet, the Lukman banquet, the Japanese youth rally, the small-business party, the Shenyang banquet and rally, and the Nepal exhibition's opening are sittings; each speech of which the paper gives some words is a part.
- The surgery report is filed under `china-economy`; a thread "China: health" would suit it better and is proposed.
- A banquet's arts evening that follows it is in the banquet's line, not its own entry, where the paper gives only that it was held.

## Not done; where the next reader starts

- The issue of Oct. 7, 1963 is done, whole. **The next reader starts at Oct. 8, 1963, p. 1** (six pages; p. 1 holds the Lei Feng editorial, the Liaoning report, Inner Mongolia's minority workers, Kang Sheng's reception of the New Zealand Communist delegation and the GDR embassy's reception). Oct. 9 to 31, 1963 follow.
- Not reached from the audit list: May and June 1964, July 14–15, 1964, Sept. 25 to Oct. 4, 1964 and Nov. 16–18, 1964 as the list gives them; the DRV trade unions' communique of Mar. 12, 1964 (try pp. 4 and 5); the *PLA Daily* editorial of Nov. 18, 1964; *Renmin ribao*, Mar. 12, 1964, p. 3.
- Run waiting-other-11 has the waiting-other-5 list (Sept. 10–11, Sept. 29–30, Oct. 2–3, Dec. 17–20, 1963, and 1964 dates). This run read none of those days, apart from the dispatches of Oct. 2 to 4 in the issue of Oct. 7, which are entered as the paper dates them; run 11 may meet them.

## R59 check

1. Nothing was passed over on a ground R18 does not give. Every item of the four pages is an entry, a part, a cite, or is listed as held.
2. Room: the run stopped at the end of an issue.
3. Each item was searched for in the tree and in the patches of runs 4 to 11 by name, date and thread before it was written. The tree held Zhou at the exhibition, the Warabiza reception, the telegrams to the GDR, Chen Yi's cable, the Algerian delegation's arrival at Shanghai and Ke Qingshi's banquet; the patch cites and extends these.
4. One act an entry: the arrival, the museum, the union visit and the banquet at Shanghai are separate; the speeches of a sitting are parts.
5. Foreign names the paper gives in characters only are quoted pinyin with a Check; Latin forms are used where a row or the tree has them.
6. Tags: searched `sources/people.yaml` and the tree's tags for each name.
7. `Names:` lists the tagged persons of each line; one `Names:` sentence.
8. Duplicates: see "For the merger".
9. Pinpoints: the printed page of the issue.
10. Places: the paper's dateline gives the place; acts of the Center have no seat set beyond Peking.
11. "Made public": none added.
12. The span: all dates are within Jan. 6, 1960 to Jan. 19, 1970.

## For the merger

`./bib patch-check inbox/2026-12-10-cuhk-waiting-other-12.yaml`: 0 errors, 127 warnings. Warnings: same-day, same-thread and "duplicate?" notices on distinct entries of one day, polity-tag notices, and the name-untagged notices that `ok:name-untagged` answers.

Merge run 8 before the held file's ops are applied. The entries of the Oct. 7 issue overlap runs 8 and 10 on Oct. 5 and 6 only in the tree entries named above; no duplicate was found against runs 4 to 11.
