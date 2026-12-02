# FRUS July 22–30, 1960: the Opus audit of the R8a repair

Patches audited: `inbox/2026-12-01-frus-1960-07d-r8a-1.yaml` and `inbox/2026-12-01-frus-1960-07d-r8a-2.yaml`. Both now pass `./bib patch-check` with 0 errors. Patch 1 has 2 warnings, one flag, for the CIA paper (`./bib resolve cal.1960-07-25.congo-11 --take keep` at the merge). Patch 2 has 4 warnings, two flags: `./bib resolve cal.1960-07-27.soviet-union-2 --take keep` and `./bib resolve cal.1960-07-29.congo-3 --take keep`.

I read all 53 documents whole from `sources/frus-text/1960-07.json.xz`, with their source notes and footnotes, and every entry made from them, old and new. I also read FRUS 1958–60, III, doc. 118 (Sept. 2) for the Check on `cal.1960-07-01.defense`. For each edit I asked three things. Is every fact borne out by the document? Does the line give what the document says that matters? Is the line free of the document's form, number and housekeeping, and written in the series' prose?

The readers' work was sound. Every telegram, despatch and report number is out of the lines and in the cites. I found four errors of fact or of quotation, and I fixed each in place. Most of my other changes cut lines to about 100 words, under ruling 104.

Nothing in my brief narrowed what is an entry, so I disregarded nothing under R0.

## Edits held, corrected, struck

- Patch 1: 41 edits. 29 held as written. 12 corrected in place. None struck. Of its 2 new entries, 1 held and cut to 104 words (`cal.1960-07-25.congo-11`, the CIA paper), 1 struck (`cal.1960-07-25.defense-3`, below). I released the struck entry's claim in the ledger. I added one `names` op: `cal.1960-07-25.cuba-2` now names Khrushchev, so he joins its Names and tags.
- Patch 2: 39 edits. 29 held. 9 corrected in place. 1 struck: the edit of `cal.1960-07-25.middle-east-2`, which patch 1 also edits from the same base, so the merge would have made a conflict; patch 1's wording ("Heath replies that ...") is kept. Its new entry (`cal.1960-07-27.soviet-union-2`) is held and corrected. Its Check on `cal.1960-07-01.defense` is held and reworded (below).
- I made one new entry, `cal.1960-07-29.congo-3`, by splitting `cal.1960-07-29.congo` (below). It is claimed in the ledger for patch 2.

The corrections of fact and quotation:

- `cal.1960-07-22.middle-east-3`: the line, old and new, quoted Heathcoat-Amory's Britain as "threw out". The record says "thrown out". It now reads: a country from which Britain was "thrown out".
- `cal.1960-07-27.soviet-union-2` (the OCB report): "Hungary's travel ban lifted" read as Hungary's own ban. It was the U.S. passport restriction on travel to Hungary. It now says "the U.S. ban on travel to Hungary lifted". "Hatred of Soviet communism" is now the record's "deep antipathy".
- `cal.1960-07-26.congo-3` (Lodge and Lumumba): the reader dropped "in the morning", which the old line had from the record and which the entry's time band rests on. It is back. "No settlement until Belgian troops leave" is now the record's sense: nothing can be dealt with until they leave.
- `cal.1960-07-26.latin-america-3` (Stewart on Guatemala): the line had Cuba arming "pro-Castro forces". The record says Cuba reportedly arms the extreme left. It now says so.

Other corrections:

