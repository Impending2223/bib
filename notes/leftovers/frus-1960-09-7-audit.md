# FRUS 1960-09 list 7: the audit

The audit of `inbox/2026-12-03-frus-1960-09-7.yaml`, the Sonnet reader's patch on the 30 documents of Sept. 18–21, 1960 (`notes/leftovers/frus-1960-09-7.md`). Brief: `notes/briefs/frus-1960-09-7-audit.md`. The patch was corrected in place. `./bib patch-check` on it ends "0 errors". All 30 documents were read again whole, with their notes, from `sources/frus-text/1960-09.json.xz`; so were IV 134, XIV 221, XIX 353, XVI 403 and the Congo and Laos part of IV 350, to settle duplicates and the order of the day.

## Counts

The reader's patch had 63 ops (51 adds, 12 ops on other entries). The audited patch has 123.

- Checked and left as they were: 16 (the adds `cal.1960-09-17.laos-2`, `-3`, `cal.1960-09-18.laos-3`, `-7`, `cal.1960-09-20.soviet-union-un-4`, `cal.1960-09-21.soviet-union-un`, `cal.1960-08-29.middle-east-6`, `cal.1960-08-30.middle-east-2`, `cal.1960-09-26.middle-east-4`, `cal.1960-08-24.europe-and-the-alliance`, `cal.1960-10-14.europe-and-the-alliance`, `cal.1960-10-10.economy`, `cal.1960-09-19.south-asia-2`; the primaries on `cal.1960-09-21.congo-lumumba`, `cal.1960-09-19.south-asia`, `cal.1960-09-27.japan-and-korea`).
- Changed: 44 (below).
- Struck: 3.
- Added: 63 (55 new entries; 8 ops on entries in the tree or in other open patches).

## Struck

