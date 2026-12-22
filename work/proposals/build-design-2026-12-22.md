# Making the site's pages: what to change

For the owner, Dec. 22, 2026. Nothing here has been built. The question: does it make sense to make every footnote and citation form afresh at every build?

## The answer

Working them out from the entries is right. Making the whole site afresh, one page at a time on one processor, and for changes that touch no page, is not. The footnotes are a small part of it.

- Every footnote and citation form in the calendar (83,706 entries), made once: 27 seconds. Finding each work's first citation on each page: 17 to 27 seconds more. The build on GitHub takes 57 minutes, and a publication 67 (the run of Dec. 22, 15:54 UTC).
- Footnotes should not be stored with the entries. Whether a citation is long, short or "*Id*." depends on the entries before it on the page. A change to one entry can change another's footnote, and a stored one would then be wrong with nothing to show it.

## What to do, in order

1. **Do not rebuild the site for a merge that changes only rules, the queue, the archive, the guides or `CLAUDE.md`.** Of the last 48 merges (from Nov. 28), 14 were of this kind. A few lines in `.github/workflows/pages.yml`. No page is made from those files, so far as a search of the code shows. To confirm before it goes in.
2. **Make two runs on the same data give the same pages.** They do not now. All 9 calendar pages compared differed, and in one thing only: New York City has two place records (`nyc` and `new-york-city`), so two Places pages, and entries that carry both print the two links in a chance order. The fix is a fixed order, and one record in place of two. Until then no change to the build can be proved harmless by comparing pages.
3. **Look up a date's page once, not hundreds of thousands of times, and make pages on all four processors.** Eight calendar pages took 127 seconds as now, 37 on four processors, 27 with the date lookup as well. The lookup changed no byte of the eight pages. 160 of the 367 places took 86 seconds on one processor and 30 on four, with the same pages.
4. **Make each entry's footnotes once in a build**, where Names and Places now make them again. A smaller saving, not measured by itself.

## What it would save

An estimate, not a measurement: the build from 57 minutes to about 20 to 25, and a publication from 67 to about 30 to 35. It assumes that Names and Threads gain as Places did, and that GitHub's machine has four processors, as this one has. The writing of the finished calendar pages (about 7 minutes) and the ebooks (about 3) were not tried.

## What it would cost, and the risk

One Opus job of about two to three hours, most of it two full builds, the old way and the new, compared file by file. The risk is that a page made on one processor needs something recorded while another page was made on a different one (the links' map, the contents, the read marks). The comparison would show it. Memory is no obstacle: 10 GB of 15 stayed free.

## What not to do now

Keep finished pages from one build to the next and remake only those a change touches. It could save the most after a small change. But any change to the site's code would mean remaking everything, and 18 of the last 28 merges that changed entries or code changed the code. Merges that change entries also change many: half of them touched 44 or more of the calendar's 138 month files. The risk is the worst kind, an old page left standing with no error. Look at it again if the first four steps are not enough.

## "Faster checks"

The queue's item stays a separate job, after this one. The check takes about 5 minutes of a publication. It may gain from the same two methods, but this has not been measured. A check of only what a branch changed suits work on a branch; a publication still needs the whole check.
