# The sweep of name tags (ruling 130)

Dec. 3, 2026. For the owner. Ruling 130: every person a calendar entry names, or whose act it records, takes a hidden `name:` tag, whether or not the person has a name entry yet. A person with no name entry gets a row in the register, `sources/people.yaml`, and the row makes that person's entry.

This note measures the work on the entries already merged and sets out the plan. Nothing in the calendar has been changed.

## How the lists were made

One script makes the three lists: `python3 -I tools/names/untagged.py`. It reads the calendar as the files held it tonight: 68,413 entries, not counting the threads' statements. Its rules are in its docstring. The lists are in `notes/names/`.

## List 1: tags with no name entry

`notes/names/tags-without-entries.tsv` is empty. No calendar entry carries a `name:` tag that fails to match a person with a name entry.

This is as expected. `patch-check` refuses a tag that matches no one. Since tonight, a reader adds the register row at the end of `sources/people.yaml` before tagging the person. So there are no register rows to add from this list.

## List 2: names in "Names:" lines that match no one

`notes/names/names-unknown.tsv` holds 515 names, in 354 entries; 322 different names. These are the names `./bib check` warns of as "names-unknown". The script sorts them three ways.

- Not a name: 140. A "Names:" line has run on into a citation or a date, so the names list holds pieces like "Jan. 10", "1960" or "Castiella. FRUS 1958–60". The fix is to the line, not to the tags.
- Tagged under another form: 104. The person is tagged, but the line writes the person in a form that person's name entry does not match: "Sarraj" beside the tag `sarraj-abdul-hamid`; "Sékou Touré" beside `toure-ahmed-sekou`; "Huang Zhen" beside `huang-zhen`. The fix is a form in `sources/name-forms.yaml`, or the line written the way the entry writes the name.
- Not tagged: 271 (147 different names). The script also lists the people with a name entry that each name could match:
  - one match, 130 names: the tag to add is that person's key ("Raza", `raza-nawabzada-agha-mohammad`; "Maurer", `maurer-ion-gheorghe`; "Segni", `segni-antonio`);
  - several matches, 64 names: the reader picks the person ("Dixon", "Snow", "Zhukov");
  - no match, 77 names: either a form of a person who has an entry ("the Shah" for Mohammad Reza Pahlavi; "Chou En-lai" for Zhou Enlai), or a person with no entry at all, who needs a register row ("Takasaki Tatsunosuke", "Ishibashi Tanzan").

"Gomułka", the most frequent name, 27 times, matches only `gomu-ka-w-adys-aw`. That key comes from FRUS's list of persons: the letter "ł" was dropped when FRUS's list was read. It should be joined to Władysław Gomułka by a line in `sources/frus-joins.yaml` or a register row, before any entry is tagged with it.

## List 3: people FRUS lists for a document an entry cites

`notes/names/frus-untagged.tsv` covers the 8,949 entries that link a FRUS document. For each document, `sources/frus-names` lists the people named in it or who sent it. A row is a person on that list whose surname the entry's line writes, whole and capitalized, and whom the entry does not tag. The surname is matched the way the FRUS survey already matches a document's heading (`tools/daybook/frus_survey.py`, STYLE 3): the sitting President only by "the President" or "President Kennedy".

There are 1,181 rows, in 1,040 entries; 343 people. Every one of them already has a name entry, since FRUS's lists of persons give each of them one. So this list needs no register rows either. The `key` column is the tag to add. The `register_key` column, for a person with no entry, is empty.

The list falls into two parts.

- 555 rows where the entry already tags another person of the same surname. Most of these are not missing tags. The entry tags Allen W. Dulles, and FRUS lists John Foster Dulles for the document. The entry tags President Johnson, and FRUS lists Thomas F. Johnson, the press aide. The entry tags Gamal Abdel Nasser, and FRUS lists Musa Nasser, Jordan's Foreign Minister. The reader keeps a row of this part only where the line names both.
- 626 rows, in 537 entries, 296 people, where the entry tags no one of the surname. These are the likely missing tags. Examples: Charles A. Coolidge, of the disarmament study, in four entries of Jan. 1960; Khrushchev, 17 entries ("Khrushchev's speech of that day" in an NSC meeting); Eisenhower, 19 entries ("on the points the President suggested"); Kishi, Zorlu, Asakai, Herter, Norstad.

Some rows are wrong because the match takes a surname inside a longer word: "anti-Castro" in a line about exile groups gave Fidel Castro. The reader drops those.

## The plan

(a) Register rows. Lists 1 and 3 need none. The rows come from list 2's 77 names that match no one: the session first takes out the forms of people who have entries (a line in `sources/name-forms.yaml`, or the tag of the person meant), then writes a row for each person left, by script. A row's key is the name in its own order, in lower case with hyphens ("Takasaki Tatsunosuke", `takasaki-tatsunosuke`), as the register requires. The session checks the rows with `./bib check` before any patch uses them.

(b) The missing tags. A script writes one patch of `names` ops from list 3's 626 likely rows and from list 2's 130 names with one match: `names: {id, add, tags}`, the surname into the "Names:" line and `name:<key>` into the tags. A Sonnet reader reads each op against its line and the FRUS document, keeps it or drops it, and writes in its own patch the tags for list 3's other 555 rows where the line names both, and for list 2's 64 names with several matches. An audit on Opus then reads the reader's patch. The 140 broken "Names:" lines and the 104 names tagged under another form go to the same reader, as edits to the lines and rows for `sources/name-forms.yaml`.

(c) The entries that cite no FRUS document. There are 59,464 of them. They have no list of people to test against. Of these, 11,539 carry no `name:` tag at all; many of them are acts of no person (a vote, a law, a figure). Two tests are already there: `check`'s rule [name-untagged] finds a person with a name entry whom the line writes in full ("Dean Rusk") and the entry does not tag; and the script finds 105 entries whose "Names:" line names a person the entry does not tag. What neither finds is a person written by surname alone ("Rusk said"), and a person who has no name entry. The test I would use: take each capitalized word of the line that is the surname of a person with a name entry; keep it where another entry of the same thread, within 30 days, tags a person of that surname, and this entry does not. That gives the reader a likely person for each word. For people with no entry, the test is a capitalized name after a title ("Ambassador", "General", "Minister", "Premier") or at the head of a line in the form "X to Y:". That list has no person to suggest, so it goes to the reader whole, a thread at a time, after (a) and (b) are done.
