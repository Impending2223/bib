# FRUS documents of Aug. 1–4, 1960 (list 1): the audit

The patch audited is `inbox/2026-12-02-frus-1960-08-1.yaml`, corrected in place. I read all 26 documents of `notes/frus-reading/1960-08-1.tsv` again, whole, with their source notes and footnotes (from `sources/frus-text/1960-08.json.xz`), and also FRUS 1958–60, VII, pt. 2, doc. 182 (de Gaulle's letter of June 10, which doc. 190 answers), XIV, doc. 157 (the 5 p.m. conference of Aug. 1), and the notes of X, pt. 2, docs. 372 and 374 (Norstad's Turkey visit). I read 74 Stat. 293 and 74 Stat. 509 on govinfo for the two statutes added. I compared every add with the tree's entries of its day, the ledger and the open patches of lists 2 and 3 (lists 4 to 6 had no patch yet).

## Counts

- Ops the reader wrote: 64 (62 adds, a `check`, a `primary`).
- Held as written: 18 adds and the `primary`.
- Corrected: 42 adds and the `check` (the lines below; dates; forward "See" pointers taken out; names and tags).
- Struck: 2 adds, both duplicates of entries already in the tree (below).
- Added: 13 new entries, and five ops on entries already in the tree (an `add-words`, a `names` and a `follows` on `cal.1960-08-01.africa`; a `check` on `cal.1960-07-01.foreign-aid`; the reader's `check` on the July 25 Turkey entry rewritten). One add (`cal.1960-08-01.indonesia-2`) was given new content: its ledger claim was released and claimed again with the new words.
- The patch now holds 79 ops: 73 adds, 2 `check`, 1 `primary`, 1 `add-words`, 1 `names`, 1 `follows`.
- `./bib patch-check`: 0 errors, 72 warnings.

## Duplicates

- `cal.1960-07-29.congo-4` (the Joint Chiefs' view on the Congo) struck: it is the paper the tree already has as `cal.1960-07-22.congo` (FRUS XIV, doc. 145, the Chiefs to Gates, July 22, circulated to the NSC July 29). The NSC entry now points to it.
- `cal.1960-08-01.congo-5` (Congo funds at the 5 p.m. conference) struck: the tree's `cal.1960-08-01.africa` is the same sitting, from the same document (XIV, doc. 157), and Eisenhower's "ferment" remark it holds was made in the middle of the Congo-funds talk. A sitting is not split by speaker (ruling 114), so the funds talk went into that entry by `add-words`, with its `names`. The Latin American program at the same sitting (`cal.1960-08-01.latin-america-2`, from ETA–45) is kept as an entry of its own, a separate matter; `follows` puts the tree entry after it, since ETA–45 has the Congo discussion follow the program.
- `cal.1960-08-01.indonesia` and the reader's `cal.1960-08-01.indonesia-2` were one call on Subandrio, reported in two telegrams that both put it "this morning": merged into `cal.1960-08-01.indonesia`, the Check on whether they were one call settled. The id `indonesia-2` now holds the labor source's report (telegram 288) that the government had decided to nationalize Shell, an event the reader left out.
- Across patches: list 3's `cal.1960-08-02.testing-3` (the principals decide no recess until safeguards are settled, from III supp., doc. 592) is the same meeting as this patch's `cal.1960-08-02.testing`, from that meeting's own record (doc. 588). Keep this patch's entry; at the merge `./bib combine cal.1960-08-02.testing cal.1960-08-02.testing-3`. I did not edit list 3's patch.
- Every other duplicate flag patch-check prints (72 warnings: same-day entries of one thread, the parts of the 454th NSC meeting, the Congo, Indonesia, Berlin, Latin America, the Turkey and Greece entries) is a distinct act: at the merge, `--take keep` for each.

## Long lines cut

Twenty-three lines of 105 to 142 words were cut, most to 100–112: the NSC parts on NATO, grant aid, the Congo and Cuba; Dillon's plans meeting; Dillon's Latin American memorandum and the 5 p.m. conference; the Diallo and the African ambassadors' entries; Eisenhower to Nkrumah; the instruction to Burden; the two United Nations instructions; the test principals; White's and Bohlen's memoranda; Eisenhower–Norstad; the Warsaw airgram; Rubottom to Bell. Two stay longer because their records will not bear less: `cal.1960-08-01.indonesia` (121 words, one call reported in two telegrams) and `cal.1960-08-04.united-nations` (111 words, for an instruction of some 10,000 words).

## Corrections of substance

- NSC, the Congo (`congo-3`): the JCS view is about Soviet military intervention, not a "takeover". The briefing (`congo-4`): the three answers Lumumba wrote in minutes are Dillon's account, not Herter's; Dillon's remark on Communists in Guinea's government added.
- NSC, grant aid (`foreign-aid`): the Council noted Eisenhower's authorization of the FY 1961 programs; it did not approve them. Italy's $1.6 billion gap added. NATO item: Douglas's figures for alert fighter-bombers added, with his tag.
- `cal.1960-07-27.europe-and-the-alliance`: Irwin's memorandum is undated; the NSC's Executive Secretary circulated it July 27. Now "By July 27", with a Check.
- `cal.1960-07-20.foreign-aid`: Dillon's request at the meeting of Aug. 1 taken out of the report's line.
- `cal.1960-07-30.congo`: the clause on the UN's role is not the statement's, by the telegram; taken out.
- `cal.1960-08-03.congo-4`: the line now gives Nkrumah's answer, not Accra's report of it.
- `cal.1960-06-18.indonesia`: Henderson was the chargé, not the Ambassador.
- `cal.1960-07-28.europe-and-the-alliance-france`: Goodpaster's approval of the draft is a later act; moved to the letter of Aug. 2.
- Macmillan's two letters of Aug. 4: the reader put the letter to de Gaulle after the letter to Eisenhower, but the letter to Eisenhower encloses the final version of the other. The `follows` now runs the other way.
- Greece (`europe-and-the-alliance-3`): split into Karamanlis's delay (telegram 293, the new `-4`) and Palamas's assurance after it (telegram 296).
- `cal.1960-08-04.berlin-and-vienna`: Herter's approval is reported by Calhoun's memorandum of Aug. 4; now "By Aug. 4", with a Check.
- The reader's `check` on `cal.1960-07-25.europe-and-the-alliance-turkey` now says both sides: VII, pt. 1, doc. 263 n.3 gives Aug. 1, X, pt. 2, doc. 374 n.1 gives July 25.
- Forward pointers ("See" an entry of a later day) taken out of ten earlier-dated entries: a note points back.
- Names and tags: persons named in `n` but not in `c` taken off the Names line (Herter on the two UN instructions, Goodpaster on the July 28 draft, Bell on the plans meeting, de Gaulle on White's memorandum, Khrushchev on the Warsaw airgram, McCone, Goodpaster and Bethe on the GAC statement); tags added for Douglas, Burke, Gomułka, Rapacki, Lumumba and Goodpaster where the line names them.

## Entries added

- `cal.1960-06-10.europe-and-the-alliance-france`: de Gaulle to Macmillan, a copy to Eisenhower, on tripartite consultation (VII, pt. 2, doc. 182). The reader had left it for a June survey; under R0 nothing waits.
- `cal.1960-06-18.europe-and-the-alliance-france`: Eisenhower's first reply to de Gaulle (doc. 182 n.5).
- `cal.1960-07-14.europe-and-the-alliance-france`: the first draft of the reply, with Merchant's memorandum to Kohler (doc. 190, source note).
- `cal.1960-06-30.foreign-aid` and `cal.1960-07-14.foreign-aid-2`: the International Development Association Act and the Supplemental Appropriation Act, 1961, the two statutes Anderson's letter names. A `check` on `cal.1960-07-01.foreign-aid`: the act gives $73,666,700, the entry $73,667,700.
- `cal.1960-07-26.testing-3`: the AEC's General Advisory Committee meeting of July 26–28, kept apart from its statement of July 29.
- `cal.1960-08-02.congo-8`, `-9`, `-10`: Hammarskjöld's appeal to Brussels, Belgium's reply on Katanga, and the Belgian statement that 1,500 troops would go home (XIV, doc. 160 and n.3).
- `cal.1960-07-30.europe-and-the-alliance-turkey`: Gürsel's invitation to Norstad, "last week" by doc. 263, with a Check against the July 25 date of the visit.
- `cal.1960-08-04.latin-america-3`: the Export-Import Bank's credit for Guatemala "this week" (ETA–46).
- `cal.1960-05.comecon`: Adam Schaff's statement of doctrine on coexistence, late May (X, pt. 2, doc. 106).
- `cal.1960-08-03.europe-and-the-alliance-4` and `cal.1960-08-01.indonesia-2`, above.

## Fields

Set or checked on every add. The place was taken off `cal.1960-08-03.europe-and-the-alliance` (the Chiefs' meeting: the record gives none). `cal.1960-08-02.congo-8` is tagged `ok:fields-place` (Brussels is the addressee, not where Hammarskjöld was); `cal.1960-08-03.europe-and-the-alliance-3` is tagged `ok:fields-time` (4 p.m. is the telegram's hour, not the talk's). The time of `cal.1960-08-01.indonesia-2` was taken off with its new content.

## What waits

- Nothing in this patch names an entry that only another open patch adds, so every op was tested by patch-check.
- The merge should combine list 3's `cal.1960-08-02.testing-3` into `cal.1960-08-02.testing` (above).
- The Executive Secretariat's note of Aug. 9 on Waugh's memorandum stays out as a covering note (R18).
