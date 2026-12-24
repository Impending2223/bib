"""tools/bib/boxscores.py: CQ's legislative box scores, a row a bill, set under the tagged entry."""
import copy

from tools.bib import boxscores
from tests.unit.test_religion import S

D = {"congress": 86, "date": "1960-07-01", "card": "w.cq-weekly-report", "issue": "1960-07-01", "page": "ii",
     "parties": {"Senate": [65, 35, 0], "House": [280, 152, 5]},
     "rows": [{"name": "Depressed areas", "bills": ["S. 722"],
               "house": [{"what": "Reported", "date": "1959-05-14"}, {"what": "Passed", "date": "1960-05-04", "entry": "cal.a"}],
               "status": {"what": "Vetoed", "date": "1960-05-13"}},
              {"name": "Postal rate increase", "house": [{"what": "Hearings completed"}]}]}


def use(monkeypatch, d):
    monkeypatch.setattr(boxscores, "load", lambda: {"1960-07-01": d})


def test_a_sound_box_score_passes(monkeypatch):
    use(monkeypatch, D)
    assert boxscores.problems() == []
    assert boxscores.problems(S([{"id": "cal.a", "tags": ["boxscore:1960-07-01"]}])) == []


def test_faults_are_named(monkeypatch):
    bad = copy.deepcopy(D)
    bad["parties"]["House"] = [280, 152]
    bad["rows"][0]["status"]["date"] = "1960-07-02"
    bad["rows"][1]["house"] = [{"what": "Reported"}] * 3
    use(monkeypatch, bad)
    got = " | ".join(m for _, m in boxscores.problems())
    assert got.count("|") == 2 and "three figures" in got and "after the box score" in got and "two steps" in got


def test_a_table_its_tag_and_its_entries_answer_each_other(monkeypatch):
    use(monkeypatch, D)
    got = [m for _, m in boxscores.problems(S([{"id": "cal.b", "tags": ["boxscore:1960-07-08"]}]))]
    assert len(got) == 3 and any("no calendar entry cal.a" in m for m in got)


def test_the_table_is_drawn_open(monkeypatch):
    use(monkeypatch, D)
    h = boxscores.block("1960-07-01")
    assert "<details" not in h
    assert "May&nbsp;14, 1959" in h and '<a href="#cal.a">May&nbsp;4</a>' in h      # the year only where another
    assert '<td class="bxs" colspan="2">Hearings completed</td>' in h
    assert "July 1, 1960, ii. Dates are of 1960 but where the year is given." in h
    assert boxscores.title("1960-07-01") == "CQ’s box score, July 1, 1960"


R = {"congress": 86, "date": "1960-09-01", "card": "w.cq-weekly-report", "issue": "1960-09-09", "page": "1549–54",
     "president": "Eisenhower", "total": [3, 1], "messages": {"D": {"name": "Farm message", "date": "1960-02-09", "entry": "cal.a"}},
     "subjects": [{"name": "Agriculture", "requests": [{"ask": "End wheat allotments", "from": "D", "acts": "xxxx."},
                                                       {"ask": "Extend the Sugar Act", "again": True, "from": "D", "acts": "yyyyy", "pl": "86-592"}]},
                  {"name": "Foreign policy", "requests": [{"under": "Treaties", "ask": "A treaty", "from": "1959-01-20", "acts": "..h.."}]}]}


def test_a_presidents_requests_line_by_line(monkeypatch):
    k = "1960-09-01-requests"
    monkeypatch.setattr(boxscores, "load", lambda: {k: R})
    assert boxscores.problems(S([{"id": "cal.a", "tags": ["boxscore:" + k]}])) == []
    h = boxscores.block(k)
    assert "<details" not in h and h.count('class="bxq"') == 3
    assert "Agriculture</a></td><td>2</td><td>1</td><td>50.0</td>" in h          # counted from the list
    assert '<tr class="bxsum"><td>All</td><td>3</td><td>1</td><td>33.3</td>' in h
    assert 'Farm message, <a href="#cal.a">Feb.&nbsp;9</a>' in h and "Sent Jan. 20, 1959" in h
    assert h.count("<circle") == 6 and h.count("<path") == 5 and "✓" not in h      # five and four, and the key's own
    assert "Extend the Sugar Act*" in h and "Treaties" in h
    assert boxscores.title(k) == "Eisenhower’s requests of 1960: CQ’s box score"


def test_a_presidents_requests_faults(monkeypatch):
    k, bad = "1960-09-01-requests", copy.deepcopy(R)
    bad["subjects"][0]["requests"][0].update(acts="xx", **{"from": "Q"})
    bad["subjects"][1]["requests"] *= 2
    monkeypatch.setattr(boxscores, "load", lambda: {k: bad})
    got = " | ".join(m for _, m in boxscores.problems())
    assert "five marks" in got and "a letter of" in got and "come to 4 and 1" in got
