# FRUS, December 1960, list 8: the audit

The Opus audit of the Sonnet reader's patch `inbox/2026-12-03-frus-1960-12-8.yaml` (31 documents dated Dec. 29–31, 1960, `notes/frus-reading/1960-12-8.tsv`), Dec. 3, 2026. The patch was corrected in place. `./bib patch-check` ends with 0 errors and 277 warnings, all of them "one event?" or "a duplicate of …?" flags; the section "Duplicates" says how each kind should be settled.

## What was read

All 31 documents on the list, each whole, with their source notes and footnotes: FRUS 1958–60, I, doc. 274; III, microfiche supp., docs. 285 and 286; V, microfiche supp., docs. PE–52, CO–39, CR–1 and CR–2; VI, docs. 626–629; VII, pt. 2, doc. 298; X, pt. 2, doc. 229; XII, doc. 305; XIV, docs. 55–64, 292 and 293; XVI, doc. 497; XVII, doc. 296; FRUS 1961–63, X–XII, microfiche supp., doc. 234; FRUS 1964–68, XXIII, docs. 52 and 53. Also read: FRUS 1958–60, XVI, doc. 496 (the editorial note the reader used for the NSC meeting of Dec. 29), and III, microfiche supp., doc. 284 (the same meeting's memorandum, used by patch 12-7). The Statutes at Large, 72 Stat. 376 (the Ship Loan Act, Public Law 85-532), from govinfo. The Public Papers, 1960–61, pp. 526, 544, 550, 608 and 610, from `sources/ppp-text/`. The calendar's entries on each day the patch touches, the ledger, and every open patch in `inbox/`, above all 12-5, 12-6 and 12-7.

## Counts

- The reader's adds: 81. Unchanged: 1. Lines rewritten: 46. Notes, fields or tags corrected without a change to the line: 33. Struck: 1, `cal.1960-12-29.congo`, a part of the NSC meeting that patch 12-7 also adds (see "Duplicates"); its words go onto 12-7's entry by `add-words`.
- New adds: 98. The patch now adds 178 entries.
- The reader's other ops: 5. The two `primary` ops on `cal.1960-07-13.africa` and `cal.1960-04-27.africa` were kept. The `primary` and the `names` op on `cal.1960-12-29.latin-america-dominican-republic` were folded into its `edit`, which now sets `n` and `tags` as well as `c`, `part_of` and `follows`; its base, bcf20e13, is the entry's rev now.
- New ops: 7. These are 3 `add-words`, 2 `primary`, 1 `names` and 1 `check`.
- Ledger: 99 ids claimed under the patch's name; 2 released (`cal.1960-12-29.congo`, and `cal.1960-06-21.africa-2`, claimed for NIE 76-60 before the tree's entry for it was found).
- Register rows added at the end of `sources/people.yaml`: john-p-mcknight, asfa-wossen.

## Corrections to the reader's lines

