# Audit of Li Zhisui, reader 2j (Dec. 10, 2026; Opus)

The patch `inbox/2026-12-10-li-zhisui-2j.yaml` was corrected in place. The held ops were audited with the rest; what became of them is under "The held ops". `./bib patch-check` shows 0 errors. Nothing was disregarded under R0.

## What was checked

- The English edition, pp. 439–43, as text from the Drive copy (PDF page = printed page plus 52 here).
- The Chinese edition, pp. 426–27, as a page image (PDF page 244 holds both pages).
- The entries the patch and the held ops touch, as `./bib show` prints them; 2i's ops on `cal.1960-11-13.china-leadership-3` in its patch; the ledger for Nov. 13, 1960.
- The calendar for any entry on Mao's call to learn from Hai Rui: `./bib find`, and a search of every calendar file for "Hai Rui" and 海瑞 with "learn", "example", "call", 號召, 學習 and 1959.
- Pp. 439 and 443 hold Mao's illness at Nanchang, Wang Dongxing's return to the village, the sleeping pills and the call to Shi Shuhan. Each is in the tree with its cite, from earlier runs.

## The new entry, `cal.1960-11-13.china-mao`

- **R5.** The entry holds. Li tells Mao's call as an act: Wu Han wrote his play "in answer to" it (442), and the play seemed to agree with it (441). Li ties it to a dated event, the play. So it is dated however loosely, and it is an entry (R5, R50).
- **R15a.** The form ("By Nov. 13", `date` the day, a Check on the day) is R15a's. But R15a dates an event by the day of the report that tells it. Here the date comes from the event Li ties the call to, the play, and the day of the play is the tree's (MacFarquhar's), not Li's. That is R15's loose date, written in R15a's form. It holds as an upper bound: a call the play answered came before the play was finished.
- **The span.** The call came before the writing began, not only before it ended. The tree's own cites on the play put the request for it in the second half of 1959 (Yang Jisheng, I, 107) and the writing after Sept. 21, 1959 (Qian, 414). So the call Wu Han answered may fall before Jan. 6, 1960, out of the span (R1). Li's "so often" may also reach into the span. Neither can be settled from Li. The entry is kept, and the Check now says this.
- **R17.** "Again and again" is Li's "so often". No page splits the calls into dated acts. The entry is one pattern, as Li gives it.
- **Already in the calendar?** No. The calendar holds no entry for a call to learn from Hai Rui in 1959 or at any other time. The calendar begins in 1960 and has no 1959 entries. The nearest is `cal.1961.china-leadership-16`, Mao's dinner for Ma Lianliang. There, by Pu Weihua (9), Mao says people like Hai Rui should be learned from. That is a later act, after the play, and its own entry. The new entry does not repeat it.
- **Changes.** English 440's "Mao himself had promoted the traditional operas about Hai Rui" is now in the line ("He promotes the traditional operas about Hai Rui."). The reader had put it on the dinner (below). The parentheticals now say which part each page bears out: 441 and 442 the call only, 440 both. The Chinese 426 reads the promotion as of the Hai Rui play, Wu Han's (毛曾親自大力鼓倡海瑞的戲, then 這齣戲的編劇吳晗). That is a variant on the new words. A Check says the Chinese reading would put the promotion after the play, perhaps at the dinner of 1961. The note's "See [[cal.1960-11-13.china-leadership-3]]" pointed forward to the play. That entry carries another event's bibliography. The link now stands inside the Check, which says what it is. The Check on the Chinese call is kept and reworded: the Chinese has Wu Han answer Mao's call, 號召, and does not say what the call was.
- **A default for the owner.** The call and the operas are two kinds of act, put in one entry. Li tells them together, in one paragraph, as Mao's own backing of Hai Rui, and no page dates either apart from the other. If the owner wants them apart, the operas take an entry of their own, dated by the night Li tells them (Jan. 9, 1966) as `cal.1966-01-09.china-mao-4` is. This default settles one entry, so it is for the session to record in `notes/minor-rulings.md`.

## The cites and variants on `cal.1961.china-leadership-16`

- The line is Mao's dinner for Ma Lianliang: the recitation, and Mao's words on the play. English 440 has Mao promote the traditional operas about Hai Rui. Chinese 426 has him strongly promote the Hai Rui play. Neither page has the dinner, Ma Lianliang, the recitation, the words or the year. The reader's own parentheticals said so.
- A source read that bears out none of the line is no cite for it (R32). The two cites are taken out of the patch.
- The two variants go too. A variant is a reading that differs from a part of the line (R41). "Mao promoted the operas" does not differ from "Mao has Ma Lianliang to dinner"; it is another act.
- The pages belong on the new entry. English 440 is there as words of the line. Chinese 426 is there as the variant.
- One Check stays on the dinner, reworded: is the dinner one of the acts by which, in the Chinese, Mao promoted Wu Han's play? It points back to the new entry for Li's account.

## The held ops

The held file (`inbox/held/2026-12-10-li-zhisui-2j-held.yaml`, now deleted) had two ops. Both name `cal.1960-11-13.china-leadership-3`, whose words 2i adds.

- **The cite of English 440 and 441, `on:` "Li Zhisui has him write it in answer to Mao's call to learn from Hai Rui."** Taken out. 440 says only that Mao asked officials to emulate Hai Rui. 441 says Wu Han's play "seemed to agree with" Mao's call. Neither says Wu Han wrote the play in answer to the call; only 442 says that, and 2i already cites 442 for these words, and Chinese 426 beside it. Both pages are cited on the new entry, for the call.
- **The `follows`: the play after the call.** Kept. Li (442) has the play written in answer to the call, so the call comes first. Both entries stand on Nov. 13 (the call "By Nov. 13"). The link puts the call before the play on that day.
- **The Shixi / 鉛山 Check on `cal.1966-01-09.china-mao-cr`.** There is no such op in the held file. The reader's note only says one would go there "if an auditor wants it". None is needed. There is no difference between the editions. Shixi is the brigade, 石溪鎮, where Li's group worked, in 鉛山 county (Chinese 412; the tree, `cal.1965-07.china-leadership-5`). The English names the village (440, "Isolated though we were in Shixi"), the Chinese the county (426, 在鉛山時就讀過). Both are true.

## The one item passed over: Li's reading of Yao's article at Shixi

- The reader passed it over as Li's own reading, "no act of a principal", and because the place and the day are loose. None of these is a ground R18 gives.
- It is not out of the brief. Li is followed in the calendar (his name entry, many entries of his acts). The article is the opening of the attack on *Hai Rui*. Reading it bears on politics.
- It is not private. R18's private is the routine of a day with no bearing on public business. Reading the article that opened the campaign, and being puzzled by it because Mao had backed Hai Rui, bears on it. R25c treats the act of reading or hearing an event as an entry that follows the event.
- It is dated: after the article's printing on Nov. 10, 1965, and before Li's return to Nanchang, about a week before the night of Jan. 9, 1966 (English 440). The place: Shixi, 鉛山 county.
- So it is an event the reader did not enter. It waits for a Sonnet reader (below).

## For the merger

- 2i was merged (29233f0e) while this audit ran. The `follows` was then moved into the patch; it is additive and takes no base (the play entry's rev after the merge is 1b9fec5b). The held file is deleted. patch-check: 0 errors.
- After the merge, `./bib resolve cal.1960-11-13.china-mao --take keep`. It is Mao's call to learn from Hai Rui. The other china-mao entry of the day, `cal.1960-11-13.china-leadership-4`, is Mao sending Zhou Enlai a Xinhua report.

## Persons with no name entry

None. Mao Zedong and Li Zhisui have keys.

## What waits for a Sonnet reader

This was read by reader 2j and passed over on a ground R18 does not give. It goes to a Sonnet reader and then to an Opus audit.

- English 440, Chinese 426: Li Zhisui, at Shixi, 鉛山 county, reads Yao Wenyuan's article on *Hai Rui Dismissed from Office*, one of the few things he read there, and is puzzled by it, since Mao had backed Hai Rui. Dated between Nov. 10, 1965 and Li's return to Nanchang about a week before Jan. 9, 1966 (R15, with `at:`).
