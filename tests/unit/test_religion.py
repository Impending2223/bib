"""tools/bib/religion.py: the Members' religion, held to CQ's printed totals and set under its entry (the owner's
request, Dec. 23, 2026)."""
import copy

from tools.bib import religion


class L:
    kind = "calendar"

    def __init__(self, es):
        self.es = es

    def entries(self):
        return [(None, e) for e in self.es]


class S:
    def __init__(self, es):
        self.lists = {"cal": L(es)}


def use(monkeypatch, d):
    monkeypatch.setattr(religion, "load", lambda: {86: d})


D = {"congress": 86, "issue": "1960-01-08", "pages": "61–63",
     "key": [{"k": "M", "name": "Methodist", "s": 1, "h": 1, "prot": True},
             {"k": "E", "name": "Episcopal", "s": 1, "h": 0, "prot": True},
             {"k": "U", "name": "Unitarian", "s": 0, "h": 0, "prot": True},
             {"k": "RC", "name": "Roman Catholic", "s": 0, "h": 1}, {"k": "V", "name": "Vacant", "s": 0, "h": 1}],
     "house": [{"st": "AK", "d": 0, "name": "Rivers, Ralph J.", "party": "D", "faith": "M"},
               {"st": "CA", "d": 5, "name": "Shelley, John F.", "party": "D", "faith": "RC"},
               {"st": "PA", "d": 17, "faith": "V"}],
     "senate": [{"st": "AL", "name": "Hill, Lister", "party": "D", "faith": "M"},
                {"st": "PA", "name": "Clark, Joseph S.", "party": "D", "faith": "U", "printed": "E", "n": "Corrected."}]}


def test_rows_answer_the_printed_totals(monkeypatch):
    use(monkeypatch, D)
    assert religion.problems() == []
    bad = copy.deepcopy(D)
    bad["house"][0]["faith"] = "RC"
    use(monkeypatch, bad)
    assert len(religion.problems()) == 2            # one short, one over
    bad = copy.deepcopy(D)
    bad["house"].append(dict(bad["house"][1]))
    use(monkeypatch, bad)
    assert any("twice" in m for _, m in religion.problems())


def test_a_tag_without_a_table_is_an_error(monkeypatch):
    use(monkeypatch, D)
    s = S([{"id": "cal.1960-01-08.x", "tags": ["religion:85"]}])
    assert [w for w, _ in religion.problems(s)] == ["cal.1960-01-08.x"]


def test_the_table_stands_at_its_entrys_end_and_is_listed(monkeypatch):
    use(monkeypatch, D)
    monkeypatch.setattr(religion.namelinks, "a", lambda series, name, inner, own=None: inner)
    s = S([{"id": "e1", "tags": ["religion:86"]}])
    page = '<html><head></head><body><ul><li id="e1">CQ.</li><li id="e2">Next.</li></ul></body></html>'
    out = religion.inject(page, s)
    assert out.index("CQ.") < out.index('class="rl"') < out.index('id="e2"')
    assert 'data-tb="Religion of Members, 86th Congress"' in out and out.count('id="rlstyle"') == 1
    assert "House members, 3, by state" in out and "Unitarian</td>" in out and "Corrected." in out
    assert religion.inject(page.replace("e1", "e9"), s) == page.replace("e1", "e9")