- The ruling that a line carries no document's form or number: telegram and despatch numbers, "Dir 19039" and the like are out of every line (Congo, Dec. 21–31 and Jan. 2; Vietnam, Dec. 29 and 31; Cuba, Dec. 30; Laos, Dec. 29). The numbers stay in the notes where they identify the record.
- `cal.1960-12-28.cuba`: the line now gives only Pawley's meeting with Eisenhower, 9:26 to 10 a.m. Eisenhower's remark about it was made on Dec. 29 and is in that day's line.
- `cal.1960-12-28.cuba-2`: its `follows` link had no basis in either line and is gone; the Dec. 29 sentence is gone.
- `cal.1960-12-28.laos`: "since the war" is not in the source; the note says "cumulative" aid, and the line now does. Merchant's comment of Dec. 29 is out of the line (it is in the NSC line of Dec. 29). "Made public" is struck: the statement was public.
- `cal.1960-12-28.latin-america-peru`: split. The Department's note of Dec. 27 is now its own entry; this line keeps the Peruvian note of Dec. 28, which completed the exchange. The statute Check is settled: the Ship Loan Act is Public Law 85-532 of July 18, 1958, 72 Stat. 376, its loan authority ending Dec. 31, 1960. FRUS's "1960" is a misprint, and the note says so.
- `cal.1960-12-29.transition-and-staff-nsc`: rewritten from III, microfiche supp., doc. 284, which gives those present and the items: attack warning channels; Dulles's briefing; Indonesia; evacuation of U.S. citizens abroad.
- `cal.1960-12-29.cuba` (the NSC's Cuba part): Moscow's pledge to combat "U.S. economic aggression" was missing and is now in the line.
- `cal.1960-12-29.indonesia`: cut from about 150 words to about 100. Eisenhower's approval of Jan. 2 is out of the line; it is patch 12-6's `cal.1961-01-02.indonesia`. The Jones and Pope interview of Dec. 28 is now its own entry, and the line's follows link now points to the Laos part.
- `cal.1960-12-29.cuba-2`: cut to about 100 words; Goodpaster, present, is named and tagged.
- `cal.1960-12-29.cuba-3` (the Special Group): its `follows` link to the President's talk with Merchant had no basis that the record states, and is gone. The note's "Made public" sentence now ends with a period.
- `cal.1960-12-29.cuba-5`: the record's own words, "Mr. Gray's associates," are in quotation marks, and a Check asks whether they mean the President, whose words to Merchant that morning they repeat. No separate entry was made for that talk, since it appears to be `cal.1960-12-29.cuba-2`.
- `cal.1960-12-29.laos-2`: "the protest to the USSR over its circular to U.N. members" misread the telegram, which asks the Lao government for the protest to the USSR the U.S. had requested; corrected. Merchant, who signed it, and the King are now named and tagged. Its link now follows the Vientiane telegrams it answers, a new entry.
- `cal.1960-12-29.middle-east`: the zone, Asia/Tehran, was missing. Hedayat's briefing of the Shah and Cabinet and his press interview are now entries of their own.
- `cal.1960-12-19.middle-east-4`: split. The line keeps the talks. The four decisions (the DLF's $26.2 million loan, the Export-Import Bank's $15 million, ICA's $22 million grant, the IMF's $50 million) are each an entry dated "By Dec. 22", from the telegrams of Dec. 21 and 22.
- `cal.1960-12-30.cuba`: "Names: Deputy Director Stevenson" is now "Stevenson". McKnight's memorandum, Bethel's despatch, Vallon's question and Coerr's question at the staff meeting are now entries of their own; the reader's Check on the staff meeting's hour moved to the Coerr entry.
- `cal.1960-12-30.defense-3`: split. Dorse's memorandum of Dec. 28 is now its own entry; the Dec. 30 line keeps Merchant's concurrence.
- `cal.1960-10-17.defense-2`: split. The ICIS suggestion to OCDM and the OCDM Director's reply came before Oct. 17 and are entries of their own.
- `cal.1960-12-31.congo`: "Merchant" was in the Names line but not in the line, and is gone.
- `cal.1960-12-31.congo-3`: the source does not say with whom "public association" is to be avoided (the name is not declassified); the reader's "the Belgians" is struck.
- `cal.1960-12-31.cuba`: now the morning papers' event, `time_range` morning in Havana. The cable's 1 p.m. stays in the note. "Braddock reports it" and "Made public" are struck. Roa's departure in the night is a new entry.
- `cal.1960-12-31.cuba-2`, `cal.1960-12-31.latin-america-peru-2`, `cal.1960-12-31.latin-america`, `cal.1960-12-31.latin-america-2`: "Made public" struck (public acts, known from the press).
- The Africa editorial notes (XIV, docs. 57–64): the PPP message cites moved from the delivery entries to new entries for each independence and its message, on the model of `cal.1960-08-05.africa-2` and `-3`. `place: abidjan` was wrong on the Dahomey and Niger deliveries and on Reams's two credentials (the Abidjan staff traveled); the place is now left open with "Check: the place". Somaliland's independence and Herter's message are now one line. Follows links with no basis (Reams's two credentials of Nov. 26; the two Lomé and Dakar announcements) are gone; those with one (each delivery after its message) carry it.
- Lines brought to about 100 words: NSC Indonesia, NSC Laos, Merchant–Eisenhower, Hedayat, Durbrow (Dec. 29), Parsons to Durbrow (Dec. 31), Iceland (NSC 6025), Finland (NSC 6024), the Horn of Africa (NSC 6028), and Vientiane telegram 698. Three remain at about 115–120 words: the NSC's Laos part, and the CIA and State cables of Dec. 31 (`cal.1960-12-31.congo-3`, `-4`), whose instructions are point by point and do not shorten without dropping one.
- Throughout: the period missing before "Made public", "Names", "See" and "To check" was restored in each note.

