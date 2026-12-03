# Audit of FRUS patch 10-7 (Oct. 22–27, 1960): 29 documents

Opus audit of `inbox/2026-12-03-frus-1960-10-7.yaml`, the Sonnet reader's patch, and its note `notes/leftovers/frus-1960-10-7.md`. The patch now holds 122 ops: 98 adds (47 of the reader's kept, 25 of them changed; 51 new), 11 `primary`, 9 `follows`, 1 `add-words`, 1 `check`, 1 `edit` and the `place-key` for Ciudad Acuña. `./bib patch-check`: 0 errors, 136 warnings.

## What was read

All 29 documents of `notes/frus-reading/1960-10-7.tsv`, whole, with their source notes and footnotes, from `sources/frus-text/1960-10.json.xz` and the microfiche supplement. Also the records their notes name that are printed: FRUS 1958–60, V, microfiche supplement, PE–1, PE–2, PE–45, PM–59, PM–63, UR–14, UR–16, UR–17, VE–41, VE–47, VE–49, VE–50 and VE–51; and the Public Papers for Oct. 24, 1960, items 334 and 335 (pp. 796–798). Every entry of the tree, the ledger and the other open patches (10-1 to 10-5 and 10-8; 10-6 has ledger claims but no file yet) on the days the patch touches was checked for the same event.

## Ops changed

- Lines brought toward about 100 words (R8a, ruling 114), every figure and name checked against the page: Herter's two telegrams to Vientiane of Oct. 22 (docs. 435, 436), Irwin from Hong Kong (437), Herter to Parsons (428), Parsons on Cambodia (149), Louw and Herter (354), the estimate on India (269), the delegation on the Fourth Committee (233), Pool to Mann (597), McSweeney to Kohler (168), Herter on the Congo (250), the CIA to the Station (XXIII, 36), Dillon and de Metz (IV, 311), Dillon and Harman (XIII, 174), Herter to Rio on Ecuador (EC–21), Herter and Carrillo Flores (345). Eight still run 111 to 124 words (435, 436, 437, 428, 250, EC–21, 174, 168): each record is over 900 words of argument, and what was cut further would be its substance.
- Taken out of lines: document forms and numbers ("Deptel 384" became "the plan of Oct. 8"; "NIE 51–60" went to the note); the asides.
- Facts corrected: the Oct. 3 talk was with Pool and Vallon, not "a colleague" (597 n.3); the Check on the CIA telegram said doc. 35 gave telegram 0162 of Oct. 22, but doc. 35 gives Leopoldville 0192 as of Oct. 26, the telegram this one answers, so the Check went and a `follows` with that basis came in; that telegram's time took its zone. The date "Oct. 15" for doc. 428 (FRUS prints Oct. 25) stands, with the reader's Check.
- Places taken out where the record does not give the scene: the two Melekh entries (II, 234), Trujillo's announcement (DR–28), Betancourt's Nov. 1 speech.
- "Made public:" taken off acts public at the time (R27): the Melekh arrest, Trujillo's announcement, the Peru loans, Betancourt's speech.
- Name tags added: Savang Vatthana (436), Houmphan (435, 437), Fedorov (428), Gerberich (CO–37), Vallon (597), de Metz, Tariki and Pérez Alfonso (311). Tags dropped where the trimmed line no longer names the person (Kossamak on the Cambodia telegram; Ileo and Eshkol where their parts became lines of their own).
- The communiqué entry (344 n.2) now gives the joint declaration on Amistad Dam from the Public Papers, p. 797, with a Check whether the communiqué FRUS cites is that declaration.
- Peru (349): the editors' view that the loans followed from Beltrán's impression moved to a `gloss`.
- The seven `primary` ops for the editorial notes 346–349 cut to the document and its label.
- The `edit` on cal.1960-10-27.latin-america-dominican-republic (base cbad418b, still current; `kind: expand`): the line rewritten from DR–28 with the two sentences the Church report quotes kept whole (155 words; the letter is 2,400); the note now cites DR–28 first and the Church report for the quoted sentences, the "To check" on the letter answered; the reader's `primary`, `names` and `check` ops on it folded into this edit.

## Ops struck

- cal.1960.latin-america-3 and -4 (Uruguay, from 350): the first is UR–16's point, already in cal.1960-08-26.latin-america-2; the second is the IMF stand-by already in cal.1960-10-10.economy. Each now takes 350 as a `primary`.
- cal.1960.latin-america-panama (347: aid raised after the flag decision): replaced by the dated acts of PM–63, below; 347 goes on cal.1960-09-17.latin-america-panama-7.
- cal.1960.latin-america-5 (351: Betancourt refuses to pair Cuba with Trujillo): the refusal of April is in cal.1960-04-27.latin-america-dominican-republic, which takes 351; the December one is now its own entry from VE–51.
- cal.1960-11.latin-america-3 (351: the Embassy on Betancourt): replaced by the Nov. 12 telegram itself, VE–47, below.
- Their five ledger claims released with `./bib ledger drop`.

## Ops added

