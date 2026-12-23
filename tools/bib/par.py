"""Work shared out over the machine's processors (the owner, Dec. 22, 2026: the build's design, step 6).

STYLE
 1. spread(fn, items): [fn(x) for x in items], in the items' order (each(): one at a time as they come), over forked processes, which start with everything
    this one has read and made (nothing is sent to them but the item's index). What fn returns is sent back; what it
    changes in memory is the worker's own and is lost, so fn returns all that is wanted.
 2. One process where there is one processor or one item, in a worker already, where the platform cannot fork, or with
    BIB_JOBS=1; BIB_JOBS gives another number. The results are the same.
 3. An error in a worker is raised here.
"""
import gc
import multiprocessing
import os

_WORK = None          # (fn, items) for the workers forked
_IN = False           # this process is a worker


def jobs():
    if _IN or "fork" not in multiprocessing.get_all_start_methods():
        return 1
    try:
        return max(1, int(os.environ.get("BIB_JOBS") or 0) or len(os.sched_getaffinity(0)))
    except (AttributeError, ValueError):
        return os.cpu_count() or 1


def _start():
    global _IN
    _IN = True


def _some(r):
    fn, items = _WORK
    return [fn(x) for x in items[r[0]:r[1]]]


def each(fn, items, chunk=1):
    """STYLE 1, each result as soon as it and those before it are ready. chunk: so many neighbouring items a task (many
    small ones)."""
    global _WORK
    items = list(items)
    n = min(jobs(), (len(items) + chunk - 1) // chunk)
    if n <= 1:
        yield from map(fn, items)
        return
    held, _WORK = _WORK, (fn, items)
    gc.collect()
    gc.freeze()                    # the workers' collector leaves what they share alone: its pages stay shared
    try:
        with multiprocessing.get_context("fork").Pool(n, _start) as pool:
            _WORK = held           # the workers have it
            for xs in pool.imap(_some, [(i, i + chunk) for i in range(0, len(items), chunk)]):
                yield from xs
    finally:
        gc.unfreeze()
        _WORK = held


def spread(fn, items, chunk=1):
    return list(each(fn, items, chunk))
