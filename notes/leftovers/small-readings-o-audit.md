# Small readings, part o: the audit

Audited Dec. 9, 2026 (Opus). Patch `inbox/2026-12-09-small-readings-o.yaml`, corrected in place; `./bib patch-check` 0 errors, 1 warning (the edit sets only `n`: no additive op writes "Made public:" or rewords a Check, so the edit stays). No ledger claims: the patch adds no entry. I made no card and read no page a reader had not read.

## The copies

Pfeiffer III: the Drive scan of vol. III, "Evolution of CIA's Anti-Castro Policies" (408 PDF pages). I read again, on the text layer and the page images: 293 (PDF 305), 287 (PDF 299), 286 (PDF 298), 268 (PDF 280), and the source notes for Part VI n.22 (384), Part VII n.16 (387) and Part VIII nn.1–2 (388). The body is PDF page minus 12 on these pages. I also read 197–99 and the notes 40–41 on them (PDF 206–08; PDF page minus 9 there), which part M's reader read, to weigh the question of the broadcast below.

*Six Crises*: the Drive copy part o read, the 1969 reissue (printed page = PDF page minus 22). I read 353 and 354 on the page images. The copy was deleted after.

## The edit on `cal.1960-10-20.cuba-bay-of-pigs`

The line holds on 353–54. Kennedy's statement and the headlines are on 353; the call through Seaton on the security line is at the foot of 353 and on 354; Seaton's answer "in half an hour" is on 354. The cite form is right: one card, `w.nixon-six-crises` (`./bib works list` and a grep of `works/` find no other card for the book), and "Made public: [[w.card]], pages (year)" is the tree's form.

"Made public: ... (1962)" holds. The note on 354 says the White House statement came "after the publication of the first edition", and Nixon's statement of Mar. 21, printed there, answers it by defending "the statements in my book". So the first edition already held the account, and it came out before Mar. 20, 1962.

Changes I made:
- Took out `kind: expand`. The edit changes no word of the line; `kind` is for an edit of `c` (R22), and "expand" says the line was rewritten from the record, which it was not.
- Corrected the old Check, which the edit carried unchanged: it said the White House denied the briefing "touched on Cuba". The note on 354 says the White House denied that the briefing covered any United States operation relating to Cuba, and the same note says Kennedy was briefed on Cuba. The Check now gives the page's terms, with its pinpoint (354 n.), and the edit lists the old sentence in `settles:`. The tree's `cal.1962-03-20.cuba-bay-of-pigs` already words it the page's way.
- Kept the reader's new Check on the first printing's pages: it is accurate.
- Refreshed the base: still 8d36d401. Part K has not merged.

What the merger must do: part K's patch edits the same entry's gloss on the same base, and adds a `cite` of Pfeiffer III, 271 to its note. If K merges first, this edit's `n` meets K's cite in the note. Join them (notemerge): K's Pfeiffer cite goes in the run of works read, after Six Crises, and nothing of this edit is lost. K's gloss is a different field and does not conflict.

What waits: the first edition is on the Drive. The owner's Drive holds a second copy, "Six Crises (Richard Milhous Nixon)" (`1ILF4kEm4rZdVVC4lpvnTvV0HSpjO_6D5`, 47 MB, 488 PDF pages; a twin of the same size is `1VmW9myq2pWLUHzbarTl9QaPWenRfpqJI`). Its title page reads 1962, Doubleday, and its copyright page Library of Congress Catalog Card Number 62-8074, "Copyright © 1962". The book-check file names only the reissue. I looked only at the front matter, to tell which copy it is. Its pp. 353–54, read against the Check "the pages of the first printing of 1962", wait for a Sonnet reader and then an audit; whether it is the first printing or a later 1962 printing is also on that copy's pages.

## The items the reader passed over

The reader took nothing out under R18, and entered nothing new. I checked each ground.

