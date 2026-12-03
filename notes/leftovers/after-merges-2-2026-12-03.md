# After the merges, second patch (Dec. 3, 2026)

The patch is `inbox/2026-12-03-after-merges-2.yaml`: 36 ops. 1 add, 11 edits, 3 `follows`, 12 `tag`, 9 `names`. `./bib patch-check` reports 0 errors and 11 warnings: nine "sets only n" on the edits that add a See pointer (or, on `cal.1968-10-01.china-leadership`, take out repeated cites), which a `names` or `cite` op cannot do; and the two "one event?" and "duplicate?" flags on the new `cal.1960-09-29.cuba-2`, a different act from `cal.1960-09-29.cuba` (below). Every edit's base is the entry's rev as the tree has it now.

Outside the patch: four joins appended to `sources/frus-joins.yaml`, and three rows appended at the end of `sources/people.yaml`. One claim in the ledger (`cal.1960-09-29.cuba-2`, for this patch).

## Commands and rows for the session

- Combines: none. Every combine the items name was already done, or never stood (below).
- At the merge: `./bib resolve cal.1960-09-29.cuba-2 --take keep` if it is flagged against `cal.1960-09-29.cuba`. The first is the Joint Chiefs' memorandum of Sept. 29, the second Dulles's briefing and Dillon's report at the 461st NSC meeting: two acts.
- Register rows for the session to drop from `sources/people.yaml`, once the patch has merged: `mrs-eisenhower` and `mrs-mcconaughy` (nothing tags them now); `franz-etzel` (nothing tags it; FRUS's `etzel-franz` is the key); `aklilou-habte-wold` (the two entries that tagged it are retagged by this patch to `habtewold-aklilou`); `francisco-franco` (its three entries are retagged to FRUS's `franco-y-bahamonde-francisco`); `chazov`, `lukomsky`, `tkachev` (their one entry is retagged to the new `e-i-chazov`, `p-e-lukomsky`, `r-a-tkachev`).
- `./bib check` also fails now on two register rows that are another agent's: `grimes-rudolph` and `zahir-shah` ("the key is the name's own"). Not touched.
- `python3 -I tools/vis/seed.py` for the polity rows of the new register keys (`sources/polities.yaml` is outside what this patch may edit); `check` warns "no polity" for them until then. The old rows of `chazov`, `lukomsky` and `tkachev` stand in `sources/polities.yaml`.

## Items done

### Name-tags-5 audit

