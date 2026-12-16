# Run waiting-other-14: *Renmin ribao*, the items run other-11's audit left waiting, and Sept. 29, 1963

First Sonnet pass; an Opus audit follows. Patch `inbox/2026-12-10-cuhk-waiting-other-14.yaml` (104 new entries, 7 cites, 2 add-words, 1 names, 1 follows, 4 place-keys), held ops `inbox/held/2026-12-10-cuhk-waiting-other-14-held.yaml`, dating file `notes/nyt/dating-2026-12-10-cuhk-waiting-other-14.tsv`, passed-over log `notes/nyt/passed-over-rmrb-1963-09.tsv` (two lines added). Not merged, not built.

## Where the next reader starts

Sept. 30, 1963, all pages. Then Oct. 2–3, 1963 (check run other-4's entries first), then Dec. 17–19, 1963 with Dec. 20 p. 3, then Mar. 12–13, Apr. 19, the CPPCC May Day meeting, May 11, June 13 p. 3, July 15, Sept. 29–Oct. 3, Nov. 15–18 and Dec. 21, 1964. Sept. 29, 1963 is read whole (pp. 1–6).

Left to run waiting-other-13, as its list covers them: May and June 1964, July 15, 1964, Sept. 29–Oct. 3, 1964, and Nov. 16–18, 1964. The next reader should read the rest of the 1964 dates only (Mar. 12–13, Apr. 19, Dec. 21).

## Read and entered

- The items other-11's audit left waiting: Sept. 10, 1963, p. 3 (Khemisti, the Aug. 27 table-tennis statement, the Prague congress of the ITTF); Sept. 11, p. 4 (Kennedy's remarks of Sept. 9); p. 5 (the *Malaiya zhenyan* article and the events in it, the Sept. 1 demonstration of 230,000, the Defense Department's plan of Aug. 24, the Indian–Soviet trade agreement and exhibition, the Kunming rally, taken from Sept. 8, p. 3); p. 6 (Du Bois).
- Sept. 29, 1963, pp. 1–6: Liu's order and appointments, the NPCSC-adjacent reception and banquet items, Lukman's, Ishibashi's and the Latin American, African and Japanese visitors, the Korean and Algerian editorials, the Albanian article and Khrushchev's two Yugoslav remarks, the General Assembly sittings of Sept. 25 and 27, Nosaka's campaign rallies, the Ceylon GANEFO decision, the Indonesian anti-Malaysia acts, the Rome tuberculosis congress, the Senate vote and Kennedy's statement.
- Cites added to entries already in the tree: cal.1962-08-27.testing, cal.1963-09-28.china-leadership-8, -china, -china-leadership-6, -china-leadership-5, cal.1963-09-25.china-leadership-8, cal.1963-09-24.testing; add-words on cal.1962-08-25.china and cal.1963-09-09.vietnam (Kennedy's remarks, checked against the Huntley–Brinkley transcript at the American Presidency Project: the special-forces and CIA question is not in the transcript, so the Chinese paper's framing of it carries "Check").

## Defaults taken

- A report whose day the paper does not give is dated by the paper's own day (R15a): `when: By Sept. 28`, with a Check.
- A foreign name known only from characters is in quoted Pinyin with a Check (R59.5). Rows added to `sources/people.yaml` (ruling 172): qiu-chuangcheng, fang-qiang, pino-santos, mohamed-khemisti, zhao-jianmin, wu-zuomin, liu-linyuan, zhang-weizhong, yuecang, lajos-czinege. Pino Santos, Khemisti and Czinege have Latin forms the characters point to without an authority read; the Auditor should confirm or change them.
- Liao Chengzhi's speech at the banquet stands alone and follows the banquet; the tree entry for Chen Yi's reception (cal.1963-09-28.china-leadership-6) is not made a parent, to avoid an edit on it.
- A sitting with one speech reported is one entry (ruling 114): the Cuban garden party, the General Assembly sittings and the Rome council have parts only where two or more speeches are reported.
- *Renmin ribao* p. 6 under R26b: entered the harvest estimate (c, e), the Wujing plant's acceptance (b), and Shandong's peanut figures (c). Logged under R26b(g) in the TSV: the Peking and Shanghai holiday report and the new-products roundup.
- Place keys added: split, brioni (Europe/Belgrade, polity yu), melbourne, gowa. People row lajos-czinege was renamed lajos-czinege (the register rule). `patch-check`: 0 errors, 160 warnings, all "one event?" or duplicate notes at the merge.

## Before R1's span

Du Bois's visits of 1936 and Feb. 1959 fall before Jan. 6, 1960 (R1).

## Leads

- Zhou Erfu's article (Sept. 11, p. 6) names Du Bois's letter to Soong Ching-ling before his trip of 1958 and his Peking talk of Oct. 1962; the first falls before the span, the second is other-11's entry.
- The Chinese Tuberculosis Association's report on the Rome congress, and the Union's own record of the council vote of Sept. 24.
- The text of the Albanian article's source paper; the Senate vote's roll call (a voteview link is cited on the Senate entry, not read).

## Held ops

`inbox/held/2026-12-10-cuhk-waiting-other-14-held.yaml`: an add-words on cal.1963-08-27.africa (the Aug. 27 evening worsening), an entry that run other-11 adds and the tree does not yet hold.

## Merger warnings

Expect "one event?" and near-duplicate warnings among the General Assembly entries (Sept. 25, 27), the Rome entries and the Indonesian reports. Run other-11's pending ids (cal.1963-08-27.africa, the Zhou Erfu article) are not linked from my notes. Works without a card: none; every cite is [[w.renmin-ribao]].

## R59 self-check

Names in `c` with a row carry `name:` tags and a Names line; names with no row or authority are in quoted Pinyin with a Check; no Latin name was guessed except the three rows above. Every new entry was checked against the tree and the inbox patches for its day and subject.
