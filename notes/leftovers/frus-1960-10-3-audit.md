# FRUS, Oct. 7–11, 1960 (list 3): the audit

The Opus audit of `inbox/2026-12-03-frus-1960-10-3.yaml`, the Sonnet reader's patch on the 29 documents in `notes/frus-reading/1960-10-3.tsv`. The brief: `notes/briefs/frus-1960-10-3-audit.md`.

## What was read

All 29 documents, whole, with their notes. To settle points they raise, I also read: the notes of FRUS 1958–60, XII, doc. 220 (the date of Hussein's address); FRUS 1958–60, XIV, doc. 70 (Lukens); and the Department of State Bulletin of Oct. 31, 1960, pp. 689, 701 and 702 (the China vote; press releases 596 and 597).

## Counts

The reader's patch had 89 ops: 84 adds and 5 other ops. I checked all 89. 54 are changed, 28 stand as the reader wrote them, and 7 are struck. I added 57 ops: 51 new entries and 6 other ops. The patch now has 139 ops. `./bib patch-check` reports 0 errors. `./bib check` reports 0 errors with the new register row in place.

## Step 0: length and splits

Lines over 125 words were cut to about 100–120 words. This covers the entries on the Assembly's finances, Herter and Home, Cabot on Quadros, Mann and Borbón, Herter and Gomułka, Eisenhower and Hussein, Flake and Nkrumah, Drumright, Herter and Nehru, Eisenhower and Luns, Macmillan and Whitney, telegram 665, Salaam and Meyer, Eisenhower and Balewa, the China vote recap, Meeker, the Congo credentials, the internal security report, DR–27, the Parsons mission, and the letter to Sarit. Document numbers were taken out of the lines.

These entries were split:

- Herter and Dejean (Oct. 6) is now apart from Krebs's memorandum to Eliot (Oct. 10, cal.1960-10-10.africa-3).
- Drumright's letter to Martin (May 24) is now apart from despatch 671 (June 8, cal.1960-06-08.china-10).
- Satterthwaite's talk with Imru is now apart from the dinner with Aklilou that night (cal.1960-10-08.united-nations-10).
- Macmillan's talk with Whitney (Oct. 7) is now apart from Whitney's report and his request for instructions (Oct. 8, cal.1960-10-08.berlin-and-vienna).

## Step 1: what was corrected

- Forward "See" links were taken out of 15 entries: the April–June Taiwan entries, Oct. 6 Foreign Minister, Herter and Balewa, Nkrumah's return, the Marines, Herter and Nehru, the Argentine oil bids, the Congo draft, Harriman's lunch, and Dillon's U.N. Week memorandum.
- "Made public" was taken off acts that were public at the time. These are Nkrumah's return, his broadcast, the Kaiser visit, the Taiwan local elections, the Assembly vote of Oct. 8, Wadsworth's broadcast, Herter's anniversary speech, the Argentine oil postponement and the Industry Secretary's statement, Frondizi's broadcast, the Guinea draft, and Nehru's departure.
- "Check: the Department's reply" was dropped where nothing showed a reply was due. "To check" phrases that named FRUS documents already in the volume were dropped.
- Taiwan: in the Names line, "Ch'en Ch'eng" is now Chen Cheng.
- Lebanon: in the Names line, "Dimechkié" is now Dimechkie. Majali is now named in the line.
- Costa Rica: the Panama clause was wrong. The record says Panama, in the same position, did not have to pay; the line had Panama failing to pay.
- Echandi's letter: the record does not give what it said, so the line no longer says. The place San José is struck, and a Check asks what the letter says and where it was written.
- Flake and Nkrumah: the record says "early this morning", so the time is now an early-morning range and the place is Accra. Two more things are now in the line: Nkrumah's praise of the Pan American charter and the party papers' attacks on Herter.
- Nkrumah and Khrushchev: they are no longer named in Flake's line, because that talk is its own entry.
- Herter and Home: Boland is added.
- Cabot on Quadros: Goulart is added.
- Mann and Borbón: Higdon is added.
- Eisenhower and Balewa: Dipcharima and Benson are added, and so is Harriman, whom Eisenhower disowns. Rockefeller is dropped from the line.
- The China vote of Oct. 8: the count is now 42 to 34, 22 abstaining. The delegation's telegram 954 and the Bulletin (Oct. 31, 1960, 689) both give 42; a Check records FRUS's note, which gives 43.
- The Parsons talk with Souvanna: the reader named Abramov, but the record does not name the Soviet Ambassador. The name is now a Check.
- The Herter–Jawad entry no longer points to doc. 220 under "To check".

## Step 2: duplicates

- The reader's cal.1960-10-13.africa-2 is struck. The tree entry cal.1960-10-13.africa is the same announcement (press release 596). That tree entry is corrected by an `edit` (kind: correct, base 3b0da4cf), and a `names` op adds Norland. The Bulletin names the Central African Republic, Chad and Gabon for Lukens's credentials. FRUS XIV, doc. 70, cites the same page for the Republic of Congo. A `check` op puts this on cal.1960-08-15.africa-3.
- The reader's cal.1960-10-11.laos-4 is struck. The tree entry cal.1960-10-12.laos (Guan) is the same talk. That tree entry is corrected by an `edit` (kind: correct, base d6f5860c). The edit moves it to Oct. 11, because Brown's telegram 729, sent at midnight Oct. 11, has the talk "late today". The edit puts FRUS first in the note, keeps Guan, and adds a Check on Guan's date and on his account of the three terms. The reader's check op on that entry, and its primary op on cal.1960-10-13.laos, are struck. The latter set the time to 11 a.m., but doc. 427 has the audience at 11:15.
- The reader's cal.1960-10-07.middle-east-7 (Hussein's Assembly address) is struck and its claim released. It is the address list 1 claims as cal.1960-10-03.middle-east-3, which XII, doc. 220, n.1 dates Oct. 3. A `primary` op carries doc. 414 to that entry. That op sits on an entry only list 1 adds, and it waits until list 1 merges.
- The reader's `edit` (kind: expand) and `primary` on cal.1960-10-07.berlin-and-vienna are replaced by one `add-words` at the end of the line, with `text:` FRUS IX, doc. 230. This keeps Kaplan's claim map whole. The reader's `names` op stays.
- List 2 has turned its own Balewa add into a `primary` op on our cal.1960-10-08.africa-2. It also has a `primary` op on our cal.1960-10-07.south-asia-2. List 7 has a `check` op on our cal.1960-10-08.africa-3. All three ids are kept.
- List 4's cal.1960-10-09.thailand-2 is no longer in its patch. Ours, cal.1960-10-09.thailand, stands.
- Our cal.1960-10-05.africa (Dillon and Eisenhower on the new posts) and list 6's cal.1960-10-05.africa-3 (Liberia) are two matters of one meeting, not duplicates. The merger may make one the parent of the other.
- Our cal.1960-10-06.africa-8 (Nkrumah's return) and list 4's cal.1960-10-05.africa-2 (Accra's telegram 412) are distinct.

## Step 3: entries added (51)

- Testing and Britain: Home to leave New York the morning of Oct. 8.
- Poland: Gomułka arrives in New York, Sept. 16; Gomułka addresses the Assembly, Sept. 27; Kohler writes Beam, Oct. 27.
- Hussein's visit: Eisenhower decides against a third trip to New York (by Oct. 7).
- Ghana (doc. 303): the Department's telegram 348, Oct. 5; Nkrumah's purchase of DC–8s and Boeings; the party papers against Herter; the Soviet and Chinese embassies' anti-American publications.
- Taiwan (doc. 354): Lei Chen's arrest (by Sept. 30) and prosecution; the summaries of CA 9705; the courts placed under the Judicial Yuan; exit and entry procedures eased; steps toward election reform; despatch 671.
- Herter and Nehru (doc. 268): Nehru's two dinner invitations; India's Vice President in Mongolia; India and Mongolia exchange scholars; Herter's one Ambassador for four African states; Herter in Burma; Ho Chi Minh's remark to Nehru; Nehru called an appeaser in Parliament.
- Indonesia (doc. 287): the briefing papers for Luns; Tosec 71 of Oct. 12.
- Berlin (doc. 232): USRO's Polto telegrams and Bonn's telegrams of Oct. 3–8; Berlin's telegram 255; Spaak's view; the British view.
- Berlin (doc. 230): Douglas's letter of Oct. 3; the Embassies at Bonn told to speed planning; suggestions to Britain and France; the sanitized checklist.
- Lebanon (doc. 380): Hare's figures put to Nasser; the Lebanese at New York easing UAR–Jordan tension; Salaam's refusal of Hakim's census; the German road survey; the Lebret report (by Sept. 22).
- Nigeria (doc. 77): the Soviet delegation at Lagos; Balewa's remark to a journalist; the French Community states' mandate to Balewa.
- The China vote (doc. 224): Quaison-Sackey to Plimsoll after the vote; the Nationalist Chinese and French warnings; their reports on the Central African Republic and Chad; the Upper Volta delegate; the Aklilou dinner.
- Laos (doc. 425): the Pathet Lao to answer Souvanna's terms, Oct. 12.
- Dominican Republic (DR–27): Brazil reported planning an OAS committee to observe elections.

These are not new entries and are already in the tree: Nehru's trip to Ladakh, the border experts, the tripartite protests, the restriction of travel documents, the interzonal trade denunciation, and the Sept. 26 Soviet note. Harriman's Nigeria visit is also already in the tree.

## Wilbur Morrison (DR–27)

These are two men. The key morrison-w-l holds "Morrison, W. L.". In the FRUS persons register that man is a Coast Guard officer, Chief Counsel of the Department of Transportation (FRUS 1969–76, E–1). The nomination-hearing matches have him as William L. Morrison, Rear Admiral, U.S. Coast Guard. In DR–27, Wilbur Morrison is a vice president of Pan American Airways. I added one row at the end of `sources/people.yaml`: `wilbur-morrison: {name: Wilbur Morrison, apart: [morrison-w-l]}`. The DR–27 entry is retagged `name:wilbur-morrison`.

## Aklilou

On the coordinator's word, Aklilou is tagged `name:habtewold-aklilou` throughout the patch.

## Step 5: duplicate flags at the merge

Every "a duplicate of ...?" warning that patch-check prints for this patch pairs entries of one day and one thread. Each one is a different act, so each should be settled with `--take keep`. The one true duplicate this patch had, cal.1960-10-13.africa-2, is struck. The Oct. 11 Laos talk is merged into the tree entry by the edit.

## What waits, and on what

- The primary op on cal.1960-10-03.middle-east-3 waits on list 1's merge. List 1's audit has also claimed Hussein and Jawad, Oct. 2, and Jordan's recognition of Iraq; I did not enter these.
- These should go to a Sonnet reader, because the Bulletin of Oct. 31, 1960 was first read here, by the audit:
  - the recess appointments it prints: Bernbaum and Villard, Oct. 10; Reams, Oct. 14 and 17;
  - the credentials Lukens and Norland presented in the six states on their days of independence in August.
- DR–28 (Dearborn's answer to DR–27) is in list 7's patch.
- Doc. 222's source note on Douglas's letter of Oct. 3 is under "To check" in cal.1960-10-03.berlin-and-vienna-4.

## Disregarded under R0

The brief set no limit on what is an entry, so nothing was set aside under R0.
