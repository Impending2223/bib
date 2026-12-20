"""tools/places/made_public_communist.py and tools/places/capitals.py (C28 [a230] as the owner ruled it, Dec. 15, 2026;
C14 [7eb5]; queue item "Made public in communist states"): the "Made public:" sentence from the works cited, and a
government's paper with no place given its capital."""
import importlib.util
import os
import subprocess
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
PLACES = os.path.join(ROOT, "tools", "places")


def load(name):
    sys.path.insert(0, PLACES)
    spec = importlib.util.spec_from_file_location(name, os.path.join(PLACES, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


mp = load("made_public_communist")
cap = load("capitals")


# --- the sentence (STYLE 3-4) ----------------------------------------------------------------------------------------

def test_frus_label():
    assert mp.frus_label("frus1958-60v10p1") == "FRUS 1958–60, X, pt. 1"
    assert mp.frus_label("frus1961-63v24") == "FRUS 1961–63, XXIV"
    assert mp.frus_label("frus1964-68v19") == "FRUS 1964–68, XIX"


def test_pin_after_a_card():
    n = "[[w.chen-yi-nianpu]], 801 (Jan. 19, 1960). Names: Zhou Enlai."
    assert mp.pin_after(n, n.index("]]") + 2) == "801"
    n = "[[w.yang-shangkun-riji]], I, 468; [[w.x]]."
    assert mp.pin_after(n, n.index("]]") + 2) == "I, 468"
    n = "[[w.x]], on Rusk (the talk)."           # a pointer in words is no pinpoint (C22)
    assert mp.pin_after(n, n.index("]]") + 2) == ""


def test_the_sentence_goes_before_to_check_and_the_check_last():
    n = "[[w.a]], 12. To check: [[w.b]]. Names: Mao Zedong."
    out = mp.insert(n, "Made public: [[w.a]], 12 (1995; marking not seen).", None)
    assert out == ("[[w.a]], 12. Made public: [[w.a]], 12 (1995; marking not seen). To check: [[w.b]]. "
                   "Names: Mao Zedong.")
    out = mp.insert("[[w.a]], 12", "Made public: [[w.a]], 12 (1995).", "Check: whether [[w.a]] prints the act.")
    assert out == "[[w.a]], 12. Made public: [[w.a]], 12 (1995). Check: whether [[w.a]] prints the act."


def test_a_made_public_sentence_and_the_words_inside_another():
    assert mp.has_made_public("[[w.a]], 3. Made public: [[w.a]] (1997). Names: Mao.")
    assert not mp.has_made_public("[[w.a]], 3. Check: whether the press reported it; if so, it takes no Made public.")


def test_a_printing_named_in_the_line(monkeypatch):
    """STYLE 2, 8a-b (the review of Dec. 17, 2026): a press name not in italics prints; a line that names a broadcast,
    an editorial or a paper without a verb of printing goes to the reader."""
    assert mp.line_printing("Pravda prints Khrushchev's speech of Jan. 6.") == "public"
    assert mp.line_printing("The People's Daily prints an editorial: the imperialists.") == "public"
    assert mp.line_printing("*Renmin ribao* prints the editorial.") == "public"
    assert mp.line_printing("Peking radio charges the Americans with intrusions.") == "reader:radio"
    assert mp.line_printing("*My Fair Lady* in Moscow; radio and television carry it.") == "public"
    assert mp.line_printing("Xinhua sends out \"Chairman Mao celebrates\".") == "public"
    assert mp.line_printing("Moscow television on the plenum.") == "reader:television"
    assert mp.line_printing("Ye Jianying's poem on the Long March.") == "reader:poem"
    assert mp.line_printing("The Politburo meets on the famine.") is None


def test_an_issue_cited_in_words_is_of_its_day():
    """STYLE 8c: an italic title and a full date, read or behind To check."""
    n = "[[w.a]], 241. To check: *New York Times*, July 14, 1963, at 1, 3; *Peking Review*, July 19, 1963, at 10."
    assert [d for d, _ in mp.issue_dates(n)] == ["1963-07-14", "1963-07-19"]
    assert mp.issue_dates("[[w.a]], 12 (Jan. 3, 1961).") == []


def test_an_act_put_in_a_noncommunist_place():
    """STYLE 8d: "in Morocco", "visits the Sudan"; not a nation named as a subject or a guest."""
    names = {"Morocco": ["ma"], "Jakarta": ["id"], "Moscow": ["ussr"], "United States": ["us"]}
    mp._NAMES.clear()
    mp._NAMES.update(names)
    assert mp.outside_named({"c": "Brezhnev in Morocco, welcomed by *Pravda*."}) == ["Morocco"]
    assert mp.outside_named({"c": "Zhou's farewell address on Radio Indonesia in Jakarta."}) == ["Jakarta"]
    assert mp.outside_named({"c": "Chen Yi at the reception of Morocco's chargé."}) == []
    assert mp.outside_named({"c": "Khrushchev in Moscow tells the United States."}) == []
    mp._NAMES.clear()


def test_strip_added():
    """STYLE 8e: the commit's inserted text taken out, or None where it was changed since."""
    n = "[[w.a]], 12. Made public: [[w.a]], 12 (1995). Names: Mao. Check: whether [[w.a]] prints the act."
    chunks = ["Made public: [[w.a]], 12 (1995). ", " Check: whether [[w.a]] prints the act."]
    assert mp.strip_added(n, chunks) == "[[w.a]], 12. Names: Mao."
    assert mp.strip_added("[[w.a]], 12. Names: Mao.", chunks) is None


def test_item_marks_a_chinese_work():
    w = dict(label="[[w.a]]", pin="III, 12", year=2009, chinese=True)
    assert mp.item(w) == "[[w.a]], III, 12 (2009; marking not seen)"
    w = dict(label="FRUS 1961–63, V", pin="", year=1998, chinese=False)
    assert mp.item(w) == "FRUS 1961–63, V (1998)"


def test_to_check_spans_leave_the_cited_by():
    n = "[[w.a]], 3. To check: [[w.b]], 7 (cited by [[w.a]], 3 n.2)."
    spans = mp.to_check_spans(n)
    assert mp.in_spans(n.index("[[w.b]]"), spans, n)
    assert not mp.in_spans(n.rindex("[[w.a]]"), spans, n)
    assert not mp.in_spans(0, spans, n)


# --- the capital (capitals.py) ---------------------------------------------------------------------------------------

def entry(c, thread="china-leadership", **kw):
    return dict(id="cal.x", date="1961-04-20", thread=thread, c=c, n="[[w.a]], 3.", **kw)


def test_a_ministry_paper_takes_peking():
    d = cap.decide(None, entry("The Foreign Ministry sends a note to the Indian embassy: a strong protest.",
                               thread="china"))
    assert d == {"place": "peking", "body": "Foreign Ministry", "gov": "prc"}
    d = cap.decide(None, entry("The Center 中共中央 forwards the Guangdong committee's report.", thread="china"))
    assert d["place"] == "peking"


def test_a_sitting_or_a_body_with_no_nation_outside_its_thread_is_left():
    assert cap.decide(None, entry("The Secretariat 书记处 on questions of international activities.",
                                  thread="china")) is None
    assert cap.decide(None, entry("The Center convenes a meeting on the famine.", thread="china")) is None
    assert cap.decide(None, entry("The Foreign Ministry sends a note to the embassy.", thread="france")) is None
    assert cap.decide(None, entry("The Foreign Ministry sends a note.", thread="china", place="shanghai")) is None
    assert cap.decide(None, entry("The Foreign Ministry sends a note.", thread="china",
                                  tags=["city:shanghai"])) is None


def test_the_other_governments():
    assert cap.decide(None, entry("The Soviet government tells the Chinese government that its experts go.",
                                  thread="china"))["place"] == "moscow"
    assert cap.decide(None, entry("The DRV government's statement: the Americans condemned.",
                                  thread="vietnam-diplomacy"))["place"] == "hanoi"
    assert cap.decide(None, entry("The Joint Chiefs to McNamara: every change reviewed.",
                                  thread="defense"))["place"] == "washington"
    assert cap.decide(None, entry("The Joint Chiefs send their own team to South Vietnam.", thread="defense")) is None
    assert cap.decide(None, entry("The CIA's memorandum to the station on the carbines.", thread="cuba")) is None


def test_add_check():
    assert cap.add_check("[[w.a]], 3. Names: Mao.") == "[[w.a]], 3. Names: Mao. Check: the place."


# --- the scripts on the fixture: they write, and a second run writes nothing (STYLE 7; capitals STYLE 3) -------------

def test_both_scripts_on_the_fixture_and_again(tmp_path):
    from conftest import fixture_copy
    root = fixture_copy(tmp_path / "fx")
    env = dict(os.environ, BIB_ROOT=root)
    for script in ("made_public_communist.py", "capitals.py"):
        subprocess.run([sys.executable, "-I", os.path.join(PLACES, script), "--root", root, "--write", "--quiet"],
                       check=True, env=env, capture_output=True, text=True)
    text = open(os.path.join(root, "lists", "cal", "196108.yaml"), encoding="utf-8").read()
    data = yaml.safe_load(text)
    notes = [e.get("n") or "" for e in data["entries"]]
    assert any("Made public: " in n and "marking not seen" in n for n in notes)
    assert any(e.get("place") == "peking" and (e.get("n") or "").endswith("Check: the place.")
               for e in data["entries"])
    assert os.path.exists(os.path.join(root, "notes", "made-public", "communist-for-reader.tsv"))
    for script in ("made_public_communist.py", "capitals.py"):
        r = subprocess.run([sys.executable, "-I", os.path.join(PLACES, script), "--root", root],
                           check=True, env=env, capture_output=True, text=True)
        assert "write" not in r.stdout and "place " not in r.stdout
        assert "('peking'" not in r.stdout and "('washington'" not in r.stdout
