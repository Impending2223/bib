"""Work shared out over the machine's processors (the owner, Dec. 22, 2026: the build's design, step 6).

STYLE
 1. spread(fn, items): [fn(x) for x in items], in the items' order (each(): one at a time as they come), over forked processes, which start with everything
    this one has read and made (nothing is sent to them but the item's index). What fn returns is sent back; what it
    changes in memory is the worker's own and is lost, so fn returns all that is wanted.
 2. One process where there is one processor or one item, in a worker already, where the platform cannot fork, or with
    BIB_JOBS=1; BIB_JOBS gives another number. The results are the same.
 3. An error in a worker is raised here.
 4. Packed: a dict of finished pages, each kept compressed until it is taken: the Names pages, 800 MB of them, made one
    process of 7.5 GB, and the build was killed for want of memory (Dec. 24, 2026). Hand a worker the page's name, and
    let it take the page itself.
 5. A worker is renewed: it does a share of the tasks (a sixth of its part) and goes, and another is forked. What the
    workers share with this process is copied into each as it is used, a gigabyte a worker over a long stage; a new one
    starts with none of it (Dec. 25, 2026: GitHub's machine was lost for want of memory in the Names pages). Not so for
    a short stage whose workers keep what they work out for the next item (renew=None: check.py's).
 6. A worker killed (the machine out of memory) stops the build with an error: its pipe closes before it is done.
 7. No threads. multiprocessing's Pool renews its workers from a thread of its own, and a process forked while another
    thread holds a lock starts with that lock held for good: the likeliest cause of two each() at once that stopped for
    ever (Dec. 30, 2026; not seen again in 4,500 tries). Here the process that takes the results forks the workers, as
    it comes for the next; each worker takes the number of its next task from a counter they share and sends what it
    makes down a pipe of its own.
"""
import gc
import multiprocessing
import multiprocessing.connection
import multiprocessing.pool
import os
import zlib

_WORK = None          # (fn, items) for the workers forked
_IN = False           # this process is a worker
RENEW = 6             # STYLE 5: the workers forked, one after another, in each one's place


def jobs():
    if _IN or "fork" not in multiprocessing.get_all_start_methods():
        return 1
    try:
        return max(1, int(os.environ.get("BIB_JOBS") or 0) or len(os.sched_getaffinity(0)))
    except (AttributeError, ValueError):
        return os.cpu_count() or 1


_ENDS = set()         # this process's ends of its workers' pipes: a worker closes the copies it is forked with


def _worker(send, count, tasks, share):
    """A worker: up to `share` tasks (None: to the end), each (its number, whether it was done, what it made or the error)."""
    for c in _ENDS:
        c.close()
    fn, items = _WORK
    while share is None or share > 0:
        with count.get_lock():
            i = count.value
            count.value += 1
        if i >= len(tasks):
            break
        try:
            made = (i, True, [fn(x) for x in items[tasks[i][0]:tasks[i][1]]])
        except Exception as err:
            made = (i, False, multiprocessing.pool.ExceptionWithTraceback(err, err.__traceback__))
        try:
            send.send(made)
        except BrokenPipeError:                # no one is there to take it
            break
        except Exception as err:               # what fn made, or its error, cannot be sent
            send.send((i, False, RuntimeError(f"par: {type(err).__name__}: {err}")))
        share = share and share - 1
    send.close()


def _fork(ctx, work, *args):
    """(our end of its pipe, the worker): forked with the work, and told it is a worker, by what it starts with."""
    global _IN, _WORK
    take, send = ctx.Pipe(duplex=False)
    _ENDS.add(take)
    was = _IN, _WORK
    _IN, _WORK = True, work
    try:
        p = ctx.Process(target=_worker, args=(send, *args), daemon=True)
        p.start()
    finally:
        _IN, _WORK = was
    send.close()                               # the worker's alone now: it closes when the worker goes, however it goes
    return take, p


def each(fn, items, chunk=1, renew=RENEW):
    """STYLE 1, each result as soon as it and those before it are ready. chunk: so many neighbouring items a task (many
    small ones). renew: the workers in each one's place, one after another (STYLE 5); None: one, to the end."""
    items = list(items)
    n = min(jobs(), (len(items) + chunk - 1) // chunk)
    if n <= 1:
        yield from map(fn, items)
        return
    tasks = [(i, i + chunk) for i in range(0, len(items), chunk)]
    share = -(-len(tasks) // (n * renew)) if renew else None
    ctx = multiprocessing.get_context("fork")
    count, at_work, ready = ctx.Value("q", 0), {}, {}
    gc.collect()
    gc.freeze()                    # the workers' collector leaves what they share alone: its pages stay shared
    try:                           # the work is handed to each worker at its fork, not sent
        for want in range(len(tasks)):
            while True:
                while len(at_work) < n and count.value < len(tasks):
                    take, p = _fork(ctx, (fn, items), count, tasks, share)
                    at_work[take] = p
                if not at_work and want not in ready:
                    raise RuntimeError(f"par: task {want} was taken and never done: its worker left without a word")
                for take in multiprocessing.connection.wait(list(at_work), 0 if want in ready else None):
                    try:
                        i, done, made = take.recv()
                    except (EOFError, OSError):        # gone: its share done, or killed
                        p = at_work.pop(take)
                        _ENDS.discard(take)
                        take.close()
                        p.join()
                        if p.exitcode:
                            raise RuntimeError(f"par: a worker was killed (exit code {p.exitcode}): the machine was most "
                                               "likely out of memory (BIB_JOBS=2 needs less)") from None
                        continue
                    if not done:
                        raise made
                    ready[i] = made
                if want in ready:
                    break
            yield from ready.pop(want)
    finally:
        for p in at_work.values():
            p.terminate()
        for take, p in at_work.items():
            p.join()
            _ENDS.discard(take)
            take.close()
        gc.unfreeze()


def spread(fn, items, chunk=1):
    return list(each(fn, items, chunk))


class Packed(dict):
    """STYLE 4: {name: text}, the text compressed while it waits. Take a page by its name; items() unpacks one at a time."""

    def __setitem__(self, k, text):
        super().__setitem__(k, zlib.compress(text.encode("utf-8"), 1))

    def __getitem__(self, k):
        return zlib.decompress(super().__getitem__(k)).decode("utf-8")

    def items(self):
        return ((k, self[k]) for k in self)

    def get(self, k, default=None):
        return self[k] if k in self else default

    def values(self):
        return (self[k] for k in self)
