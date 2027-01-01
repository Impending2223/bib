"""tools/docreads/typed_heads.py: a head typed before a document's link, tested against the document's row."""
import importlib.util
import os

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_s = importlib.util.spec_from_file_location("typed_heads", os.path.join(ROOT, "tools", "docreads", "typed_heads.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)


def r(**k):
    return {**dict.fromkeys(("key", "kind", "no", "by", "to", "parties", "body", "title", "date", "undated", "post", "sure"), ""), **k}


JFK, RUSK, LBJ = "John F. Kennedy|Kennedy|kennedy-john-f", "Dean Rusk|Rusk|rusk-dean", "Lyndon B. Johnson|Johnson|johnson-lyndon-b"
STATE, SAIGON = "the Department of State|State|@", "the Embassy in Saigon|Saigon|@"
MEMO = r(kind="Memorandum", by=RUSK, to=JFK, date="1961-02-07")
TEL = r(kind="Telegram", no="1149", by=SAIGON, to=STATE, date="1962-03-09")
TALK = r(kind="Record of conversation", parties=f"{RUSK}; others||+", date="1962-07-28")
SAME = [("Memorandum from Secretary of State Rusk to President Kennedy, ", MEMO), ("Rusk to Kennedy, Feb. 7, 4:30 p.m., ", MEMO), ("Memorandum, ", MEMO),
        ("Memorandum from Rusk to Kennedy, with its attachment, ", MEMO), ("Telegram from Rusk in Belgium to Kennedy, ", dict(MEMO, kind="Telegram")),
        ("Telegram 1149 from Frederick Nolting, Saigon, to the Department of State (Mar. 9, 1962, noon), ", TEL), ("Telegram from the Embassy in Vietnam, Mar. 9, 1345Z, ", TEL),
        ("Memorandum of conversations (July 28 and after, 1962), drafted by Crawford Sept. 5, ", TALK), ("SNIE 83.3–67, \"Prospects\", ", r(kind="Special National Intelligence Estimate", no="83.3-67"))]
STAY = [("Memorandum from Rusk to Kennedy, Feb. 8, ", MEMO, "date"), ("Memorandum from Rusk to Kennedy, Feb. 7, 1962, ", MEMO, "date"), ("Memorandum from Bundy to Kennedy, ", MEMO, "person"),
        ("Rusk to Johnson, ", MEMO, "person"), ("Letter from Rusk to Kennedy, ", MEMO, "kind"), ("Telegram 1150 from Saigon, ", TEL, "number"),
        ("Memorandum from Rusk to Kennedy (JCSM–45–61), ", MEMO, "gain"), ("Memorandum from Rusk and McNamara to Kennedy, ", MEMO, "gain"),
        ("Memorandum from Rusk to Kennedy, ", dict(MEMO, to=""), "gain"), ("Memorandum for the file by William C. Foster (Feb. 7, 1961), ", r(kind="Memorandum for the file", date="1961-02-07"), "gain"),
        ("Schultze to Kennedy, attached to Rusk's memorandum, ", MEMO, "part"), ("Memorandum, Appendix A, ", MEMO, "part")]


@pytest.mark.parametrize("h,row", SAME)
def test_same(h, row):
    assert T.test(h, row) == ("same", "")


@pytest.mark.parametrize("h,row,want", STAY)
def test_stay(h, row, want):
    assert T.test(h, row)[0] == want
