"""tools/sittings/parts.py (C7 [4eab] as the owner amended it on Dec. 16, 2026; queue item "Speeches as parts"): the
long sittings listed, and the speeches the line marks split into parts."""
import importlib.util
import os
import re
import subprocess
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SCRIPT = os.path.join(ROOT, "tools", "sittings", "parts.py")

spec = importlib.util.spec_from_file_location("sitting_parts", SCRIPT)
P = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)

LINE = ("The U.N. First Committee, 11 a.m., on Africa. The Chairman asks the Vice-Chairman to take his place. "
        "Stevenson: the Africans should shape the programme and the U.S. will help; more help is to go through the "
        "U.N. and the Economic Commission for Africa. Pakistan's Hasan: a regional programme on the Colombo Plan's "
        "model, planned by the Africans; an Africa Fund for pre-investment, governed by a committee of Africans. "
        "Nigeria's Wachuku: all Africa free within ten years at most; the U.S. has put forward no programme; a "
        "debate without one is a waste of time. Stevenson: yes. The draft is adopted unanimously, without a vote, "
        "as the Chairman proposes, and the Committee rises at 12:50 p.m. after a long debate on the programme, "
        "its fund and its committee of Africans, and Stevenson thanks the Chairman.")
NOTE = ("U.N. doc. [A/C.1/SR.1137](https://example.org/x), 3–6, paras. 1–23 (Mar. 23, 1961). Stevenson, 3–4, "
        "paras. 5–8; Hasan, 4–5, paras. 9–16. Made public: the summary record (1961). Names: Stevenson, Wachuku.")


# --- the sentences and the sitting (STYLE 1-2) ----------------------------------------------------------------------

def test_sentences_keep_abbreviations_quotations_and_brackets():
    ss = P.sentences('Johnson: "Can you write it? Send it to Jack." U.S. troops go (see A/C.1/L.2. here). Dec. 6, '
                     'Zhou: done.')
    assert ss == ['Johnson: "Can you write it? Send it to Jack."', "U.S. troops go (see A/C.1/L.2. here).",
                  "Dec. 6, Zhou: done."]


def test_a_sitting_and_what_is_not_one():
    assert P.is_sitting("NSC, 450th meeting, on Cuba. Dulles: oil.")
    assert P.is_sitting("Peking 北京. Zhu De 朱德 presides over the 124th meeting of the NPC Standing Committee. x")
    assert not P.is_sitting("Memorandum for the Special Group, prepared for its meeting of Nov. 10. x")
    assert not P.is_sitting("The White House, the Oval Room, an evening, with Johnson and O'Donnell. x")
    assert not P.is_sitting("Herter calls in Brosio on the Assembly presidency. x")
    assert not P.is_sitting("Kennedy, Rusk and Bundy talk at lunch about the long debate on the General Assembly.")


# --- the plan (STYLE 2-4, 6) -----------------------------------------------------------------------------------------

def test_the_speeches_of_substance_become_parts():
    e = {"id": "cal.x", "c": LINE, "tags": ["name:stevenson-adlai-e", "name:wachuku-jaja-anucha"]}
    newc, taken = P.plan(e, ["Stevenson", "Wachuku"])
    assert [w for w, _ in taken] == ["Stevenson", "Pakistan's Hasan", "Nigeria's Wachuku"]
    assert taken[1][1].startswith("Pakistan's Hasan: a regional programme")
    assert "Stevenson: yes." in newc                                    # too short: stays in the sitting's line
    assert "Stevenson, Pakistan's Hasan and Nigeria's Wachuku speak (below)." in newc
    assert "The draft is adopted unanimously" in newc                   # an act of the sitting ends the speech
    assert newc.startswith("The U.N. First Committee, 11 a.m., on Africa. The Chairman asks")


