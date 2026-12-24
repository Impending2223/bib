"""tools/bib/scores.py: CQ's scores, a figure for every column, set under the tagged entry."""
import copy

from tools.bib import scores
from tests.unit.test_religion import S

D = {"congress": 86, "issue": "1960-09-30", "card": "w.cq-weekly-report", "pages": "1601–10", "name": "Federal role",
     "cols": [{"k": "a", "head": "86th", "group": "Larger role", "means": "votes for a larger Federal role"},
              {"k": "b", "head": "1960", "group": "Larger role"}],
     "rows": [{"st": "AL", "d": "s", "party": "D", "name": "Hill, Lister", "v": [70, 12]},
              {"st": "AK", "d": 0, "party": "D", "name": "Rivers, Ralph J.", "v": [None, 5], "n": "Ill."}]}


def use(monkeypatch, d):
    monkeypatch.setattr(scores, "load", lambda: {"1960-09-30": d})


def test_rows_answer_the_columns(monkeypatch):
    use(monkeypatch, D)
    assert scores.problems() == []
    bad = copy.deepcopy(D)
    bad["rows"][0]["v"] = [70]
    bad["rows"] += [{**bad["rows"][1], "n": ""}] * 2
    use(monkeypatch, bad)
    got = [m for _, m in scores.problems()]
    assert len(got) == 2 and "1 figures, 2 columns" in got[0] and "twice" in got[1]


def test_a_table_and_its_tag_answer_each_other(monkeypatch):
    use(monkeypatch, D)
    s = S([{"id": "cal.1960-09-30.x", "tags": ["scores:1960-10-07"]}])
    assert len(scores.problems(s)) == 2


def test_the_table_is_drawn(monkeypatch):
    use(monkeypatch, D)
    monkeypatch.setattr(scores.namelinks, "a", lambda series, name, inner, own=None: inner)
    h = scores.block("1960-09-30", None)
    assert h.count("<details") == 2 and "Senate members, 1" in h and '<td>AL</td>' in h
    assert '<td class="v rlo">–</td>' in h and '<td class="v">70</td>' in h and 'colspan="2">Larger role' in h
    assert "votes for a larger Federal role" in h and scores.title("1960-09-30") == "Federal role: Members' scores"
