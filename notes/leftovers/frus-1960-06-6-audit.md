# Audit of FRUS June 28–30, 1960 (patch 2026-12-02-frus-1960-06-6.yaml)

R0 governs this audit. One claim in the caller's message was mistaken: it said the reader read docs. 536 and 537 of volume VI but entered neither. The reader did enter them, as cal.1960-06-27.cuba-5 (Herter's meeting, doc. 536) and cal.1960-06-27.cuba-4 (the conference with the President, doc. 537). Doc. 532 is the special NSC meeting of June 22, which patch 06-5 adds as cal.1960-06-22.cuba-2. None of the three is on any list in `notes/frus-reading/`, because the tree's cal.1960-06-29.cuba already cites all three. Nothing else in the briefs narrowed what is an entry.

## What was read

I read the 22 documents on the list again, whole, with their source notes and footnotes, from `sources/frus-text/1960-06.json.xz`. I also read docs. 532, 536 and 537 of volume VI. A Sonnet reader read every one of these first. No document waits for a first reading.

## Ops checked and changed

The patch had 46 adds and one edit when the audit began. I checked every op against its page. Patch-check now shows 0 errors.

- Wrong volume: docs. 187 and 379 are in VII, pt. 2, not pt. 1. Doc. 369 is in X, pt. 2, not pt. 1. I fixed the cite, the link and the "Made public" line in each.
- Wrong year: FRUS 1958–60, I, was published in 1986, not 1985 (cal.1960-06-30.vietnam).
- Wrong hour: the reader put Averoff's word to Briggs at 9:00Z in Athens (cal.1960-06-29.europe-and-the-alliance). Noon is the hour of Briggs's telegram, and noon in Athens is 10:00Z. The time now goes on a new entry for the telegram, cal.1960-06-29.europe-and-the-alliance-2. Averoff's word has no hour of its own: it is tagged `ok:fields-time` and carries "Check: the hour".
- Spelling: "Inonu" is now İnönü, the tree's form, in the Turkey part of the NSC meeting.
- A line that held a document's number: cal.1960-06-30.europe-and-the-alliance-4 named "telegram 9975" in its line. Ruling 114 bars that, so the line now says what the record gives.
- A line that said more than its source: cal.1960-06-25.africa-algeria-morocco said the Paris telegram was "on Tunisian suggestions". Note 2 of doc. 311 does not say so, and the line now gives only the telegram's argument. The Tunisian suggestions are their own entry, cal.1960-06-25.africa-algeria-morocco-2.
- Name tags: Goodpaster was added to cuba-4. Merchant, Bohlen, Morse and King were added to cuba-5, and Raúl Castro removed from it, since his trip is now its own entry. Anderson was added to cuba-3. Cabell was added to cal.1960-06-30.testing. Names and tags now match the line where people moved out of it: cal.1960-06-30.africa, cal.1960-06-30.laos-2, cal.1960-06-28.europe-and-the-alliance-2 and cal.1960-07-02.europe-and-the-alliance-3.
- Lines split, one act to an entry (R17, R25b). Acts the reader had folded into a meeting's line or a report's line became entries of their own, and the lines were cut toward about 100 words (R8a):
  - cuba-4: Nixon's suggestion (cuba-8).
  - cuba-5: Gray's questions (cuba-9); Gates's intelligence report (cuba-10).
  - cuba-3: the Swan Island station (cal.1960-06-30.cuba-5).
  - The Athens telegram: Briggs's call to Averoff (cal.1960-06-28.europe-and-the-alliance-3); the strikes (-5); the Department's word to Liatis (cal.1960-07-02.europe-and-the-alliance-4).
  - Crowe's telegram: Verwoerd's assurance, Nkrumah's withdrawn invitation, Louw's arms soundings, the Congo's withdrawn invitation (cal.1960-06-30.africa-3 to -6).
  - The Thanat–Herter talk: the Chargé's caution, Thanat's talk with Hammarskjöld, Thailand's decision, Thanat's word to Sihanouk (cal.1960-06-30.cambodia-3 to -6).
  - cal.1960-07-05.cambodia: the July 14 meeting (cal.1960-07-14.cambodia-2).
