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
