# A "read" mark on each entry, kept in the browser

The owner, Dec. 6, 2026: "Could we have a "read" flag on the entries, keyed to the version, pushed and updated somewhere in the browser's user storage? How hard would that be? What's the best/standard practice here?"

## The standard practice

This is the "Viewed" box on each file of a GitHub pull request. You tick it; the file folds away; if the file changes after you ticked it, the box clears itself and the file is marked "changed since last viewed". Feed readers keep read and unread the same way. The mark is stored on the reader's side, against a version of the item, and a new version clears it.

In a browser the standard tools are:
- **IndexedDB**, the browser's built-in database, for this size of data. The site has about 80,000 entries; a mark for each (its id and an 8-character version) is a few megabytes. That is near the limit of the simpler store, localStorage (about 5 MB a site, shared with the visibility panel's settings), so localStorage is the wrong place for it.
- **idb-keyval**, a very small, widely used library that makes IndexedDB as simple to use as localStorage (get, set, many at once). We would use it as it is, not write our own.
- **navigator.storage.persist()**, the standard request that the browser not clear the site's storage when the disk runs low. Without it a browser may drop the marks.

The site already does a small version of this: the visibility panel keeps its choices in localStorage, with every read and write guarded so the page works when storage is blocked (`tools/bib/vispage.py`, item 6). The read marks would follow the same pattern and the same way of shipping a script (a file named by its content's hash, written once a build).

## What "the version" should be

Each entry already has a version, the `rev` that `./bib show` prints: a hash of the whole entry. It changes when anything in the entry changes, a hidden tag included. For a reader that is too much: an entry would show as changed when nothing they can see has changed. So the build would print, on each entry, a short hash of what the page shows for it (its date, its line and its note as rendered). A changed word, a new cite or a new "Check" clears the mark; a changed hidden tag does not.

## What the reader would see

- A small "read" box on each entry. Ticked, the entry is marked read at the version shown.
- An entry that has changed since it was marked shows "changed since read".
- On the page, a count: read, unread, changed. A choice to hide the read entries, and to mark a whole day read.
- An entry marked read is not hidden unless the reader asks.

All of this in the site's existing style: the visibility panel's controls and type, no new look. The departures, each with its reason, are listed when the work is shown.

## Other devices

Browser storage stays in one browser on one device. The standard way to carry it to another is a file: "Export my marks" saves a small file, "Import" reads it on the other device. That is simple and needs no server. Keeping marks in step across devices automatically needs a server and an account, which a GitHub Pages site does not have; I would not build that.

An option for later: to show what changed (not only that it changed), the browser could keep the text it showed when the entry was marked read and show the difference beside the new text. IndexedDB has room for it. Not in the first version.

## How hard

Moderate, and mostly code, not reading:
- the build: one short hash per entry, printed as an attribute on the entry (`build.py`); a few bytes a line, within the page budget (`./bib pages` to confirm);
- one script and one small style sheet, shipped as the visibility panel's are; idb-keyval included as a file;
- the reader page (`series.html`) loads days as they are opened (`tools/bib/lazydays.py`), so the script must mark entries that arrive after the page loads;
- tests for the hash (a hidden change does not change it; a shown change does).

One agent, one sitting; then a preview for you before it goes to the site.

## In the queue

Layout and design work comes before token-heavy work in the queue (the owner, Nov. 16), so this goes ahead of the reading once the pause ends. The default taken where you have not ruled: the version is what the page shows, not the whole entry; export and import, not automatic sync.
