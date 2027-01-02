# The site's layout

Decisions on the site's layout the owner approved, and the code that carries them out. Each module's STYLE notes at its top give the detail.

## Places pages and the "Places:" line

- Places are followed by pages built from the entries, not by threads. No entry is re-threaded for a place. Code: `tools/bib/placepages.py`.
- Which places have a page: each nation, each American State, each Chinese province of 1966, and each city with 50 entries or more (`CITY_MIN`). Every build makes the pages anew from the entries' places, their tags and the visibility register (`sources/polities.yaml`). A place page is laid out as a thread page is.
- Which entries a nation's page lists. An entry concerns a nation by the visibility register's rule (`vis.address`): the nations of its people, its place tags and its `polity:` tags. A place the entry's line names counts too, and brings its nation, as a `place:` does. Where the tags name no nation, the entry's threads' nations count, but only if the entry has no place of its own (a `place:` or a place its line names). Code: `where()`.
- A thread marked `region: true` in `sources/polities.yaml` lends no nations to the "Places:" line or to the nation pages. These threads are Europe and the Alliance, Comecon, Latin America, Africa, the Middle East, South Asia, and Japan and Korea: Far East. A subthread with its own row in the register lends its own nations. The visibility record still reads these rows as before. Code: `lent()`.
- Special cases (`FOLD`). The National Liberation Front's entries go on the pages of both North and South Vietnam. The Pathet Lao's entries go on Laos's page. Washington, D.C., has a city page, not a State page. Peking and Shanghai were both cities and provinces in 1966; each has one page, the province's. A State's page also lists an entry tagged for a city in that State.
- On a nation's page each line is marked "In Laos" or "About Laos". Other place pages carry no such mark.
- The dateline links a place of record that has a page. The link uses the calendar's one cross-reference style: the faint solid underline of the Works and Names links. The dateline never links the clock's city. The link adds nothing to the dateline's length. Code: `placepages.py` STYLE 6; `tools/bib/dateline.py` STYLE 5.
- The "Places:" line. The build writes it into each calendar entry's citation block, just before "Names:". It is never stored. It lists the cities, provinces, States and nations with a page that the entry took place in or concerns. The order runs from the smallest tier: cities, then provinces, then the States with D.C. among them, then the nations ("New York City, New York, United States"). Among the nations, those the entry took place in come before those it only concerns. Code: `placepages.py` STYLE 7.
- Short names on the line (`LINE_NAME`): "South Vietnam" and "North Vietnam" for the RVN and the DRV; "South Korea" and "North Korea"; "D.C." for the District, sorted among the States; "Washington" for the State. A city named for a State in the same line is "New York City". The short names are for the line only. Each place page keeps its full name.
- The United Kingdom. A United Kingdom place carries its part in the gazetteer (`part:` in `sources/places.yaml`): Great Britain, Northern Ireland, or a territory abroad such as Hong Kong. The line writes the part in place of "United Kingdom". A part that is itself a listed place (Hong Kong) is not written twice. An entry that concerns the United Kingdom but has no United Kingdom place keeps "United Kingdom". Code: `_uk_parts`.
- Nation codes. A nation's tag is its ISO 3166-1 alpha-2 code of 1974, in lower case. These short forms are used instead: `drv`, `rvn`, `ussr`, `prc`, `dprk`, `uar`, `uk`. Each half of a divided state has the short form of its own name: `rok` and `dprk`, `rvn` and `drv`, `roc` and `prc`. West Germany is `de` and East Germany `ddr`. A state gone before 1974 has a three-letter code.
- A state whose name changed keeps one code for the whole span, its code of 1974 (Cambodia `kh`, Ceylon `lk`). The Congo of Léopoldville is `zr`. The Socialist Republic of Vietnam is `srv`. The Federation of South Arabia is `fsa`. Codes the standard dropped later are kept as they were in 1974. Norway's `no` is quoted in YAML. A polity's label on the visibility pages is its code in capitals. The table: `tools/places/recode.py`, `TABLE`; `notes/proposals/nation-codes.md`.
- The American States keep their postal codes, with no prefix. `check` warns on a place tag that nothing in the entry supports. `patch-check` prints each added place tag with its name.

## Maps

