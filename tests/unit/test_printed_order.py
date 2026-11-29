"""tools/sequence/printed_order.py: the printed-order sweep by script (owner-rulings 93). Each test pins a rule of its
STYLE on entries made up for the test; a failure is a change of behaviour.
"""
import importlib.util
import os

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(os.path.dirname(os.path.dirname(HERE)), "tools", "sequence", "printed_order.py")
_spec = importlib.util.spec_from_file_location("printed_order", PATH)
po = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(po)

CHEN = "w.chen-yi-nianpu"
ZHOU = "w.zhou-enlai-nianpu-1949"
YANG = "w.yang-shangkun-riji"
WENGAO = "w.jianguo-yilai-mao-zedong"


def ent(i, n, date="1964-06-05", **kw):
    e = {"id": f"cal.{date}.china-leadership{'-' + str(i) if i > 1 else ''}", "when": "June 5", "date": date,
         "thread": "china-zhou", "c": f"Item {i}.", "n": n}
    e.update(kw)
    return e


def run(entries, existing=None, held=()):
    ex = existing or {e["id"]: set() for e in entries}
    return po.day(entries, ex, held)


def pairs(links):
    return {(ls[0].later.rsplit(".", 1)[1], ls[0].earlier.rsplit(".", 1)[1]) for ls in links}


# STYLE 2: pages

def test_pages_forms():
    assert po.pages(", II, 482") == ("II", 482, 482, "482", ((482, 482),))
    assert po.pages(", 919–20")[1:3] == (919, 920)
    assert po.pages(", II, 508–9")[1:3] == (508, 509)
    assert po.pages(", 9 n.15")[1:3] == (9, 9)
    assert po.pages(", 137, 164")[4] == ((137, 137), (164, 164))
    assert po.pages(", June 7, 1968, 1395") is None
    assert po.pages(", xvii") is None
    assert po.pages(", IV, May 3, 1960") is None


def test_cites_reads_works_runs_only():
    n = (f"[[{CHEN}]], 919 (June 5, 1964); [[w.other-book]], 12. Check: [[{ZHOU}]], II, 500. "
         f"To check: [[{YANG}]], I, 4. Made public: [[{WENGAO}]], XV, 3. Names: Chen Yi.")
    got = po.cites(n)
    assert set(got) == {CHEN}
    assert got[CHEN].paren == "June 5, 1964"


def test_cites_joins_one_card_cited_twice():
    got = po.cites(f"[[{CHEN}]], 919; [[{CHEN}]], 921–22.")[CHEN]
    assert (got.first, got.last, got.text) == (919, 922, "919, 921–22")


# STYLE 3: who takes part

def test_one_day_and_spans():
    for w, ok in [("June 10", True), ("Mar. 27, night", True), ("June 1–2", False), ("June 1 and 3", False),
                  ("By June 1", False), ("Aug. 24, 26", False), ("July 3 or 4", False)]:
        assert po.one_day({"date": "1962-06-01", "when": w}) is ok, w


def test_paren_day():
    assert po.paren_day("June 10, 1962", "1962") == "1962-06-10"
    assert po.paren_day("Jan. 7–17, 1960; the meeting", "1960") == "span"
    assert po.paren_day("the meeting", "1960") is None


# STYLE 4: the pages' order

def C(a, b=None, vol=None, spans=None):
    b = a if b is None else b
    return po.Cite("w.x", vol, a, b, str(a), "", spans or ((a, b),))


def test_before():
    assert po.before(C(482), C(483)) is True
    assert po.before(C(483), C(482)) is False
    assert po.before(C(482), C(482)) is None                 # same page
    assert po.before(C(482, 484), C(483)) is None            # one inside the other
    assert po.before(C(482, 483), C(483)) is True            # B begins where A ends
    assert po.before(C(482, vol="II"), C(483, vol="III")) is None
    assert po.before(C(771, 779, spans=((771, 772), (775, 779))), C(776, 777)) is None


def test_chain_links_only_the_entry_directly_before():
    es = [ent(1, f"[[{CHEN}]], 919."), ent(2, f"[[{CHEN}]], 920."), ent(3, f"[[{CHEN}]], 921.")]
    links, hand, _ = run(es)
    assert pairs(links) == {("china-leadership-2", "china-leadership"), ("china-leadership-3", "china-leadership-2")}
    assert hand == []


def test_same_page_goes_to_the_hand_list_and_a_tie_group_is_followed_by_both():
    es = [ent(1, f"[[{CHEN}]], 919."), ent(2, f"[[{CHEN}]], 919."), ent(3, f"[[{CHEN}]], 920.")]
    links, hand, _ = run(es)
    assert pairs(links) == {("china-leadership-3", "china-leadership"), ("china-leadership-3", "china-leadership-2")}
    assert [h.reason for h in hand] == ["same page"]
    op, = po.ops(links)
    assert op["add"] == ["cal.1964-06-05.china-leadership", "cal.1964-06-05.china-leadership-2"]
    assert op["basis"] == f"the printed order alone ([[{CHEN}]], 919, 920)"


