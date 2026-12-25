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


def test_two_at_once_keep_their_own_work():
    a, b = par.each(lambda x: x + 1, range(40)), par.each(lambda x: x * 10, range(40))
    assert list(zip(a, b)) == [(x + 1, x * 10) for x in range(40)]


def test_an_error_in_a_worker_is_raised_here():
    with pytest.raises(ZeroDivisionError):
        par.spread(lambda x: 1 / (x - 5), range(10))


def test_a_worker_killed_is_an_error():
    with pytest.raises(RuntimeError, match="killed"):
        par.spread(lambda x: os.kill(os.getpid(), 9) if x == 3 else x, range(10))