## New entries (98)

- Cuba, from Dulles at the NSC (VI, doc. 626): Guevara back in Cuba with the Bloc agreements; relations with North Vietnam, Mongolia, Albania and Hungary; the Czechoslovak credit; Moscow's pledge against "economic aggression"; the Soviet sugar-for-oil agreement signed in Havana; the $300 million loan refused. China's credit and training are the tree's `cal.1960-11-30.china`, which takes a `primary`.
- Cuba, from doc. 627: the Department's quiet work with friendly ambassadors toward an OAS Foreign Ministers' meeting.
- Cuba, from doc. 628: Coerr's question at the staff meeting; Vallon's question; McKnight's memorandum to Mann; Bethel's despatch; CMA's talk with Braddock (its Check asks whether this is the Working Group of Dec. 22, patch 12-6's `cal.1960-12-22.cuba`).
- Cuba, from doc. 629: Roa's departure for New York in the night of Dec. 30.
- The Special Group (doc. 234): the dissidents' proposal to seize an airfield and port near Havana; Pawley's view on overt intervention in the Dominican Republic; López Mateos's wish to meet Dulles.
- Laos (XVI, docs. 496 and 497): Khrushchev to the British Ambassador, Dec. 26; the AN-12s; the attaché plane fired on; Phoumi's three columns; Souvanna Phouma with Sihanouk; the U.S. persuading the British to urge his resignation; Mansfield's two earlier statements; Vientiane's three telegrams of Dec. 29; the kip removed; the talk of dividing the kingdom and ousting the French.
- Indonesia (XVII, doc. 296): Jones and Mrs. Pope with Sukarno, Dec. 28; the secret talks with the Australians; Indonesia's written pledges; the rebel flier's redefection; Lemnitzer to Gates, Dec. 27; Lay's memorandum of Dec. 28; Lay's memorandum of June 24 and the OCB Working Group's recommendation behind it.
- Peru (PE–52): the Department's note of Dec. 27; its request that Peru avoid publicity.
- Iran (XII, doc. 305): Hedayat's briefing of the Shah and Cabinet; his press interview; the four loan and grant decisions.
- The Congo (XXIII, docs. 52 and 53): the CIA–State discussion and Penfield's question; Hammarskjöld's reaction to the U.S. Mission's démarche; the U.N.'s stopping of the Ilyushins; Mobutu's defeat at Bukavu (dated "By Jan. 2", with a Check on the day).
- BW and CW (III, microfiche supp., doc. 285): the ICIS suggestion; the OCDM Director's reply; the Planning Board's consideration and its request to Kistiakowsky; the group's conclusions; the President's request on protecting facilities; Dorse's memorandum; the President's approval of the action, which the record's note places after the vote, its day unknown (`cal.1960-12-30.defense-5`, "After Dec. 30" in the line, with "Check: the day, and the President").
- Iceland (VII, pt. 2, doc. 298): the OCB recommendation of Oct. 18; the stabilization program of February 1960; Britain's informal observance of the 12-mile limit; the $6 million grant and the word that it is the last; the failed U.S. efforts on Defense Force restrictions; the U.K.–Iceland fisheries agreement of Mar. 11, 1961; the Bloc's offers of credit "from time to time" ("By Dec. 29", with a Check on the offers and their days).
- Finland (X, pt. 2, doc. 229): the Planning Board's approval of NSC 6024, Dec. 21; convertibility and dollar trade; the IBRD loan; the Soviet insistence on most-favored-nation treatment; the armed forces' strength on Aug. 15, 1960; the trade union takeover; Kekkonen's acknowledgment of a Soviet veto.
- The Horn of Africa (XIV, doc. 55), each "By Dec. 30": the Crown Prince publicly cleared; the DLF loans to Ethiopia; Ethiopia's Assembly votes; the Somali program of moderation and austerity; the Somali aid estimates; the Inter-River Survey; the Common Market fund; Italy's commitment; Britain's promised grant; Hammarskjöld's contemplated representative; the Somali request for U.N. experts; the British–Italian military aid agreement; the U.A.R.'s arms offer; the U.S. word on the Somali Army; the Somali relations with the USSR and six Bloc states; the Northern Frontier District; France's word on French Somaliland. The attempted coup of December 1960 is patch 12-5's `cal.1960-12-14.africa-3`, which takes a `primary`. The Tunis conference's Greater Somalia resolution goes into the tree's `cal.1960-01.africa` by `add-words`; NIE 76-60's aid figure into the tree's `cal.1960-06-21.africa` by `add-words`.
- Colombia (CO–39): martial law in five provinces; banditry spread to three; Dillon's recommendation of the Determination.
- Africa (XIV, docs. 57–64): Cameroun independent, Jan. 1; Merchant to Eisenhower on the Togo message, Apr. 16; the message to Olympio, Apr. 18; the Mali message sent to Dakar, June 17; Mali, the Malagasy Republic, the Somali Republic, Dahomey and Niger each independent, with Eisenhower's message; Norland's credentials to Dahomey, Aug. 1; Abidjan's report of the delivery, Aug. 3.

