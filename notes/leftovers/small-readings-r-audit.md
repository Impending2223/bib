# Small readings, part r: the audit

Audited Dec. 9, 2026, by Claude (Opus), from `notes/briefs/small-readings-audit.md`.

## What was checked

The part is a first reading of Eisenhower, *Waging Peace, 1956–1961* (1965), `w.eisenhower-white-house-years`, pp. 533, 603 and 613–14.

The files are the patch `inbox/2026-12-09-small-readings-r.yaml` and the reader's note `notes/leftovers/small-readings-r.md`.

The copy is the Drive's PDF of the book, 826 pages. Each of the four pages was read as a page image. The offsets hold: the printed page is the file's page less 70 at 533 and less 78 at 603, 613 and 614.

Every op was held against its page, and every entry it touches was read in the tree.

`./bib patch-check` on the patch: 0 errors, 16 warnings. Every warning is a "one event?" or "duplicate of?" flag. Each pair was read, and each is a distinct act.

## Changes to the reader's entries

- By Nov. 8 (`cal.1960-11-08.transition-and-staff`), the machinery for the transfer: the page records the act ("even before the election"), so the entry stays, dated by the election (R15a). Its "Made public" is dropped. The page does not say the act was private, and R27 is for acts nobody saw at the time.
- Dec. (`cal.1960-12.transition-and-staff-8`), the talks with Dillon: the page puts the talks only after Dillon's invitation, and dates them no closer. "After Dec. 1" had no ground. The entry is now placed before Dec. 16. The talks were meant to dissuade Dillon, so they came before he accepted, and his appointment was announced Dec. 16 (`cal.1960-12-16.robert-kennedy`). The Check says so, and that the talks may have begun in late November (`cal.1960-11-28.transition-and-staff`). "May be destined" is now "might be destined", as the page has it. "By Eisenhower's own account" is dropped from "Made public"; it is not part of that sentence's form.
- Dec. (`-9`), the letter: the page says only that he "later" sent it. It now stands beside the talks, with the same position, and keeps `follows` on them. The Check says it may fall after Dec. 16 or in January.
- Dec. 6 (`cal.1960-12-06.transition-and-staff-2`), the memorandum dictated after the meeting: "603 (Appendix BB)" is now "603". The "To check" now names the memorandum itself, Eisenhower's "Account of My December 6th, 1960 meeting with President-elect Kennedy" (Whitman File, Presidential Transition Series), already registered as `x.1960-12-06.eisenhower-account-of-my-december-6th`.
- By Nov. 1 and Nov. 1 (`cal.1960-11-01.cuba-8`, `-9`), the Marines and the mine fields at Guantánamo: both are acts the page records ("some days earlier"; "now"). The dating by the statement of Nov. 1 holds; 613 does not print the statement's day, but the tree's `cal.1960-11-01.cuba` is the statement the page describes. No change.

## Changes to the reader's other ops

