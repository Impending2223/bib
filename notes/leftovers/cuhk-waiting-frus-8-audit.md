# Audit of runs waiting-frus-8 and -8b (Opus, Dec. 16, 2026)

The patches audited: `inbox/2026-12-10-cuhk-waiting-frus-8.yaml` with `inbox/held/2026-12-10-cuhk-waiting-frus-8-held.yaml`, and `inbox/2026-12-10-cuhk-waiting-frus-8b.yaml` with `inbox/held/2026-12-10-cuhk-waiting-frus-8b-held.yaml`. Run 8b mended run 8's files before its own reading; both runs are audited here. The readers' notes: `notes/leftovers/cuhk-waiting-frus-8.md` (with `cuhk-waiting-frus-8-removed-rows.yaml`) and `notes/leftovers/cuhk-waiting-frus-8b.md`. All four patch files are corrected in place.

Ops checked: 223 (run 8: 112 and 34 held; run 8b: 74 and 3 held). After the audit, run 8 holds 128 ops (116 adds) and its held file 32; run 8b holds 75 ops (56 adds) and its held file 3. `./bib patch-check`: 0 errors on both main patches. The held files' errors (15 and 6) are all links and `follows` to entries the main patches add, which is why they are held. The ledger (`inbox/new-entries.tsv`) claims every add in the four files under its patch's name, and nothing else; the claim loop run 8's note names is not needed.

## What was read again

- The Cabinet minutes, from the Bundesarchiv's edition, whole with their notes: the 54th sitting (Nov. 20, 1962), the 57th (Dec. 12, 1962), the 62nd (Jan. 30, 1963) for the held ops, the 93rd (Oct. 2, 1963), the 95th (Oct. 17, 1963) and the 96th (Oct. 23, 1963).
- The Bundestag's Plenarprotokolle 4/46 (Nov. 8, 1962; Anlagen 2 and 3), 4/47 (Nov. 9, 1962; pp. 2071, 2089–91), 4/73 (Apr. 25, 1963; pp. 3417–45) and 4/77 (May 16, 1963; pp. 3742–55), from the Bundestag's PDFs.
- Granieri, *The Ambivalent Alliance*, pp. 167–80, with the chapter's notes 49–50, 58–77 and 85.
- Mayer, *Adenauer and Kennedy*, pp. 90–93, with notes 79–86.
- *Peking Review* 1963, no. 36, pp. 4–9, 16, 24–25, 31–43 (the pages run 8b read).

## Faults, by kind

**C7, the sitting and its parts (6).** Run 8's three parent edits (54th, 57th, 93rd) and run 8b's (96th) cut each line to "Bonn, the Cabinet, ... Fifty-fourth sitting.": a line that names no item. Each is rewritten to name every item, outside the agenda and on it, with what was decided (`kind: expand`, the minutes first in the note). Run 8's note says the 95th parent was reworded, but the patch held no edit; the audit adds it (`cal.1963-10-17...-4`, base 14b917c2). The 96th tree line said the test-ban bill was "approved"; the minutes (TOP 2) say only that Schröder explained the Berlin clause and the Cabinet agreed to normal handling.

**C16, what an edit may drop (2).** The 54th and 57th edits dropped the tree's "To check" (Bulletin no. 214 and FRUS, Berlin Crisis, 427–43; Bulletins nos. 231 and 232). Both are kept. The 54th and 57th edits were also on stale bases (31051d11, 64d92b6d); now e6b3d267 and 8af113b5.

**C14, place and time (12).**
- `place: bonn` removed where no record gives it: the inter-zonal trade committee of Nov. 9, 1962 (54th, n.5) and of Dec. 11, 1962 (57th, n.13); Krone's meeting of Feb. 5, 1963 (62nd, n.28; held); Strauß's letter of June 14 and Brentano in the caucus, June 26, 1963 (Granieri 176–77).
- The Foreign Office papers of June 15, 22 and 29, 1963 keep Bonn with "Check: the place" (3).
- Per Fischer's search, Jan. 22, 1963: `time: 09:00Z` is not in Mayer, who says "morning" (91). Now a morning band, 05:00Z–11:00Z, Europe/Paris.
- The first reading of Apr. 25, 1963 (4/73): `time: 13:32Z` was the sitting's opening, not the item's. Removed; the sitting's hours go in the note.
- The rally of Aug. 30, 1963: the Review says it was "held in Peking" (24), so the Check is on the hour only.
- Adenauer and Brentano, Apr. 14–15, 1963: Cadenabbia is in the line and in Granieri (175); now `place: cadenabbia`.