## Duplicates

- `cal.1960-12-29.transition-and-staff-nsc` (this patch) and `cal.1960-12-29.transition-and-staff-nsc-2` (patch 12-7) are the same NSC meeting. Keep this patch's, claimed first and carrying the hour (the 12-7 audit agrees); the merge should run `./bib combine cal.1960-12-29.transition-and-staff-nsc cal.1960-12-29.transition-and-staff-nsc-2`, so that 12-7's parts (`-congo-3`, `-defense`, `-defense-2`) point to it by alias. Patch 12-7 was not edited.
- `cal.1960-12-29.congo` (this patch, struck) and 12-7's `cal.1960-12-29.congo-3` are the Congo item of the same briefing. 12-7's entry is kept; Merchant's words on the U.A.R. go into it by `add-words` (record XVI, doc. 496) and a `names` op adds Hammarskjöld. These two ops are on an entry only patch 12-7 adds, so 12-7 merges first.
- `cal.1960-12-30.defense-4` (this patch: Lay sends the NSC NSC 6027) and 12-7's first `cal.1960-12-30.defense-5` ("Lay circulates NSC 6027") were the same act. The 12-7 audit struck its entry and released the id, and now puts a `primary` on this patch's. This patch's new `cal.1960-12-30.defense-5` (the President's approval of the BW and CW action) took that released id; it is another act.
- Ops on entries other open patches add: the `add-words` and `names` on 12-7's `cal.1960-12-29.congo-3`; the `primary` on 12-5's `cal.1960-12-14.africa-3`. Both wait for those patches.
- The "a duplicate of …?" flags patch-check prints: every one, apart from the two NSC and NSC 6027 pairs above, is distinct and should be settled with `--take keep`. They are same-day entries of one thread that record different acts: the NSC's parts, the Special Group's items, the Horn of Africa paper's reported acts, the four Iran decisions, the BW and CW steps, and the Africa independence, message, credentials and announcement entries, each against the tree's other entries of its day (none of them the same act; for example `cal.1962-05-02.europe-and-the-alliance` rescinds NSC 6006/1 on Scandinavia, this patch's `-2` NSC 6025 on Iceland).

## What waits, and on what

- The Vientiane telegrams of Dec. 29 (`cal.1960-12-29.laos-8`) are in FRUS 1958–60, XVI, microfiche supplement; the entry stands with "To check" and "Check: what they report" until a reader reads them there.
- Each "By" entry carries "Check: the day".

## Disregarded under R0, and grounds given

- XIV, docs. 56 and 293, V, microfiche supp., docs. CR–1 and CR–2, and the message to Cameroun of Dec. 31, 1959: read. Their acts are of 1959 or earlier, before Jan. 1, 1960, so R1 keeps them out, as the reader said. The same ground covers the 1959 acts that the policy papers recall (Lleras Camargo's request of June 1959 and the survey team of November and December 1959 in CO–39; the President's approval of NSC 5914/1, Oct. 14, 1959; Ethiopia's Soviet credit of 1959).
- Perkins's note to Ryder of Dec. 19 (doc. 285) asks for the memorandum that Dorse wrote: a routine office transmittal, which R18 takes out.
- Nothing in the batch brief narrowed what is an entry, so nothing in it was set aside; the reader's own grounds for passing over the editorial notes' background acts were set aside under R0, and those acts are now entries.
