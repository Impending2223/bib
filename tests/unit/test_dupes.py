"""dupes.py (`./bib dupes`): the likely duplicates of a calendar entry. Its parts on small made-up entries (the days,
the ratio, the keys kept, the President's rule, the rank, the pool's index), and the command on the fixture with a
patch and a ledger claim of the test's own."""
import datetime

import pytest

from bib import dupes, ledger, store


@pytest.fixture(autouse=True)
def narrow(monkeypatch):
    """The tables below were written for one day either side, day with day (the first trial); the widened setting is
    tested by name (test_meets_loose_and_wide, test_another_precision_needs_two_kinds, test_defaults)."""
    monkeypatch.setattr(dupes, "WIDTH", 1)
    monkeypatch.setattr(dupes, "LOOSE", False)


def test_defaults():
    import importlib
    fresh = importlib.reload(dupes)
    assert (fresh.WIDTH, fresh.LOOSE, fresh.CROSS, fresh.LEVEL, fresh.PRES_LEVEL) == (2, True, 2, 0.3, 0.1)


def it(eid, date, thread="t", c="", **kw):
    e = {"id": eid, "date": date, "thread": thread, "c": c}
    e.update(kw)
    return dupes.item(e)


TEXT = "Kennedy meets Khrushchev at Vienna, the first day of talks on Berlin and Laos at the American embassy"


# ---------------------------------------------------------------- the days (STYLE 1)

@pytest.mark.parametrize("date,when,other,want", [
    ("1961-06-03", "June 3", "1961-06-03", True),
    ("1961-06-03", "June 3", "1961-06-02", True),         # the day before
    ("1961-06-03", "June 3", "1961-06-04", True),         # the day after
    ("1961-06-03", "June 3", "1961-06-05", False),
    ("1961-06-03", "June 3", "1961-06-01", False),
    ("1961-06-03", "June 3–5", "1961-06-06", True),       # a span: its last day and one more
    ("1961-06-03", "June 3–5", "1961-06-07", False),
    ("1961-06", "June", "1961-06", True),                 # month-dated: the month-dated of its month
    ("1961-06", "June", "1961-06-03", False),
    ("1961-06-03", "June 3", "1961-06", False),
])
def test_meets(date, when, other, want):
    assert dupes.meets(it("a", date, when=when), it("b", other)) is want


def test_meets_other_span():
    """An entry over a span falls on the days its span meets."""
    assert dupes.meets(it("a", "1961-06-10"), it("b", "1961-06-05", when="June 5–9"))
    assert not dupes.meets(it("a", "1961-06-11"), it("b", "1961-06-05", when="June 5–9"))


@pytest.mark.parametrize("date,when,other,loose,width,want", [
    ("1961", "1961", "1961", False, 1, True),              # year-dated with year-dated
    ("1961", "1961", "1961-06", False, 1, False),
    ("1961", "1961", "1961-06", True, 1, True),            # loose: the months of its year
    ("1961", "1961", "1961-06-03", True, 1, False),        # never the days of a year
    ("1961-06", "June", "1961", True, 1, True),
    ("1961-06", "June", "1961-06-30", True, 1, True),      # loose: the days of its month
    ("1961-06", "June", "1961-07-01", True, 1, False),
    ("1961-06-03", "June 3", "1961-06", True, 1, True),    # loose: its month and its year
    ("1961-06-03", "June 3", "1961", True, 1, True),
    ("1961-06-03", "June 3", "1961-07", True, 1, False),
    ("1961-06-30", "June 30–July 2", "1961-07", True, 1, True),   # a span: each month it touches
    ("1961-06-03", "June 3", "1961-06-05", False, 2, True),        # two days either side
    ("1961-06-03", "June 3", "1961-06-06", False, 2, False),
])
def test_meets_loose_and_wide(monkeypatch, date, when, other, loose, width, want):
    monkeypatch.setattr(dupes, "LOOSE", loose)
    monkeypatch.setattr(dupes, "WIDTH", width)
    a, b = it("a", date, when=when), it("b", other)
    assert dupes.meets(a, b) is want
    pool = dupes.Pool([b])
    assert (pool.near(a) == [b]) is want


def test_another_precision_needs_two_kinds(monkeypatch):
    monkeypatch.setattr(dupes, "LOOSE", True)
    day = it("a", "1961-06-03", thread="berlin", tags=["name:rusk-dean"])
    assert dupes.shared(day, it("b", "1961-06", thread="berlin")) is None                       # a thread only
    assert dupes.shared(day, it("b", "1961-06", thread="berlin", tags=["name:rusk-dean"]))      # thread and name
    assert dupes.shared(day, it("b", "1961-06-04", thread="berlin"))                            # a day: one is enough