- Lines trimmed with no act lost: Bonhomme's call, Satterthwaite's memorandum, the King's call on Eisenhower, Wilcox's memorandum, the meeting of the test principals.
- The day's order:
  - cuba-4 follows cuba-8 (the record: "had just suggested").
  - cal.1960-06-28.europe-and-the-alliance-3 follows -2 (the record: "thereafter").
  - cal.1960-06-29.europe-and-the-alliance-2 follows cal.1960-06-29.europe-and-the-alliance.
  - cal.1960-06-29.indonesia-2 follows -3.
  - The reader's follows were kept: cuba-5 after cuba-4; cuba-3 after cuba-2; cambodia after cambodia-2; testing-2 after testing; the Turkey part after the defense part.
- The edit on cal.1960-06.vietnam was kept as the reader wrote it. Its base, 0562f127, is still current. Doc. 178 dates the Chiefs' memorandum June 6, which settles that entry's "Check: the day."
- Struck: none.

## Ops added

Added, 62 new entries:

- From doc. 536:
  - Nixon's suggestion to Eisenhower.
  - Gray's questions.
  - Gates's intelligence report on Raúl Castro.
  - Holland's advice to Rubottom.
  - ARA's draft notes ending the trade agreements.
  - Jamison's paper.
  - Cuba's funds moved to the Bank of Nova Scotia.
  - The Central American countries moving to break with Cuba.
  - Cuba's stand on Nicaro.
  - British and European cooperation on oil and arms.
  - Beltrán's admission on the Dorticós invitation.
  - Beltrán's talk with Herter of June 9, from n.6.
- From doc. 541: the Department's refusal of industry's letter on bonds; the Swan Island station.
- From doc. 540: U.S. pressure on the Peace Committee; the governments wanting a foreign ministers' meeting on the Dominican Republic.
- From HA–23: the acceptance of Cantave and Jospitre; Ward's departure and his temporary replacement; the draft press release; the state of the Development Loan Fund loans to Haiti.
- From doc. 296: Briggs's call; Briggs's telegram; the Government's advice to the King; the strikes; the Government's planned relief; the departure for Yugoslavia; the Department's word to Liatis.
- From doc. 311: the Tunisian suggestions.
- From doc. 351: Verwoerd's assurance; Nkrumah's withdrawn invitation; Louw's arms soundings; the Congo's withdrawn invitation; the decision to admit Tambo; Gross as counsel for Liberia; Tambo's flight at the end of March.
- From doc. 32: the circulation of the Tangier report.
- From doc. 551, n.1: the Thai visit's start, June 14; the State visit, June 28; the King's address to Congress; the joint communiqué of July 1.
- From doc. 552: the oral understanding at the SEATO meeting; the first consultation with India, set for August.
- From doc. 142: the Chargé's caution; Thanat's talk with Hammarskjöld; Thailand's decision; Thanat's word to Sihanouk; Sihanouk's plans for France and Peking; Zellweger's successor in Laos; Thanat's second meeting with Hammarskjöld, July 14.
- From doc. 267: the meeting in Merchant's office. The memorandum sets it for "3:00 Thursday, June 29", but June 30 was the Thursday, so the entry carries a Check.
- From doc. 106: McGuire's briefing at Carlisle Barracks; Gray and Eisenhower on the mobilization base, July 6; the President's approval of the record of action, July 6.
- From doc. 369: the Planning Board's decision of the week before; the request of the Operations Coordinating Board; the twelve members leaving the Committee of National Unity in mid-June; the list of June 12; the introduction of the coup's planners on May 30.
- From doc. 577: McCone's idea of the evening of June 29; the AEC's look at declassification; the new Vela list.
- From doc. 339: Kirk's memorandum to Brewster, July 6.

Additive ops on tree entries, five in all:

- An add-words on cal.1960-07-28.china, on the short Policy Planning Staff memorandum filed with Herter's memorandum (doc. 339).
- A primary on cal.1960-06-20.testing (doc. 577).
- A primary on cal.1960-06-27.testing-3 (doc. 577).
- A primary on cal.1960-04-24.vietnam (doc. 178, ref. a).
- The reader's edit on cal.1960-06.vietnam, kept.

## Items with a ground under R1 or R18

These events are dated before 1960, so R1 keeps them out:
- the Magloire government's delays of 1956 and Hurricane Hazel (HA–23);
- the restoration of Thai–Cambodian relations in 1958, the Palace bomb plot and the Beck-Friis mission (doc. 142);
- Murphy's tripartite talks on Africa a year earlier, and the French silence after them (doc. 187);
- the President's request of November 1959, and the Council's meeting on the mobilization base in 1959 (doc. 106);
- the Santiago meeting of August 1959 (doc. 540).