- **Castro's broadcast** (293, 293 n.1). The page and the note give no day; the page says only "his famous TV broadcast on the Bay of Pigs". Part K's entry `cal.1961.cuba-bay-of-pigs-2` holds it, dated 1961 with a Check on the day. That is right under R15a: no ground is needed, because the item is in. The sources for the day cannot be had here, and so are leads, not grounds: *Playa Girón*, I, 436, and Halperin, *The Rise and Decline of Fidel Castro* (1972), 89.
- **Roa's charge** (293 n.*, 293 n.2). No day or place on the page or in the note. Part K's `cal.1961.cuba-bay-of-pigs` holds it, dated 1961 with a Check. The source for the day, *Playa Girón*, III, 387, is a lead.
- **The leads of 268 n.22.** I read note 22 on 384: it lists the Prop Notes and "MR's from Robert W. Andrews, 23 and 26 Sep and 4 Oct 60, sub: William Jackson Powell", and nothing more. Pfeiffer's text (265–68) does not name Powell. The reader's ground, "no entry can be written", is not an R18 ground. But the memoranda are not events Pfeiffer treats: they are records he cites for the García Kohly passage, so they are witnesses (R35) and go into "To check:" on the entry they bear on (R31). The reader left them for the merger; I added them by a `to-check` op to K's pending `cal.1960-09-26.cuba-bay-of-pigs`, whose dates they bracket. The op waits in `inbox/deferred.yaml` until K's entry lands. Whether each memorandum is an entry of its own waits on a reader of the records themselves: they are CIA files, not on the Drive. The Prop Notes of Oct. 11 and 17 are already in To check on K's `cal.1960-07-11.cuba-bay-of-pigs`.
- **Drain's letter of Jan. 24, 1976, and Pfeiffer's of Jan. 22** (note 16, 387). The reader's ground holds. The letters are of 1976, outside R1's span (they are not on the primaries), which is an R18 ground for entering them as events. I confirmed on the image that the call "16" is not legible. It falls between note 15 (286) and note 17 (288), on the struck-out strip at the head of 287, which speaks of the Chief of Operations' comment on the "attempt" on Guevara. As witnesses, though, the letters belong in To check of the entry they bear on (R35, R31). I added them by a `to-check` op to K's pending `cal.1961-02-28.cuba-bay-of-pigs` (Drain's note "CI and D watch ..."), cited as "287 n.16".

## K's broadcast and M's `cal.1961-04-23.cuba-bay-of-pigs`: are they one?

I decided on the pages readers have read: 198, 198 n.40, 199 and 199 n.41 (part M's reader); 293 and 293 n.1 (parts K and o). On those pages:
- On 198 Pfeiffer quotes Castro's television appearance of Apr. 23, 1961, from *Playa Girón*, I, 405 (n.40).
- On 199, in the next sentence, Pfeiffer tells of Castro's two-week alert over the change of administrations, citing "Ibid., 436" (n.41).
- On 293 Pfeiffer quotes the broadcast, in which Castro says Cuba mobilized and waited for the inauguration, citing *Playa Girón*, I, 436 (n.1).

So the same page, I, 436, stands behind the words on 293 and behind the alert told right after the Apr. 23 broadcast. That makes one broadcast likely. But no page read says the words on I, 436 are from the appearance of Apr. 23: the volume may print other speeches between 405 and 436. They are not settled as one, and no combine is to be done yet. I added a Check to K's entry by a `check` op that sets this out, so the question is not lost.

What waits, for a Sonnet reader first:
- The text of Castro's appearance of Apr. 23, 1961: an archived copy of the LANIC Castro Speech Database's file for that day is at `http://web.archive.org/web/20230808042047/http://lanic.utexas.edu/project/castro/db/1961/19610423.html` (I checked only that the address answers; I did not read it). If the words on Pfeiffer's 293 are in it, the two entries are one: combine K's into M's (`./bib combine cal.1961-04-23.cuba-bay-of-pigs cal.1961.cuba-bay-of-pigs-2`), K's words joining M's line.
- *Playa Girón: derrota del imperialismo* (card `w.playa-giron`), I, 405–36 and III, 387. Not on the Drive: I searched titles for Playa, Girón, Giron, Derrota and the full text for "Playa Girón". Not on archive.org (searched by title and words). Part o's reader found no copy online either.
- Halperin, *The Rise and Decline of Fidel Castro* (1972), 89. Not on the Drive (title searches for Halperin and "Rise and Decline"). On archive.org only as a lending copy (`risedeclineoffid0000halp`, access restricted), which cannot be read here. No card; I made none.
- Roa's charge: *Playa Girón*, III, 387, or Roa's speeches to the United Nations General Assembly's First Committee in April 1961, which part o's reader found named in web searches but did not read.

## For the merger, on part K's entries (not in this patch)

K's broadcast entry is dated '1961' with no position. Pfeiffer's 293 calls it a broadcast "on the Bay of Pigs", so it came after the landing of Apr. 17, 1961 (R25a, the approximate date): `when: '1961, after the Bay of Pigs'` with its `at:`, unless the entry is combined into M's first.

## R59, gone through

No item passed over on a ground R18 does not give. No new entry, so no duplicate. Pinpoints are printed pages, notes as "n.". "Made public: 1962" is the year of the work cited, borne out by its own note. No name or tag changes. The span: the 1976 letters are outside it, as events; their place in To check is as witnesses.
