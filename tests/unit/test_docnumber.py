"""docnumber.py: a document's form and number in a calendar entry's line (C9 [e0be]), the detector and its two levels:
a warning in check, an error in patch-check for a number a patch puts in a line. Written Dec. 18, 2026, from the hits
on main's calendar and the model trial's patches (docnumber.py, STYLE 3). A row that fails is a change of behaviour."""
import pytest

from bib import check, docnumber, patchcheck, store


def cal(c, **kw):
    e = {"id": "cal.1961-04-20.cuba", "date": "1961-04-20", "when": "Apr. 20", "thread": "cuba", "c": c, "n": "Src, 1."}
    e.update(kw)
    return e


TRUE = [
    ("The Embassy at Brussels, by telegram 480, comments on reports of rising anti-American feeling.", ["telegram 480"]),
    ("The Embassy at Brussels, as telegram 768, sends Part II.", ["telegram 768"]),
    ("The Embassy at Belgrade (telegram 543, signed Lisle) reports Yugoslav concern.", ["telegram 543"]),
    ("Thompson, instructed in Deptel 660, sees Gromyko.", ["Deptel 660"]),
    ("Kennedy to Lodge, Deptel 431, answering Embtel 1234.", ["Deptel 431", "Embtel 1234"]),
    ("Cordier concurs, by cables 277 to Vientiane and 719 to Bangkok.", ["cables 277"]),
    ("The Secretariat's secret cable no. 117 to the zone.", ["cable no. 117"]),
    ("The Secretariat to the Nam Bộ Executive Committee, cable no. 35/NB: a campaign.", ["cable no. 35/"]),
    ("The Department's circular airgram A-2 on the Korean uprising.", ["airgram A-2"]),
    ("Rusk to Lodge, msg 753, eyes only.", ["msg 753"]),
    ("The Department, in Tosec 71 to New York, reports Kohler's talk.", ["Tosec 71"]),
    ("The Mission to NATO at Paris, Polto 480, on the meeting.", ["Polto 480"]),
    ("The Embassy at La Paz reports in despatch 597 a statement of Guevara.", ["despatch 597"]),
    ("Telegram 1123 from USUN reports the vote.", ["Telegram 1123"]),
    ("Stevenson reports it in Secto 36.", ["Secto 36"]),
]

FALSE = [
    "The Embassy's telegram of Sept. 7 reports the vote.",
    "Kennedy cables Macmillan: no urgent need for atmospheric tests.",
    "Kennedy to Macmillan, in reply to his message of the 7th.",
    "The Army is to dispatch 500 troops to Oxford.",
    "The cable carries 2,000 words.",
    "The message ran to 12 pages.",
    "NSAM 109 directs the Pentagon to plan for Laos.",
    "NIE 13-61 judges the Chinese economy.",
    "The Secretariat amends directive no. 157.",
    "ECOSOC adopts resolution 799.",
    "Rusk cabled 3 Embassies.",
]


@pytest.mark.parametrize("c,want", TRUE)
def test_true(c, want):
    assert docnumber.hits(cal(c)) == want


@pytest.mark.parametrize("c", FALSE)
def test_false(c):
    assert docnumber.hits(cal(c)) == []


def test_the_lines_only():
    assert docnumber.hits(cal("Rusk sees Gromyko.", n="FRUS 1961-63, V, doc. 120 (telegram 662 from Moscow).")) == []
    assert docnumber.hits(cal(["Rusk sees Gromyko.", "He reports it in telegram 662."])) == ["telegram 662"]
    assert docnumber.hits(cal("Rusk sees Gromyko.", c2="Reported in telegram 662.")) == ["telegram 662"]


def test_finding_and_tag():
    e = cal("Thompson, instructed in Deptel 660, sees Gromyko.")
    assert "Deptel 660" in docnumber.finding(e) and "C9 [e0be]" in docnumber.finding(e)
    assert docnumber.finding(dict(e, tags=["ok:doc-number"])) is None
    assert docnumber.finding(cal("Thompson sees Gromyko.")) is None


def test_new_finding():
    old = cal("Thompson, instructed in Deptel 660, sees Gromyko.")
    assert docnumber.new_finding(None, old)                                   # an add
    assert docnumber.new_finding(old, dict(old, c=old["c"] + " At 4 p.m.")) is None   # held before: not the patch's
    two = dict(old, c=old["c"] + " He reports in telegram 662.")
    assert "telegram 662" in docnumber.new_finding(old, two) and "Deptel 660" not in docnumber.new_finding(old, two)
    assert docnumber.new_finding(old, dict(two, tags=["ok:doc-number"])) is None


# -- the two levels, on the fixture (April 1961) -------------------------------------------------------------------------
EID = "cal.1961-04-30.cuba-bay-of-pigs"


def patch_errors(tmp_path, ops):
    series = store.Series()
    base = store.rev(series.get(EID)[2])
    p = tmp_path / "2026-12-18-fx.yaml"
    p.write_text("patch: fx-doc-number\nby: tests\nops:\n" + ops.replace("BASE", base), encoding="utf-8")
    errors, _ = patchcheck.check(series, str(p))
    return [x for x in errors if "[doc-number]" in x]


def add(c, tags=""):
    return ("  - add:\n      section: '196104'\n      entry: {id: cal.1961-04-29.fx, when: Apr. 29, date: '1961-04-29', "
            f"thread: cuba-bay-of-pigs, c: '{c}', n: A note.{tags}}}\n")


def test_patch_check_add(tmp_path):
    errs = patch_errors(tmp_path, add("The Department, by telegram 660, instructs Thompson."))
    assert len(errs) == 1 and errs[0].startswith("cal.1961-04-29.fx: ") and "telegram 660" in errs[0]
    assert patch_errors(tmp_path, add("The Department instructs Thompson.")) == []
    assert patch_errors(tmp_path, add("The Department, by telegram 660, instructs Thompson.",
                                      ", tags: [ok:doc-number]")) == []


def test_patch_check_edit(tmp_path):
    errs = patch_errors(tmp_path, f"  - edit: {{id: {EID}, base: 'BASE', set: {{c: 'Rusk reports in Embtel 12.'}}}}\n")
    assert len(errs) == 1 and errs[0].startswith(EID + ": ") and "Embtel 12" in errs[0]


def test_check_warns():
    series = store.Series()
    lst, sec, e = series.get(EID)
    got = [(lvl, rule) for lvl, _, rule in check.entry_problems(series, lst, sec, dict(e, c="Rusk reports in Embtel 12."))]
    assert (check.WARN, "doc-number") in got
    assert not [r for _, _, r in check.entry_problems(series, lst, sec, dict(e, c="Rusk reports."))
                if r == "doc-number"]