# STYLE 5: what stops a link

def test_an_existing_link_settles_or_contradicts():
    es = [ent(1, f"[[{CHEN}]], 919."), ent(2, f"[[{CHEN}]], 920.")]
    a, b = es[0]["id"], es[1]["id"]
    links, hand, counts = run(es, {a: set(), b: {a}})
    assert not links and not hand and counts["settled already"] == 1
    links, hand, _ = run(es, {a: {b}, b: set()})
    assert not links and hand[0].reason == "an existing link bears on it"


def test_a_time_against_the_pages_takes_the_day():
    es = [ent(1, f"[[{CHEN}]], 919.", time="1964-06-05T12:00Z"), ent(2, f"[[{CHEN}]], 920.", time="1964-06-05T02:00Z"),
          ent(3, f"[[{CHEN}]], 921.")]
    links, hand, _ = run(es)
    assert not links
    assert {h.reason.split(" (")[0] for h in hand} == {"a time bears on it", "out of order that day"}


def test_parts_of_the_day_against_the_pages():
    es = [ent(1, f"[[{CHEN}]], 919.", c="Chen Yi, evening, a banquet."), ent(2, f"[[{CHEN}]], 920 (June 5, 1964; 上午).")]
    links, hand, _ = run(es)
    assert not links and hand[0].reason == "a time bears on it"
    assert po.day_parts("the next morning") is None
    assert po.day_parts("until 2 a.m.") == (0, 30)


def test_times_that_already_place_the_pair_need_no_link():
    es = [ent(1, f"[[{CHEN}]], 919.", time="1964-06-05T02:00Z"), ent(2, f"[[{CHEN}]], 920.", time="1964-06-05T08:00Z")]
    links, hand, counts = run(es)
    assert not links and not hand and counts["times already place them"] == 1


def test_two_volumes_that_disagree():
    es = [ent(1, f"[[{CHEN}]], 919; [[{ZHOU}]], II, 560."), ent(2, f"[[{CHEN}]], 920; [[{ZHOU}]], II, 559.")]
    links, hand, _ = run(es)
    assert not links and {h.reason for h in hand} == {"volumes disagree"} and len(hand) == 2


def test_two_volumes_that_agree_give_one_op_naming_both():
    es = [ent(1, f"[[{CHEN}]], 919; [[{ZHOU}]], II, 559."), ent(2, f"[[{CHEN}]], 920; [[{ZHOU}]], II, 560.")]
    links, hand, _ = run(es)
    op, = po.ops(links)
    assert op["basis"] in (f"the printed order alone ([[{CHEN}]], 919, 920; [[{ZHOU}]], II, 559, 560)",
                           f"the printed order alone ([[{ZHOU}]], II, 559, 560; [[{CHEN}]], 919, 920)")


def test_a_day_an_audit_found_out_of_order():
    es = [ent(1, f"[[{ZHOU}]], II, 576.", date="1963-09-05"), ent(2, f"[[{ZHOU}]], II, 577.", date="1963-09-05")]
    links, hand, _ = run(es)
    assert not links and hand[0].reason.startswith("out of order that day (notes/sequence/rerule/audit-printed-c.md")


def test_a_diary_or_documents_need_the_text_dated_to_the_day():
    es = [ent(1, f"[[{YANG}]], II, 4 (June 5, 1964)."), ent(2, f"[[{YANG}]], II, 5 (June 5, 1964).")]
    links, hand, _ = run(es)
    op, = po.ops(links)
    assert op["basis"] == f"the diary's order alone ([[{YANG}]], II, 4, 5)"
    es = [ent(1, f"[[{WENGAO}]], XV, 4 (June 5, 1964)."), ent(2, f"[[{WENGAO}]], XV, 9.")]
    links, hand, _ = run(es)
    assert not links and hand[0].reason == "the text's date not given"


def test_spans_and_other_days_take_no_part():
    es = [ent(1, f"[[{CHEN}]], 919."), ent(2, f"[[{CHEN}]], 920.", when="June 5–7"),
          ent(3, f"[[{CHEN}]], 921 (June 4, 1964).")]
    links, hand, counts = run(es)
    assert not links and not hand
    assert counts["a span"] == 1 and counts["another day's heading"] == 1