- Where the maps of Indochina and China stand is set out in `notes/guide/indochina-maps.md` ("The span", "In the calendar's pages", "On the threads' pages", "The page of the two maps") and `notes/guide/china-map.md` (the provinces of 1966, the counties of 1964, the later unit shown where a county cannot be traced to 1964, the Republic of China's units). Code: `tools/bib/maps.py`, `tools/bib/vnmap.py`, `tools/bib/cnmap.py`.
- A pin reads every layer the map has, ticked or not: `notes/guide/indochina-maps.md`, "The pin". Code: `vnmap.py` STYLE 9 and `vnmap.js`.

## Thread pages

- The order of the threads, in their lists and in a day's entries: the United States' threads, then the world's, a nation under its region (the owner, Jan. 1, 2027). The title a thread is filed by ("Africa: Ghana", "U.S.: Defense") stands in light grey brackets beside its name on the lists of threads (`threads.html`, `cal.html` and the list on each calendar page), and on a line under the title of its own page. It is not shown in the navigator or in an entry. Code: `build.sort_title`, `check.thread_key`; the regions: `tools/threads/regions.py`.
- The filed title's style (approved by the owner, Jan. 1, 2027): the name's own weight, so that it reads as a title, in a grey lighter than `--muted` (`opacity:.7`), to set off the weight; under a page's title, the titles' typeface at 1rem. Departures from the site's rules (S18), and why: the lighter grey, since `--muted` in bold stood out as much as the name; `p.srt`, since no rule set a line directly under a title. Code: `calsplit.SRT`.
- A subthread whose name stands by itself is shown without its parent's: "NSA at home", "Counterintelligence programs" (`whole:` in `th.yaml`). One that would be unclear keeps it: "Domestic intelligence: Informants" (the owner, Jan. 1, 2027).
- A parent thread's page lists only its own entries. Code: `tools/bib/threads.py` STYLE 1 and 9.
- At its head the parent's page names every thread under it that has a page. Each is linked, with its count and the span of its dates. A subthread is named after the page's thread ("Split with Moscow: Polemic" on the page of "China: Foreign affairs").
- Where the two numbers differ, a count gives both: the thread's own entries, and the entries of the thread and every thread under it, each entry counted once.
- A parent with no entries of its own has a page with its statement and its subthreads only. It has no map. The calendar's index gives it no "All entries" link.
- An old link to an entry or a day that a thread's page no longer lists goes to the calendar: the entry by its permalink, the day to `cal.html`. Code: `threads.py` STYLE 10.

## The calendar's contents

- A link in the calendar's contents (the grid of years, months and days on each calendar page, the index and the Outline drawer) to the year, month or day that comes first on its page goes to the top of that page, with no anchor. A link to any other year, month or day goes to its heading (the owner, Dec. 16, 2026). The README's links to the calendar's pages already go to each page's top. Code: `tools/bib/contents.py` STYLE 9, `tops()`, `to_top()`.
- Not changed: the top bar's breadcrumb still sends a year to its first entry and a month to its heading, even where that year or month comes first on the page (the owner's ruling of Nov. 18, 2026, on the top bar's year). The owner's words of Dec. 16 speak of links "from a navigation tool", and the breadcrumb is one. Whether it should also go to the page's top is a question for the owner (`work/questions.md`).

## Read marks and the permalink

- Only calendar entries carry a read mark. Code: `tools/bib/readmarks.py` (STYLE), `readmarks.js`, `readmarks.css`.
- An entry's version is a hash of the words the pages show for it: its date, line, note, "Places:" line, and the records behind "To check:". It is made from the entry itself. A work cited in full on one page and short on another counts as the same words. A hidden tag does not change the version.
- An entry is marked read after 2 seconds on screen with six tenths of it, or half the screen, showing. It is also marked read when it leaves the screen at the top after a second on it. There is nothing to click and there are no bulk marks.
- An entry the reader marks unread by hand stays unread until the page is left.
- A count of none is not shown. A count is the number alone. Its tooltip reads, for example, "12 unread, 3 changed since read".
- A count is a link to the first unread entry it counts: the month's first unread entry, the day's, the person's, the thread's (the owner, Dec. 16, 2026). It goes to the entry on the same page where it is there, else to the entry on the page of the person, thread or place the count stands beside, else to the entry's permalink. The count in the "Read" panel is such a link too. Code: `readmarks.js`, `target()`.
- No counts appear in the contents' grid of years and months. The grid of days keeps its counts.
- On import, a mark is taken where this browser has none for the entry, or where the mark is the entry's current version.
- The permalink box is full (■) while an entry is unread and empty (□) once it is read. Code: `readmarks.js`; the box itself is `tools/bib/permalink.py`.

## Long "See" lists

- Where more than six entries follow one, its note folds their links under "59 entries that follow", dotted underlined; a click opens the list in place (Jan. 1, 2027). Departure (S18): `details.seel`, since no rule folded part of a line. Code: `dayorder.py`, `footnotes.py`.

## The top bar

- Each unit of the date stands apart, and is a link to the first entry of its span, on this page or another (the owner, Jan. 1, 2027): "1960 / Nov. / 8 火"; a month in thirds, "1960 / Nov. / 上 / 8 火"; a third in thirds, "1960 / Nov. / 上 / 下 / 8 火". 上 中 下 are the first, middle and last third of what stands before them.
- The month is in its brief form on every page. The day's number is bold; its weekday follows, muted, in one character, without 曜, whose form differs between fonts (the owner, Jan. 1, 2027).
- Nothing is dropped on a narrow screen without the owner's word. If room is short, the spaces about the strokes are made tighter first. The owner's phone: `calendar-contents.md`, "The test widths".
- Code: `templates/list.html` (updateCrumb), `build.headings`, `calsplit.py` STYLE 17.

## Datelines

- A dateline drops a leading "the" from its place ("LBJ Ranch", "Plain of Jars"). The gazetteer keeps the article, so running text, the "Places:" line and the place pages keep it. Code: `tools/bib/dateline.py` STYLE 3, `_bare`.
- The rest of the dateline: `notes/guide/entries.md`, "The dateline".
- The one-page reader is retired (the owner, Dec. 19, 2026): `series.html`, which the deploy copies to `index.html`, is the front page alone (`build.front_page`: the lede, each list and calendar page, Names, Threads, Works, Elections, Indicators, the Executive, the two maps, the ebooks, each linked to its own page), not the whole series on one page. `build_series` stays in the code, unused.
