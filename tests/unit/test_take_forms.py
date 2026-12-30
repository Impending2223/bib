"""tools/names/take_forms.py: a quoted pinyin name taken into a line, its note, its tags and the register."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "tools", "names"))
import take_forms as F  # noqa: E402

ROW = {"characters": "松村谦三", "quoted": "Songcun Qiansan", "form": "Matsumura Kenzō", "names_as": "",
       "authority": "wikidata:Q11104512", "sentence": "Wikidata gives 松村谦三 as Matsumura Kenzō (Q11104512).",
       "true_name": "yes", "polity": "jp"}


def entry():
    return {"id": "cal.1964-04-13.x", "c": 'Zhou receives "Songcun Qiansan" 松村谦三.{1} "Songcun" leaves.{2}',
            "n": 'A, 1. Names: Zhou Enlai, Songcun. Check: the Latin form of "Songcun Qiansan" 松村谦三.',
            "tags": ["name:zhou-enlai"]}


def test_the_name_the_check_and_the_tag_change_and_the_marks_stay():
    p = F.Person(ROW)
    p.key = "matsumura-kenzo"
    e = entry()
    assert F.concerns(e, p)
    assert F.change(e, [p]) == []
    assert F.A.stored_line(e) == "Zhou receives Matsumura Kenzō 松村谦三.{1} Matsumura leaves.{2}"
    assert e["n"] == ("A, 1. Wikidata gives 松村谦三 as Matsumura Kenzō (Q11104512). "
                      "Names: Zhou Enlai, Matsumura Kenzō.")
    assert e["tags"] == ["name:zhou-enlai", "name:matsumura-kenzo"]
    assert not F.concerns(e, p)


def test_a_longer_pinyin_name_is_not_taken_for_a_shorter_one():
    p = F.Person(dict(ROW, characters="金一", quoted="Jin Yi", form="Kim Il"))
    assert not F.concerns({"c": "x", "n": 'Check: the Latin form of "Jin Yingxiu" 金英秀.'}, p)


def test_a_register_row_in_quotation_marks_takes_the_form():
    p = F.Person(ROW)
    p.key, p.row = "k", {"name": '"Songcun Qiansan"', "chars": "松村谦三"}
    text = "k: {name: '\"Songcun Qiansan\"', chars: 松村谦三}\n"
    assert F.register_text(text, [p]) == ("k: {name: Matsumura Kenzō, chars: 松村谦三, polity: jp, "
                                          "authority: wikidata:Q11104512}\n")