# ---------------------------------------------------------------- the ratio (STYLE 4)

def test_ratio_share_of_shorter():
    a = it("a", "1961-06-03", c=TEXT)
    b = it("b", "1961-06-03", c="Vienna: Kennedy and Khrushchev, talks on Berlin")        # a ledger claim's few words
    assert dupes.ratio(a, b) == 1.0
    assert dupes.ratio(b, a) == 1.0


def test_ratio_markup_case_and_marks():
    a = it("a", "1961-06-03", c="*Pravda* prints Ngô Đình Diệm's letter to Khrushchev")
    b = it("b", "1961-06-03", c="PRAVDA prints Ngo Dinh Diem's [letter](https://x.org) to Khrushchev")
    assert dupes.ratio(a, b) == 1.0


def test_ratio_too_few_words():
    a = it("a", "1961-06-03", c="Vienna talks")
    assert dupes.ratio(a, it("b", "1961-06-03", c=TEXT)) == 0.0


def test_ratio_unlike():
    a = it("a", "1961-06-03", c=TEXT)
    b = it("b", "1961-06-03", c="The Senate passes the minimum wage bill after three days of debate on coverage")
    assert dupes.ratio(a, b) < dupes.LEVEL


# ---------------------------------------------------------------- the keys (STYLE 3, 5)

def test_shared_thread_also():
    a = it("a", "1961-06-03", thread="berlin", c="one two three")
    b = it("b", "1961-06-04", thread="vienna", also=["berlin"], c="four five six")
    score, keys = dupes.shared(a, b)
    assert keys == ["thread:berlin"] and score == 3


def test_shared_name_and_place():
    a = it("a", "1961-06-03", thread="x", tags=["name:rusk-dean"], place="vienna")
    b = it("b", "1961-06-03", thread="y", tags=["name:rusk-dean", "topic:z"], place=["vienna", "paris"])
    score, keys = dupes.shared(a, b)
    assert keys == ["name:rusk-dean", "place:vienna"] and score == 2 + 1 + 1


def test_nothing_shared():
    assert dupes.shared(it("a", "1961-06-03", thread="x"), it("b", "1961-06-03", thread="y")) is None


def test_common_place_not_alone():
    a = it("a", "1961-06-03", thread="x", place="washington")
    b = it("b", "1961-06-03", thread="y", place="washington")
    assert dupes.shared(a, b) is None
    b2 = it("b", "1961-06-03", thread="x", place="washington")
    assert dupes.shared(a, b2)[1] == ["thread:x", "place:washington"]


def test_words_alone():
    a = it("a", "1961-06-03", thread="x", c=TEXT)
    b = it("b", "1961-06-04", thread="y", c="At Vienna, Kennedy and Khrushchev open their talks: Berlin, Laos, the test ban")
    score, keys = dupes.shared(a, b)
    assert keys[-1].startswith("words:")


@pytest.mark.parametrize("day,other,c2,want", [
    ("1961-06-28", "1961-06-28", "News conference on the housing bill, the mayors at the White House", True),  # a few words
    ("1961-06-28", "1961-06-28", "Signs the housing bill in the Rose Garden with the mayors", False),  # no word shared
    ("1961-06-28", "1961-06-29", "News conference on the housing bill, the mayors at the White House", False),  # next day
])
def test_president_alone(day, other, c2, want):
    k = "name:kennedy-john-f"
    a = it("a", day, thread="x", tags=[k], c="News conference. Asked of Berlin: the West stays; questions on taxes")
    b = it("b", other, thread="y", tags=[k], c=c2)
    assert bool(dupes.shared(a, b)) is want


def test_president_on():
    assert dupes.president_on("1961-01-19") == "name:eisenhower-dwight-d"
    assert dupes.president_on("1961-01-20") == "name:kennedy-john-f"
    assert dupes.president_on("1963-11-22") == "name:johnson-lyndon-b"
    assert dupes.president_on("1969-02") == "name:nixon-richard-m"


def test_president_with_another_name_counts():
    a = it("a", "1964-03-02", thread="x", tags=["name:johnson-lyndon-b", "name:rusk-dean"])
    b = it("b", "1964-03-03", thread="y", tags=["name:johnson-lyndon-b", "name:rusk-dean"])
    score, keys = dupes.shared(a, b)
    assert keys == ["name:johnson-lyndon-b", "name:rusk-dean"] and score == 1 + 2


# ---------------------------------------------------------------- the rank and the pool

