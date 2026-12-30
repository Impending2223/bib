"""The Wikidata matches taken into the register and the lines (tools/names/take_wikidata.py; rules/languages.md, L5; the
owner, Dec. 19, 2026): which match is taken and why another is not, the words of a line, "Names:", the Checks answered
or left, the sentence that names the item, the register's rows, the old forms kept, a second run that changes nothing.
On matches, evidence and entries written for each test."""
import copy
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                                "tools", "names"))
import take_wikidata as W  # noqa: E402
from bib import lives, store  # noqa: E402


def match(**k):
    m = dict(characters="袴田里见", status="match", qid="Q11626638", en="Satomi Hakamada", ja="袴田里見", ko="", vi="",
             birth="", born="1904-08-11", died="1990-05-10", citizenship="Japan",
             compared="agrees with jp (polity: tag)", written='"Kutian Lijian"', entries="cal.1960-11-10.china",
             check='Check: the Latin form of "Kutian Lijian" 袴田里见.')
    m.update(k)
    return m


def evidence(**k):
    e = dict(characters="袴田里见", qid="Q11626638", holds="yes", form="Hakamada Satomi", form_from="item", names_as="",
             polity="jp", true_name="yes", dates="", also="", key="", item_says="a communist",
             entries_say="of the Japanese party")
    e.update(k)
    return e


def person(m=None, ev=None, key="hakamada-satomi", row=None, held=False):
    return W.Person(match(**(m or {})), evidence(**(ev or {})), key, row, held)


NOSAKA = dict(characters="野坂参三", qid="Q337436", en="Sanzō Nosaka", written='"Yeban Cansan"')
FORM = dict(characters="野坂参三", form="Nosaka Sanzō")


# ---- is it taken
def test_a_match_that_holds():
    assert W.reasons(match(), evidence()) == []


@pytest.mark.parametrize("m, ev, word", [
    ({"citizenship": ""}, {}, "no citizenship"),
    ({"citizenship": "United States", "compared": "agrees with us (thread china)"}, {}, "not one the entries give"),
    ({"compared": "no polity in common"}, {}, "not one the entries give"),
    ({"born": ""}, {}, "no date of birth"),
    ({"born": "1948"}, {}, "do not fit"),
    ({"died": "1959-01-01"}, {}, "do not fit"),
    ({"en": ""}, {"form_from": "tree"}, "no Latin form"),
    ({"check": "Check: the leader's given name: the page prints 袴田里见 and a garbled character."}, {}, "doubts"),
    ({}, {"holds": "no", "item_says": "a baseball player"}, "a baseball player"),
    ({}, {"form": "Hakamada Satoshi"}, "is not the item's"),
    ({}, {"form_from": "tree"}, "the tree has no"),
])
def test_why_it_is_not_taken(m, ev, word):
    assert any(word in w for w in W.reasons(match(**m), evidence(**ev)))


def test_no_evidence_row_no_taking():
    assert any("not yet set beside" in w for w in W.reasons(match(), None))


def test_a_surname_alone():
    m = dict(characters="贾维", en="Terence Garvey", citizenship="United Kingdom", compared="agrees with uk (thread x)")
    assert "the characters are a surname alone" in W.reasons(match(**m), evidence(form="Terence Garvey"))
    m["characters"] = "特伦斯·贾维"
    assert W.reasons(match(**m), evidence(form="Terence Garvey")) == []


def test_a_nation_a_thread_gives_to_everyone():
    prc = dict(citizenship="People's Republic of China")
    assert W.nation(match(compared="agrees with prc (thread china)", **prc)) == ""
    assert W.nation(match(compared="agrees with prc (thread china, polity: tag)", **prc)) == "prc"


def test_a_doubt_on_another_name_is_not_his():
    c = "Check: the names printed 稻积七郎 and 韩德铢 in Latin letters; 稻积七郎 may be a misprint of 穗积七郎."
    assert W.doubted(c, "穗积七郎") and not W.doubted(c, "韩德铢")


def test_dates_of_the_evidence():
    assert W.reasons(match(born="", died=""), evidence(dates="1904-08-11 / 1990-05-10")) == []


# ---- an entry
def entry(c, n, tags=("polity:jp",), i="cal.1960-11-10.china"):
    return {"id": i, "date": "1960-11-10", "thread": "china", "c": c, "n": n, "tags": list(tags)}