**Pinpoints and citation forms (10).**
- 54th: the pay bill and the Spiegel affair are n.17, not n.18 (the PDF ends its notes at 17): the entries of Oct. 23 and Dec. 3, 1962, and the tree's parts `cal.1962-11-20...-5` and `-6` (two `edit`s, `kind: correct`).
- 57th, TOP D: n.20, not nn.19–20.
- Mar. 8, 1962: *Dokumente zur Deutschlandpolitik* IV/8/1, not IV/8 (54th, n.14).
- Altmaier and Süsterhenn, Feb. 19: Granieri 175 (the note marker is on 175).
- The held add-words on the 62nd sitting, Jan. 30: the item is now in pinpoint form.
- Kohut, Nov. 8, 1962: the held `cite` used a bare link, and the `add-words` began mid-sentence. Both are replaced by one `edit` in the main patch (base e2830022), with 4/46, 2067 (Anlage 2) first and the "To check" settled.
- Mao's statement of Aug. 29: two `cite`s of page 6 on one entry; one is kept.

**Misreadings and wording (11).**
- May 10, 1962: "The Cabinet's note" is the editors' note (54th, n.14).
- 4/73, Adenauer: the trade figures are for 1961, "the latest to hand" (3418).
- 4/73, Wehner: Hallstein's words are "ein neues und dem Vertrag fremdes Gesicht" (3430); "fremdes Gewicht" is Birkelbach's paraphrase (3441–43). The record has "Kennedy vom 4. Juli vergangenen Jahres", with no Philadelphia.
- 4/73, Mende: he did not "set out four basic ideas"; he named four men (Churchill, Schuman, Monnet, Adenauer; 3435). The line is rewritten from 3434–38.
- 4/73, Schröder: the four basic ideas are the treaty's, approved "on all sides" (3438–39), not the Government's.
- Aug. 26, 1963: "the Deoli camp" is the Review's own paragraph; the Ministry's note says "the Indian concentration camp and prisons" (5).
- Sept. 1, 1963: the add-words had China "make them itself" and "not crawl to the baton of the Soviet Union". The Review: China must master the means of resisting U.S. nuclear blackmail, and, even unable to make an atom bomb for a hundred years, will neither crawl to the Soviet leaders' baton nor kneel before U.S. blackmail (8). The second add-words' anchor follows.
- Lünenstraß, May 16, 1963: he died "in den frühen Morgenstunden", "wohl auf dem Wege zur Sitzung" (3755); SPD, mayor of Mettmann.
- Apr. 14–15, 1963: "Granieri cites the talk ... for" is talk about the source in the line (C15); reworded.
- Apr. 23, 1963, the handshake: "The gesture is repeated before the Bundesvorstand three days later" is another day's event in the line (C7); it is already `cal.1963-04-26...-3`, now linked.
- The 96th tree line on the test-ban bill (under C7 above).

**C8, thin lines (16).** Each is filled from the page: the 93rd, TOP A (Article 56 of the Weimar constitution, n.2) and TOP 2 (Adenauer on weighing goods and duties; Schröder on the Defense Council and Adenauer's answer; Scheel named); the 95th, TOP C (Dürr, not "an FDP member"; the Justice Minister acted "auf Anregung von zwei anderen Ressorts"; Schröder thinks it harmful that immunity must go merely to begin inquiries); the 54th, TOP 8, and the submission of Oct. 31 (Höcherl, Lemmer named); 4/77, Wehner (Britain at the start of a political union, 3746), Brentano (yes as continuation since 1949, no substitute for political union, Art. 237, recognition of examinations, semesters and qualifications; 3748–49) and Adenauer (Baden-Baden, 3753); 4/73, Majonica ("Washington and Paris", reunification, Furler as reporter; 3421–24), Birkelbach (the rules of procedure as constitutional provisions; the smaller countries' fear of hegemony; 3442–43) and Margulies (the European University; the Coal and Steel Community's supranational rights; Majonica's "new rule of law"; 3444); the held 4/47 parts (Denmark to the Finance Committee; Luxembourg, IV/697, on joint border clearance and railway stations, to Finance with Interior and Transport advising, so its Check goes; Dürr objects; Rasner agrees); Kane, director of Mali's National Broadcasting Station (4).