- Joins, in `sources/frus-joins.yaml`: Kozyrev (`kozyrev-semyon-pavlovich`, `kozyrev-semen-p`: Ambassador to Italy 1963, Deputy Foreign Minister 1968–69, Deputy Minister 1976, FRUS XXV, XL, E-3); Aleksandrov-Agentov (`aleksandrov-agentov-andrei-m`, `aleksandrov-agentov-andrei-a`, `aleksandrov-andrei-m`: Brezhnev's adviser and assistant in the volumes of 1969–76; the `-a` key has the same description as the `-m` key in XIV and is the misprinted initial; the third key is the surname without its second part, the same post in 1972–74).
- Initials from the record, for the three bare register keys of `cal.1968-08-25.soviet-union-leadership`: E. I. Chazov, P. E. Lukomsky, R. A. Tkachev. The initials are the name-tags-5 audit's (Brezhnev's notebooks, II, 279, Е.И., П.Е., Р.А.); I did not read the notebooks again. New rows `e-i-chazov`, `p-e-lukomsky`, `r-a-tkachev` (polity `ussr`); a `tag` op swaps the three tags. The Names line keeps the surnames, as `Rodionov` does for `n-g-rodionov`.
- Shelest tagged on `cal.1969-12-17.soviet-union-leadership` (`name:shelest-pyotr-y`, Part III's key), a `tag` op. His name stood in "Names:" with no tag.
- `cal.1968-10-01.china-leadership`: the second copies of three cites (the Mao nianpu, Zhou's chronicle at 530, the *Mao Zedong zhuan* ch. 77 n.33) are out of the note; the first copies and their claim-map rows stand. The sentence on the nianpu's 赛义德 follows the run as before.
- Cager Lee, Hoang Tu and I. T. Novikov in the entries the new rows made untagged, by `names` ops: Cager Lee on `cal.1965-03-21.voting-rights` and `cal.1965-08-20.voting-rights`; I. T. Novikov on `cal.1966-04-26.soviet-union-leadership`; Hoang Tu on six entries, not three: `cal.1965-05-28.vietnam-hanoi-3`, `cal.1966-06-02.middle-east`, `cal.1966-06-02.vietnam-diplomacy`, `cal.1966-06-03.vietnam-diplomacy`, `cal.1966-09-10.vietnam-diplomacy` and `cal.1966-11-21.vietnam-diplomacy`. Each line names the DRV's ambassador at Bucharest of `cal.1965-07-24.vietnam-hanoi`, as its own words say.
- Not done: the Romanian transcripts of the Wilson Center's archive (Apostol's and Czesak's full names, the Polish emissary, the DRV's ambassador). The archive's host is still outside the network and its mirror answered 403 in the audit; I did not try it again.

### The 09-11 audit (Sept. 29–30)

- `./bib combine cal.1960-09-28.berlin-and-vienna cal.1960-09-28.berlin-and-vienna-5`: does not stand. The tree has no `-5`; `cal.1960-09-28.berlin-and-vienna` already holds the talk with both accounts, Hood's and the British telegram (its sources, docs. 221 and 223, are in its claim map).
- The 461st NSC meeting's items: `cal.1960-09-29.congo`, `defense` and `defense-2` already carry `part_of: cal.1960-09-29.transition-and-staff-nsc`; `defense` already follows `europe-and-the-alliance-2` and `defense-2` follows `defense`. Written here: `cal.1960-09-29.congo` follows `cal.1960-09-29.laos-2` (Laos opens Dulles's briefing, XVI, doc. 410; "Turning to the Congo" follows, XIV, doc. 232), and `cal.1960-09-29.europe-and-the-alliance` (Greece, item 3) takes the Congo among its `follows`.
- The six sets of cross-patch links, each an edit adding a See on the later entry: Kohler and Hood (`cal.1960-09-29.berlin-and-vienna-2`) to `cal.1960-09-28.berlin-and-vienna-3` and `-4`; Byroade and Daud (`cal.1960-09-29.south-asia`) to `cal.1960-09-24.south-asia`; Parsons and Nasution (`cal.1960-09-29.indonesia`) to `cal.1960-09-27.indonesia` and `cal.1960-09-28.indonesia-2` and `-3`; Timberlake and Mobutu (`cal.1960-09-28.congo`) to `cal.1960-09-24.congo-2` and `cal.1960-09-26.congo-7`; the "yen oil" entry (`cal.1960-09-30.japan-6`) to `cal.1960-09-16.trade-3`; the Turkish entries to Sarper's talk with Herter, `cal.1960-09-21.europe-and-the-alliance-turkey`, from `cal.1960-09-21.europe-and-the-alliance-turkey-4` (the postponement) and `cal.1960-09-29.europe-and-the-alliance-turkey` (the NSC item). The early-September entry on the Committee of National Union's decision (`cal.1960-09.europe-and-the-alliance-turkey`) takes no link: it is dated before Sept. 21, and a note points back, not forward.
- `francisco-franco` against `franco-y-bahamonde-francisco`: FRUS's key is the filed one (`sources/frus-joins.yaml` already joins its three forms). The three entries that tag the register's `francisco-franco` (`cal.1960-03-23.europe-and-the-alliance-3`, `cal.1960-09-29.europe-and-the-alliance-2`, `cal.1960-10-01.soviet-union-un`) are retagged to it by `tag` ops; the row is listed above for dropping.
- The tree's `cal.1960-09-29.cuba` held two acts, the NSC meeting's Cuba item and the Joint Chiefs' memorandum to Gates (JCSM-441-60, FRUS VI, doc. 584). The 09-11 audit left the split for the merger (R17). Done: `cal.1960-09-29.cuba` is cut to the meeting (`kind: correct`; its claim map unset, since its second part is gone; doc. 584 and Jones's pages leave its note, with a sentence that the memorandum is an act of its own); `cal.1960-09-29.cuba-2` is new, the memorandum alone, from doc. 584 and Jones, 31–32 (claimed in the ledger first), no part of the meeting, and no hour. Names: Gates, Burke, Castro.
- Not done: Dillon's report on Cuba (item 2, VI, doc. 583) and the acts it reports, which the audit sent to a Sonnet reader first; the microfiche-supplement texts under "To check:".
- Seen on the way, not changed: the line of `cal.1960-09-28.berlin-and-vienna` states Hoyer-Millar's account and then the British telegram's, which say the same words ({4} and {3}). It wants one of them out; that is an edit of words in a line, for an audit.

### The 09-8 audit (Sept. 21–23)

- `cal.1960-09-21.vietnam-2` takes `part_of: cal.1960-09-21.defense-3` (Dulles on South Vietnam at the 460th NSC meeting). Its `follows` on `cal.1960-09-21.congo-lumumba` stands: that entry is a part of the same meeting.
- `cal.1960-09-21.congo` (the CIA's outline for its briefing of the Council): no part. The line is "By Sept. 21", the preparing of an outline for the briefing, before the meeting and no item of its discussion; it already points to `cal.1960-09-21.congo-lumumba` (the meeting's Congo item). Not written.
- `cal.1960-09-23.laos-3` (Herter, Home and Couve on Laos): no part of the dinner `cal.1960-09-23.europe-and-the-alliance`. The memorandum of the dinner (FRUS 1958–60, II, doc. 186, 8 p.m.) is headed "Soviet Aggressive Tactics" and gives that discussion alone; the Laos talk is the other memorandum of Sept. 23 (XVI, doc. 407, editorial note, the memorandum itself in the microfiche supplement, unread). The Check on whether it was at the dinner stays.
- The Panama `-8` of 09-6: no longer stands. `cal.1960-09-17.latin-america-panama-8` is the diplomatic corps' reaction alone; the Department's reply is `-5`.

### The after-merges audit and 09-6 (Sept. 19)