- `cal.1960-11-01.cuba`: the parenthetical said Eisenhower had received a letter in October faulting the government's silence. Page 613 does not say this; it opens after that passage. That part is cut. The cite now stands for his directing the statement, and not its day.
- `cal.1960-10-28.cuba-10`: reworded only ("Eisenhower's decision to issue a statement").
- `cal.1960-11-13.elections-1960-2`: the added words no longer repeat that Eisenhower agrees Nixon should accept, which the line already says. A second cite of 603 now stands for the call, the Sunday after the election, Kennedy's suggestion through his father and Hoover, and Eisenhower's agreement, but not for the words the line quotes.
- `cal.1960-12-06.transition-and-staff`: the cite of 603 no longer stands for the memorandum, which is now its own entry. It now stands for the meeting at the White House, organization, NATO and the imbalance of payments. What else 603 gives of the meeting is put into the line (R33b): Kennedy came at Eisenhower's invitation, alone; they also talked of Berlin, Cuba, the Far East and the leading European figures; both understood the old administration kept full responsibility to the last minute.
- The same entry's Check is reworded. The reader said part m's words (Cuba among the first three subjects; Dulles's briefings) rest on Pfeiffer's note alone. But Pfeiffer cites both 603 and 712 for them (III, 176 n.12), and the entry already cites 712–16, Eisenhower's printed memorandum, as his account. The Check now says 603 does not bear those words and that 712–16 is not yet read against them.
- `cal.1960-11-17.latin-america`: 613's orders to the ships are put into the line (R33b, R14): report any Castroite attempt to supply or reinforce the rebels; no combat unless authorized or to bar a direct Communist invasion. So is Nicaragua's claim of Cuban complicity in a recent revolt. The parenthetical is cut to the requests, the patrols and the recall.
- `cal.1961-01-10.cuba` (the *Times* article): the parenthetical held Eisenhower's judgment of the article. That judgment, written in 1965, now goes in the entry's gloss by an `edit` with base `df25dca2` (R19b). "With a map" is added to the line.
- `cal.1961-01-10.cuba-2`: Eisenhower's reason for saying nothing (his successor might want to help the refugee forces) is put into the line, as his account. The parenthetical is cut to the decision.
- `cal.1961-01-17.defense`: the cite of 614 stands only for the address, the evening of Jan. 17, and its opening words. A Check now says the words the line quotes, on 615 and after, are not yet read.
- `cal.1960-12.cuba-bay-of-pigs-5` (part m's): 613–14 bears the whole line, so the cite has no parenthetical now.
- Unchanged, and checked: `cal.1960-03-17.cuba` (533), `cal.1961.cuba-bay-of-pigs-5` (533, the account as printed), `cal.1960-11-14.latin-america-2` (613, and its Check: Eisenhower gives Nov. 13, FRUS Nov. 14), `cal.1961-01-03.cuba` (613, and the added figures: 300 alleged, 80 percent spies; 87 in fact, more than half Cubans).

## What the audit added

The reader missed these items on the pages read; R18 gives no ground for leaving them out, and each is entered (R5). Each is claimed in the ledger under the patch.

- `cal.1960-03-02.latin-america-trip`: 533 dates the return from Puerto Rico less than two weeks before Mar. 17. The reader called it undated, but it is cited in this entry, on the line's "Home by Puerto Rico, Mar. 7.", not for the day.
- `cal.1960-11.cuba-2` (Nov., after the 1st): the Cuban government hastily lets it be known that it will never attack the base (613). Tagged `ok:fields-place`: Guantánamo is the subject, not the scene.
- `cal.1960-10.latin-america-5` (Oct.): Castroite groups begin stirring up trouble against Betancourt's government in Venezuela (613). The page dates it only "a few weeks" before the concern over El Salvador.
- `cal.1960-10.latin-america-6` (Oct., after the 26th): the administration's concern about possible Communist influence in El Salvador's new government, which "had just seized power" (613).
- `cal.1961-01-20.cuba-bay-of-pigs` (By Jan. 20): the exile units Eisenhower left to the new administration, training mainly in Guatemala and grown in strength; no leader both anti-Castro and anti-Batista; no specific invasion plans possible (613–14, and 613 n.16).

- `cal.1960-11-01.cuba-10` (By Nov. 1): Eisenhower had "often told" his associates that Castro would never give the United States so clear a reason to eliminate him (613), dated by the statement it comes before (R15a).

The footnote on 533 (1954, 1956, 1958, February 1959) is before the span (R1), as the reader said.

## For the merger

- Settle the duplicate flags with `./bib resolve ID --take keep`. Each new entry is distinct: `cal.1960-11-08.transition-and-staff`, `cal.1960-12.transition-and-staff-8`, `-9`, `cal.1960-12-06.transition-and-staff-2`, `cal.1960-11-01.cuba-8`, `-9`, `cal.1960-11-01.cuba-10`, `cal.1960-11.cuba-2`, `cal.1960-10.latin-america-5`, `-6`, `cal.1961-01-20.cuba-bay-of-pigs`.
- The `edit` on `cal.1961-01-10.cuba` has base `df25dca2`. It sets only the gloss.
- Part M: drop part M's `to-check` op on `cal.1960-12-06.transition-and-staff`, the one that adds "[[w.eisenhower-white-house-years]], 603 (cited by [[w.pfeiffer-official-history-of-the]], III, 176 n.12)" (`inbox/2026-12-09-small-readings-m.yaml`, the `to-check` op after the `add-words` on that entry). This patch's cite reads 603. The op would add nothing anyway, since the note already cites the card at 712–716, but it should not stand in the patch as if 603 were unread. Keep part M's `add-words`, `names` (Dulles) and `also` (cuba-bay-of-pigs) on that entry. This patch's Check on those words stays with them.
- Part M's own "To check" items for *Waging Peace* on `cal.1960-12.cuba-bay-of-pigs-5` (613–14) and `cal.1961.cuba-bay-of-pigs-5` (533) need no hand work. This patch's `cite` ops take the card out of "To check" when they apply. If this patch merges before M, those two cites wait in `inbox/deferred.yaml` until M's entries land.
- Both this patch and part M add words at the end of the Dec. 6 line. Either order reads.

## What waits for a Sonnet reader

- *Waging Peace*, 612: the letter of October the reader named, and the statement's setting and day. The cite on `cal.1960-11-01.cuba` no longer claims them.
- *Waging Peace*, 532: what comes before the top of 533 ("I urged upon all leaders the need for internal social reforms"), and its date.
- *Waging Peace*, 615 and after: the words of the farewell address that `cal.1961-01-17.defense` quotes, and Eisenhower's comments on it. The new Check stands until then.
- *Waging Peace*, 712–16 (Appendix BB, the memorandum of Dec. 6): whether it bears part m's words on `cal.1960-12-06.transition-and-staff` (Cuba among the first three subjects; Dulles's briefings of Kennedy). The Check stands until then.
- *Playa Girón*, vol. I, 405 and 436: still unread. The reader searched the Drive by title (Playa, Girón, Giron, derrota, imperialismo, Bahía de Cochinos), the inventories and the book-check files, the Internet Archive (by title and by Otero) and Open Library, and found no copy. The question stays: whether Castro's broadcast of Apr. 23, 1961 (`cal.1961-04-23.cuba-bay-of-pigs`) and the broadcast part K enters (`cal.1961.cuba-bay-of-pigs-2`) are one.

## Disregarded under R0

Nothing in the audit brief narrowed the work. The reader's note called the Puerto Rico return "undated", but R18 gives no such ground, and it is cited in the trip's entry.