R18 keeps these out as covering notes or transmittals:
- Herter's memorandum of June 29 to Eisenhower, sending the draft letter to Macmillan (doc. 187);
- Herter's memorandum of June 30 sending doc. 540 to Eisenhower;
- the transmittal of doc. 541;
- Irwin's letter to Parsons of Sept. 16, sending a copy of the Chiefs' memorandum (doc. 178, n.3);
- CINCPAC's letter of Apr. 27 sending the study, which the tree holds as cal.1960-04-24.vietnam and which now cites doc. 178;
- Bell's sending of his memorandum to Hare (doc. 32).

## The reader's note, against `tools/daybook/leaveouts.py`

The tool flags three lines in the reader's note. Each one has a ground:

- Line 12, doc. 532: the special NSC meeting of June 22 is already entered in patch 06-5, as cal.1960-06-22.cuba-2.
- Line 34: this line is about links between entries, not events. The links are listed below, for the merger.
- Line 46, the reader's list of items kept out. Each one is already in the tree or an open patch, or is kept out under R18:
  - The covering memoranda are kept out under R18, as above.
  - Doc. 187 names the earlier tripartite letters. Each is already in the tree or in an open patch: Macmillan's letter of May 25 is cal.1960-05-25.europe-and-the-alliance-britain; de Gaulle's letter of June 10 is cal.1960-06-10.europe-and-the-alliance-france; Eisenhower's reply is cal.1960-06-18.europe-and-the-alliance-france, now linked from cal.1960-06-30.europe-and-the-alliance-3; the June 1 talks are in patch 06-1, as cal.1960-06-01.europe-and-the-alliance.
  - Doc. 267 tells no meetings after July 8. All its dated acts are entered.

## Duplicate flags at patch-check

Patch-check gives 155 warnings. All of them are "a duplicate of ...?" or "also holds ... (one event?)". I read each neighbor in the tree, in the ledger and in the open patches. Each is a distinct act (R17). Some examples: cal.1960-06-27.cuba to -3, -6 and -7 in the tree; cal.1960-06-29.cuba, Texaco's refinery seized; cal.1960-06-30.laos, a Foreign Office cable; cal.1960-07-01.foreign-aid-3, Unger's letter on aid; cal.1960-06-30.europe-and-the-alliance-2, Nolting on the answer to Spaak; cal.1960-07-06.china, Zhang Weilie and Malik; cal.1960-07-14.cambodia, the Embassy on military aid. At the merge, resolve every such flag with `--take keep`.

## For the merger: links and ops kept out because only another open patch adds the target

- cal.1960-06-29.cuba-2 should say "See [[cal.1960-06-22.cuba-2]]" (06-5; the special NSC meeting that Gray describes).
- cal.1960-06-26.europe-and-the-alliance should say "See [[cal.1960-06-09.europe-and-the-alliance]]" (06-2; Averoff on the bonds).
- cal.1960-06-09.latin-america-peru-2 and cal.1960-06-27.latin-america-peru should say "See [[cal.1960-06-09.latin-america-peru]]" (06-2; Beltrán's call on Eisenhower).
- cal.1960-06-30.cambodia should say "See [[cal.1960-06-20.cambodia-2]]" (06-4; Cambodia's circular note) and "See [[cal.1960-06-05.cambodia]]" (06-4; the referendum).
- 06-5's cal.1960-06-20.cuba (Rubottom before the House subcommittee) should take a primary: "[FRUS 1958–60, VI, doc. 536](https://history.state.gov/historicaldocuments/frus1958-60v06/d536) n.4 (Rubottom's statement of June 20; Department of State Bulletin, July 11, 1960, 60–64)".
- 06-1's cal.1960-06-06.vietnam-2 (O'Donnell to Irwin) and its primary of doc. 170 on cal.1960-06.vietnam both agree with this patch's edit dating the Chiefs' memorandum June 6. The edit settles 06-1's day question.

## What waits

No document waits for a Sonnet reader. Every record that FRUS cites but does not print is listed under "To check" in its entry. These include the telegrams from Athens, Tunis and Paris, the memoranda of conversation of June 2 and June 9, circular telegrams 44 and 79, Merchant's memorandum of July 2, the Business Advisory Council's report, and the Bulletin texts of the King's address and the joint communiqué.