**Duplicates struck (4).** `cal.1963-10-02...-11` (Augstein in *Der Spiegel*) duplicates the tree's `-2`; `cal.1963-04-23...-3` and the `add-words` on `cal.1963-04-23...` repeat the vote the tree's line already gives (and the add-words cited 1009/1 where n.72 has 1009/2); the `check` on `cal.1963-01-22.europe-and-the-alliance` repeats the Check on Mayer's "2 January" slip that `cal.1963-01-20...` carries. The two ledger claims are released.

**Polity tags (8).** `polity:ec` is Ecuador: six entries meant the European bodies and now carry `polity:eec` (the ECJ posts, Spierenburg, Linthorst-Homan, the flour levy, Müller (Worms), the sugar order). `polity:us` and `polity:uk` came off the IDA board's meeting; `polity:lu` went on the Luxembourg agreement. `ok:polity-tag` marks the East German entries the check cannot see.

**Day order (3).** The held `follows` of Dec. 12, 1962 gave "TOP A is first" as basis for following the newspapers' printing; the basis is now Adenauer's complaint of it. `-4` of Apr. 23 followed the struck `-3`. The 96th's TOP 3 part followed TOP A; it now follows the new TOP 2 part.

**C30, the leave-out rows (1).** Run 8's note says "Nothing for scope" with no rows, while the notes it read held dated acts the patch did not hold. The audit enters them (below). Run 8b's rows are kept; they name texts not read.

## Entries the audit adds from the runs' leave-outs (13)

- `cal.1961-08.europe-and-the-alliance-federal-republic`: the Deutscher Sportbund breaks off inter-German sport after the Wall (54th, n.14).
- `cal.1962-11-05...-3` and `cal.1962-12-05...-4`: Meyers's letters to Adenauer (57th, n.6).
- `cal.1962-11-26...`, `cal.1962-11-29...-2`, `cal.1962-12-04...`, `cal.1962-12-11...-3`: the economic committee's approval, the Economics Ministry's submission, the Finance Ministry's demand on the building-land tax C, the Housing Ministry's reply (57th, n.10).
- `cal.1962-12-18...-3`: no agreement on the High Authority's first vice-president; Linthorst-Homan against Hellwig (57th, n.19).
- `cal.1963-01...-3`, `cal.1963-01...-4`, `cal.1963-01-21...`: Acheson's and McCloy's telegrams, Clay's warning, Adenauer handing de Gaulle the record of the Ball talk (Mayer 91–92).
- `cal.1963-10-23...-13`: the 96th, TOP 2, the test-ban bill's Berlin clause (n.5).
- `cal.1963-09-01.china-polemic-2`: by Sept. 1 the Soviet papers have printed China's statement of Aug. 15 (*Peking Review* no. 36, 16).

Other ops added: `check` and `primary` on `cal.1963-05-16.europe-and-the-alliance` (4/77 counts no votes; Granieri gives four and four); `check` on `cal.1963-02...-2` and `-3` (Granieri 188 n.64 dates the letters Feb. 26 and 27, as run 8 noted); a `cite` of Mayer 91 on the Élysée signing.

## Disregarded under C1

Nothing in either run's notes narrows what is an entry. Run 8's "Not reached for time" is not a ground: what it left of the pages it read is entered above.

## For a new reader

- The TOP 1 personnel of the 54th (n.7), 57th (n.3), 93rd (n.4) and 96th (n.4): the named appointments wait for a Sonnet reader as entries of their own.
- The 96th sitting, n.14 (the sitting of Nov. 6, 1963, TOP E): not read.
- The *Bulletin des Presse- und Informationsamtes* nos. 214, 231 and 232: no copy online; they stay under "To check".
- AAP 1963, 631–32, 638–39, 654–56; the CSU Landesgruppe papers; the caucus minutes of June 26, 1963: no copy.
- Granieri's notes 51–57 and Mayer's notes after 86: outside what was assigned.

## Leads

- `cal.1963-05-16.europe-and-the-alliance`: the record gives 9:02 a.m. to 12:30 p.m. (4/77, 3742 and 3755): `time_range` 08:02Z–11:30Z, `range_basis: record`, in place of the workday band. An `edit` for the next run on the entry.
- Nitze's view of the treaty as a betrayal of the Alliance's goals (Mayer 91) rests on a 1990 interview: later commentary, a gloss for the treaty entry if one is wanted (C15).
- Run 8b's note says "*Peking Review* names Birkelbach and Margulies only by surname": it is the Bundestag record that does.
