# Questions for the owner

Each question has the default taken meanwhile. The rules for this file are in `rules/README.md`, "Questions".

## A thread for health in China

The audit of CUHK run waiting-other-12 proposed a thread "China: health" for public health and medicine in the PRC. Should it be made? Default meanwhile: no new thread; those entries are filed under the nearest China thread (C4). To be put to the owner again once the thread filing shows how many entries it would hold (the owner, Dec. 16). Applies to: the health entries of the CUHK runs. Asked: 2026-12-16.

## Threads for Iraq, Israel and Ethiopia

The reading of FRUS for March 1961 made three subthreads: Iraq and Israel under the Middle East, Ethiopia under Africa. Do they stay? Default meanwhile: they stay, with the entries of that run; the older entries on those countries keep their threads until you say. Applies to: `cal.thread.iraq`, `cal.thread.israel`, `cal.thread.ethiopia`. Asked: 2026-12-22.

## The top bar's breadcrumb and the page's top

Your note of Dec. 16 says a link to a year, month or day "from a navigation tool" should go to the top of the page when that year, month or day comes first on the page. This is now done in the calendar's contents and the Outline drawer. The top bar's breadcrumb is also a navigation tool, on every calendar page. Should its year and month go to the page's top too, where they come first on the page? Default meanwhile: no change; the breadcrumb's year goes to the year's first entry, as you ruled on Nov. 18, and its month to the month's heading. Applies to: the breadcrumb on every calendar page (`templates/list.html`, `tools/bib/build.py`). Asked: 2026-12-17.

## What the clean-up's merge of main dropped from the old queue branch

Merging main into the new queue branch (from 8f0cc758 of claude/epic-meitner-egg2mr), main's side was kept where both had changed the same lines, as the instructions say. These changes of the old branch were dropped: in `notes/guide/calendar-by-day.md`, the day's order paragraph's words on `follows:` within a day or a month's undated block and across days, with "See" printed both ways and the other entry's `see_as:` words in parentheses; in `notes/guide/changing.md`, the additive-ops paragraph's words on tying a "Made public:" that names a part by a `row:`, and on naming a part by its words (`on:`) and the old letters read only with `base:`; in `notes/guide/entries.md`, the "Characters" paragraph's words on Japanese and Korean readings needing a cited authority, the quoted form of a transcribed name ("Peilika Bikuli" 培利卡·比库里) and titles kept as printed, and the "Standing conditions" paragraph's words on long sittings split by `tools/sittings/parts.py`; in `notes/guide/reading.md`, the paragraph "The old letter units"; in `archive/README.md`, the old branch's rule keys in the old-to-new table (main's, restamped); in `tools/bib/store.py`, the field `see_as` in the list of entry fields (the entries of February to April 1963 that carry it keep it, after the listed fields; the fast tests pass). Should any of these be put back? Default meanwhile: main's text stands. Applies to: those four guides and `tools/bib/store.py`. Asked: 2026-12-18.

## The readers' notes in a book-check file that already exists

Each reader writes its findings into the work's book-check file (`notes/book-checks/<card>.md`), and that file usually exists already. `./bib readers merge` brings each reader's new files into the tree but leaves a file that already exists, saying only that the reader changed it; neither the merger brief nor the guide says what is then done with the readers' lines. Default meanwhile: where each reader only added lines to the end of the file, the session appends them to the tree's file as written, the Sonnet reader's first, before the merger starts; anything else waits for your answer. Applies to: every run of two readers on a work with a book-check file (first, fix-pages, Dec. 19). Asked: 2026-12-19.

## Five smaller points on the places' parents

(1) Does a contested place read "Algiers, Algeria; France"? Default: yes. (2) Is Ladakh contested in the war of 1962, as the NEFA is? Default: once a source is read for the days. (3) Do Hong Kong and the Bahamas keep their names alone, as you ruled on Nov. 27, though C15 [e64a] would add the United Kingdom? Default: yes. (4) Are Ruanda-Urundi and the Federation of Mali places between, as Rhodesia and Nyasaland is? Default: no. (5) Does an entry that only concerns a colony, with nothing done there, name its ruler too, and so stand on the ruler's page? Default: yes; it adds 188 entries to France's page and 226 to the United Kingdom's. Applies to: `sources/polities.yaml`; detail: `notes/places/parents-dec21.md`. Asked: 2026-12-21.

## Sükhbaatar Square

The Mongolian names now take their marks, so the man is written Su̇khbaatar. One entry names the square in Ulan Bator called after him, "Sükhbaatar Square", which is the square's name in English. Should the square follow the man's spelling? Default meanwhile: the square keeps its English name. Applies to: one entry; `notes/names/russian-romanization.md`. Asked: 2026-12-22.

## White's and Witcover's own reporting

About 140 calendar lines name Theodore White or Jules Witcover as their source ("By Witcover's account."), 108 of them for Robert Kennedy's campaign of 1968, which Witcover travelled with. C27 [10a1] keeps a writer's name in the line only for what the writer did, saw or heard, and calls a journalist's narrative a secondary source. Neither book says, line by line, what its writer saw. Should the names go? Default meanwhile: they go, and the fact is told plainly with the book in the note, except where the writer is a person in the scene (White's talk with Mrs. Kennedy). These lines are mended last. Applies to: the rows for White and Witcover in `notes/leftovers/historians-in-lines.tsv`. Asked: 2026-12-22.