- `cal.1960-09-16.laos-6` (telegram 315): the tree's `cal.1960-09-16.laos` already records that telegram, from Anthony. The FRUS summary goes on it instead, as `add-words` with the record in `text:`. The id is released in the ledger.
- `cal.1960-09-21.vietnam` (Lansdale's covering note to Black): a covering note (R18, the passed-over papers). What it shows, that Black and Douglas saw the memorandum, is now in the note of `cal.1960-09-20.vietnam`. The id is released.
- The `follows` op on `cal.1960-09-21.congo-lumumba-2`: its basis was "the printed order alone", and the entry is now a different event (below).

## Changed

- Lines cut to about 100 words, with no document form or number in the line (R8a, ruling 114): `cal.1960-09-18.laos-4`, `laos-6`, `cal.1960-09-19.laos-2`, `laos-3`, `cal.1960-09-18.soviet-union-un-2`, `cal.1960-09-19.soviet-union-un-3`, `cal.1960-09-20.soviet-union-un-2`, `-5`, `cal.1960-09-19.united-nations-3`, `cal.1960-09-20.vietnam`, `cal.1960-09-20.middle-east-2`, `-3`, `-4`, `cal.1960-09-20.latin-america`, `cal.1960-09-19.europe-and-the-alliance-france`, `cal.1960-09-20.japan`, `cal.1960-09-20.testing`.
- Words the page does not bear, struck or set right: `cal.1960-09-15.soviet-union-un-2` ("calls the letter understanding" is not in the letter); `cal.1960-09-18.laos-5` (the Department held up "the action" telegram 316 asked, not a démarche to the King; the note's place, at Brown's request to wait, answers the old Check on which request it met, so the follows on `laos-4` is set with that basis); `cal.1960-09-18.laos-2` (the pinpoint is the last paragraph of doc. 399, and n.5); `cal.1960-09-06.japan-and-korea-normalization` (the place Seoul and "at home" are not in the page; Check: where, and who criticized him); `cal.1960-10-10.european-community` (Paris is not in the note; Check: where); `cal.1960-09-20.testing` ("Chou En-lai" is Zhou Enlai); `cal.1960-09-20.canada` (the record's "at his request" does not say whose).
- `cal.1960-09-14.laos-4`: the forward link to Sept. 17 out; the leaflets Souvanna's (doc. 402 ¶3).
- `cal.1960-09-18.laos`: the Department's reading of the two telegrams (Ouane's admission that he does not control Vientiane) added, with its source.
- `cal.1960-09-21.congo-lumumba-2`: now Lumumba's request for visas (By Sept. 21). What the reader had there, the Station's telegram 974, is the same cable as the tree's `cal.1960-09-20.congo-lumumba` (Devlin's "arrest or other more permanent disposal"), which the Church report dates Sept. 20 and FRUS Sept. 21. It goes on that entry: a `primary`, `add-words` (the warrant and passport advice, the call at Mobutu's home, the warning on reconciliation), `names` (Timberlake, Mobutu, Kasavubu) and a `check` on the day.
- `cal.1960-09-21.vietnam-2`: `follows: cal.1960-09-21.congo-lumumba`, basis XIV 223 ("Mr. Dulles said he would first summarize developments in the Congo"). Where Laos came in the briefing the records read do not show.
- `cal.1960-09-19.soviet-union-un-3`: its `follows: cal.1960-09-19.united-nations` taken out. Neither XIX 353 nor any other page read gives the hour of the Home meeting, so the order of the two is open.
- `cal.1960-09-20.soviet-union-un-5`: `follows: cal.1960-09-20.soviet-union-un-4` (Beale "aware" of Macmillan's message).
- `cal.1960-09-20.middle-east`: `follows` `-2` now rests on Jones's words that the letter "has been sent to the White House".
- Names and tags held to the persons in `c`: Jones out of `cal.1960-09-19.middle-east`; Ben-Gurion, Macmillan and Menzies out of `-3`; Donald D. Kennedy out of `-4`; Herter out of `cal.1960-09-18.laos-6` (Steeves in); Falaize out of `cal.1960-09-19.laos-3` (his own entry now); Khrushchev out of `cal.1960-09-20.testing`; Minh, McGarr, Ladejinsky and Fishel out of `cal.1960-09-20.vietnam`, Eisenhower and Madame Nhu in. Adenauer, de Gaulle, Heath, Achilles and Kohler are now in the Couve line; Fujiyama, Rhee, de Gaulle and Macmillan in the MacArthur line, Kennedy moved to `cal.1960-09-20.japan-2`.
- O'Donnell (ISA, Far East) in `cal.1960-09-20.vietnam` takes `name:odonnell-edward-j`, the name entry already held; `ok:name-untagged` out. No register row was needed.
- Times and places: `cal.1960-09-19.europe-and-the-alliance` takes the telegram's 9:49 p.m. (01:49Z Sept. 20); `cal.1960-09-15.europe-and-the-alliance-britain` takes London and Washington.
- `cal.1960-09-20.canada` and `cal.1960-09-20.united-nations-3`: one sitting of two matters. The first is now the parent (Green, Heeney, Herter, Merchant, Kohler, noon to 1 p.m.); the U.N. talk is `part_of` it; the talk on relations is a new subentry, `cal.1960-09-20.canada-2`, following the U.N. talk ("After some discussion of current UN problems").
- `cal.1960-09-20.trade`: Randall's request was made after a talk with Brandt (IV 28 n.0); the line says so, and IV 134 is cited as the same memorandum.
- Ops on tree entries: `cal.1960-09-21.congo-lumumba` (`add-words` cut to what was said at the meeting, the reported events being entries of their own; Gray added to `names`); `cal.1960-09-26.economy` (the Bulletin pages dropped from the primary: IV 28 n.3 is the record read); `cal.1960-11-16.economy` (the primary's `on` moved to "less buying abroad … aid loans and grants to pay for American goods.": IV 29 does not name Augusta); `cal.1960-12-06.transition-and-staff` (a label: the balance of payments only); `cal.1960-09-12.japan-3` (the parenthetical quotes n.3); the `check` on `cal.1960-09-16.japan-and-korea` reworded (n.3's "September 16 reply" is the Public Papers' day of release; the Bulletin dates the letter Sept. 14).

## The three points the brief named

- IV 28 and IV 134 are one memorandum, Brandt to Randall, Sept. 21, word for word the same: IV 134 printed from the CFEP Records, IV 28 from the CFEP Chairman Records with Randall's covering memorandum of Oct. 12 (R18). Patch 8's `cal.1960-09-21.trade` is kept. This patch puts IV 28 on it as a second `primary` on the whole line (the reader's `on: Karl Brandt` was no part of the line). The request of Sept. 20 stays here as `cal.1960-09-20.trade`, its own event.
- O'Donnell: above.
- VII 322: the Skyshield exercise is in the tree (`cal.1960-09-10.defense`); VII 322 goes on it as a `primary` (Herter and Green on its success). The CL–44 swap is entered, `cal.1960-09-20.canada-3`, dated by its report (R15a). Patch 10 cites VII 323 n.2 for the Defense offer of July that came before it. The Canadian-American Committee's statement is `cal.1960-03.canada`, a new works card made for it (`w.committee-wheat-surpluses-and-the`, To check). VII 322 n.3 goes on `cal.1960-04-26.united-nations` (the dates of the Geneva conference).

## Added: new entries

- Laos (XVI 399–402): Phoumi's terms of Sept. 8 for reconciliation (`cal.1960-09-08.laos-2`, from 401 n.7); the *Lao Presse* commentary (`cal.1960-09-14.laos-5`); Vongvichit's order to the Pathet Lao (`cal.1960-09-17.laos-4`); the leaflets dropped on the Sam Neua flight, signed by Vongvichit by Parsons's reports and not by Brown's, the two readings given (`cal.1960-09-18.laos-8`); Kong Le holding up the supply mission (`laos-9`); the wish of Inpeng, Ou Voravong and Ouane to resign (`cal.1960-09-19.laos-4`); Brown telling Addis and Falaize (`laos-5`, `laos-6`); Phoumi refusing help from Vientiane (`laos-7`); the Thai criticism of U.S. firmness in Laos (`cal.1960-09-20.laos-2`, from III microfiche 599 ¶6).
- Congo (XIV 223, XXIII 25): Kasavubu's announcement and Lumumba's paper (`cal.1960-09-20.congo-2`, `-3`); the visas refused (`cal.1960-09-21.congo-lumumba-3`); the arrest declared and the warrant (`-4`, `-5`; each asks whether it is the warrant of Sept. 8 in patch 9 or Mobutu's order of Sept. 18 in patch 6); Mobutu's council (`cal.1960-09-21.congo-2`); the African states' efforts for Lumumba (`-3`); the UAR and Guinean troops' placing (`-4`); the Soviet diplomats' exit (`-5`). XIV 223's report of the failed attempt on Mobutu goes as a `primary` on patch 6's `cal.1960-09-18.congo-2`.
- Vietnam (I 198): Big Minh's disaffection (`cal.1960-09-20.vietnam-2`).
- Iran (XII 300, 301 and their notes, the tabs): `cal.1960-08-13.middle-east-2`, `cal.1960-08-27.middle-east`, `cal.1960-09-01.middle-east`, `-2`, `cal.1960-09-08.middle-east-3`, `cal.1960-09-09.middle-east-10`, `cal.1960-09-12.middle-east`, `cal.1960-09-13.middle-east-3`, `-4`, `-5`, `cal.1960-09-14.middle-east-2`, `-3`, `cal.1960-09-15.middle-east-2`, `-3` (Jones's draft), `cal.1960-09-19.middle-east-2` (the Shah's measures), `cal.1960-09-20.middle-east-5` (the IMF agreement), `-6` and `-9` (the two deferrals of construction funds), `-7` (Miklos's memorandum), `cal.1960-10-08.middle-east` (the loan team due).
- Israel (XIII 168, 169): the two DLF applications (`cal.1960-09-19.middle-east-3`); the briefing paper for Eshkol (`-4`; R18 counts the preparation of a meeting an entry); the agreement with Ecuador and Dillon's word to an Ecuadorean (`cal.1960-09-20.middle-east-8`, `cal.1960-09-20.latin-america-2`); the Jewish organizations' work against demonstrations (`cal.1960-09-20.jewish-diaspora`).
- Canada (VII 322): `cal.1960-03.canada`, `cal.1960-09-20.canada-2`, `-3`.
- Europe (VII 123): France's consultations with the Six (`cal.1960-09-19.europe-and-the-alliance-france-2`); the French visit to Bonn early in October (`cal.1960-10.europe-and-the-alliance-france`).
- Disarmament (III microfiche 599): the proposal to enlarge the Ten (`cal.1960-09-20.testing-3`); Zhou's statement (`cal.1960-09-20.china-foreign`).
- Japan (XVIII 201): MacArthur's lunch with a Kennedy adviser (`cal.1960-09-20.japan-2`); MacArthur's meeting with Kosaka (`-3`); the Japanese letters to Eisenhower (`-4`).

## Register rows

Appended to `sources/people.yaml` (ruling 130): `inpeng` and `ou-voravong` (polity `la`). A third, `jack-c-miklos`, was taken out by the after-merges audit as a duplicate of the name already held, `miklos-jack-c`; this patch now tags `name:miklos-jack-c`.

## Duplicates and the merge

- `patch-check` flags 73 adds as possible duplicates at the merge. Every one is a distinct event of the same day and thread (the flags name the entries beside it, in the tree or the ledger): `./bib resolve ID --take keep` for each. None is a true duplicate.
- Two open patches adding the same event: none found among this patch's adds. Patch 6's `cal.1960-09-21.congo` is the CIA's outline for the NSC briefing, not the meeting, so it does not duplicate `cal.1960-09-21.congo-lumumba`. `cal.1960-09-18.soviet-union-un-2` (Herter and Home on Assembly tactics, II 171) and patch 8's `cal.1960-09-18.berlin-and-vienna-2` (Home's talks on travel documents, IX 215) may be two matters of one sitting; both are kept, each a distinct record and matter, and a parent can join them once the memorandum of the conversation is read.
- Merge after patch 8 and patch 6. Ops here on entries only another open patch adds: the `primary` on patch 8's `cal.1960-09-21.trade`; the `primary` on patch 6's `cal.1960-09-18.congo-2`. Both wait in `inbox/deferred.yaml` if this patch merges first.
- `cal.1960-09-21.vietnam-2` belongs under patch 8's parent, `cal.1960-09-21.defense-3` (the 460th NSC meeting), as patch 8 sets `cal.1960-09-21.congo-lumumba` there. `patch-check` refuses a `part_of` to an entry not yet in the tree, so this patch carries the `follows` alone; once patch 8 is merged, an `edit` adds `part_of: cal.1960-09-21.defense-3` to it.

## Not entries, and the rule for each (R1, R18)

- R1 (before Jan. 6, 1960, or in 1959): the 1958 riots in Japan and the Gettysburg College speech of April 1959 (XVIII 201); the invitation to Khrushchev in 1959 (III microfiche 599 ¶6); de Gaulle's letter of Sept. 17, 1959 (VII 123 n.2); Eshkol's visit of 1959 (XIII 169); the Afro-Asian bloc's word at Tunisia's seating in 1959 (XIII 168).
- Already in the tree: the Shah's letter of Mar. 30 (`cal.1960-03-30.middle-east-iran-arms`); Ikeda's letter, handed over Sept. 12 (`cal.1960-09-12.japan-3`); Haneda in January; Embtel 522 and doc. 364 (Laos); Mobutu's order to the Soviet and Czechoslovak embassies (`cal.1960-09-14.congo`).
- R18, private: General MacArthur's thanks, passed on by his nephew, for an invitation to the dinner for the Crown Prince (a courtesy, no public business in it).
- The Mannerheim stamp ceremony (X pt. 2, 225): the plan to use it is entered, in `cal.1960-09-19.europe-and-the-alliance`; the ceremony itself is after the record, and the record does not report it held.

## What waits

- The `part_of` on `cal.1960-09-21.vietnam-2`, after patch 8 merges (above).
- The many "Check:" sentences, chiefly the days of the By-dated entries and the telegrams FRUS summarizes but does not print (in the microfiche supplement or the Central Files).
- The memorandum of the Herter–Home conversation (Central Files 320/9–1860), to settle the place and the hour of Sept. 18 and whether it is one sitting with patch 8's entry.

Nothing in the audit brief narrowed what is an entry, so nothing in it was disregarded under R0. The reader's ground for the VII 322 items, "none is dated", is no ground (R18, R15a) and was overruled.
