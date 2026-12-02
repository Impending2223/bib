# FRUS July 1–8, 1960: the audit of the R8a repair

Patches: `inbox/2026-11-30-frus-1960-07a-r8a-1.yaml` (now 58 ops) and `inbox/2026-11-30-frus-1960-07a-r8a-2.yaml` (now 25 ops). Both pass `./bib patch-check` with 0 errors and 0 warnings. Nothing was merged, built or committed.

I read all 52 documents whole, from `sources/frus-text/1960-07.json.xz`, and every entry made from them, as it stands in the tree and as the readers left it. I asked three things of each line: is every fact in the document; does the line give what the document says that matters; is it free of the document's form and number, and of housekeeping.

## The count

- The readers' 63 edits: 40 held, 22 corrected in place, 1 struck.
- Entries the readers left, now rewritten: 16, all as `kind: expand` edits with the base `./bib show` gives.
- Names added where a corrected or held line names a person with a name entry that the note's Names line lacked: 5 `names` ops.
- No new entries and no splits. No line holds two acts of different days after the corrections below. The long lines (the NAC minutes, the Bell staff paper, the 450th NSC meeting, the test principals' meeting, Hare and Nkrumah) each record one meeting or one paper, so R17 does not split them; R8a allows their length.
- The entry `cal.1960-07-05.soviet-union-7` is now edited once, in patch 1; the patch 2 edit of it is struck.

## Corrected in place

- `cal.1960-07-01.foreign-aid-2` (P1): compressed; the appendix label out.
- `cal.1960-07-01.latin-america-5` (P1): the veto remark the reader dropped restored (the note links the override); compressed.
- `cal.1960-07-01.europe-and-the-alliance-france-2` (P1): the planning remark put in its order, as Eisenhower's answer to Herter.
- `cal.1960-07-01.middle-east-2` (P1): the signature, a matter of transmission, moved from the line to the cite (R8a).
- `cal.1960-07-02.africa-9` (P1): Hare's answer of July 2, an act of another day already in the July 2 meeting entry, taken out (R17).
- `cal.1960-07-03.congo` (P1): Inga and the comment worded to the cable; names added.
- `cal.1960-07-05.latin-america-5` (P1): the reader had Smith already reading Part A; Bell only hopes he will.
- `cal.1960-07-02.latin-america-7` (P1): the copies are sent July 5, an act of that day already in its entry (R17).
- `cal.1960-07-01.latin-america-6` (P1): "later called" not in the record; Herter's mention, as Smith reports it, said.
- `cal.1960-07-01.middle-east-6` (P1): Nasser's judgment of July 1, an act of the July 1 meeting, moved there (R17).
- `cal.1960-07-01.middle-east-3` (P1): the arms sentence worded to the despatch; Nasser's view of Okasha's Paris talk moved here from the Okasha entry.
- `cal.1960-07-05.indonesia-2` (P1): the doubt was Dulles's in 1958, not Steeves's now.
- `cal.1960-07-06.comecon` (P1): the passports worded to the despatch (more passports, chiefly for favored groups).
- `cal.1960-07-07.testing` (P2): the British objection is to the reciprocity, not the ultimatum (by this record); the U.N. observers belong to unilateral research, not to the fallback offer.
- `cal.1960-07-07.latin-america-2` (P2): "alone can keep order" put as the record has it (in most countries; Spencer's agreement); the lessened risks and the pending cases given.
- `cal.1960-07-07.middle-east-3` (P2): the 1956 warning put as Jones puts it: what a flat refusal might stir, not a push already under way.
- `cal.1960-07-08.united-nations` (P2): France and Belgium are Arneson's view; the fishing phase-out his suggestion, not part of the Navy's formula.
- `cal.1960-07-05.soviet-union-7` (P1): one edit of the entry, joining the two readers' (task 3); worded to doc. 327 n.2.
- `cal.1960-07-01.latin-america-dominican-republic-3` (P2): the instruction was to let Betancourt see them; Sparks read them to him only because of his hands.
- `cal.1960-07-08.cuba-2` (P2): the line opened with its actor; "Castro's violence" put as the telegram has it, the violence of Cuba's reaction.
- `cal.1960-07-08.soviet-union-4` (P2): Menshikov's threat of retaliation on the bases, and Bohlen's answer, added from the memorandum.
- `cal.1960-07-08.europe-and-the-alliance` (P2): Bonn's ties with Eastern Europe were Tito's answer to Kennan's question, not Kennan's view; the Iran point worded to the memorandum.

## Struck

- `cal.1960-07-05.soviet-union-7` (P2): the entry is edited once, in patch 1 (task 3).

## Held

Each of these is borne out by its document, gives its substance, and carries no form or number in the line: `cal.1960-07-02.africa-7`, `cal.1960-07-02.africa-8`, `cal.1960-07-03.south-asia-3`, `cal.1960-07-03.south-asia-2`, `cal.1960-07-09.south-asia`, `cal.1960-07-03.korea`, `cal.1960-07-04.south-asia-5`, `cal.1960-08-12.south-asia`, `cal.1960-07-03.soviet-union-5`, `cal.1960-07-05.soviet-union-6`, `cal.1960-07-05.soviet-union-8`, `cal.1960-07-05.soviet-union-5`, `cal.1960-07-01.latin-america-8`, `cal.1960-07-05.latin-america-2`, `cal.1960-07-05.cuba-10`, `cal.1960-07-01.europe-and-the-alliance-2`, `cal.1960-07-04.europe-and-the-alliance-4`, `cal.1960-07-27.italy`, `cal.1960-06-28.middle-east`, `cal.1960-07-01.middle-east-4`, `cal.1960-07-06.indonesia`, `cal.1960-07-11.indonesia`, `cal.1960-07-06.testing`, `cal.1960-07-06.testing-6`, `cal.1960-07-06.latin-america-3`, `cal.1960-07-05.latin-america-4`, `cal.1960-07-06.latin-america`, `cal.1960-07-06.middle-east`, `cal.1960-07-07.cuba`, `cal.1960-07-07.middle-east`, `cal.1960-07-07.middle-east-2`, `cal.1960-07-09.middle-east`, `cal.1960-07-07.south-asia`, `cal.1960-07-08.europe-and-the-alliance-federal-republic`, `cal.1960-07-08.soviet-union-3`, `cal.1960-07-08.latin-america`, `cal.1960-06-27.latin-america`, `cal.1960-07-07.latin-america-3`, `cal.1960-07-08.cuba`, `cal.1960-07-13.cyprus`.

## Entries the readers left, now rewritten

- `cal.1960-07-03.middle-east-2` (patch 1): the telegram reference replaced by what was pressed.
- `cal.1960-06-30.south-asia` (patch 1): telegram number out of the line (it stays in the note).
- `cal.1960-06-02.europe-and-the-alliance` (patch 1): telegram number out of the line.
- `cal.1960-06-04.europe-and-the-alliance` (patch 1): telegram number out of the line.
- `cal.1960-06-28.europe-and-the-alliance` (patch 1): telegram number out; the review of other features added.
- `cal.1960-06-30.europe-and-the-alliance-2` (patch 1): telegram numbers out of the line.
- `cal.1960-07-05.europe-and-the-alliance-2` (patch 1): the despatch number and classification out of the line.
- `cal.1960-08-26.indonesia` (patch 1): the despatch number and title out of the line.
- `cal.1960-07-06.defense` (patch 1): the FRUS part rewritten from the memorandum: the targeting dispute, the 15-day Navy delay, SAC as the Chiefs' agent; the cut marks kept.
- `cal.1960-03-14.comecon` (patch 1): telegram number out of the line.
- `cal.1960-03-31.comecon-2` (patch 1): telegram number out of the line.
- `cal.1960-04-06.comecon` (patch 1): despatch numbers out of the line.
- `cal.1960-04-28.comecon` (patch 1): despatch and Weeka numbers out of the line.
- `cal.1960-05-05.comecon` (patch 1): despatch number out of the line.
- `cal.1960-05-12.comecon` (patch 1): despatch numbers out of the line.
- `cal.1960-07-08.soviet-union-2` (patch 2): telegram number out of the line.

The other entries the readers left were read against their documents and pass: they give all the document says of them (most come from a single footnote or an editorial note), and their lines carry no telegram or despatch numbers.

## Names added

- `cal.1960-07-03.congo` (patch 1): Herter, Burden, Khrushchev.
- `cal.1960-07-05.cuba-10` (patch 1): Castro.
- `cal.1960-07-07.latin-america-2` (patch 2): Lleras Camargo.
- `cal.1960-07-08.soviet-union-3` (patch 2): Matthews.
- `cal.1960-07-08.soviet-union-4` (patch 2): Nixon, Kennedy, Zorin.

## Other findings

- The first reader's note says every edit is `kind: correct` and that each note gains the sentence "The line follows the document's text." The patch does not match the note: all 41 edits are `kind: expand` and no note has that sentence. Nothing needs striking.
- The second reader's note says the July 5 protest entry lost "telegram 19" and that `cal.1960-07-05.soviet-union-6` still had "telegram 34". Both were handled in patch 1. But `cal.1960-07-08.soviet-union-2` still had "Vienna telegram 75" in the line; it is now out.
- `cal.1960-07-06.defense` (III, doc. 107) was not in the list of entries the readers started from. Its first part rests on Watson's book and was left as it is; its second part, from the memorandum, was rewritten with the cut marks kept.
- `cal.1960-07-05.latin-america-5` is Bell's covering memorandum to his staff's paper. It is kept as an entry, since it carries his own request to defer the NSC review, which the paper's entry does not.
- `cal.1960-07-05.europe-and-the-alliance-2` (Torbert) has nothing to say: the volume withholds the text. It is kept, its line now free of the despatch number.
- The brief's assignment narrowed nothing, so nothing was disregarded under R0.

## Five before-and-after pairs

**`cal.1960-07-01.middle-east-4`**

- Before: Department to Cairo, telegram 18: P.L. 480 aid still under consideration; Reinhardt to point out the procedures that protect third countries' interests.
- After: The Department tells Reinhardt in Cairo that P.L. 480 aid to the U.A.R. is still under careful consideration, and to point out that the U.S. must follow the procedures that protect third countries' interests.

**`cal.1960-07-01.latin-america-dominican-republic-3`**

- Before: Department to Sparks, airgram A–2: he may let Betancourt see the Chafardet documents, but release now is undesirable.
- After: The Department authorizes Sparks to let Betancourt see the Chafardet documents, but finds their release undesirable now.

**`cal.1960-07-03.south-asia-3`**

- Before: Byroade, in Washington for consultation, to Dillon at his request: a memorandum on moving from project aid to long-term commitments for Afghanistan, for the NSC's discussions.
- After: Byroade, in Washington for consultation, writes a memorandum at Dillon's request, for illustration in the NSC's discussions: the difficulties of planning Afghan aid project by project, and the case for long-term commitments covering the total the U.S. will allocate if suitable projects are offered. He understood that, with the elections and the Congressional cycle, nothing positive could be done on it for Afghanistan before next year.

**`cal.1960-07-03.congo`**

- Before: Murphy, with Tomlinson of the Embassy, calls on Lumumba, the Prime Minister. Lumumba: the Congo must be unitary, with substantial provincial autonomy; neutral, not to lose its independence to domination by another power; Communist ideology not for the Congolese; he looks to the U.S. and Belgium. Guarantees for private investment; aid at once and training in the U.S.; he hopes Eisenhower will visit, and be the first. Murphy: 300 study grants and an I.C.A. program once an agreement is made. Tomlinson's comment: his switch from neutrality to pro-Western words typical; the bid no sign he would refuse Communist aid.
- After: Murphy, with Tomlinson of the Embassy, calls on Lumumba, the Prime Minister, and asks him to outline his policies and programs for Eisenhower and Herter. Lumumba: the Congo must be unitary, not federal, since federalism in Africa would become tribalism and break the Congo up, but the provinces should have substantial local autonomy; neutral, so as not to lose its independence to another power's domination; Communist ideology not for the Congolese, a freedom-loving and Christian people; they look to the U.S., Belgium and the Western democracies, the U.S. above all. Development capital needed, with guarantees for private investment and property; agriculture, industry and the Congo's resources, Inga among them, to develop; aid at once and training in the U.S., for the effect on the Congolese. He regrets he could not accept Burden's invitation to the U.S. this spring, and hopes Eisenhower will visit, and be the first. Murphy: 300 study grants and an I.C.A. program once an agreement is made; aid in both countries' interest. Tomlinson's comment: the switch from neutrality to pro-U.S. words typical of a man who suits his words to his audience; the bid for aid no sign he would refuse Communist aid, but a warning that the Communists will come if U.S. aid does not come soon and in enough; the same of the invitation to Eisenhower, with Khrushchev's visit to Guinea and Ghana reported in the press.

**`cal.1960-07-06.defense`**

- Before: Gates with Eisenhower: strategic targeting to SAC, the Hickey study the basis of the target list; SAC, as the Chiefs' agent and with officers of the other services, to prepare a single operational plan. Gates has been through fifteen meetings with the Chiefs on targeting; he does not want the unified strategic command the Air Force proposes. Eisenhower: the first mistake no single service in 1947; a single strategic command not feasible now; the Chiefs might be told to produce an integrated plan within six months or all be replaced. Colonel Eisenhower takes the record.
- After: Gates with Eisenhower: strategic targeting to SAC, the Hickey study the basis of the target list; SAC, as the Chiefs' agent and with officers of the other services, to prepare a single operational plan. Gates has been through fifteen meetings with the Chiefs on targeting, a highly emotional subject. At issue, the Air Force's proposal of a unified strategic command: targeting by the Joint Staff is cumbersome and slow, the Navy with some weapons not planning to put warheads on target until some fifteen days into a war, while SAC has an integrated targeting set-up; the other Chiefs would keep targeting by the unified commanders, coordinated at the annual commanders' conference, with no referee. Gates: the Hickey report, on the mix of counterforce and soft targets, a basis for an integrated plan; no strategic command needed, SAC and Polaris too different, the Chiefs to keep command; but a single operational plan is needed, and only SAC can make it, as the Chiefs' agent; the Army and Navy suspect an Air Force power play; matters now cumbersome and wasteful of nuclear materials. Eisenhower: the first mistake no single service in 1947; the Navy's prejudices, as he met them as a theater commander; a single strategic command not feasible now; an integrated plan of objectives, approaches, means and forces wanted, the Chiefs to produce it within six months or all be replaced; he does not mind SAC doing it as the Joint Staff's agent, and agrees more heartily when Gates says SAC's planners will be joined by officers of the other services. Colonel Eisenhower takes the record.