def test_one_speech_is_left_for_a_reader():
    e = {"id": "cal.x", "c": "NSC meeting. Dulles: " + "the Soviets will make much of it " * 4 + ". Gates: yes.",
         "tags": ["name:dulles-allen-w", "name:gates-thomas-s-jr"]}
    assert P.plan(e, ["Dulles", "Gates"]) == "one speech or none marked"


def test_speaker_runs_and_names():
    assert P.speak(["Dillon", "Dillon", "McCone"]) == "Dillon (twice) and McCone speak (below)."
    assert P.speak(["Mao"]) == "Mao speaks (below)."


def test_the_parts_note_and_the_sittings_names():
    n = P.part_note(NOTE, "cal.x", ["Stevenson"], "Stevenson")
    assert n == ("U.N. doc. [A/C.1/SR.1137](https://example.org/x), 3–6, paras. 1–23 (Mar. 23, 1961). Stevenson, "
                 "3–4, paras. 5–8. Made public: the summary record (1961). See [[cal.x]]. Names: Stevenson.")
    assert P.part_note(NOTE, "cal.x", [], "Pakistan's Hasan").endswith("Hasan, 4–5, paras. 9–16. Made public: the "
                                                                       "summary record (1961). See [[cal.x]].")
    assert P.parent_note(NOTE, ["Stevenson", "Wachuku"], ["Stevenson"]).endswith("Names: Stevenson.")


# --- the script on the fixture: it writes, and a second run splits nothing (STYLE 5-7) -----------------------------

def test_the_script_on_the_fixture_and_again(tmp_path):
    from conftest import fixture_copy
    root = fixture_copy(tmp_path / "fx")
    path = os.path.join(root, "lists", "cal", "196104.yaml")
    text = open(path, encoding="utf-8").read()
    block = ("  - id: cal.1961-04-23.africa-test\n    when: Apr. 23\n    date: '1961-04-23'\n    place: nyc\n"
             "    thread: africa\n    also: [united-nations]\n"
             "    c: '" + LINE.replace("'", "''") + "'\n    n: '" + NOTE.replace("'", "''") + "'\n"
             "    tags: [name:stevenson-adlai-e, name:wachuku-jaja-anucha, polity:us]\n")
    text = text.replace("entries:\n", "entries:\n" + block, 1)
    open(path, "w", encoding="utf-8").write(text)
    env = dict(os.environ, BIB_ROOT=root)
    subprocess.run([sys.executable, "-I", SCRIPT, "--root", root, "--write", "--quiet"], check=True, env=env,
                   capture_output=True, text=True)
    data = yaml.safe_load(open(path, encoding="utf-8").read())
    by = {e["id"]: e for e in data["entries"]}
    parent = by["cal.1961-04-23.africa-test"]
    parts = [e for e in data["entries"] if e.get("part_of") == "cal.1961-04-23.africa-test"]
    assert len(parts) == 3
    assert "speak (below)." in parent["c"]
    assert parts[0]["thread"] == "africa" and parts[0]["place"] == "nyc" and parts[0]["also"] == ["united-nations"]
    assert parts[1]["follows"] == [parts[0]["id"]] and "follows" not in parts[0]
    assert parts[0]["tags"] == ["name:stevenson-adlai-e", "polity:us"]
    assert "See [[cal.1961-04-23.africa-test]]." in parts[2]["n"]
    listed = open(os.path.join(root, "notes", "sittings", "long-sittings-for-reader.tsv"), encoding="utf-8").read()
    assert "cal.1961-04-23.africa-test\t" in listed and "split: 3 parts" in listed
    r = subprocess.run([sys.executable, "-I", SCRIPT, "--root", root, "--write", "--quiet"], check=True, env=env,
                       capture_output=True, text=True)
    assert not re.search(r"\d  split$", r.stdout, re.M)
    again = yaml.safe_load(open(path, encoding="utf-8").read())
    assert len([e for e in again["entries"] if e.get("part_of") == "cal.1961-04-23.africa-test"]) == 3
