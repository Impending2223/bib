# Run waiting-other-11: Renmin ribao, Sept. 10 p. 3 and Sept. 11, 1963

Patch `inbox/2026-12-10-cuhk-waiting-other-11.yaml`; dating file `notes/nyt/dating-2026-12-10-cuhk-waiting-other-11.tsv`. Every cite is `[[w.renmin-ribao]]`; no work lacks a card.

## Read

- Sept. 10, 1963, p. 3: the rest of the page. Run other-7 had entered most of it (Korean banquet, gymnastics and parade, the Saigon student demonstration of Sept. 7, the NLF statements of Sept. 6, the US school demonstrations, Nicaragua, table tennis, the Algerian cabinet, the London Polaris march); only the second Saigon dispatch was new.
- Sept. 11, 1963, pp. 1–6, whole, every article and caption. The issue has no pp. 7–8.

## Entered

- 89 new entries (Sept. 10 p. 3: 4; Sept. 11: the rest), with the rally and meeting speeches as `part_of` their sitting (ruling 114).
- Additive ops on tree entry `cal.1963-09-10.china-leadership-2` (Zhou's lunch for Tôn Quang Phiệt: the guests' names, Yang Xiufeng, Zhang Zhixiang, Trần Tử Bình) and on `cal.1963-09-09.vietnam`. The `add-words` on run other-7's pending `cal.1963-09-09.laos` (the UPI report) is in `inbox/held/2026-12-10-cuhk-waiting-other-11-held.yaml`, to apply once other-7 merges. Run other-9 cited p. 4 of Sept. 11 for the Zhou lunch; the item is on p. 1.
- Rows added to `sources/people.yaml` (ruling 172): wang-shangrong, liu-shaowen, wang-xinggang, jia-ruoyu, li-jing, shi-jinqian, xiao-ming, wang-zhaoming, dong-danxiu, zhong-wanrong, akamatsu-isamu, hatanaka-masaharu, takeuchi-shichiro, iwama-masao, fuwa-tetsuzo, shi-licheng. Takeuchi Shichiro is not the Takeuchi Ryuji already there.
- Two `place-key` ops: evreux, santa-clara-cuba.

## Defaults taken

- A dispatch that gives only the report's day is dated "By" the day of the report (R15a); "dusk" and "midday" are time bands.
- Latin forms of Japanese and Korean names read from the characters (Han Su-dong, Fuwa, Takeuchi, Iwama, Akamatsu, Hatanaka) are guesses; each has a Check. The rightist general 奔勒 is written "Benle" with a Check and no name tag (R59.5).
- Xu Tingze's visit is under thread `china-army`.
- Nothing was disregarded under R0 and run other-9 logged the Sept. 10 p. 4 and Sept. 11 p. 2 items under R26b(g), and they stay in its log.

## Merger warnings

- `./bib patch-check` ends at 0 errors and 135 warnings, almost all "one event?" on the same thread and day (distinct acts) and the polity tag list. Those would resolve `--take keep`.
- The ten Laos entries and one Cyprus entry of this patch pointed back with "See [[cal.1963-09-09.laos]]", "See [[cal.1963-09-10.laos]]" and "See [[cal.1963-09-08.china-foreign-15]]", ids that only runs other-7, other-9 and other-10 add. The links were taken out so the check passes; the merger can restore them (the Laos entries of Sept. 9 and 10 of other-7; the AAPSO delegation's departure of Sept. 8 of other-9) after those runs merge. One entry (the Burma 28-parties note) now reads "the Laos entry of Sept. 9 (run other-7)" in plain words and needs its link back too.
- `cal.1963-09-11.japan` (the Akahata article) is dated Sept. 11, the report's day, with "By Sept. 10" in `c`.

- Expect "one event?" and "duplicate of" warnings against runs 5 to 10; most resolve `--take keep`.
- Some entries stand on pending ids of runs 7, 9 and 10 (`cal.1963-09-09.laos`, `cal.1963-09-08.china-foreign-15`). Merge after them. None of runs 5 to 10 had merged when this was written (only other-4 had), so no op here edits their entries except additive ones.
- The Burma 28-parties statement is its own entry, parallel to the Rangoon meeting parent; the merger may make it a part.

## Rows for the passed-over log (R26b)

None new.

## Where the next reader starts

Sept. 29, 1963, issue whole, then Sept. 30, Oct. 2–3 (check run other-4's entries first), Dec. 17–19 with Dec. 20, p. 3, then Mar. 12–13, Apr. 19, the CPPCC May Day meeting, May 11, June 13 p. 3, July 15, Sept. 29–Oct. 3, Nov. 15–18 and Dec. 21, 1964. Nothing of these was read by this run (the coordinator told it to read no further issues). Oct. 6, 1963 onward of the other-4 list is run other-10's.

## R59 self-check

Each entry's `n` has the record first, the words, then Names and Check; each Chinese name has characters at first mention; foreign names without a Latin source form are quoted Pinyin with a Check; no source is cited for more than it bears.
