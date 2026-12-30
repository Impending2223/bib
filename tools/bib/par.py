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
 6. A worker killed (the machine out of memory) stops the build with an error; a Pool alone would wait for it for ever.
"""
import gc
import multiprocessing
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


def _start(work):
    global _IN, _WORK
    _IN, _WORK = True, work


class _Pool(multiprocessing.pool.Pool):
    """A Pool that keeps every worker it starts in `started`: a renewed one may come and be killed between two looks."""

    def __init__(self, *a, **k):
        self.started = []

        def process(ctx, *args, **kw):
            p = ctx.Process(*args, **kw)
            self.started.append(p)
            return p
        self.Process = process
        super().__init__(*a, **k)


def _come(pool, it):
    """The results as they come; an error once a worker has been killed (STYLE 6)."""
    while True:
        try:
            yield it.next(timeout=5)
        except StopIteration:
            return
        except multiprocessing.TimeoutError:
            for p in list(pool.started):
                if p._popen is not None and p.exitcode not in (None, 0):
                    raise RuntimeError(f"par: a worker was killed (exit code {p.exitcode}): the machine was most likely "
                                       "out of memory (BIB_JOBS=2 needs less)") from None


def _some(r):
    fn, items = _WORK
    return [fn(x) for x in items[r[0]:r[1]]]


def each(fn, items, chunk=1, renew=RENEW):
    """STYLE 1, each result as soon as it and those before it are ready. chunk: so many neighbouring items a task (many
    small ones). renew: the workers in each one's place, one after another (STYLE 5); None: one, to the end."""
    items = list(items)
    n = min(jobs(), (len(items) + chunk - 1) // chunk)
    if n <= 1:
        yield from map(fn, items)
        return
    tasks = [(i, i + chunk) for i in range(0, len(items), chunk)]
    share = renew and -(-len(tasks) // (n * renew))
    gc.collect()
    gc.freeze()                    # the workers' collector leaves what they share alone: its pages stay shared
    try:                           # the work is handed to each worker at its fork, not sent
        with _Pool(n, _start, ((fn, items),), share, multiprocessing.get_context("fork")) as pool:
            for xs in _come(pool, pool.imap(_some, tasks)):
                yield from xs
    finally:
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