def test_an_entry_whole_and_twice():
    p = person()
    e = entry('Yang Shangkun meets "Kutian Lijian" 袴田里见. "Kutian" agrees.',
              '[[w.x]], 1. Names: Yang Shangkun. Check: the Latin form of "Kutian Lijian" 袴田里见.')
    did, stay = W.change(e, [p], {})
    assert e["c"] == "Yang Shangkun meets Hakamada Satomi 袴田里见. Hakamada agrees."
    assert e["n"] == ("[[w.x]], 1. Wikidata gives 袴田里见 as Hakamada Satomi (Q11626638). Names: Yang Shangkun, "
                      "Hakamada Satomi.")
    assert e["tags"] == ["polity:jp", "name:hakamada-satomi"]
    assert set(did["袴田里见"]) == {"Check answered", "words", "tag"} and not stay
    was = copy.deepcopy(e)
    assert W.change(e, [p], {}) == ({}, []) and e == was


def test_no_names_sentence_and_a_check_that_stays():
    e = entry('"Kutian Lijian" 袴田里见 speaks.', '[[w.x]], 1. Check: the day. Check: 袴田里见 in Latin letters.')
    W.change(e, [person()], {})
    assert e["n"] == ("[[w.x]], 1. Wikidata gives 袴田里见 as Hakamada Satomi (Q11626638). Names: Hakamada Satomi. "
                      "Check: the day.")


def test_another_man_of_the_surname_keeps_his_quotation():
    p = person(dict(characters="铃木茂三郎", qid="Q3652649", en="Mosaburō Suzuki", written='"Lingmu Maosanlang"'),
               dict(characters="铃木茂三郎", form="Suzuki Mosaburō"), "suzuki-mosaburo")
    e = entry('"Lingmu Maosanlang" 铃木茂三郎 and "Lingmu Yixiong" 铃木一雄. "Lingmu" speaks.', "[[w.x]], 1.")
    W.change(e, [p], {})
    assert e["c"] == 'Suzuki Mosaburō 铃木茂三郎 and "Lingmu Yixiong" 铃木一雄. "Lingmu" speaks.'


def test_a_titles_pinyin_stays_and_its_english_changes():
    p = person(dict(characters="宿谷荣一", qid="Q100454061", en="Eiichi Shukutani", written='"Sugu Rongyi"'),
               dict(characters="宿谷荣一", form="Shukutani Eiichi"), "shukuya-eiichi")
    e = entry("The exhibition opens.", '"Sugu Rongyi juxing zhaodaihui" 宿谷荣一举行招待会 ("Sugu Rongyi holds a '
              'reception"), [[w.x]], 1. Names: Sugu Rongyi, Shukuya Eiichi.')
    W.change(e, [p], {})
    assert e["n"].startswith('"Sugu Rongyi juxing zhaodaihui" 宿谷荣一举行招待会 ("Shukutani Eiichi holds')
    assert e["n"].endswith("Names: Shukutani Eiichi, Shukutani Eiichi.")
    assert "name:shukuya-eiichi" not in e["tags"]           # the line does not name him


def test_the_surname_alone_in_names_is_left_as_the_house_writes_it():
    e = entry('"Yeban Cansan" 野坂参三 cables.', "[[w.x]], 1. Names: Nosaka.", ("name:nosaka",))
    W.change(e, [person(NOSAKA, FORM, "nosaka")], {})
    assert e["n"].endswith("Names: Nosaka.")


def test_a_fresh_claim_map_stays_fresh():
    from bib import claims
    e = entry('Mao meets "Kutian Lijian" 袴田里见; they talk.', "[[w.x]], 1.")
    e["src"] = {"c": claims.chash(e["c"]), "rows": ["w.x 1: 2"]}
    W.change(e, [person()], {})
    assert e["src"]["c"] == claims.chash(e["c"])
    e["src"]["c"], e["c"] = "00000000", 'Mao meets "Kutian Lijian" 袴田里见; they talk.'
    W.change(e, [person()], {})
    assert e["src"]["c"] == "00000000"                       # a stale one stays stale


# ---- the Checks
def settled(n, *ps, asked=None):
    n2, done, stay = W.settle(n, list(ps), asked or {})
    return n2, [p.chars for p in done], stay


def test_a_list_loses_the_name_taken():
    h, n = person(), person(NOSAKA, FORM, "nosaka")
    c = 'Check: the Latin form of "Yeban Cansan" 野坂参三, "Kutian Lijian" 袴田里见 and "Tianzhong Zhengchun" 田中正春.'
    assert settled(c, h, n)[0] == 'Check: the Latin form of "Tianzhong Zhengchun" 田中正春.'
    assert settled(c, h)[0] == ('Check: the Latin forms of "Yeban Cansan" 野坂参三 and "Tianzhong Zhengchun" 田中正春.')
    c = '[[w.x]]. Check: the day of the visit; "Kutian Lijian" 袴田里见 and "Hengshan Mao" 横山茂 in Latin letters.'
    assert settled(c, h)[0] == '[[w.x]]. Check: the day of the visit; "Hengshan Mao" 横山茂 in Latin letters.'


