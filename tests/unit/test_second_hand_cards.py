"""Cards for works cited second-hand (tools/works/second_hand_cards.py)."""
import os
import sys

import pytest
import yaml

REPO = os.path.join(os.path.dirname(__file__), "..", "..")
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, os.path.join(REPO, "tools", "works"))
import second_hand as S  # noqa: E402
import second_hand_cards as C  # noqa: E402
from bib import works as W  # noqa: E402


def row(**kw):
    out = dict.fromkeys(S.COLUMNS, "")
    out.update({"kind": "book", "language": "English", "cites": "1"}, **kw)
    return out


@pytest.fixture
def cat(tmp_path):
    os.makedirs(tmp_path / "works")
    (tmp_path / "works" / "h.yaml").write_text(
        "# head\ncards:\n  - id: w.hu-book\n    editor:\n      - Hu Sheng\n    title: The Book\n    year: '1991'\n"
        "  - id: w.huge-thing\n    c: 'Huge, *The Thing*, 2 vols. (1986–89)'   # kept as it is\n", encoding="utf-8")
    return W.Catalogue(str(tmp_path))


def card(cat, made=None, eng=(), fix=None, **kw):
    m = C.Maker(cat, {"fix": fix or {}}, list(eng))
    return m.build(row(**kw), made or {})


def test_book_with_every_part(cat):
    c = card(cat, author="Lin Furui; Chen Daiguang", author_characters="林福瑞; 陳代光", pinyin="Henan renkou dili",
             characters="河南人口地理", year="1983", place="Zhengzhou", publisher="Henan renmin chubanshe", language="Chinese",
             eng=[{"title": "Henan renkou dili", "characters": "河南人口地理", "english": "The population geography of Henan", "note": ""}])
    assert c["author"] == ["Lin Furui 林福瑞", "Chen Daiguang 陳代光"]
    assert (c["place"], c["publisher"], c["tags"]) == ("Zhengzhou", "Henan renmin chubanshe", [C.TAG])
    assert W.render(c, cat=cat) == ("Lin Furui 林福瑞 & Chen Daiguang 陳代光, *Henan renkou dili* 河南人口地理 "
                                    "[The population geography of Henan] (1983)")


def test_a_missing_part_holds_no_card_back(cat):
    c = card(cat, author="Watters", title="Down to Now")
    assert c["c"] == "Watters, *Down to Now*" and c["tags"] == [C.TAG, "lacks:given-name", "lacks:year"]
    assert C.fields(c)["title"] == "Down to Now"
    c = card(cat, author="Joanne Grant (ed.)", title="Black Protest")
    assert W.render(c, cat=cat) == "*Black Protest* (Joanne Grant ed.)" and "year" not in c


def test_the_english_file_and_never_its_guesses(cat):
    guess = [{"title": "Zhenshi de huiyi", "characters": "", "english": "A true memoir", "note": "read as 真實的回憶"}]
    c = card(cat, eng=guess, author="Zhang Guanghua", pinyin="Zhenshi de huiyi", year="2010", language="Chinese")
    assert c["trans"] == "A true memoir" and "script" not in c


@pytest.mark.parametrize("text,want", [
    ("4:5 (May 1968), 4", ("4", "5", "May 1968")), ("Aug. 23, 1966, at 3", ("", "", "Aug. 23, 1966")),
    ("20, no. 1 (2013), 141–182", ("20", "1", "2013")), ("2012, no. 2", ("", "2", "2012")), ("2007 no. 11", ("", "11", "2007")),
    ("2008年,第1期", ("", "1", "2008")), ("no. 21 (Ningxia renmin chubanshe, May 1998)", ("", "21", "May 1998")),
    ("April 16, 1968, 23", ("", "", "Apr. 16, 1968")), ("28", ("", "", "")), ("nos. 8–9 (1996–97)", ("", "8–9", "1996–97"))])
def test_issue(text, want):
    assert C.issue_of(text)[:3] == want


def test_articles(cat):
    c = card(cat, kind="article", author="Lee W. Huebner", title="'The Fierce Urgency of Now'", journal="Ripon Forum",
             issue="4:5 (May 1968)", year="1968")
    assert c["c"] == 'Lee W. Huebner, *"The Fierce Urgency of Now"*, 4 Ripon F., no. 5, May 1968'
    c = card(cat, kind="article", author="McGeorge Bundy", title="The End of Either/Or", issue="45:189", journal="Foreign Aff.",
             year="1967", as_cited='McGeorge Bundy, "The End of Either/Or," 45 Foreign Aff. 189 (1967)')
    assert W.render(c, cat=cat) == "McGeorge Bundy, *The End of Either/Or*, 45 Foreign Affs. 189 (1967)"
    c = card(cat, kind="article", author="R. Ul'ianovskii", title="Nauchnyi Sotsializm", journal="Kommunist", issue="4 (1968)", year="1968")
    assert c["c"].endswith("Kommunist, no. 4 (1968)")


