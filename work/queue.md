# The queue

The one queue (rules S6 to S9 in `rules/running.md`). One line an item, in the order the items are taken up. A finished item is deleted; the commit message says what was done. Rebuilt Dec. 16, 2026 from the old hand-off (`archive/handoff/handoff.md`).

## Running

Nothing is running. The patches below were written before the container was replaced; their agents are gone.

- **Inbox of Dec. 10**: 40 patches in `inbox/` and 11 in `inbox/held/` (ckxx 0115-0116; cuhk-waiting frus-5 to 7, jin-2 to 4, other-6 to 12; frus-1961-01 1, 2, 2b, 3, 4; li-zhisui 2j to 2l; small-readings w3 to y19; the printed-order sweep of Nov. 25). Audit those not yet audited (Opus), then merge in order, the held ones after the patch each names. From: the owner's runs, Dec. 9-10. Last worked: 2026-12-10. Status: audits missing for frus-1961-01-2b and -3, ckxx 0115-0116, cuhk-waiting frus-7, jin-4, other-11 and -12; check each patch's `by:` line first.

## Next

- **Scheduled tasks after the merge**: once this rebuild is merged to `main`, the owner turned off "Weekday resume (working hours)" (Dec. 15); change the prompt of "Weekday pause (working hours)", and of the resume task if the owner turns it back on, to point to `rules/running.md` (S1) and `work/queue.md` instead of the old CLAUDE.md section and `notes/handoff.md`; ask the owner whether to delete the two disabled October tasks. From: the session (the rebuild). Last worked: 2026-12-16. Status: waiting for the merge.
- **Guides and tools in line with the new rules**: fix the guides that disagree with `rules/content.md` (entries.md "Characters" on quoted transliterations and Japanese and Korean readings, C13; the 75,000 test for a U.S. place's State, entries.md against the old places script; the old letter units in changing.md); make `tools/bib/dayorder.py` and patch-check accept `follows:` between two entries of the same month and `at:` (C14). From: the session (the rebuild). Last worked: 2026-12-16. Status: not started.
- **Answers to the short list**: carry out the owner's answers on `work/proposals/old-rulings-short-list.md`, then delete it. From: the owner, 2026-12-16. Last worked: 2026-12-16. Status: waiting for the answers.
- **Made public in communist states**: under C27 as the owner ruled it on Dec. 15, an act in a communist state is public only by open publication. Find by script the entries of acts in the USSR, the PRC, the DRV and the other communist states that have no "Made public:" and cite no open printing of the time, and the entries marked open under the old "in the open" rule; give each its "Made public:" from the works cited, or list it for a reader. Also by script: give a government's paper with no place its capital, with "Check: the place" (C14). From: the owner, 2026-12-15. Last worked: 2026-12-16. Status: not started.
- **CKXX and RMRB citation form**: re-render about 1,126 cites of *Cankao xiaoxi* and *Renmin ribao* in the Chinese periodical form (`notes/guide/reading.md`, "Citation forms"), by script; a reader for the English and pinyin the script cannot give. From: the owner, 2026-12-09. Last worked: 2026-12-09. Status: not started.
- **Speeches as parts**: list by script the old entries where one sitting has several speeches in one entry; split them into a parent and parts (C7); readers for what the script cannot split. From: the owner, 2026-12-10. Last worked: 2026-12-10. Status: not started.
- **Unprocured list at each build**: make the list of most-cited works not yet procured a step of the build (`notes/proposals/most-cited-unprocured.csv` is the first copy). From: the owner, December. Last worked: 2026-12-09. Status: not started.
- **Wu Lengxi follows**: add the `follows:` links of china-leadership-6 once `dayorder.py` accepts them (item "Guides and tools" above). From: the owner, 2026-12-03. Last worked: 2026-12-08. Status: held on the tool fix.
- **Card the new collections**: one job agent cards and places: *Liu Shaoqi wengao* vols. 10-12; the Zhou and Deng *wenji* and Zhong Yanlin; *Hongqi*, *Peking Review* and the *Gazette*; the 2012 *Wuchanjieji huibian* (a work in parts); *Zuzhishi ziliao* vol. 6; the Cultural Revolution book list (`notes/proposals/cultural-revolution-booklist.md`); FEER and RFE reports; the periodicals of record abroad (`notes/proposals/periodicals-of-record-abroad.md`). From: the owner, December. Last worked: 2026-12-09. Kept: 2026-12-16. Status: not started.
- **Names joined to namesakes**: three pairs by hand, and Kirilenko. From: the owner, 2026-12-09. Last worked: 2026-12-09. Status: partly done.
- **Collections inventory to the owner**: send `notes/proposals/document-collections-inventory.md` (checked Dec. 9). From: the owner, 2026-12-08. Last worked: 2026-12-09. Status: to send.
- **Drive inventory check**: the Opus check of the Drive inventory since Dec. 1, and its note to the owner. From: the owner, 2026-12-01. Last worked: 2026-12-08. Status: inventory done; the check unclear.
- **CUHK history, vols. 4-5**: readers by group, audits, merges, the waiting items. From: the owner, 2026-12-09. Last worked: 2026-12-10. Status: running before the container was lost; see the inbox item.
- **FRUS, Jan. 1961 on**: 144 documents for January, four readers and audits; then the months after. From: the owner, 2026-12-10. Last worked: 2026-12-10. Status: January in the inbox.
- **Cankao xiaoxi from Jan. 15, 1960**: reader then audit, day by day. From: the owner, 2026-12-10. Last worked: 2026-12-10. Status: Jan. 15-16 in the inbox.
- **Small readings**: the remaining small items (stale maps, claims leftovers). From: the owner, 2026-12-09. Last worked: 2026-12-10. Status: W, X, Y in the inbox.
- **Center documents from May 1961**: month by month, with Liu vol. 10 and CUHK. From: the owner, December. Last worked: 2026-12-09. Status: not started.
- **After the chronologies**: read Wang Jiaxiang, Kang Sheng, Yu Ruxin, the 2012 collection and the Cultural Revolution list. From: the owner, 2026-12-03. Last worked: 2026-12-03. Status: not started.
- **Fursenko and Naftali re-check**: check the quotations. From: the owner. Last worked: 2026-12-08. Status: not started.
- **Regional threads re-filed**: Europe first (`notes/proposals/regional-threads-2026-11-28.md`). From: the owner, 2026-11-28. Last worked: 2026-11-28. Kept: 2026-12-16. Status: not started.
- **Reading passes of the owner's requests**: the requests waiting on the audit trial (items 12, 16, 21 of the old queue). From: the owner, 2026-12-08. Last worked: 2026-12-08. Status: not started.
- **After-merges leftovers**: five small checks left from the Dec. 3 merges. From: the session, 2026-12-03. Last worked: 2026-12-03. Kept: 2026-12-16. Status: may be in hand in another session; check before starting.
- **Made public by part**: a code change so that "Made public:" can apply to one part of an entry. From: the session, 2026-12-10. Last worked: 2026-12-10. Status: not started.
- **Re-read passed-over rows**: re-read the rows readers passed over before the rules tightened. From: the owner, 2026-11-15. Last worked: 2026-11-15. Kept: 2026-12-16. Status: not started.
- **Batch 18 (Nixon, 1968)**: From: the owner. Last worked: 2026-11-24. Kept: 2026-12-16. Status: not started.
- **Foreign indicators and the 1969 foundations**: From: the owner. Last worked: 2026-12-03. Kept: 2026-12-16. Status: not started.
- **Sequence pass, 56 months**: the day's order for the months never read. From: the owner. Last worked: 2026-11-29. Kept: 2026-12-16. Status: not started.
- **Bibliography reading of the FRUS 1960 entries**: 10,606 entries. From: the owner, 2026-12-09. Last worked: 2026-12-09. Status: at the bottom by the owner's word.
- **Notes pass**: readers read every cited page, month by month, with full Opus audits (about 18,440 entries). From: the owner. Last worked: 2026-11-29. Kept: 2026-12-16. Status: the last reading item, by the owner's word.
- **Chinese industry tables**: the last item, by the owner's word; waits for the reading to cover the span. From: the owner, 2026-12-03. Last worked: 2026-12-03. Kept: 2026-12-16. Status: waiting.

## Waiting on the owner

- **The Drive reading plan**: `notes/proposals/drive-reading-plan.md`, for the owner's approval. From: the owner. Last worked: 2026-12-09. Status: sent; no answer yet.
- **Things to procure**: the lists of copies to get (copyright pages for "Made public:", the Pike hearings and the foreign list, the most-cited unprocured works, `sources/access.yaml`, the *Amsterdam News* release day). From: the session. Last worked: 2026-12-09. Status: with the owner.
