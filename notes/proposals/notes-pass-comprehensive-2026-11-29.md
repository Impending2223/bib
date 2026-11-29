# A comprehensive notes pass, done efficiently

The owner asked on Nov. 29, 2026: "What I want is a more comprehensive notes pass. Do you have a suggestion on how to do that efficiently?" The example was `cal.1960-02-11.china-leadership-3`, whose cite tells of Deng Xiaoping's journey while its line names only Yang Shangkun.

## How large it is

- 19,468 calendar entries have, in their cites, a parenthetical of four words or more. Those parentheticals hold about 739,000 words.
- In nearly all of them (19,156) the parenthetical holds some word the line lacks. Many of these are only a page's own wording for what the line already says, but a script cannot tell those apart from real substance.
- The old pass read about 1,740 entries, 60 to a reader, with the pages open. At that rate the whole calendar would take more than 300 reader runs and as many audits.

## What makes it cheaper

**1. Read the notes, not the books.** The substance in question is already in the tree: the parenthetical is a reader's own record of what the page says. A reader can move it into the line, or make it an entry of its own, from the note alone. The book is opened only where the new line would say more than the note does. This takes out most of the cost of the old pass, which was fetching and reading pages.

**2. A script prepares each entry first.** For each entry the script writes one short row: the line, then each cite's parenthetical, with the words the line lacks marked. The reader reads rows, not whole entries. The script also adds the name tags itself, for every person a cite names and the line does not, so Names and search are right before any reader starts.

**3. Batches by month, not by score.** A reader takes all of a month's entries together, so it sees each day whole. That is how it can tell when a parenthetical is a separate act that needs its own entry (Deng's journey), or the same act as a neighbouring entry (a duplicate). It is also why no cutoff is needed: every entry of the month is read.

**4. Larger runs.** With no pages to read, a reader can take about 400 to 500 entries in a run, not 60. The whole calendar would be about 40 reader runs and 40 audits. The audit checks the reader's changes against the same rows, and opens the book only where the reader did.

**5. Skip what is done.** The 1,740 entries the old pass read are left out, unless the fixed measure now finds more in them.

## The cost, roughly

At about 250,000 to 350,000 tokens a run, 80 runs come to roughly 20 to 28 million tokens. That is about a quarter of what the old method would need for the same entries. A pilot on one month would give the true figure.

## What I would do first

Run a pilot on one month: the script's rows, one Sonnet reader, one Opus audit. That gives the cost per entry and shows whether the rows are enough to work from. Then the rest, month by month, six at a time, as the machine allows.

## What you might decide

- Whether the audit reads every change, or a sample of each batch. A sample would cut the audit cost by half or more. The standing rule now is a full Opus audit.
- Whether this goes ahead of the sequence pass's hand reading, now running, or after it.
