# A shelf for items taken off the queue

## The issue

The owner wants a place for queue items they may come back to later but do not want on the current queue at all. Today there is none. `work/queue.md` has three sections (Running, Next, Waiting on the owner); an item is either in the queue or deleted, with git keeping the deleted line. "Kept" (S8) is not a shelf: it leaves the item in Next and only stops it being raised for 60 days. A shelf changes how the queue is kept, so it needs the owner's word.

## The proposal

- **`work/shelf.md`**, a new file: items taken off the queue on the owner's word, each with its whole line and its pointers. The shelf is not a queue: nothing on it is worked on, counted toward the queue's limit, flagged as stale, pruned or raised.
- **`work/queue.md`**: one line above "Running", not a list item (so it is not counted or dated): "Off the queue: `work/shelf.md`, items shelved on the owner's word."
- **`rules/README.md`**: a row in the map for `work/shelf.md` (who reads it: the session and the owner; who changes it: the session, on the owner's word); in "The queue", a sentence saying that the queue's one line points to the shelf.
- **S6** (`rules/running.md`), one sentence added: "An item goes onto the shelf (`work/shelf.md`) or comes back from it only on the owner's word; the shelf is off the queue, holds each item whole with its pointers, and is never pruned or raised."
- In the same commit: `./bib rules stamp`, then `./bib rules`. Under S16 the change goes to `main` by itself, in its own pull request, ahead of the pull request with the data.
- Which items go on the shelf first is the owner's to say; with none named, the shelf starts empty.

## How it came about

The queue session first offered two forms: a separate file (the one above), or a fourth section, "Shelved", at the foot of `work/queue.md`. The owner answered: "I'm not sure we should have a "shelved" item at the foot of the queue. We might have a single (non-numbered) line with a pointer, but the shelf isn't "inside the one queue"; it's off the queue." The proposal above is the queue session's design after that answer. The owner then asked that it go to the session "Repository workspace reorganization" for its view.

## The answer of the session "Repository workspace reorganization" (Dec. 19, 2026)

How it would address the issue: the same way, a separate file in `work/`, off the queue, with one pointer line in the queue that is not an item. Not in `archive/`, which is for retired material; a shelved item is not retired. A section at the foot of the queue would put it back inside the one queue, which the owner ruled out.

It recommends adopting the proposal with four amendments:

- **(a) A limit.** Add `work/shelf.md` to "Limits" in `rules/README.md` (say 16 KB, like the queue). Past the limit, the session puts the list to the owner to drop items; it never prunes on its own. The owner is the only pruner.
- **(b) Why each item is there.** Each shelved item carries the date it was shelved and the owner's words, or a pointer to them in `rules/owner-words/`, and keeps its "From:" and "Last worked:" as they stood.
- **(c) One editor.** Only the queue session edits `work/shelf.md`, as for the queue. An item brought back goes where the owner puts it, else in its S7 place. A hold on the queue that names a shelved item is lifted or rewritten in the same commit.
- **(d) The S6 sentence reworded:** "An item goes onto the shelf (`work/shelf.md`) or comes back from it only on the owner's word. The shelf is off the queue: it keeps each item whole, with its pointers, the date it was shelved and the owner's words, and the session never prunes it or raises it; past its limit, it is put to the owner."

The rest stands as proposed. One check: `./bib rules` must know the new file, for the limit and for the map, so that it is not reported as unmapped.
