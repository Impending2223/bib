# Small readings, part E: the audit (Dec. 9, 2026, Opus)

The patch is `inbox/2026-12-09-small-readings-e.yaml`, corrected in place; `./bib patch-check` shows 0 errors and 0 warnings. The bases were taken fresh (0e2f8404, 438122db) and had not moved. R0: I disregarded nothing in my brief.

## What I read

- FRUS 1958–60, VI, docs. 470, 473, 474, 481, 483, 484, 486 and 488, and XVI, docs. 391, 392, 394 and 396, in the local FRUS text; FRUS 1961–63, X, doc. 231, pars. 1–4 and its notes 0–2.
- The owner's Drive copies: Fursenko and Naftali, *One Hell of a Gamble*, 43–44 and notes 31–36; *Khrushchev's Cold War*, 303–04 and notes 47–53; Jones, 19–20 and note 24; Bissell, 152–54 (p. 153 checked on the image: PDF page less 8); Nixon, *RN*, 202–03 (PDF page less 16); *Six Crises*, 352 (on the image: PDF page less 22); Paterson, 258; Ball, 362 (on the image: PDF page less 18); Guan, 164.
- The DTIC copies on archive.org: Watson, 651, 764 and notes 133, 143–49; Poole, VIII, 108 and 122 (the folio stands at the foot of the page before; the index agrees: Guatemala 108, Phoumi 121–22).
- The *Bulletin*, Sept. 26, 1960, 499, on archive.org (press release 527, Sept. 10).
- Every copy is deleted.

## The claim hash

`claims.chash` hashes the line with its cut marks taken out; the store loads it so. The reader's hashes (dc541519, a16e6422) are right for the lines as they stood, and both maps were stale by them. The Laos line changes in this audit (below), so its map now carries f2b6c9be, the hash of the corrected line.

## `cal.1960-03-17.cuba`: the rows

- Doc. 481: 1–5 holds. The paper has the title, the 5412 Committee, the opposition, Swan Island, the network, the force trained outside in six to eight months; n.1 gives the approval of Mar. 17. Not the two or three, not those present.
- Doc. 486: 1–7 and the date, time and place hold. The plan is named by n.2 (doc. 481), not by its title in the text.
- Doc. 231: 1–5 and the date hold. Par. 1 gives the title, the approval of Mar. 17 and the four parts; n.1 makes the Special Group the 5412 Committee; par. 2 the six to eight months; par. 4 Radio Swan on Swan Island as the program carried out.
- Watson 764: 1, 2, 4, 5 holds. The plan's second part is a "propaganda offensive", with no radio or island. Notes 147a and 147b (doc. 231, doc. 481) bear out the units; 147c and 147d (Burke's and Lansdale's memoranda of Mar. 18 and 25) are unread, and their rows at unit 1 stay.
- Nixon, *RN*, 203: 1, 5, 7 holds, each in part (authorization to train exiles; Nixon present; no date).
- *One Hell of a Gamble*, 43–44: 1, 2, 4, 5, 6 holds. Note 35 (doc. 486) is at the paragraph of Eisenhower's answer, so its `via` row at 1, 5, 6 holds.
- Jones 19: 1–5 holds, part 3 as the program carried out (Radio Swan on Great Swan Island) and part 5 without the eight months, as the parenthetical says. **Changed:** the `via` rows for note 24a (Rubottom to Herter, Mar. 9, doc. 473) and 24b (the Embassy's telegram of Mar. 8, doc. 470) are struck. I read both: they come before the program and say nothing of it; in Jones's note they stand for the paragraph's earlier sentences (the Country Team, the decision against military action). Rows 24c (Bissell's testimony, unread) and 24d (doc. 231) stay.
- Bissell 153: 1, 2, 3, 6, 7 holds (the White House meeting in March, those present, "no better plan", the two or three, the title, the opposition, Radio Swan). Part 5 is rightly left out: the force of twenty exiles has no eight months, and the training sites are on p. 154.
- *Six Crises*, 352: 1, 5 holds, in part. Paterson, 258: 1, 5 holds, in part.
- *Khrushchev's Cold War*, 304: 1, 2 holds, in part, as the parenthetical says (the 5412 Committee on Mar. 16; the opposition, not said to be in exile).
- Poole 108: 1, 5 holds, in part. **Changed:** the row adds `date` (the page gives 17 March).

## `cal.1960-03-17.cuba`: the note

