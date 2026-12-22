"""The second-hand cites as links to the works' cards (tools/works/second_hand_links.py)."""
import os
import sys

import pytest

REPO = os.path.join(os.path.dirname(__file__), "..", "..")
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, os.path.join(REPO, "tools", "works"))
import second_hand as S  # noqa: E402
import second_hand_links as L  # noqa: E402

CARDS = """# cards
cards:
  - id: w.fager-selma-1965
    author:
      - Charles Fager
    title: 'Selma, 1965'
    year: '1985'
    place: Boston
    publisher: Beacon
  - id: w.lin-henan-renkou-dili
    author:
      - Lin Furui 林福瑞
    title: Henan renkou dili
    script: 河南人口地理
    trans: The population geography of Henan
    year: '1983'
    place: Zhengzhou
    publisher: Henan renmin chubanshe
  - id: w.huebner-battle-plan
    kind: article
    c: 'Lee W. Huebner, *The Battle Plan*, 4 Ripon F., no. 5, May 1968'
  - id: w.gaoyou-xian-zhi
    title: Gaoyou xian zhi
    script: 高郵縣志
    year: '1990'
    publisher: 江蘇人民出版社
  - id: w.citer
    author:
      - Ann Citer
    title: The Citing Book
    year: '2005'
"""


@pytest.fixture
def cards(tmp_path):
    os.makedirs(tmp_path / "works")
    os.makedirs(tmp_path / "notes" / "works")
    (tmp_path / "works" / "a.yaml").write_text(CARDS, encoding="utf-8")
    head = list(S.COLUMNS)
    rows = [dict(kind="book", author="Charles Fager", title="Selma 1965", year="1985"),
            dict(kind="book", author="Lin Furui", author_characters="林福瑞", pinyin="Henan renkou dili", characters="河南人口地理"),
            dict(kind="article", author="Lee W. Huebner", title="The Battle Plan", journal="Ripon Forum", issue="4:5 (May 1968)"),
            dict(kind="book", characters="高郵縣志", publisher="江蘇人民出版社", year="1990")]
    ids = ["w.fager-selma-1965", "w.lin-henan-renkou-dili", "w.huebner-battle-plan", "w.gaoyou-xian-zhi"]
    full = [{**dict.fromkeys(head, ""), **r} for r in rows]
    (tmp_path / "notes" / "works" / "second-hand-works.tsv").write_text(L.C.tsv(head, [[r[h] for h in head] for r in full]), encoding="utf-8")
    (tmp_path / "notes" / "works" / "second-hand-cards.tsv").write_text(
        L.C.tsv(list(L.C.MADE), [[i, r["kind"], 1, "", L.C.row_key(r)] for i, r in zip(ids, full)]), encoding="utf-8")
    return L.Cards(str(tmp_path))


def run(cards, text):
    log = []
    return L.change(text, cards, {}, log), log


BY = "(cited by [[w.citer]], 26 n.1)"


@pytest.mark.parametrize("cite,link", [
    ("Fager, *Selma 1965*, 26–27", "[[w.fager-selma-1965]], 26–27"),
    ("Charles Fager, *Selma 1965* (Boston: Beacon, 1985), pp. 26, 31", "[[w.fager-selma-1965]], 26, 31"),
    ("Fager, *Selma 1965*, p 26", "[[w.fager-selma-1965]], 26"),
    ("Fager, *Selma 1965*, 26 (1985)", "[[w.fager-selma-1965]], 26"),
    ("Fager, *Selma 1965*, II, 26", "[[w.fager-selma-1965]], II, 26"),
    ("King to Fager, May 1, 1966, in Charles Fager, *Selma 1965*, 26", "King to Fager, May 1, 1966, in [[w.fager-selma-1965]], 26"),
    ("Lin Furui 林福瑞, *Henan renkou dili* 《河南人口地理》 (Zhengzhou: Henan renmin chubanshe, 1983), p. 115",
     "[[w.lin-henan-renkou-dili]], 115"),
    ("Lin Furui 林福瑞, 《河南人口地理》 (Henan renmin chubanshe 河南人民出版社, 1983)", "[[w.lin-henan-renkou-dili]]"),
    ('Lee W. Huebner, "The Battle Plan," *Ripon Forum* 4:5 (May 1968), 4', "[[w.huebner-battle-plan]], 4"),
    ("《高郵縣志》,江蘇人民出版社,1990年,第69頁、71頁", "[[w.gaoyou-xian-zhi]], 69, 71")])
def test_links(cards, cite, link):
    t = f"[[w.citer]], 26. To check: {cite} {BY}. Names: King."
    new, log = run(cards, t)
    assert new == f"[[w.citer]], 26. To check: {link} {BY}. Names: King."
    assert run(cards, new)[0] == new


@pytest.mark.parametrize("cite,why", [
    ("Charles Fager, *Selma 1965* (Boston: Beacon, 1985), pp", "a page sign"),
    ("Fager, *Selma 1965* (2d ed. 1974), 26", "another year"),
    ("Charles Fager, *Selma 1965* (New York: Scribner, 1985), 26", "not on the card: New York Scribner"),
    ("the article by Kang Sheng mishu tan *Henan renkou dili*, 3", "not read as its author"),
    ('Lee W. Huebner, "The Battle Plan," *Ripon Forum* 4:6 (June 1968), 4', "not on the card")])
def test_left(cards, cite, why):
    t = f"To check: {cite} {BY}."
    new, log = run(cards, t)
    if new == t:
        assert log and why in log[0][1]
    else:
        raise AssertionError(new)


def test_only_second_hand_cites(cards):
    t = "Fager, *Selma 1965*, 26. See [[cal.1965-03-07.voting-rights]]."
    assert run(cards, t)[0] == t


def test_what_follows_the_place_stays(cards):
    t = "To check: Fager, *Selma 1965* (1985; marking not seen; cited by [[w.citer]], 26 n.1)."
    assert run(cards, t)[0] == "To check: [[w.fager-selma-1965]] (marking not seen; cited by [[w.citer]], 26 n.1)."
