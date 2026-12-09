# The read marks: a preview

Dec. 9, 2026. For the owner. This follows `notes/proposals/read-flags.md` and its corrected section. The defaults taken are in `notes/owner-rulings.md`, ruling 144.

## Where to look

The pages are in `notes/proposals/read-flags-preview/`:

- `cal1961Q2.html`: one part of the calendar, April to June 1961.
- `cal.html`: the calendar's contents page.
- `names.html` and `names-jiangq-johnsonj.html`: the Names index and one Names page.
- `threads.html` and `threads-cuba-bay-of-pigs.html`: the threads' index and one thread's page.
- `places-alabama.html`: one place page.

Open the folder through a small web server, as the place-pages preview did: `npx http-server notes/proposals/read-flags-preview`, then open the address it prints. Opened straight from the disk, the pages read, but the counts may not show and the marks may not be kept.

The folder is 22 MB. It holds the pages, their styles and scripts, and the file of every entry's id and version (`read/marks-901fa34857.json`, 6.3 MB, about 1 MB as sent). It leaves out the map's relief and climate layers.

Links from the preview to pages outside it do not work in the folder. They will on the site.

The marks you make in the preview are kept by your browser for the preview's address only. They are not the site's marks and do not carry over.

## What you will see

There is nothing to click to mark an entry read. An entry counts as read when it has stayed on the screen for two seconds, taking most of the screen or most of the entry. It also counts as read when you scroll past it after it has been on the screen for one second.

A small grey number stands after each heading: the year, the month, the day, and the days between the months. It is the count of entries under that heading not yet read. When all are read, the number goes.

The same numbers stand in the contents page's grid, beside each year and month, and in each part's list of days.

On the Names, Threads and Places pages, each person, thread and place has its count, and so does each letter and group heading. The counts on the indexes are of the calendar's entries that person, thread or place leads to.

An entry read on one page counts as read on every page that shows it. Read the calendar's entries on Jiang Qing, and her count on the Names index goes down.

An entry whose words have changed since you read it shows a small line, "Changed since read", above it, and counts as unread again. Changes to hidden tags do not count as a change. Only what the page shows does.

Point at a read entry, or tap it on a phone, and a "Mark unread" button shows in its lower right corner, left of the visibility box. Pressed, the entry is unread again and stays so while you are on that page.

Under the visibility panel, or under the title where a page has none, a box headed "Read" gives the count unread on that page. Its two buttons, Export and Import, save your marks to a file and load them back, for another browser or a backup. Nothing is sent to a server.

If the browser will not keep the marks (a private window, or storage turned off), the box says so. The marks then last until the page is closed.

Only the calendar's entries are marked. The bibliographies, the works and the names' own entries are not.

## Numbers

- 74,069 calendar entries, each with its version.
- 6,233 calendar headings with counts.
- 6,289 persons, 371 threads and 339 places with counts on their indexes.
- The added marks make a page about 1 percent larger.
- The April–June 1961 part loads in about two seconds with the counts in place.

## The page budget

`./bib pages` reports 21 pages over the budget. Each was over before this change: the calendar's 1960 parts, `names-zhouenlai`, `names-e`, `places-washington-1960` and others. The added marks make up about 1 percent of each. Splitting them is the page budget's own work (`./bib pages --plan`), not done here.

## Departures from the existing style and layout

1. The count after each heading and index link. It is new. It takes the style of the counts in the visibility panel (`.vis .vt .vn`: the sans face, grey, small). The reason: the counts asked for, in the least new style.
2. The counts in the contents page's grid of years and months and in the lists of days. Same style as 1. The reason: the owner asked for counts at every year, month and day.
3. The line "Changed since read" above a changed entry. It takes the style of the line marking an entry not yet read in the visibility panel (`li.vny::before`: small grey capitals). The reason: to show which entries changed.
4. The "Mark unread" button in the corner of a read entry, shown on pointing, tapping or focus. It takes the style of the visibility panel's "Hide" link (`.vis .vcol`: the sans face, the link color), with the page's background behind it so it reads over the text. The reason: the owner asked for no bulk buttons, so the one undo is per entry.
5. The "Read" box. It is built from the visibility panel's own parts: its heading, its summary line, its "Defaults" buttons for Export and Import, and its note line. One new rule lets the summary line take the free width beside the buttons (`.rd .vfoot .vsum{flex:1}`). The box sits under the visibility panel, or under the title and opening lines where a page has no panel. Those pages now load the visibility panel's style sheet for it. The reason: a place for the count of the page and for Export and Import.
6. Headings that had no short form for the bar at the top now carry one. Nothing changes on the screen. The reason: so the count does not show in the bar's heading.
7. Hidden marks in the pages: each calendar entry carries its version, each index link the group it counts, and each link to another part's year the year's address. Nothing changes on the screen. The reason: the script reads them to count.
8. New files on the site, in `read/`: the file of ids and versions, a small file naming the current one, the script, its style sheet, and the storage library (idb-keyval 6.2.1, kept in `tools/bib/vendor/`). The reason: the marks are kept in the browser, and the script must know each entry's current version.

## Added Dec. 8, evening: the owner's two requests

The owner asked to see the two ways of mending the counts that ran into the month names in the contents' grid, and asked that the permalink box show what is read: "could we indicate which entries have been "read" or not by changing the permalink icon from an empty box (read) to a full box (unread)?"

- The permalink box is now full (■) while an entry is unread and empty (□) once it is read. It changes as you read, and back when you mark an entry unread. This is departure 9: the box's character changes with the mark; its size, place and link are as before.
- Alternative A (`cal1961Q2-a.html`, `cal-a.html`): no counts in the grid of years and months. The counts stay on the headings and in the grid of days.
- Alternative B (`cal1961Q2-b.html`, `cal-b.html`): the count stands on its own line under each year and month in that grid. Each row of the grid is taller. This is one rule more (departure 10).