- Docs. 474 and 483. **Changed: both cites struck.** I read both whole: neither names the program, the 5412 Committee or the meeting of 2:30 p.m. (doc. 474 has two sentences undeclassified). Each has entries of its own, which cite it: doc. 474 at `cal.1960-03-10.cuba` and `cal.1960-03-10.transition-and-staff-nsc`; doc. 483 at `cal.1960-03-17.transition-and-staff-nsc` and the 437th meeting's Cuba entries of Mar. 17. A gloss saying "the program is not mentioned" makes a cite that supports nothing (R32, R33); the reader's map had already dropped doc. 474's row and never had one for doc. 483.
- Poole's parenthetical. **Changed.** It held matter that is not the line's: the model of 1954 (Poole's own characterization, moved to a `gloss`, titled Commentary, by R19b), and the Guatemalan president's agreement to host the camps (another act, listed below as owed). Its list of what Poole does not give also lacked the eight months and the two or three Americans. It now reads: "(Mar. 17: Eisenhower approves a CIA "paramilitary" plan, exiles trained abroad to infiltrate Cuba; not the title, the 5412 Committee, the radio, the network, the eight months, the two or three Americans or those present)".
- Doc. 231's gloss "pars. 1–4" holds.

## The committee's dates: no Check

The line dates the President's approval, Mar. 17; every source that gives a day for it agrees (doc. 481 n.1, docs. 486 and 231, Fursenko 44, Jones 19, Poole 108; Watson 764 counts the committee's day as "four days after" it). The three other dates belong to other acts of the committee: on Mar. 15 the Special Group met on the CIA's draft (*One Hell of a Gamble*, 43, n.33); on Mar. 16 the committee's paper is dated, and *Khrushchev's Cold War*, 304, has the committee discuss it; on Mar. 21 the committee approved the plan (Watson 764). None disputes a part of the line, and "from the 5412 Committee" stands on docs. 481 and 486. So no Check and no variant (R41). Each of the three is an entry of its own (R5, R8, R17), owed below.

## `cal.1960-09-10.laos`

- Doc. 394: 1 holds (Phoumi's intention, Boun Oum's joining, Sept. 10). Doc. 391: 1 holds (revolution against Souvanna's government in Boun Oum's name; n.5 the hour on Radio Savannakhet).
- The *Bulletin*: 1, 2 and the date hold, after the correction below. Watson 651: 1 holds; notes 133a and 133b are unread and stay. Poole 122: 1 and the date hold. Ball 362: 1 and the place hold. Guan 164: 1, the date and the place hold.
- **Changed: the line's second sentence, `kind: correct`.** The line quoted State as warning "outside powers" and had it regret "the split among the non-Communists". The statement, printed on p. 499, says the U.S. "would regret a situation in which violence destroyed unity", has "no desire to intervene", and warns "any other outside power" against intervening; it names no non-Communists. The sentence now reads: "State would regret violence that destroyed unity in Laos, disclaims any desire to intervene, and warns "any other outside power" against intervening." The note adds the sentence naming the *Bulletin* as the settling record. The cut marks are kept; the map is rehashed (f2b6c9be).
- Poole's parenthetical, "(Phoumi joined Boun Oum and on Sept. 10 announced a rival government; not the State statement)", holds.

## For the merger

- Merge the patch as it stands. There is no combine or resolve in it.

## Left, for the session

- The witness registry has no edges for these notes, which the maps would use: *One Hell of a Gamble*, 44 n.34 (the paper of Mar. 16, a copy in the Eisenhower Library, White House Office, Office of the Staff Secretary, International Series, Box 4: `x.1960-03-16.a-program-of-action-against-the`), 43 n.32 ("First Meeting of the Green Study Group," Apr. 23, 1961) and 43 n.33 (Jackson, CIA internal history of Dulles as Director, vol. 3, p. 116: the Special Group of Mar. 15; the registry holds only vol. 5); *Khrushchev's Cold War*, 304 n.51 and n.52 (both the paper of Mar. 16, FRUS VI, 850–51); Jones, 19 n.24's two works, Higgins, *Perfect Failure*, 49, and Wyden, *Bay of Pigs*, 24 (the registry's letters skip them). With an edge at 44 n.34, a row `via w.fursenko-one-hell-of-a 44 n.34: 1, 2, 4, 5` can follow; with edges at 304 n.51–52, `via` rows at 1, 2.
- The registry marks docs. 470 and 473 (`x.1960-03-08.embassy-in-cuba-to-the-department`, `x.1960-03-09.rubottom-to-herter-mar-9-1960`) `read: false`; both are now read.
- Entries owed, on pages read, each needing a ledger claim, which this audit could not make: (1) Mar. 15, 1960, the Special Group meets on the CIA's draft plan to overthrow Castro (*One Hell of a Gamble*, 43; n.33); (2) Mar. 16, the 5412 Committee's paper, "A Program of Covert Action Against the Castro Regime" (doc. 481, R8; *Khrushchev's Cold War*, 304: the committee's discussion that day); (3) Mar. 21, the 5412 Committee approves the plan (Watson 764); (4) 1960, after Mar. 17, Guatemala's president secretly agrees that the exiles may train in his country (Poole 108, "Check: the day").
- `cal.1960-09-10.laos` holds two acts of one day: the proclamation at Savannakhet, timed 1 p.m. (doc. 391 n.5), and State's statement in Washington (press release 527). By R17 and R25b it should be split: the statement its own entry, with `follows:` on it. That needs a ledger claim and is left for the session. The entry also carries `name:herter-christian-a`, though Herter is not in the line or the Names sentence (R59.7); the split would settle where it belongs.
