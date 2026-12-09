"""tools/times/from_lines.py: the time fields from an entry's own line and note (queue item 6; owner-rulings 92), on
lines of the test's own."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = importlib.util.spec_from_file_location(
    "from_lines", os.path.join(os.path.dirname(os.path.dirname(HERE)), "tools", "times", "from_lines.py"))
fl = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(fl)

DAY = "1962-04-03"          # a Tuesday


def test_exact_hour_the_first_acts():
    (hm, approx, said, _), why = fl.exact_hour("Noon, Juxiang Shuwu. Mao with Liu Shaoqi.", DAY)
    assert (hm, approx, why) == ("12:00", False, None)
    (hm, approx, _, _), _ = fl.exact_hour("The governors at the ranch, about 11:30 a.m., to lunch.", DAY)
    assert (hm, approx) == ("11:30", True)
    (hm, _, _, _), _ = fl.exact_hour("Johnson, alone at his desk, 10:40 to 11:06 a.m., writes it out.", DAY)
    assert hm == "10:40"                                   # a span: its start
    (hm, _, _, _), _ = fl.exact_hour("The caucus, 11 to 1 p.m., in the old chamber.", DAY)
    assert hm == "11:00"


def test_exact_hour_left():
    assert fl.exact_hour("Mao reads the report on the steel output. At 3 p.m. he meets Liu.", DAY)[1].startswith("an hour only after")
    assert "plan" in fl.exact_hour("The council will meet at 3 p.m.", DAY)[1]
    assert "to close at" in fl.exact_hour("Cabarets are made to close at midnight.", DAY)[1]
    assert "for a meeting at" in fl.exact_hour("The program, for a meeting at 6 p.m.", DAY)[1]
    assert "another day" in fl.exact_hour("He leaves at 9 a.m. Friday.", DAY)[1]
    assert fl.exact_hour("Wallner to Dillon, on Javits's call at noon.", DAY)[1].startswith("the hour after")
    assert fl.exact_hour("Mao reads it.", DAY) == (None, None)


def test_cn_hour():
    m = fl.CN_HOUR.match("下午5时45分, 王宫")
    assert fl.cn_hour(m)[0] == "17:45"
    assert fl.cn_hour(fl.CN_HOUR.match("上午9时"))[0] == "09:00"
    assert fl.cn_hour(fl.CN_HOUR.match("晚11时半"))[0] == "23:30"
    assert fl.CN_HOUR.match("9时") is None                  # morning or evening not said


def test_note_spans_lead_item():
    line = "Zhou Enlai receives the delegation."
    n = "[[w.x]], 283 (Apr. 3, 1962; 下午, 中南海紫光阁). Names: Zhou."
    found, kinds = fl.note_spans(n, DAY, line)
    assert ("span", "afternoon", 12, 18) in kinds
    n = "[[w.x]], 139 (Apr. 3, 1962; 4 to 5:30 p.m., Mao's meeting)."
    assert any(k[:2] == ("hour", "16:00") for k in fl.note_spans(n, DAY, line)[1])
    # another day's entry in the chronology; an hour deep in the item; a prefix naming another act
    assert fl.note_spans("[[w.x]], 5 (Apr. 5, 1962; 下午).", DAY, line) is None
    assert fl.note_spans("[[w.x]], 5 (the news of his death at about 6 a.m.).", DAY, line) is None
    assert fl.note_spans("[[w.x]], 5 (Johnson's call from Air Force One, 3 p.m.: is he President).", DAY,
                         "Hoover tells Robert Kennedy the President has been shot.") is None