- `cal.1960-07-26.middle-east`: the line still carried the cable's routing ("for Schwinn at Dhahran to pass to the Acting Chief"). R8a puts transmission in the cite, so it moved there. Schwinn left the Names and tags; McGehee, now named in the line, joined them.
- `cal.1960-07-25.latin-america-dominican-republic`: Herter's view that Dominican money lay behind Cooley's anger over the sugar law is in; the President's asking to see purchase proposals is out.
- `cal.1960-07-25.malaya` and `-2`: the Department's forecast that Malaya might vote against the moratorium moved from the first line, which is Abdul Rahman's view, to the second, which is the Department's. "He has been told and not budged" left the second line, since it is the act of `cal.1960-07-25.malaya-4`.
- `cal.1960-07-22.middle-east-2`: "the Secretary-General" is now Hammarskjöld, whom the Names already had. The record's note that some Israeli statements were contentious too is in.
- `cal.1960-07-28.defense-2` (the limited-war study): "by State, Defense and CIA", which the reader dropped, is back.

## Entries the readers left

I asked of each the same two questions: does it give the record's substance, and is it free of form and number. All passed. The one-fact lines made from footnotes and passing mentions (the July 16 and 18 Guatemala incidents, the Kreisky and Matthews telegrams, the Malaya replies, the Turkey and Laos side entries, and the like) give all their records give. I rewrote none of them by `expand`. One left line I did change: `cal.1960-07-01.defense`, below.

## The long lines

Patch 1 named nine lines of 110 to 140 words; patch 2 named one of about 120. I also cut other lines that ran past about 110. Where each stands now:

