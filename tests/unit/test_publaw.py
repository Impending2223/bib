"""The Statutes and Code cites of public laws (tools/bib/publaw.py, tools/statutes/)."""
import importlib.util
import os

import pytest

from bib import executive, publaw, store

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


@pytest.fixture(autouse=True)
def the_data(monkeypatch):
    """The series' own files, which the fixture's root has not."""
    monkeypatch.setattr(store, "ROOT", REPO)
    monkeypatch.setattr(publaw, "_D", {})
    monkeypatch.setattr(publaw, "_BY", {})
    monkeypatch.setattr(executive, "_USC", None)


def script(name):
    s = importlib.util.spec_from_file_location(name, os.path.join(REPO, "tools", "statutes", name + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def plain(x):
    import re
    return re.sub(r"\]\([^)]*\)", "]", x).replace("\u00a0", " ")


@pytest.mark.parametrize("day, want", [("1958-08-23", "(1958)"), ("1960-07-06", "(1958 Supp. II)"), ("1963-12-31", "(1958 Supp. V)"),
                                       ("1964-07-02", "(1964)"), ("1965-08-06", "(1964 Supp. I)"), ("1970-01-01", "(1964 Supp. V)"),
                                       ("1970-12-31", "(1970)"), ("1972-02-07", "(1970 Supp. II)")])
def test_the_printing_of_the_day(day, want):
    assert publaw.label(*publaw.edition(day)) == want


def test_sections_in_the_codes_order():
    ss = ["2000a-4", "2000h-6", "2000a", "2349z", "2349aa", "1999", "2000a-10"]
    assert sorted(ss, key=publaw.key) == ["1999", "2000a", "2000a-4", "2000a-10", "2000h-6", "2349z", "2349aa"]
    assert publaw.sections("1101 nt, 1651-1656, 2000a-1, 2292f to 2292q") == [
        ("1101", True, "1101"), ("1651", False, "1656"), ("2000a-1", False, "2000a-1"), ("2292f", False, "2292q")]


def test_a_new_chapter_is_a_run_and_moved_sections_go_back():
    assert plain(publaw.code("89-110")) == "[42 U.S.C. §§ 1971, 1973–1973p] (1964 Supp. I)"          # today's Title 52
    assert plain(publaw.code("88-352")).startswith("[42 U.S.C. §§ 2000a–2000h-6]")
    assert plain(publaw.code("88-365")) == "[49 U.S.C. §§ 1601–1611] (1964)"
    assert "uscode1964-009042021" in publaw.code("88-352")


def test_the_acts_own_chapter_leads():
    assert plain(publaw.code("89-670")).startswith("[49 U.S.C. §§ 1651–1659]")     # the Transportation Act
    assert plain(publaw.code("88-272")) == "scattered sections of 26 and 42 U.S.C. (1964)"      # a tax act amends


def test_a_section_is_pinned():
    assert plain(publaw.stat("88-352", "703")) == "[78 Stat. 241, 255]"
    assert publaw.stat("88-352", "703").endswith("STATUTE-78-Pg241.pdf#page=15)")
    assert plain(publaw.code("88-352", "703")) == "[42 U.S.C. § 2000e-2] (1964)"


def test_what_is_not_told():
    assert publaw.code("88-408") is None and not publaw.rewritten("88-408")      # the Gulf of Tonkin resolution: uncodified
    assert publaw.code("88-210") is None and publaw.rewritten("88-210")          # rewritten whole, not looked up
    assert plain(publaw.code("89-329")) == "[20 U.S.C. §§ 1001–1144] (1964 Supp. I)"      # in part: its new chapter


def test_the_law_a_link_names():
    assert publaw.at(74, 330, "https://x/STATUTE-74-Pg330-2.pdf") == "86-592"
    assert publaw.at(74, 330) is None                                             # two laws begin on the page


def turn(m, c, laws=None, day="1963-12-24", said=None, i="cal.x"):
    """A calendar line put through the script: its text, its `us_laws`."""
    es, rows = m.line({"id": i, "date": day, "when": "", "us_laws": laws}, c, m.bills(),
                      (lambda why, what: said.append(why)) if said is not None else lambda *a: None)
    return m.put(c, es), rows


def test_a_line_names_its_laws_and_the_script_writes_once():
    m, said = script("cite_laws"), []
    say = lambda why, what: said.append(why)
    line = "Eisenhower signs P.L. 86-502: S. 2611, a bill."
    assert turn(m, line) == (line, {"86-502": "P.L. 86-502"})
    assert turn(m, line, {"86-502": "P.L. 86-502"}) == (line, {"86-502": "P.L. 86-502"})
    note = "CQ (Public Law 88-365). To check: Public Law 86-592 (cited)."
    once = m.put(note, m.edits(note, "n", False, say))
    assert plain(once) == "CQ (Public Law 88-365, [78 Stat. 302], [49 U.S.C. §§ 1601–1611] (1964)). To check: Public Law 86-592 (cited)."
    assert m.edits(once, "n", False, say) == []
    assert m.edits(note, "n", False, say, {"88-365"}) == []                  # the line names it: cited there
    assert m.edits("CQ on P.L. 88-138 to 88-147.", "n", False, say) == [] and "in a run of laws" in said
    assert turn(m, 'He said "Public Law 88-365 is dead" today.', said=said)[1] == {} and "in a quotation" in said


L1 = {"83-480": "[68 Stat. 454](https://www.govinfo.gov/content/pkg/STATUTE-68/pdf/STATUTE-68-Pg454-2.pdf)",
      "86-384": "[73 Stat. 719](https://www.govinfo.gov/content/pkg/STATUTE-73/pdf/STATUTE-73-Pg719.pdf)",
      "89-10": "[79 Stat. 27](https://www.govinfo.gov/content/pkg/STATUTE-79/pdf/STATUTE-79-Pg27.pdf)",
      "89-97": "[79 Stat. 286](https://www.govinfo.gov/content/pkg/STATUTE-79/pdf/STATUTE-79-Pg286.pdf)"}


@pytest.mark.parametrize("line, want, laws", [
    ("More PL 480 (83-480) wheat.", "More PL 480 wheat.", {"83-480": "PL 480"}),
    ("The Trade Act (P.L. 480 (83-480)), by request.", "The Trade Act (P.L. 480), by request.", {"83-480": "P.L. 480"}),
    ("Medicare (Public Law 89-97, 89-97): signed.", "Medicare (Public Law 89-97): signed.", {"89-97": "Public Law 89-97"}),
    ("Eisenhower signs S. 99, 89-97, a headquarters.", "Eisenhower signs S. 99, a headquarters.", {"89-97": "S. 99"}),
    ("Passes P.L. 89-97, 89-97, on the tax.", "Passes P.L. 89-97 on the tax.", {"89-97": "P.L. 89-97"}),
    ("The law, P.L. 89-97, 89-97, leaves it.", "The law, P.L. 89-97, leaves it.", {"89-97": "P.L. 89-97"}),
    ("The Higher Education Act of 1965, 89-97, signed: aid.", "The Higher Education Act of 1965 signed: aid.",
     {"89-97": "Higher Education Act of 1965"}),
    ("Elementary and Secondary Education Act signed, 89-10. Aid.", "Elementary and Secondary Education Act signed. Aid.",
     {"89-10": "Elementary and Secondary Education Act"}),
    ("Peace Corps Act amended, 89-97: more.", "Peace Corps Act amended: more.", {"89-97": "Peace Corps Act amended"}),
])
def test_a_link_leaves_the_line_with_its_commas(line, want, laws):
    """publaw.py, STYLE 7; a link stands where the line here has the bare number after a comma or in parentheses."""
    import re
    m = script("cite_laws")
    c = re.sub(r"(?<=\()(83-480)(?=\))|(?<=, )(\d\d-\d+)", lambda x: L1[x[0]], line)
    assert turn(m, c, day="1901-01-01") == (want, laws)


def test_a_link_with_no_law_or_no_words_stays_and_is_told():
    m, said = script("cite_laws"), []
    c = "To the States, [79 Stat. 1327](https://www.govinfo.gov/content/pkg/STATUTE-79/pdf/STATUTE-79-Pg1327.pdf)."
    assert turn(m, c, said=said) == (c, {}) and len(said) == 1
    c = f"The House agrees; signed July 30, {L1['89-97']}."
    assert turn(m, c, said=said) == (c, {}) and len(said) == 2


def test_a_row_follows_the_lines_new_words():
    m, said = script("cite_laws"), []
    assert turn(m, "Public Law 89-97 signed.", {"89-97": "Medicare bill"}, said=said)[1] == {"89-97": "Public Law 89-97"} and not said
    assert turn(m, "The aid bill signed.", {"89-97": "Medicare bill"}, said=said)[1] == {"89-97": "Medicare bill"}
    assert said == ["its words are not in the line"]


def test_a_note_gives_up_the_cite_its_line_has():
    m, say = script("cite_laws"), lambda *a: None
    x = L1["89-97"]
    assert m.doubled(f"{x} (Pub. L. 89-97, July 30, 1965); [[w.a]], 9.", "89-97", say) == "[[w.a]], 9."
    assert m.doubled(f"[[w.a]], 9; {x}. Names: Johnson.", "89-97", say) == "[[w.a]], 9. Names: Johnson."
    assert m.doubled(f"[[w.a]], 9 (Public Law 89-97, {x}).", "89-97", say) == "[[w.a]], 9 (Public Law 89-97)."
    said = []
    kept = f"{x} (the $500 million)."
    assert m.doubled(kept, "89-97", lambda why, what: said.append(what)) == kept and said == ["89-97"]


def test_the_claim_map_goes_with_the_line():
    from bib import claims
    m = script("cite_laws")
    c, new = f"Medicare signed, {L1['89-97']}.", "Medicare signed."
    u = L1["89-97"][15:-1]
    e = {"c": new, "us_laws": {"89-97": "Medicare"}, "src": {"c": claims.chash(c), "rows": [f"{u}#page=3: a", "w.a 9: a"]}}
    m.remap(e, c, new)
    assert e["src"] == {"c": claims.chash(new), "rows": [f"{u}: a", "w.a 9: a"]} and claims.current(e["src"], new)


def said(pl, words):
    return publaw.sentences_of([(pl, words, 0, None)])[0]


def test_the_footnotes_sentence():
    """The year is the law's own, not the entry's (the owner, Dec. 31, 2026: PL 480 is of 1954, in an entry of 1960)."""
    s = said("83-480", "PL 480")
    assert plain(s) == '"PL 480": Pub. L. No. 83-480, [68 Stat. 454] (1954) (codified at [7 U.S.C. §§ 1691–1724] (1958)).'
    assert plain(said("88-272", "Revenue Act")).endswith("[78 Stat. 19] (1964) (codified in scattered sections of 26 and 42 U.S.C. (1964)).")
    assert plain(said("88-408", "Southeast Asia resolution")) == \
        '"Southeast Asia resolution": Pub. L. No. 88-408, [78 Stat. 384] (1964).'                       # uncodified
    assert plain(said("88-352", 'the "rights" bill')).startswith("\"the 'rights' bill\": Pub. L. No. 88-352, ")
    assert said("91-190", "Environmental Policy Act").count("(1970)") == 1                      # 83 Stat., Jan. 1, 1970
    assert plain(publaw.stat("88-423")) == "[78 Stat. 397]" and publaw.stat("88-423").endswith("Pg396.pdf#page=2)")


def test_a_section_the_line_names_is_pinned():
    e = {"c": "To amend sec. 703 of P.L. 88-352, he says; Public Law 480 too.", "us_laws": {"83-480": "Public Law 480", "88-352": "P.L. 88-352"}}
    assert [(pl, sec) for pl, _, _, sec in publaw.named(e)] == [("88-352", "703"), ("83-480", None)]


@pytest.mark.parametrize("note, want", [
    ("", "S."), ("[[w.a]], 9.", "[[w.a]], 9. S."), ("[[w.a]], 9", "[[w.a]], 9. S."),
    ("[[w.a]], 9; [[w.b]], 7. Remarks at the Signing, [1965 Pub. Papers 811](https://x) (July 30, 1965). To check: the Archives. See "
     "[[cal.x]]. Names: Johnson.",
     "[[w.a]], 9; [[w.b]], 7. Remarks at the Signing, [1965 Pub. Papers 811](https://x) (July 30, 1965). S. To check: the Archives. See "
     "[[cal.x]]. Names: Johnson."),
    ("Names: Johnson.", "S. Names: Johnson."),
])
def test_a_block_note_closes_its_sources_with_the_laws(note, want, monkeypatch):
    monkeypatch.setattr(publaw, "sentences_of", lambda rows: ["S."] if rows else [])
    assert publaw.with_laws({"c": "Medicare signed.", "us_laws": {"89-97": "Medicare"}}, note) == want
    assert publaw.with_laws({"c": "Medicare signed."}, note) == note


def test_check_tells_a_row_whose_words_left_the_line(monkeypatch):
    import types
    from bib import check, claims

    def told(c, laws):
        monkeypatch.setattr(claims, "calendar", lambda series: [(None, {"id": "cal.x", "c": c, "us_laws": laws})])
        return [m[3] for m in check.us_laws(types.SimpleNamespace(series=None))]
    assert told("PL 480 wheat.", {"83-480": "PL 480"}) == []
    assert "is not in the line" in told("Wheat.", {"83-480": "PL 480"})[0]
    assert "is not in the line" in told("PL 4801 wheat.", {"83-480": "PL 480"})[0]
    assert "no law of" in told("PL 999 wheat.", {"99-999": "PL 999"})[0]
    assert "number: the line's words" in told("PL 480.", ["83-480"])[0]


@pytest.mark.parametrize("line, day, want", [
    ("Signed: P.L. 86-430 on the tax, 86-431 on sales and 86-436 on the District.", "1960-04-22",
     {"86-430": "P.L. 86-430", "86-431": "86-431", "86-436": "86-436"}),
    ("A year more of P.L. 815 and 874.", "1961-07-06", {"81-815": "P.L. 815", "81-874": "874"}),
    ("The laws (Public Laws 88-156 and 88-164).", "1963-11-21", {"88-156": "Public Laws 88-156", "88-164": "88-164"}),
    ("Signs P.L. 88-148 and 88-150 to 88-152.", "1963-10-17",
     {"88-148": "P.L. 88-148", **{f"88-{n}": "88-150 to 88-152" for n in (150, 151, 152)}}),
    ("Signs P.L. 88-165 to 167.", "1963-11-04", {f"88-{n}": "P.L. 88-165 to 167" for n in (165, 166, 167)}),
    ("He signs Public Laws 86-490 to 86-492: H.R. 276, 641 and 7502 (Avery).", "1960-06-08",
     {"86-490": "H.R. 276", "86-491": "641", "86-492": "7502"}),
    ("He signs Public Laws 86-490 and 86-491: H.R. 276 (Teague), 641 (Saylor).", "1960-06-08",
     {"86-490": "Public Laws 86-490", "86-491": "641"}),
    ("P.L. 86-385 passes the House 86-12; the Senate, by 86-9.", "1960-02-20", {"86-385": "P.L. 86-385"}),
])
def test_lists_and_runs_of_laws(line, day, want):
    """Rule 8 (the owner, Jan. 1, 2027: "the whole run should probably be named and linked in the notes")."""
    assert turn(script("cite_laws"), line, day=day)[1] == want


def test_a_runs_matters_named_by_hand_stay():
    rows = {"88-138": "uses of Alcatraz Island", "88-139": "court terms"}
    c = "Signs P.L. 88-138 to 88-140: uses of Alcatraz Island; court terms; reservoirs."
    assert turn(script("cite_laws"), c, rows, day="1963-10-16")[1] == {"88-140": "P.L. 88-138 to 88-140", **rows}


def test_a_run_prints_as_one_sentence():
    e = {"c": "Signs P.L. 88-165 to 167.", "us_laws": {f"88-{n}": "P.L. 88-165 to 167" for n in (165, 166, 167)}}
    s, = publaw.sentences_of(publaw.named(e))
    assert s.startswith('"P.L. 88-165 to 167": Pub. L. No. 88-165, ') and s.count("; Pub. L. No. ") == 2 and s.endswith(").")


def test_a_law_before_1958_has_its_sections_from_the_edition_of_1958():
    """publaw.py, STYLE 9: read by hand, the Statutes page from the register."""
    assert plain(publaw.cite("81-815")) == "Pub. L. No. 81-815, [64 Stat. 967] (1950) (codified at [20 U.S.C. §§ 631–645] (1958))"
    assert plain(publaw.cite("74-835", "901")) == "Pub. L. No. 74-835, [49 Stat. 1985, 2015] (1936) (codified at [46 U.S.C. § 1241] (1958))"


@pytest.mark.parametrize("name, want", [
    ("Departments, 5 U.S.C. §§ 1-133z(15) (Suppl. 4 1958).", (5, "1", "133z-15", 4)),
    ("Flood Control, 33 U.S.C. §§ 701r(1)-709a (Suppl. 2 1958).", (33, "701r-1", "709a", 2)),
    ("Advisers, 15 U.S.C. §§ 80a(2)-80b(18a) (Suppl. 2 1958).", (15, "80a-2", "80b-18a", 2)),
    ("Indians, 25 U.S.C. § 372(1) (Suppl. 1 1958).", (25, "372-1", "372-1", 1)),
    ("Indians, 18 U.S.C. §§ 1151-1163 (1958)", (18, "1151", "1163", 0)),
    ("Library, 2 U.S.C. § 145a (Suppl. 1 1952).", (2, "145a", "145a", 1)),
])
def test_the_librarys_items_of_the_code(name, want):
    import importlib.util
    spec = importlib.util.spec_from_file_location("make_uscode_index", "tools/executive/make_uscode_index.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    assert m.parse(name) == want


def test_a_page_standing_unlinked_goes_too():
    m, said = script("cite_laws"), []
    assert turn(m, "The Act, P.L. 88-258, 77 Stat. 857, is approved.", said=said) == ("The Act, P.L. 88-258, is approved.", {"88-258": "P.L. 88-258"})
    assert not said
    assert turn(m, "P.L. 88-258, 77 Stat. 9.", said=said)[0] == "P.L. 88-258, 77 Stat. 9." and "the text gives another page" in said


def test_a_reference_list_takes_the_code_once():
    m = script("cite_laws")
    t = "Act, " + publaw.stat("92-603").replace("[86", "[Pub. L. No. 92-603, 86") + " (1972)"
    once = m.put(t, m.edits(t, "c", True, lambda *a: None))
    assert " (1972) (codified in scattered sections of " in once
    assert m.edits(once, "c", True, lambda *a: None) == []


def test_a_signing_by_the_bills_number_names_its_law():
    cite_laws = script("cite_laws")
    byb, said = cite_laws.bills(), []
    say = lambda why, what: said.append(why)
    e = {'date': '1960-06-27', 'when': 'June 27'}
    c = "Eisenhower signs: S. 1358, a headquarters site; S. 1185 (agreed June 10)."
    assert cite_laws.signings(e, c, byb, {}, say) == {'86-521': 'S. 1358', '86-523': 'S. 1185'}
    assert cite_laws.signings(e, c, byb, {'86-521': 'x', '86-523': 'x'}, say) == {}      # named already
    assert cite_laws.signings(e, c.replace('signs', 'studies'), byb, {}, say) == {}
    e = {'date': '1968-10-08', 'when': 'Oct. 8'}
    assert cite_laws.signings(e, "The agreement signed, 672 U.N.T.S. 119.", byb, {}, say) == {}     # a treaty series
    assert not said
    e = {'date': '1968-08-12', 'when': 'Aug. 12'}
    assert len(cite_laws.signings(e, "Johnson signs H.R. 10864.", byb, {}, say)) == 1
    assert said == ['the Statutes give another day']


def test_a_cite_looked_up_by_hand_stands_in_place_of_the_scripts():
    assert plain(publaw.code("89-10")).startswith("[20 U.S.C. §§ 241a–241l]")
    assert not publaw.rewritten("89-10")
    assert plain(publaw.code("87-69")) == "31 U.S.C. § 757b note (1958 Supp. III)"
    assert publaw.code("87-148") is None                                  # looked for and not found
    for pl, v in store.load_yaml(os.path.join(REPO, "sources", "public-laws-hand.yaml")).items():
        assert pl in publaw.data()["laws"] and v["saw"]