- Laos: Brown and Souvanna, Oct. 18 (437 n.2); Parsons's press statement, by Oct. 15 (428); Holt on the King's audience, the London view of Kong Le, and the Department on Kong Le's pay, Oct. 21 (436 nn.3–4, 435 n.4); Brown's cautiously optimistic telegram from Bangkok, Oct. 22, before Herter's reply (435 n.2); and, by Oct. 22, Souvanna's announcement that the Pathet Lao accept two of his three terms for talks, Irwin's promise to Phoumi, and Houmphan's moves (437).
- Mexico: Carrillo Flores's six hours with López Mateos, Oct. 23 (345); Eisenhower's broadcast remarks at Ciudad Acuña, 12:50 p.m. (Public Papers, 796).
- Ghana: Nkrumah's "four stream" speech, Oct. 9; his speech of Oct. 18; Flake's complaint to the Foreign Office and to Kaiser, by Oct. 19 (305 nn.2–5).
- South Africa, by Oct. 25 (354): the Fourth Committee's refusal on Ethiopia's objection; Ghana's flight restrictions; Herter's letter on the Congo evacuees; Mason Sears's letter to the *Herald Tribune*; Diefenbaker's "no double standard". 354 is also cited on cal.1960-06-30.africa-4.
- Cuba: West Germany's approach to the Swiss, by Oct. 26 (597).
- India: Nehru's parting statement in New York, Oct. 9 (168 n.3).
- Congo: Penfield tells the CIA that State will approach Hammarskjöld again, Oct. 26 (XXIII, 36).
- Israel, by Oct. 27 (174): Eshkol told of the $7.5 million; Eshkol and Waugh on an Export-Import Bank line of credit; the DLF asked to reconsider the telecommunications loan.
- Panama (PM–63): Dillon approves $6.0 million, Oct. 31; Stoessel to Goodpaster, Nov. 2; the DLF loans for roads and housing, by Nov. 2.
- Venezuela: Stewart's telegram, Nov. 12, 7 a.m. Caracas time, with, by Nov. 12, Betancourt's devaluation proposal and exchange controls and his talk with Stewart on aid (VE–47); Nov. 30, the Venezuelan request to the Peace Committee, the Foreign Minister's reports of a Trujillo-backed plot, the Embassy's report on the Communists and the MIR, the Department's word to Pérez de la Cova; Dec. 1, Dillon's telegram, 8 p.m. (VE–49); Dec. 2, Sparks with Falcón Briceño (VE–50); Dec. 5, Sparks and Stewart with Betancourt at noon, and, by Dec. 5, Betancourt and Quadros (VE–51). The add-words on cal.1960-12-24.oil: Seaton urged the change and State protested (351).
- Ecuador and Peru (EC–21): the Department to Chiriboga, Oct. 1; the Department to Rio on Peru's assertions, Oct. 19; Quito's report of a "gentlemen's agreement", Oct. 21; Chiriboga's telegram to Herter and Lima's view of the Court, Oct. 22; the Chilean suggestion, by Oct. 27.
- Dominican Republic (DR–28): the Nuncio's departure in May; by Oct. 27, the Foreign Minister on Clark's approach, U.S. arms for Haiti, and the Dominican reaction; Dearborn's letter to Devine on Pawley, Oct. 27.
- New `follows`: Herter's reply after Brown's telegram; Flake to Kaiser after Flake to the Foreign Office; the Dominican reaction after the arms; the Department's word to Pérez de la Cova after the Council session; the CIA telegram after the Station's and after Penfield.
- Register rows appended to `sources/people.yaml`: fedorov, holt (apart from the five other Holts), brownfield (apart from brownfield-lyman-hugh), victor-de-metz, edwin-n-clark, lucina-sanchez-martinez.
- `notes/owner-rulings.md`, ruling 132: the reader's question on a thread for the Board's review of Australia and New Zealand, the default taken (`transition-and-staff-nsc`) recorded, as CLAUDE.md requires, so that nothing waits on the owner.

## Ops on another patch's entries

- A `check` on cal.1960-10-08.africa-3, which only patch 10-3 adds: whether Nkrumah's promised broadcast is the Oct. 9 "four stream" speech. Patch 10-3 must merge first.

## Duplicates

- The 56 duplicate flags patch-check prints are all distinct acts: same-day, same-thread entries of this patch, or of this patch beside tree entries on other matters (Bonsal, the export ban, the nationalizations, the General Assembly, the Salvadoran junta, Chile's grant, Benson, Farland). The merge should settle every one with `--take keep`.
- One to look at when patch 10-6 is handed in: its claim cal.1960-10-20.laos-3 ("An official report says the Pathet Lao have agreed to withdr...") may be the same event as this patch's cal.1960-10-22.laos-5 (Souvanna's announcement that the Pathet Lao accept two of his terms, one being government control restored in Sam Neua). If it is, keep 10-6's entry, which carries the day, and fold this one in with `./bib combine`.
- Patch 10-8's cal.1960-10-24.cuba-3 (a suggestion to Eisenhower in Mexico on the exile groups) and cal.1960-10-25.laos (Brown with the King) are other events than this patch's.

## What waits, and on what

- VE–53 (the oil import order of December) is cited through 351 only; it is not read here. It is a December document of the microfiche supplement and so on the December run's list.
- Records the notes name but FRUS does not print (Rio's telegrams 545, 550 and 565; Quito's 231; Lima's 286; Deptel 493; Accra's 462 and 468; despatches 121 and 236; Nunley's memorandum; Dearborn's letter to Devine): entered from what the notes say of them, with "To check" or "Check" where the note says too little.
- The days marked "Check: the day" (the "By" entries) wait on those records.

## Disregarded under R0

Nothing in the audit brief narrowed what is an entry. The reader's note limited its notes' events to the 29 documents; under R0 the records those notes name and FRUS prints (PM–63, VE–47, VE–49, VE–50, VE–51, the Public Papers of Oct. 24) were read and their events entered. Scratch files were kept in the session's scratchpad directory rather than /tmp, as the environment requires; they are deleted.