def test_chapters(cat):
    c = card(cat, kind="chapter", author="A. B. Cee", title="A Piece", journal="The Book", year="1961",
             as_cited='A. B. Cee, "A Piece," May 1, 1961, in *The Book* (1991), 4')
    assert c["in"] == "w.hu-book" and W.render(c, cat=cat) == "A. B. Cee, *A Piece*, *in* *The Book* (Hu Sheng ed., 1991)"
    c = card(cat, kind="chapter", author="A. B. Cee", title="A Piece", journal="The Book", year="2007",
             as_cited='A. B. Cee, "A Piece," in *The Book* (2007), 4')
    assert c["c"] == "A. B. Cee, *A Piece*, *in* *The Book* (2007)" and "in" not in c       # another edition
    c = card(cat, kind="chapter", author="A. B. Cee", title="A Piece", **{"in": "w.huge-thing"})
    assert c["c"] == "A. B. Cee, *A Piece*, *in* Huge, *The Thing*, 2 vols. (1986–89)"


def test_ids(cat):
    n = lambda **kw: C.new_id(card(cat, **kw), set(cat.cards))  # noqa: E731
    assert n(author="Sun Yancheng", author_characters="孫言誠", pinyin="Women de shidai", year="2001") == "w.sun-women-de-shidai"
    assert n(author="Charles Fager", title="Selma, 1965", year="1985") == "w.fager-selma-1965"
    assert n(author="S. Zhuravlev", title="Avtovaz", year="2006", as_cited="S. Zhuravlev et al., *Avtovaz*") == "w.zhuravlev-avtovaz"
    assert n(author="Hu", title="Book", year="2001") == "w.hu-book-2001"


def test_twins(cat):
    ix = C.index(cat)
    assert C.twin(cat, card(cat, author="Hu Sheng", title="The Book: A Study", year="1991"), ix) == "w.hu-book"     # a subtitle one of them lacks
    ix = {"w.x": C.sign({"author": ["Luo Yisuo"], "title": "My Years in Poland"}), "w.y": C.sign({"title": "Vietnam: A Television History"}),
          "w.z": C.sign({"title": "Documents on Disarmament, 1963"})}
    assert C.twin(cat, card(cat, author="Luo Yisu", title="My Years in Poland"), ix) == "w.x"
    assert C.twin(cat, card(cat, author="Kenneth Crawford", title="Vietnam: All is Lost?"), ix) is None
    assert C.twin(cat, card(cat, title="Documents on Disarmament, 1960"), ix) is None


def test_covers():
    assert C.covers("1986–89", "1989") and C.covers("", "1990") and C.covers("1991", "1991") and not C.covers("2000", "2007")


def test_write_touches_no_other_line(cat):
    was = open(os.path.join(cat.dir, "h.yaml"), encoding="utf-8").read()
    cat.cards["w.hua-new"] = {"id": "w.hua-new", "title": "New: Old", "year": "1990", "tags": [C.TAG]}
    cat.file_of["w.hua-new"] = "h.yaml"
    C.write(cat, ["w.hua-new"])
    now = open(os.path.join(cat.dir, "h.yaml"), encoding="utf-8").read()
    assert [c["id"] for c in yaml.safe_load(now)["cards"]] == ["w.hu-book", "w.hua-new", "w.huge-thing"]
    i = now.index("  - id: w.hua-new")
    assert now[:i] + now[now.index("  - id: w.huge"):] == was


def test_place_and_publisher_show_only_before_1900(cat):
    f = {"author": ["Marin Sanudo"], "title": "Diarii", "place": "Venice", "publisher": "Vitale Mascardi", "year": "1665"}
    assert W.render(f, cat=cat) == "Marin Sanudo, *Diarii* (Venice, Vitale Mascardi 1665)"
    assert W.render(dict(f, year="1965"), cat=cat) == "Marin Sanudo, *Diarii* (1965)"
    assert W.render(dict(f, paren="Verona 1665"), cat=cat) == "Marin Sanudo, *Diarii* (Verona 1665)"