- `cal.1960-07-25.defense-2` (the NSC on readiness): the two halves of patch 1's split are one line of 117 words (below). The record is 3,800 words, the longest of the 53, and the line holds the measures, the figures, the Atlas slip, how to present it, and the decision.
- `cal.1960-07-25.latin-america-dominican-republic` (the NSC on the OAS): 133 to 114. Four separate arguments are each kept: the OAS measures, the President's Trujillo-first view, the sugar law, and the mediation offer.
- `cal.1960-07-25.congo-6` (the NSC on the Congo): 130 to 110.
- `cal.1960-07-22.congo` (the Joint Chiefs): 127 to 108.
- `cal.1960-07-23.congo` (Canup at Elisabethville): 130 to 105.
- `cal.1960-07-24.latin-america` (Dillon's Sunday meeting): 145 to 105.
- `cal.1960-07-25.malaya`: 133 to 106.
- `cal.1960-07-23.berlin-and-vienna`: 121 to 105.
- `cal.1960-07-25.congo-11` (the CIA paper): 136 to 104.
- `cal.1960-07-28.defense` (Smith's memorandum): 120 to 111.
- Others cut: `cal.1960-07-22.middle-east` 123 to 99; `cal.1960-07-22.middle-east-2` 112 to 110; `cal.1960-07-22.middle-east-3` 115 to 101; `cal.1960-07-26.latin-america-3` 114 to 105; `cal.1960-07-27.middle-east-3` 116 to 111; `cal.1960-07-28.middle-east` 117 to 102; `cal.1960-07-28.japan-2` 112 to 104; `cal.1960-07-28.defense-2` 115 to 104.
- Held between 105 and 109 words, each a rich record whose line is already its points: `cal.1960-07-26.cuba`, `cal.1960-07-26.congo`, `cal.1960-07-29.europe-and-the-alliance`, `cal.1960-07-25.soviet-union-u2`, `cal.1960-07-28.cuba`, `cal.1960-07-27.latin-america-2`. `cal.1960-07-25.testing` (Eaton, 116 words) was left by the readers and is left by me: it lists Eaton's ten points, already cut to their bones.

## The splits

- Patch 1's split of the NSC readiness item (`cal.1960-07-25.defense-3`, "how to present and fund it"): struck. It divides one agenda item of one sitting, with one Council action, into what to do and how to present it. The record argues the two together: Eisenhower's "tell the public" comes in the middle of the talk on Atlas. Under ruling 104 that is one entry. `defense-2` now holds both halves; Herter's aside, Staats, Gray's $200 million, Burke's strong-arm squads and the convention remark were cut as asides. Dillon and Khrushchev are back in its Names and tags.
- Patch 1's CIA paper on the Congo (`cal.1960-07-25.congo-11`): held. It is a paper of its own (R8), the CIA's written assessment, and its judgments (the Belgian bases the first problem, the drift toward Soviet-oriented neutralism) are not in the minutes. I cut the parts the minutes' line already gives.
- Patch 2's split of the OCB report from the OCB meeting (`cal.1960-07-27.soviet-union-2`): held. The report is a paper; the meeting is the Board's act on it.
- My own split, `cal.1960-07-29.congo` and the new `cal.1960-07-29.congo-3`: the one line held Iléo's talk with an Embassy officer (by July 29) and the Embassy's own judgment written in the telegram (July 29, noon). R8a names this case: "a call, and a comment written after it". The first entry keeps the talk and the officer's answer, with no hour, placed at Léopoldville. The new entry has the Embassy's view and the telegram's noon, and follows the talk. State's reply, `cal.1960-07-29.congo-2`, now follows the telegram, not the talk.

## The proposed combines

My rulings, for the session to carry out with `./bib combine`:

- `cal.1960-07-27.laos` into `cal.1960-07-13.laos` (patch 2): agreed. The pouching of the estimate is a transmittal (R18).
- `cal.1960-07-18.berlin-and-vienna` into `cal.1960-06-30.berlin-and-vienna` (my own): proposed on the same ground. The line is the Embassy's sending of a translation of the Gromyko memorandum, whose substance is entered June 30.
- `cal.1960-08-05.vietnam` and `cal.1960-08-11.vietnam` (patch 1): refused. They are two papers, by two authors, of two days (R17).
- `cal.1960-07-22.latin-america` into `cal.1960-07-15.latin-america-3` (patch 2): refused. Two roundup letters of two days are two papers. Each entry already has a Check saying the record quotes them together.
- `cal.1960-07-25.middle-east-3` and `cal.1960-07-26.middle-east-2` into `cal.1960-07-26.middle-east` (patch 2): refused. Two incoming cables and State's reply are three acts, "a note and its reply" (R17).
- `cal.1960-07-15.soviet-union-2` into `cal.1960-06.soviet-union-3` (patch 2): refused. Despatch 19 is an evaluation written July 15; the visit it judges was in June.
- `cal.1960-07-28.south-asia` and `-2` stay apart (patch 2's own view): agreed.
- FRUS III microfiche doc. 586 is doc. 258's letter (patch 1's note): agreed; `cal.1960-07-25.testing` cites both and needs no change.

## The Check on cal.1960-07-01.defense

This is the owner's own example. I confirmed that no printed text gives the letter or its paper. Doc. 110 (Smith, July 28) names the letter and says its Tab B was not found (n.4). Doc. 118 (Sept. 2) n.2 says neither the letter nor the paper was found.

But doc. 118's text gives part of the paper at second hand. The Joint Staff's presentation said the State paper's stress on NATO and forward deployment was sound. Later, Herter "restated several points in the State Department paper": a deterrent known to be invulnerable to surprise attack, substantial mobile forces for limited war, the fear of nuclear weapons in a limited war, and a review of MC–70. FRUS ties the first of these mentions to the July 1 paper (n.2); the second is apparently the same paper.

So I added one sentence to the line by `add-words`, citing doc. 118: "The paper sent with it, by the Joint Staff's account of Sept. 2, stresses NATO and forward deployment." The Check now says what doc. 118 gives and what it does not. Herter's Sept. 2 restatement is not put in the line, since the record does not say for certain that it is the July 1 paper.

## Five before-and-after pairs

1. `cal.1960-08-03.transition-and-staff-nsc`
   - Before: "Eisenhower approves NSC Action No. 2272, on measures to raise military readiness."
   - After: "Eisenhower approves the Council's action on military readiness: the Secretary of Defense to develop a program of measures along the lines of July 25 that visibly enhance U.S. readiness and show firmness, to give the American people and the Free World confidence and warn the Soviet Bloc."
2. `cal.1960-07-26.middle-east`
   - Before: "State to Jidda, telegram 59, Dhahran for Schwinn only: how to convey the substance of telegram 44 to Faisal or the King is left to Heath; the suggestion of petitions may be dropped; the source not to be identified. No present evidence that the UAR is behind the plot. No alternative to advising a constructive approach. The Acting Chief of USMTM to be briefed at once."
   - After: "State to Heath at Jidda on the Saudi coup plot: how to convey its earlier warning to Faisal or the King is left to him; the source not to be named. No evidence the UAR is behind the plot. Persuading the plotters to drop the coup will be hard, but there is no alternative to urging a constructive approach: Faisal himself invited responsible press criticism, and the dissidents could act within that. The petitions suggestion may be dropped. The Acting Chief of USMTM, McGehee absent, to be briefed at once and kept informed."
3. `cal.1960-07-26.cuba`
   - Before: "Gates to Herter, copies to Commerce, the CIA and Gray: the best course for now lies in economic action; since the sugar and oil actions have "crossed one Rubicon," further economic measures should be applied together, not in turn. He attaches a list: trade reprisals, withdrawal of Cuba's preferential tariff rates, export controls up to a full embargo, transportation and bunkering controls, freezing Cuban accounts, curbs on tourism and communications."
   - After: "Gates to Herter: short of more direct action, the best course is more economic action, and since the sugar and oil actions "crossed one Rubicon," it should come together, not by turns, or Cuba adjusts between blows. Otherwise its government, perhaps with Soviet help, survives to spread its influence, and other small nations learn to play the Soviet Union against the West, raising the risk of East–West war. Half-way measures are riskier than all-out ones. His list: end Cuba's tariff preference (about 20 percent below the usual rate; six months or more), full or partial export embargo, trade cutoff, bunkering limits, frozen accounts, curbs on tourism and communications."
4. `cal.1960-07-22.congo`
   - Before: "JCSM–321–60, Burke for the Joint Chiefs to Gates, on Sino-Soviet bloc military intervention in the Congo: Congolese officials incline to invite Soviet intervention if Belgium does not withdraw at once. The Chiefs urge the United States to seize the initiative: a UN blockade and arms embargo; UN control of the lower Congo's river, harbor and pipeline, with Western technicians; against an airlift, pressure on overflight and staging states and blocking of Congo airfields; against a sealift, the blockade. If intervention comes, the United States to be ready to act militarily, unilaterally if need be."
   - After: "The Joint Chiefs to Gates, Burke signing: Congolese officials incline to invite Soviet troops if Belgium does not withdraw at once, and Moscow says it is ready; that would undercut the UN force, risk clashes with the Belgians and could bring Soviet domination and Communism's spread in Africa. The Chiefs urge a UN blockade and arms embargo; UN operation of the lower Congo's river, harbor and pipeline with Western technicians; against an airlift, pressure on overflight and staging states and blocked airfields. If intervention comes, the United States must be ready to act militarily, alone if need be: Moscow must know a Soviet takeover will not be tolerated."
5. `cal.1960-07-28.laos`
   - Before: "Brown, Vientiane, telegram 177, sends the summary of the estimate: the army has improved relatively more than the Pathet Lao, and the Pathet Lao keep the initiative in sizable areas; the government claims 80 percent of the land, marginally. The Pathet Lao cannot displace the government by force for now, but may recruit the tribes. Brown, just arrived, withholds comment."
   - After: "Brown, just arrived, sends Washington the estimate's summary and the committee's comments, withholding his own. The committee: Laos is a primary target on the Communist timetable, pursued by every means short of overt aggression; the improvement is transient unless the government keeps the initiative, for fighting goes on and its claimed control of 80 percent of the land is marginal; if it lets up, the rebels would expand rapidly."

## Every ruling, by document

- d339 (Saudi plot): `cal.1960-07-15.middle-east-5`, `-07-16.middle-east-2`, `-07-20.middle-east-4` held; `cal.1960-07-22.middle-east` corrected (99 words; "perpetuates malaise", as the record says, not "breeds"; petitions within the monarchy); `cal.1960-07-25.middle-east-2` patch 1 held, patch 2 struck.
- d160 (Arab-Israeli border): `cal.1960-07-18.middle-east-3`, `-07-29.middle-east` held; `cal.1960-07-22.middle-east-2` corrected.
- d145 (Joint Chiefs, Congo): `cal.1960-07-22.congo` corrected.
- d194 (MacArthur and Ikeda): `cal.1960-07-19.japan`, `-japan-2` held; the July 21–22 lines left.
- d435 (Dillon and Couve): lines left.
- d203 (Berlin, to Vienna): `cal.1960-07-20`, `-07-25`, `-07-18.berlin-and-vienna` held (the last proposed for combining); `cal.1960-07-23.berlin-and-vienna` corrected.
- d407 (Jordan budget): `cal.1960-07-22.middle-east-3` corrected.
- d408 (Amman bombing): `cal.1960-08-30.middle-east` held.
- d146 (Elisabethville): `cal.1960-07-20.congo-5` held; `cal.1960-07-23.congo` corrected.
- d562 (Ottawa): lines left.
- d142 (Malaya): `cal.1960-07-25.malaya`, `-2` corrected; the five reply lines held; the "By July 25" lines left.
- d109 (NSC readiness): `defense-3` struck; `defense-2` corrected; `cal.1960-08-03.transition-and-staff-nsc` held.
- d258 and d586 (Eaton): lines left.
- DR–25 (NSC on the OAS): corrected. DR–26: held.
- ETA–40 (Dillon's Sunday meeting): `cal.1960-07-24.latin-america` corrected; the rest left.
- d563 (Amoedo and Castro): `cal.1960-07-25.cuba-3` held. d564 (Rubottom): `cal.1960-07-25.cuba-2` held, Khrushchev added to its Names.
- d195 (INR on the summit): `cal.1960-07-25.soviet-union-u2` held.
- d372 and d373 (Warren and Gürsel): the three edits held.
- d147 (Lumumba's arrival): `cal.1960-07-25.congo-7` held.
- d148 and 1964–68 XXIII d7 (the NSC Congo briefing and the CIA paper): `congo-6` and `congo-11` corrected.
- d65 (NSC 6012): `cal.1960-08-24.vietnam` held.
- ES–17 (El Salvador): held.
- ETA–41, ETA–42: lines left.
- GT–29 (Guatemala): `cal.1960-07-23.latin-america-2` held; `cal.1960-07-26.latin-america-3` corrected.
- d567 (Gates on Cuba): held.
- d340 (Saudi reply): `cal.1960-07-26.middle-east` corrected; `cal.1960-07-25.middle-east-3`, `-07-26.middle-east-2` held.
- d150 (McIlvaine on the circular): the three edits held.
- d151 (Lodge and Lumumba): `cal.1960-07-26.congo-3` corrected.
- d182 (Durbrow), d143 (Outer Mongolia), CR–24 (Willauer), d195 XVIII (MacArthur and Kosaka), d568 (Herter and Green), d154 (Hammarskjöld), d263 (the Export-Import Bank), d354 (the Laos estimate), d343 (Drumright), ETA–43 (Achilles), d301 (Norway): every edit held.
- d120 (Rambouillet), d381 (Macmillan's letter, not declassified): lines left.
- X pt. 1 d30 (OCB): the meeting edit held; the report entry held and corrected.
- d161 (Hawks): corrected. d162 (to Tel Aviv): corrected. d196 XVIII (lunch with Ikeda): `cal.1960-07-28.japan-2` corrected, the rest held.
- d110 (Smith's memorandum): `cal.1960-07-28.defense`, `-2` corrected; the Check on `cal.1960-07-01.defense` reworded, and one sentence added from doc. 118.
- d155 (Iléo): `cal.1960-07-29.congo` corrected and split; `cal.1960-07-29.congo-2` held.