def test_the_papers_characters_go_with_the_clause_they_explain():
    c = 'Check: the Latin form of "Kutian Lijian"; the paper gives characters only.'
    assert settled(c, person())[0] == ""
    c = 'Check: the Latin forms of "Kutian Lijian" and "Jingang Xiuyi"; the paper gives characters only.'
    assert settled(c, person())[0] == 'Check: the Latin form of "Jingang Xiuyi"; the paper gives characters only.'


def test_one_mans_name_only_where_nothing_else_was_asked():
    c = "Check: the leader's name in Latin letters."
    assert settled(c, person(), asked={c: {"袴田里见"}})[0] == ""
    assert settled(c, person(), asked={c: {"袴田里见", "横山茂"}})[0] == c
    assert settled(c, person())[0] == c


def test_another_question_on_his_name_stays_and_is_told():
    c = "Check: the Japanese names are the Chinese (袴田里见, 冈正芳) read back."
    assert settled(c, person()) == (c, [], [c])


# ---- the register, the names table
def test_the_registers_text():
    text = ("# head\nnosaka: {name: Nosaka, polity: jp}\nhakamada-satomi: {name: '\"Kutian Lijian\"', chars: 袴田里见, "
            "apart: [x-y]}\nzhou-enlai: {name: Zhou Enlai}\n")
    row = store.yaml.safe_load(text)["hakamada-satomi"]
    huysmans = person(dict(characters="卡米勒·胡斯曼", qid="Q14998", en="Camille Huysmans", written="Huysmans"),
                      dict(characters="卡米勒·胡斯曼", form="Camille Huysmans", names_as="Huysmans", polity="be",
                           true_name="no"), "camille-huysmans")
    held = person(key="bitar", held=True)
    ps = [person(row=row), huysmans, held]
    new = W.register_text(text, ps)
    rows = store.yaml.safe_load(new)
    assert rows["hakamada-satomi"] == {"name": "Hakamada Satomi", "chars": "袴田里见", "polity": "jp", "apart": ["x-y"],
                                       "authority": "wikidata:Q11626638"}
    assert rows["camille-huysmans"] == {"name": "Camille Huysmans", "polity": "be", "authority": "wikidata:Q14998"}
    assert "bitar" not in rows and new.startswith("# head\nnosaka: {name: Nosaka, polity: jp}\n")
    ps[0].row, huysmans.row = rows["hakamada-satomi"], rows["camille-huysmans"]
    assert W.register_text(new, ps) == new
    assert all(not lives.authority_problem(r) for r in rows.values())


def test_the_old_forms_are_kept_for_the_table():
    p = person(ev={"also": "Kutian Satomi; Kutian's wife > Hakamada's wife"})
    rows = W.table_rows([p], set())
    assert [(r["key"], r["form"], r["fix"]) for r in rows] == [
        ("hakamada-satomi", "Kutian Lijian", "Hakamada Satomi"), ("hakamada-satomi", "Kutian Satomi", "Hakamada Satomi")]
    assert W.table_rows([p], {(r["key"], r["form"]) for r in rows}) == []


def test_every_match_has_its_evidence():
    """The files as they stand: a row a match, one word yes, no or settled, a yes with its form."""
    ev = {r["characters"]: r for r in W.read(W.EVIDENCE)}
    ms = [m for m in W.read(W.MATCHES) if m["status"] == "match"]
    assert {m["characters"]: m["qid"] for m in ms if m["characters"] in ev} == {c: r["qid"] for c, r in ev.items()}
    for r in ev.values():
        assert r["holds"] in ("yes", "no", "settled") and (r["holds"] != "yes" or r["form"] and r["form_from"] in ("item", "tree"))
        assert r["item_says"] and r["entries_say"]


def test_a_row_the_table_has_is_given_its_fix(monkeypatch, tmp_path):
    from bib import nameforms as N
    p = tmp_path / "t.tsv"
    p.write_text("# head\n" + "\t".join(W.COLS) + "\n" + "".join(
        "\t".join({"key": k, "form": f, "system": "series"}.get(c, "") for c in W.COLS) + "\n"
        for k, f in (("hakamada-satomi", "Kutian Lijian"), ("benle", '"Benle"'))), encoding="utf-8")
    monkeypatch.setattr(N, "table_path", lambda: str(p))
    N._table.cache_clear()
    W.write_table(W.table_rows([person(ev={"also": "Kutian Satomi"})], set()))
    N._table.cache_clear()
    assert p.read_text(encoding="utf-8").startswith("# head\nkey\t")
    assert [(r["form"], r["fix"]) for r in N.table()] == [
        ("Kutian Lijian", "Hakamada Satomi"), ('"Benle"', ""), ("Kutian Satomi", "Hakamada Satomi")]
    N._table.cache_clear()
