# Small readings, part Y4: other copies of the Laos items the Tuomioja file lacked

Reader: Claude (Sonnet), Dec. 10, 2026. Patch `inbox/2026-12-10-small-readings-y4.yaml`; it passes `./bib patch-check` with 0 errors. The 28 warnings are the usual "one event?" and "a duplicate of" flags for new Laos entries on busy days; each new entry is a separate act (resolve with `--take keep`). For the Opus audit.

## Where the other copies are

- The Royal Library (Stockholm) holds the Hammarskjöld papers, Laos 1959–1961, in several digitized files, each at `weburn.kb.se/handskrifter/<box>/<id>.pdf`. The Tuomioja letter of Jan. 8 is `555/004351555,7000007`. Its neighbours `004351555,7000001` to `7000053` (HS L 179:88, Dec. 1959 to Apr. 1960), boxes `552`, `553`, `554` (HS L 179:85–87) and `559` (HS L 179:89, 1960–61) are on the same server, with text layers. I fetched every file in boxes 552 to 555 and 559 and searched them.
- Read page by page as images: `555,7000001` (Tuomioja's letter of Jan. 1, 1960, with five enclosures), `7000003` (Cordier's cable of Jan. 4), `7000004` (Engers's memorandum of Jan. 4), `7000008` (Cordier's letter of Jan. 8 and two cables), `7000009` (three telegrams from Laos to Hammarskjöld, Jan. 8 and 13).

## The items

- The dean's address (Lao Presse of Jan. 2, p. A-2): found. Enclosure no. 5 of the Jan. 1 letter is the address, typed (`7000001`, file pp. 11–12). The dean is "the French Ambassador" (the letter, para. 8). Entered into `cal.1960-01-01.laos-2`. The address mourns the late King (not Katay), as the page says.
- The place of the New Year homage (A-2): not found. Neither the letter nor the enclosure gives it. The Check "the place" stays on `cal.1960-01-01.laos-2`.
- The opening of the Plan committee report (Lao Presse of Jan. 1, p. A-4) and its speaker: not found. Looked in: every file of boxes 552–555 and 559 (text search for the Lao Presse, the Plan, and the Direction des Conférences Internationales); the web search for the Lao Presse of Jan. 1960; the Drive (title and full-text search for "Lao Presse" and "Tuomioja" found only books on Laos, no bulletin). The Check on `cal.1960-01-01.laos-5` stands.
- The services at the Jan. 2 meeting at the Direction des Conférences Internationales (Lao Presse of Jan. 4, p. A-5): not found, same places. The Check on `cal.1960-01-02.laos-14` stands.
- The end of the airfield report (Lao Presse of Jan. 2, p. A-5): not found, same places.
- Communiqué no. 1 of the High Command: not found. FRUS 1958–60, XVI, doc. 318 (editorial note) summarizes the communiqués of Dec. 30–31 but does not print them; I read only the search summary of it. The communiqué is of Dec. 30–31, which the series treats as before its span (ruling 121). Searched: the Royal Library files above, FRUS by web search, the Drive.
- Tuomioja's cablegrams nos. 21 and 23: not found. The files hold Cordier's cables and Jakhelln's and Heurtematte's message, not Tuomioja's own cablegrams of Jan. 5–7. His letter of Jan. 15 (`7000011`, para. 6) cites his cablegrams nos. 32 and 33, which I did not find either. "To check:" stays on the Laos entries.
- Looked and not found: the U.N. archives' catalogue (search.archives.un.org), the U.N. Digital Library, gallica.bnf.fr, the French Ministry's and U.S. Embassy's press summaries. I could reach them only through the web search tool, which returned no item for the bulletin of Jan. 1960 or for the cablegrams; I did not search the catalogues directly.

## What the patch does

- Edits `cal.1960-01-01.laos-2` (kind: correct): the King's first New Year audience, his speech, the four dignitaries, the dean's address; dated "this morning" by the letter; time range, morning. Names tagged. A new Check on the President of the National Assembly and of the King's Council, whom the letter does not name.
- Edits `cal.1960-01-03.laos-2` and `-4` (kind: reword): the Heurtematte–Jakhelln message (relayed by Cordier, Jan. 4) says the call was with Sounthone and Phoumi together, gives Phoumi's answer on administration and the four or five days, and says the evening meeting was held, with the two U.N. men invited. The old Check on `-4` (arranged, not held) is settled.
- Adds `cal.1960-01-01.laos-7` (the King's talk at the informal gathering), `-8` (the President of the King's Council to Jakhelln), `-9` (Tuomioja's talks with the diplomats); `cal.1960-01-03.laos-9` (the King leaves for Luang Prabang); `cal.1960-01-04.laos-14` (the Soviet delegate approaches Tuomioja at Geneva), `-15` (Cordier's cable to Hammarskjöld), `-16` (Engers's memorandum); `cal.1960-01-07.laos-13` (Cordier's cable no. 12 to Tuomioja, Heurtematte and Jakhelln), `-14` (Cordier's lunch); `cal.1960-01-08.laos-16` (Tuomioja's reply), `-17` (Cordier's letter), `-18` (Phoui's telegram), `-19` (Khamphan's telegram); `cal.1960-01-13.laos-3` (Kou Abhay's telegram). `follows:` where one acts on another.
- A new Check on `cal.1960-01-04.laos-6`: the message puts the King at Luang Prabang from the late afternoon of Jan. 3, while the entry has the audience of Jan. 4, 10 a.m., at Vientiane.

## For the session

- The Royal Library files other than `7000007` have no card. The brief bars me from `works/`, so the new entries cite them in the note as plain links labelled "Hammarskjöld papers, Royal Library, Stockholm", and I used edits where an additive `cite` would have needed a card. Make a card for the Jan. 1 letter, one for Cordier's cable of Jan. 4 and one for the Jan. 8 telegrams (`./bib works new`), then the notes can point to them.
- People: `name:mr-heurtematte` and `name:carl-j-jakhelln` are used as in `sources/people.yaml`. Engers has no row and no tag. Anatole of `cal.1960-01-07.laos-14` has no surname on the page; the Check says so.

## Not entered, and why

- The Dec. 30–31 resignation of the Phoui government, the Royal Palace's communiqué of Dec. 30 and the King's letter of Dec. 31 (enclosures 1–3 of the Jan. 1 letter), and the Lao Presse of Dec. 29 on the King's Council: acts of December 1959, before the span (ruling 121); the Jan. 1 entries name them where they bear.
- Engers's covering memoranda of Jan. 5, 6 and 15, which only forward clippings (R18, the passed-over papers); the clippings themselves (New York Times, Le Monde, Times, FBIS) report events the tree already has, and I did not check each against the tree. The Jan. 15 memorandum's FAO remark and the Neue Zürcher Zeitung quotation are not acts on the political record.
- Not read: `555,7000010` to `7000017` and later (the weekly letters of Jan. 15, 22, 29 and Feb. 5, with Lao Presse enclosures of Jan. 8 to Feb. 8). They hold dated events of later January new to the tree's Tuomioja readings and need a Sonnet reader, then an Opus audit.

## Disregarded under R0

The session's message framed the work as looking for the missing pages. I treated the copies found as sources and entered the dated events they report. I left the later weekly letters unread for want of time, which is a limit of this run and not a ground for passing them over.
