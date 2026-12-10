# Li Zhisui, reader 2h (Dec. 10, 2026; Sonnet)

The patch is `inbox/2026-12-10-li-zhisui-2h.yaml`: 61 ops: 3 adds, 25 gloss edits, 23 cites, 7 variants, 2 checks, 1 follows. `./bib patch-check` shows 0 errors and 6 warnings, all the same-day duplicate warnings on the three new entries. Each is a distinct act and takes `--take keep` at the merge. The ledger holds the three ids under this patch.

## What the merger does

- Merge after reader 2g's patch (it has landed in the tree). The bases were read from `./bib show` while the patch was written.
- The `variant` ops with `field: date` on `cal.1966-07-20.china-mao-cr` and `cal.1966-07-21.china-may-sixteenth` follow Chinese 453, which dates Mao's call July 22; the tree has the English "two days after" July 18.
- Run `./bib claims show cal.1966-01-09.china-mao-cr` after the merge: the cite on its first part names the part by its whole text.

## For the session

- The Chinese prints 逢先知 for the English Pang Xianzhi (460). The surname is read Pang (逄 and 逢 are variant forms of it), so the entries keep Pang Xianzhi.
- Chinese 449 n.1 dates Fu Lianzhang's death to March 1968; `cal.1968-03.china-leadership-3` already cites it, and the patch adds Chinese 443 to `cal.1966.china-leadership-129`.
- Chinese 440, note: Ye Qun visited Mao twice, Nov. 1965 and Feb. 1966. To set against the tree's Nov. 1965 Hangzhou entries.

## R0

The brief opened with R0 and set no other limit. Nothing was disregarded.