- The hour and those present of the Eisenhower–Home talk are on the parent, `cal.1960-09-19.united-nations-4` (9 a.m.; Caccia, Herter, Whitney, Kohler, John Eisenhower; doc. 174). The merge of 09-6 put no such ops on `cal.1960-09-19.united-nations`, the part. Nothing to write there.
- `cal.1960-09-19.soviet-union-un-3` (the 9:45 a.m. conference on the Assembly speech) had no `follows`; the 09-7 audit took out the link to the part because no page gave the hour of the Home talk. FRUS 1958–60, II, doc. 174 gives it, 9 a.m., so a `follows` op puts the conference after the parent `-4` (not the part), basis docs. 174 and 263 (the conference's participants: Herter and Colonel Eisenhower, who were at the Home talk, then Bohlen, Smith, Moos and Twining).
- Naim: a change to `tools/lives/frus_names.py` and a rerun of `--all`. Not done (code).
- The rows `mrs-eisenhower` and `mrs-mcconaughy`: nothing tags them; listed above.

### The 09-9 audit

- `./bib combine cal.1960-09-23.africa cal.1960-09-23.africa-9`: does not stand. The tree has no `africa-9` on Sept. 23 (`africa` to `africa-6` only), and `cal.1960-09-23.africa` is the one entry of the Eisenhower–Olympio meeting.
- `./bib combine cal.1960-09-23.indonesia-3 cal.1960-09-23.europe-and-the-alliance-2`: does not stand. The tree has no `cal.1960-09-23.europe-and-the-alliance-2`; `cal.1960-09-23.indonesia-3` is the Herter–Luns talk.
- The ops of 09-9 on 09-10's `cal.1960-09-26.south-asia-2`, `soviet-union-un-2` and `africa`: `inbox/deferred.yaml` is gone and the entries hold II, doc. 191 and the Nehru and Olympio matter. Nothing to write.
- The NSC meeting of Oct. 13 (XIV, doc. 242) as a parent entry: an item of the October run. Left to it.

### The 09-7 audit

- The `primary` ops on `cal.1960-09-21.trade` (IV, doc. 28) and `cal.1960-09-18.congo-2` (XIV, doc. 223): both are in the notes.
- `cal.1960-09-21.vietnam-2`: see the 09-8 item above.
- The Check on `cal.1960-09-21.congo-lumumba-5` (the warrant): an edit adds "See [[cal.1960-09-08.congo-19]]; [[cal.1960-09-18.congo-5]]" and rewrites the Check (`settles:` its opening). The three entries do not settle which warrant Dulles meant. Kasavubu told Timberlake on Sept. 26 that the Attorney General's warrant of Sept. 8 was still valid (XIV, doc. 229, ¶3), his word alone; the Station's telegram of the day before speaks of one still to be issued; Mobutu's order of Sept. 18 is for arrests (XIV, doc. 220), not a warrant. The Check now states those three facts and the open question, with doc. 229 linked.

### The 09-10 audit

- Retagged `cal.1960-09-17.united-nations-2` and `-5` from the register's `aklilou-habte-wold` to FRUS's `habtewold-aklilou`. FRUS lists the man under three keys (`habtewold-aklilou`, 1952–57; `aklilu-abte-wold-tsahafi`, 1964–76; `habte-wold-tsehafi-taizaz-aklilu`, 1969–76, "Prime Minister of Ethiopia from April 1961"): joined in `sources/frus-joins.yaml`, so the three entries that carry `aklilu-abte-wold-tsahafi` (09-10's) and these two are one person.
- `franz-etzel`: nothing tags it; the row is listed above.
- `hassan-ii` joined with FRUS's `hassan-moulay` and with `hassan-muhammed-ibn-yusuf-mawlay-al` (FRUS 1969–76, XXIII, "King of Morocco from 1961"), a third form the audit did not name: Crown Prince Moulay Hassan, Chief of Staff and from May 1960 Deputy Prime Minister and Defense Minister, then King from 1961. `ok:name-untagged` is off the five entries that carried it for him (`cal.1960-09-27.africa-3`, `africa-4`, `africa-algeria-morocco-2`, `-6`, `-7`) by `tag` ops; `patch-check` shows no untagged warning left on them.
- The ledger's second claim of `cal.1960-09-29.congo` for 09-10: no longer there; `inbox/new-entries.tsv` holds no line for that id.

## Items that no longer stand, or are not for this patch

- The three combines above (`berlin-and-vienna-5`, `africa-9`, `europe-and-the-alliance-2`): the second entry is not in the tree.
- The Panama `-8` sentence and the 09-9 deferred ops: already done.
- Naim, the Shah, `lives.fold` and the Romanian transcripts: code, or a host out of reach.
- The October list 1 item (`cal.1960-10-05.defense-3` and `-4`, the Palmer visit and the Saigon statement): by the brief, not this patch.

## Disregarded under R0

Nothing in the brief narrowed what is an entry. The audits' notes spoke of what the merger should or should not do ("an edit that cuts an entry in two is the merger's"); I took the split of `cal.1960-09-29.cuba` because R17 asks for it and the brief allows new entries where an audit split an act out.
