"""par.py, STYLE 5 and 6: the workers renewed as the work goes on, and a worker killed an error, not a wait for ever."""
import os
import time

import pytest

from bib import par


@pytest.fixture(autouse=True)
def two(monkeypatch):
    monkeypatch.setenv("BIB_JOBS", "2")


def test_the_results_in_order_from_more_workers_than_jobs():
    got = par.spread(lambda x: (time.sleep(.002), x * x, os.getpid()), range(120), 2)
    assert [g[1] for g in got] == [x * x for x in range(120)]
    pids = {g[2] for g in got}
    assert os.getpid() not in pids and len(pids) > 2


def test_workers_kept_to_the_end():
    """renew=None (check.py's): no more workers than jobs, so what each works out serves its next item."""
    got = par.each(lambda x: (time.sleep(.002), x, os.getpid()), range(60), renew=None)
    got = list(got)
    assert [g[1] for g in got] == list(range(60)) and len({g[2] for g in got}) <= 2


def test_two_at_once_keep_their_own_work():
    a, b = par.each(lambda x: x + 1, range(40)), par.each(lambda x: x * 10, range(40))
    assert list(zip(a, b)) == [(x + 1, x * 10) for x in range(40)]


def test_an_error_in_a_worker_is_raised_here():
    with pytest.raises(ZeroDivisionError):
        par.spread(lambda x: 1 / (x - 5), range(10))


def test_a_renewed_worker_killed_at_once_is_an_error():
    """One forked and killed between two looks of the parent (it waited for ever, Dec. 30, 2026)."""
    with pytest.raises(RuntimeError, match="killed"):
        par.spread(lambda x: os.kill(os.getpid(), 9) if x == 40 else time.sleep(.01), range(60))


def test_a_worker_killed_is_an_error():
    with pytest.raises(RuntimeError, match="killed"):
        par.spread(lambda x: os.kill(os.getpid(), 9) if x == 3 else x, range(10))


def test_a_worker_that_leaves_without_a_word_is_an_error():
    with pytest.raises(RuntimeError, match="never done"):
        par.spread(lambda x: os._exit(0) if x == 3 else x, range(10))


def test_what_cannot_be_sent_is_an_error():
    with pytest.raises(RuntimeError, match="par: "):
        par.spread(lambda x: (lambda: x), range(10))


def test_no_threads_and_nothing_left_behind():
    """STYLE 7, and a generator left before its end takes its workers with it."""
    import multiprocessing
    import threading
    threads = threading.active_count()
    got = par.each(lambda x: x, range(60))
    assert next(got) == 0 and threading.active_count() == threads and multiprocessing.active_children()
    got.close()
    assert not multiprocessing.active_children() and not par._ENDS
