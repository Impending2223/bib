# Audit of small-readings-y28

Auditor: Claude (Opus), Dec. 16, 2026, under `rules/briefs/auditor.md` and `rules/content.md`. Patch `inbox/2026-12-10-small-readings-y28.yaml` and its held file `inbox/held/2026-12-10-small-readings-y28-held.yaml`; the reader's note `notes/leftovers/small-readings-y28.md`.

## How I checked

Every page the reader cited, read again as an image from the Royal Library's files: 7000034, file p. 13 (enclosure 3, the King's speech of May 11, 1960, French translation) and file p. 5 (Zellweger to Hammarskjöld, May 13, letter p. 3, paras. 9–12); 7000031, file p. 5 (the Apr. 8 letter, paras. 5–6); 7000014, file p. 7 (*U.S. News & World Report*, Jan. 25, 1960, p. 73); 7000020, file pp. 7–8 (Xinhua bulletin, Jan. 27, 1960); 7000051, file p. 4 (Kaemmerer to Hammarskjöld, Oct. 24, 1960). Every op checked against its page; each target entry shown with `./bib show`; the open patches Y9, Y25, Y26, Y27 searched for ops on the same entries and days.

Before this audit the patch's `by:` line already named an Opus audit of Dec. 10, and the patch held two ops the reader's note does not give (the time field and the Check on `cal.1960-05-11.laos-3`; the ops on Y9's `cal.1960-05-11.laos-10` in the held file). No audit note of that pass exists. I took the patch as it stood and checked those ops like the rest; all four hold against file p. 5 (para. 12, "The King's speech of the afternoon").

## Faults, by kind

- **C8, C11 (the record's substance, the prose): 1.** Add-words on `cal.1960-05-11.laos-3` (the King's speech): "in order and security", which the speech's para. 3 says of the running of the elections, was joined to para. 2's will to respect the Constitution, and para. 2's "même dans les circonstances difficiles" was dropped. Rewritten from file p. 13, and cut from about 130 words to about 100 so that the line stays near C8's length without splitting the sitting.
- **C17 (build on the entry): 1.** Add-words on `cal.1960-01-19.laos-2`: the article's word that the United States and Britain are ready to help India defend its northern frontiers, and its "increasing indications" that the Chinese Communists are using the take-over by five generals as a pretext for East–West tension, were not in the line. Added to the same op (file p. 7).
- **C9 (passed over on no ground): 1.** 7000051, file p. 4: the reader left out Mme Kaemmerer's lost courage and memories ("too slight"); also on the page and in none of Y9's or Y26's lines: Hammarskjöld's last words to her, "Auf Wiedersehen", her wish that he come to Laos on holiday, and her word that his integrity gives the actors of Laos's drama pause. Added to the held add-words on Y9's `cal.1960-10-24.laos-4`.
- **C14 (the day's order): 1.** May 11: Y9's dinner, `cal.1960-05-11.laos-6`, comes "That night" after the opening ceremonies (para. 11, after para. 10). A held `follows:` op puts it after `cal.1960-05-11.laos-3` and the new `cal.1960-05-11.laos-13`. The two ceremonies' order to each other: the letter does not say; left open.
- **C30 (the passed-over list): 1.** The reader's note had no section for the items set aside under C3, C9 or C10. Added to it, with grounds (C3, C9); `leaveouts.py` now prints nothing.
- **Placement: 1.** Add-words on `cal.1960-04-08.united-nations-5` ran `after: end`, behind Y9's add-words of paras. 7–8 and the closing request of the letter. Anchored instead after the sentence on French sources, so paras. 5–6 come before the request.

Counts: C8/C11 1; C17 1; C9 1; C14 1; C30 1; placement 1. Six in all.

## Checked and found good

- New entry `cal.1960-05-11.laos-13` (the Conseil du Roi's opening ceremony): on the page (para. 10), with Checks on the day ("10 January" in the letter) and on the Council's members, place and speech. At the merge, patch-check flags it as a possible duplicate of the May 11 Laos entries; it is distinct (another body's opening): `./bib resolve cal.1960-05-11.laos-13 --take keep`.
- New entry `cal.1960-05-13.laos` (Zellweger's remark on paras. 5–7 of the speech): on the page (para. 10); a word of a public figure (C5). Patch-check flags `cal.1960-05-13.laos-2` (Y9, Phoumi's denial) on the same day; not the same event.
- Edit of `cal.1960-01-19.laos-2` (`n`, settling the Check on Xinhua's account): the article does give Parsons's conferences and the police-force planning (file p. 7). Its other add-words and the names op on Parsons: borne out.
- Add-words on `cal.1960-03-17.laos-4` (the tour of all provinces, para. 6) and on `cal.1960-04-08.united-nations-5` (paras. 5–6): borne out by file p. 5 of 7000031. "CDIN" is the letter's spelling and the entry's own; the tree has both "CDIN" and "CDNI".
- Time on `cal.1960-05-11.laos-3`: afternoon band, 05:00–11:00Z, Asia/Vientiane, from para. 12; the words are in the Check op's text (C14).
- Held: Chabert add-words and Check (file p. 4, the name read as "Chabert"); add-words and names op on `cal.1960-05-11.laos-10` (para. 12, quotations exact). Y9's own "Check: what the group made of it" on that entry is answered by the held add-words; it cannot be settled by an additive op, so the merger may strike it.
- Item 3 (the *Lao Presse* page A-3) and item 4 (Xinhua items 012658, 012654): no copy in the files, as the reader says; the heading pages read again and agree.
- Y9 has a `primary` op on `cal.1960-05-11.laos-3` (para. 10), which the reader's note says no open patch has; it fits with this patch's ops.

## Pages left unread

None in the assignment. The *Lao Presse* of Jan. 12, 1960, p. A-3, and the texts of Xinhua items 012658 and 012654 are not in the files (no copy); they wait on another copy, not on a reader of these files.

## Disregarded under C1

Nothing in the assignment narrowed the work.

## Order of merge

Main patch after Y9 or before it: its ops touch only tree entries. Held patch after Y9 (it names Y9's `cal.1960-05-11.laos-6` and `-10` and `cal.1960-10-24.laos-4`) and after this patch's main file (it names the new `cal.1960-05-11.laos-13`).