def test_rank_order_and_skips():
    new = it("n", "1961-06-03", thread="berlin", c=TEXT, aliases=["old"])
    pool = dupes.Pool([
        it("n", "1961-06-03", thread="berlin"),                              # itself
        it("old", "1961-06-03", thread="berlin"),                            # its alias
        it("b", "1961-06-04", thread="berlin"),                              # 3
        it("a", "1961-06-03", thread="berlin"),                              # 3 + 1, the same day
        it("c", "1961-06-03", thread="berlin", c=TEXT, tags=["name:x"]),     # 3 + 4 + 1
        it("d", "1961-06-05", thread="berlin"),                              # two days on
        it("e", "1961-06-03", thread="other"),                               # nothing shared
    ])
    got = dupes.rank(new, pool)
    assert [x["id"] for _, x, _ in got] == ["c", "a", "b"]
    assert [s for s, _, _ in got] == [8.0, 4.0, 3.0]


def test_pool_first_kept_and_remove():
    p = dupes.Pool()
    a = it("a", "1961-06-03", when="June 3–4", c="tree")
    assert p.add(a)
    assert not p.add(it("a", "1961-06-03", c="ledger"))
    assert p.by_id["a"]["show"] == "tree"
    assert [x["id"] for x in p.near(it("q", "1961-06-05"))] == ["a"]
    assert p.remove("a") is a
    assert p.near(it("q", "1961-06-05")) == [] and "a" not in p.by_id
    m = it("m", "1961-06")
    p.add(m)
    assert p.near(it("q", "1961-06")) == [m] and p.remove("m") is m and p.near(it("q", "1961-06")) == []


# ---------------------------------------------------------------- the command on the fixture

PATCH = """ops:
  - add:
      entry:
        id: cal.1961-04-17.cuba-99
        when: Apr. 17
        date: '1961-04-17'
        thread: right-and-the-military
        c: Major General Edwin Walker is relieved of his division in Germany while the Army inquires into his talks to the troops.
        n: A test.
  - tag: {id: cal.1961-04-17.court, add: [todo]}
"""


@pytest.fixture
def fixture_series(tmp_path, monkeypatch):
    patch = tmp_path / "p.yaml"
    patch.write_text(PATCH, encoding="utf-8")
    led = tmp_path / "new-entries.tsv"
    led.write_text("1961-04-18\tcuba-bay-of-pigs\tcal.1961-04-18.cuba-99\tCastro's forces close on the beachhead at Girón\tq\n"
                   "1961-04-18\tcuba\tcal.1961-04-18.cuba-98\tSomething (not used: the event is cal.x)\tq\n",
                   encoding="utf-8")
    monkeypatch.setattr(ledger, "PATH", str(led))
    monkeypatch.setattr(dupes, "inbox_patches", lambda: [])
    return store.Series(), str(patch)


def test_report_patch(fixture_series):
    series, patch = fixture_series
    text, bad = dupes.report(series, [patch])
    assert not bad
    head, first = text.splitlines()[:2]
    assert head.startswith("cal.1961-04-17.cuba-99  1961-04-17  right-and-the-military  (")
    assert first.split()[1] == "cal.1961-04-17.right-and-the-military"          # the same event, first
    assert "thread:right-and-the-military" in first and "words:" in first
    assert "cal.1961-04-17.court" not in text                                   # a tag op adds nothing


def test_report_id_and_ledger(fixture_series):
    series, _ = fixture_series
    text, bad = dupes.report(series, ["cal.1961-04-17.cuba"])
    assert not bad
    assert "cal.1961-04-18.cuba-99" in text and "[ledger q]" in text           # a claim of the next day, its thread
    assert "cuba-98" not in text                                                # marked not used
    ids = [ln.split()[1] for ln in text.splitlines()[1:] if ln.startswith("  ") and not ln.startswith("     ")]
    assert "cal.1961-04-17.cuba" not in ids
    pool = dupes.pool(series)
    me = pool.by_id["cal.1961-04-17.cuba"]
    assert ids and all(dupes.meets(me, pool.by_id[i]) for i in ids)              # each on its days (a span counts)
    assert "cal.1961-04-15.cuba-bay-of-pigs" in ids                              # Apr. 15–17: its span meets
    assert pool.by_id["cal.1961-04-15.cuba-bay-of-pigs"]["last"] == datetime.date(1961, 4, 17)
    text, bad = dupes.report(series, ["cal.1961-04-18.cuba-99"])                # a claim is found by its id
    assert not bad and text.startswith("cal.1961-04-18.cuba-99  1961-04-18  cuba-bay-of-pigs")


def test_report_unknown(fixture_series):
    series, _ = fixture_series
    text, bad = dupes.report(series, ["cal.1961-04-17.nothing"])
    assert bad and "no such entry" in text
