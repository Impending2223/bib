# Making the site's pages: what to change

For the owner, Dec. 22, 2026; rewritten the same day on the owner's second message. The owner approved it that afternoon, with the bar of marks kept. Built that evening but for step 4: see "What was built", at the end.

## The answer

Make each work's two citation forms once, make each entry once, and let the reader's browser do what depends on the page: which citation of a work is the first, and which characters have already been shown. An entry then reads the same on every page, and one copy serves them all.

- **The forms are made afresh now**, at every appearance and not only at every build: 102,231 times for the 18,349 entries on 62 Places pages. Making both forms of all 6,512 works once takes a tenth of a second. So they need no store kept from one build to the next: made once at the start of each build, they are never out of date.
- **Each entry is made afresh for every page that shows it.** Places alone shows 219,928 entries, from about 82,000 different ones; the calendar, Names and Threads make them again. The first-on-the-page rules are the main reason one copy cannot serve.
- A trial of Places with each entry made once, and no record of firsts for each page: 139 seconds for all its pages, against about 316 the present way (worked out from a sample). Nearly all of the 139 went on entries that Threads, Names and the calendar could then use.

## A correction

The first version said that footnotes cannot be kept with an entry because a citation may be long, short or "*Id*." by what comes before it on the page. That is wrong for "*Id*.": it looks only to the entry's own footnotes. Only the long form, a statute's first citation, a Chinese paper's, and the characters depend on the page. Those are what the browser would settle.

## What to do, in order

1. Do not rebuild the site for a merge that changes only rules, the queue, the archive, the guides or `CLAUDE.md`: 14 of the last 48 merges.
2. Give New York City one place record in place of two, and a fixed order, so that two runs on the same data give the same pages and a change can be proved by comparing them.
3. Make each work's long and short form once a build.
4. Move the firsts to the browser. Each entry carries the short form and its page number; the page carries one list of the long forms of the works it cites; a small script puts in the long form at the first citation, and hides characters already shown.
5. Make each entry once a build, and place that copy on every page.
6. Look up a date's page once, and use all four processors.
7. Mend the other repeated searches the timing shows: the tables put into calendar pages, about 6 seconds a page.

## What it would save

An estimate, not a measurement: the build from 57 minutes to about 12 to 18, and a publication from 67 to about 22 to 28. Of the rest of a publication, the tests, the check and the upload take about 10 minutes. The writing of the finished calendar pages (about 7 minutes) and the ebooks (about 3) are the largest parts not yet looked into. Finding the firsts at the build costs about a minute by itself; the larger saving is from making each entry once.

Keeping finished entries from one build to the next also becomes sound once an entry no longer depends on its page. By this estimate it would save only a minute or two more, so it can wait.

## What the browser's part changes for a reader

- With scripts off, every citation shows its short form, linked to the work's card, and characters show every time.
- The script must run before the page is shown, or lines will move as long forms go in. The largest pages are 9 MB, and the time on a phone has to be tried.
- The ebooks run no scripts, so the build goes on settling the firsts for them.
- `patches.html` could use the same script for its long and short forms.

## The bar of marks for highlights

It stays as it is (the owner, Dec. 22). The build works out no positions for it: the reader's browser measures the page when a thread is lit, and again whenever the page changes size (`tools/bib/calsplit.py`, STYLE 8 and the end of `SCRIPT`). So no step changes on its account. To test with step 4: with a thread lit, the marks stand at their entries, and a click goes to the right one, after the long forms are in.

## Cost and risk

About three to five hours of an Opus session, much of it in full builds, the old way and the new, compared. Step 4 changes the pages on purpose, so it cannot be proved by comparing files: the pages would be opened in a browser and their text compared with the old ones. The steps can go in one at a time.

## "Faster checks"

The queue's item stays a separate job, after this one. The check takes about 5 minutes of a publication.

## What was built

Steps 1, 2, 3, 5, 6 and 7 are done, on `claude/build-design`. Step 4, the browser's part, is left out, by the owner's word that evening.

- **Why step 4 is left out.** With the other steps done, it has little left to save. The calendar, Threads and Places pages show entries 435,569 times, and only 114,061 of those differ. An entry is now made once for all the pages on which the same of its citations and characters are first, so the firsts cost about 30,000 entries made again, well under a minute of the build. The pages stay as they were, and need no script.
- **The time.** The whole build took 6 minutes 49 seconds on a machine with four processors, against about 35 minutes for the old code there. The old code took 57 on the publishing machine, so the build there may take 11 to 14; the first publication will show.
- **The proof.** Of the 1,846 files a build writes, 1,836 are the same as the old code's, byte for byte, in runs with different `PYTHONHASHSEED`. The other 10 (eight feeds, their list, the calendar's ebook) differ only in the time of building they carry.
- **Step 1.** The old build, watched for the files it opened, read none under `rules/`, `work/`, `archive/`, `notes/guide/` or `.claude/`, nor `CLAUDE.md`.

## The patches page beside the build: two workers, not four (Dec. 22, 2026)

`.github/workflows/pages.yml` makes the patches page beside the build with `--jobs 2`. Four were tried, on the owner's word, in a rehearsal on a machine of four processors and 16 GB: the machine ran out of memory while the Names pages were being made, and the build was killed. With two, the least memory free was 2.9 GB, while the ebooks were being made; the build's main process then held 3.9 GB. Do not raise the number without first making the build smaller. After the patches page prints each version once (#296), the run waits about 3½ minutes for it (run 51242586058, 24 min 28 s in all).