def test_pages_far_apart_and_subentries_and_notes():
    links, hand, _ = run([ent(1, f"[[{CHEN}]], 919."), ent(2, f"[[{CHEN}]], 930.")])
    assert hand[0].reason == "pages far apart"
    es = [ent(1, f"[[{CHEN}]], 919."), ent(2, f"[[{CHEN}]], 920.", part_of="cal.1964-06-05.other")]
    assert run(es)[1][0].reason == "a subentry"
    es = [ent(1, f"[[{CHEN}]], 919."), ent(2, f"[[{CHEN}]], 920. Check: which came first, the talk or the visit.")]
    assert run(es)[1][0].reason == "a note bears on it"
    es = [ent(1, f"[[{CHEN}]], 919."), ent(2, f"[[{CHEN}]], 920. See [[cal.1964-06-05.china-leadership]].")]
    assert pairs(run(es)[0]) == {("china-leadership-2", "china-leadership")}


def test_a_link_that_would_break_a_clock_through_the_tree():
    es = [ent(1, f"[[{CHEN}]], 919.", time="1964-06-05T12:00Z"), ent(2, f"[[{CHEN}]], 920."),
          ent(3, "No chronology.", time="1964-06-05T08:00Z")]
    a, b, c = (e["id"] for e in es)
    links, hand, _ = run(es, {a: set(), b: set(), c: {b}})       # the tree: 3 after 2; so 2 after 1 puts 3 after 1
    assert not links and hand[0].reason == "a time bears on it"


# STYLE 6: the held links

def test_held_links():
    es = [ent(1, f"[[{CHEN}]], 919."), ent(2, f"[[{CHEN}]], 919."), ent(3, f"[[{CHEN}]], 920.")]
    a, b, c = (e["id"] for e in es)
    links, hand, counts = run(es, held=[(b, a, CHEN), (c, b, CHEN)])
    assert [(h.later, h.earlier, h.reason, h.source) for h in hand] == [(b, a, "same page", "held")]
    assert counts["held, found by the sweep"] == 1


# STYLE 7: the patch

def test_render_patch_reads_back_in_the_held_patch_form():
    es = [ent(1, f"[[{CHEN}]], 919."), ent(2, f"[[{CHEN}]], 920.")]
    text = po.render_patch(po.ops(run(es)[0]), "the script")
    d = yaml.safe_load(text)
    assert d["patch"] == "2026-11-29-sequence-printed-script"
    assert d["ops"] == [{"follows": {"id": es[1]["id"], "add": [es[0]["id"]],
                                     "basis": f"the printed order alone ([[{CHEN}]], 919, 920)"}}]
    rows = po.render_hand([po.Hand("a", "b", "1964-06-05", CHEN, C(919), C(919), "same page", "sweep")]).splitlines()
    assert rows[0].split("\t") == ["id", "might follow", "day", "work and pages", "why", "from"]
    assert rows[1].split("\t")[3] == f"{CHEN}: 919 | 919"


def test_an_editors_note_in_a_collection_stands_with_its_text():
    es = [ent(1, f"[[{WENGAO}]], XVI, 359 (June 5, 1964; Mao's note of June 5)."),
          ent(2, f"[[{WENGAO}]], XVI, 419 (June 5, 1964; note 3 to Mao's note of Sept. 29).")]
    links, hand, _ = run(es)
    assert not links and hand[0].reason == "a note to another text"


def test_a_month_the_audit_of_group_c_swept():
    es = [ent(1, f"[[{CHEN}]], 919.", date="1962-06-05"), ent(2, f"[[{CHEN}]], 920.", date="1962-06-05"),
          ent(3, f"[[{CHEN}]], 921.", date="1962-06-05")]
    a, b, c = (e["id"] for e in es)
    links, hand, _ = run(es, held=[(c, b, CHEN)])
    assert pairs(links) == {("china-leadership-3", "china-leadership-2")}
    assert [h.reason.split(" (")[0] for h in hand] == ["an audit read the page and wrote no link"]


def test_days_a_note_of_the_re_ruling_leaves_unlinked(tmp_path):
    d = tmp_path / "notes" / "sequence" / "rerule"
    d.mkdir(parents=True)
    (d / "audit-printed-x.md").write_text("# 1966\n\n- Mar. 10, 1967: not on the page. No link.\n- Mar. 12: linked.\n")
    (d / "audit-printed-c.md").write_text("- June 5, 1964: No link.\n")
    assert po.noted_days(str(tmp_path)) == {"1967-03-10": "notes/sequence/rerule/audit-printed-x.md"}
    es = [ent(1, f"[[{CHEN}]], 919."), ent(2, f"[[{CHEN}]], 920.")]
    links, hand, _ = po.day(es, {e["id"]: set() for e in es}, (), {"1964-06-05": "the note"})
    assert not links and hand[0].reason.startswith("a note of the re-ruling leaves a pair of the day unlinked")
