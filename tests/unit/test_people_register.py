"""The register (sources/people.yaml; the owner, Nov. 22, 2026: "Can't we just give the name register and start
going?"): the fourth source of name entries. lives.people reads it; a second man of one name keeps his own key; the
'Names:' linker settles a token by its tag; check holds the keys and the names (lives.register_problems). On the
fixture, with a register written for each test."""
import pytest

from bib import lives, store
from bib.build import Linker


@pytest.fixture
def register(tmp_path, monkeypatch):
    def use(text):
        p = tmp_path / "people.yaml"
        p.write_text(text, encoding="utf-8")
        monkeypatch.setattr(lives, "register_path", lambda: str(p))
        lives._CACHE.clear()
        lives._REG.clear()
        return store.Series()
    yield use
    lives._CACHE.clear()
    lives._REG.clear()


ROWS = """yang-shangkun: {name: Yang Shangkun, chars: 杨尚昆, polity: prc}
feng-xuan: {name: Feng Xuan, chars: 冯铉}
feng-xuan-2: {name: Feng Xuan, chars: 冯弦}
kong-yuan: {name: Kong Yuan}
"""


def by_key(series):
    return {lives.key_of(p["name"]): p for p in lives.people(series)}


def test_key_of_a_second_man(register):
    register(ROWS)
    assert lives.key_of("Feng Xuan 冯弦") == "feng-xuan-2"
    assert lives.key_of("Feng Xuan 冯铉") == "feng-xuan"
    assert lives.key_of("Rusk, Dean") == "rusk-dean"            # every other name its own
    assert lives.register_name({"name": "Kong Yuan"}) == "Kong Yuan"


def test_people_reads_the_register(register):
    ps = by_key(register(ROWS))
    y = ps["yang-shangkun"]
    assert y["reg"] and y["name"] == "Yang Shangkun 杨尚昆" and "Yang Shangkun" in y["names"]
    assert ps["kong-yuan"]["name"] == "Kong Yuan"
    # two men of one name: each by his characters alone, the bare name neither's
    assert ps["feng-xuan"]["names"] == {"Feng Xuan 冯铉"} and ps["feng-xuan-2"]["names"] == {"Feng Xuan 冯弦"}
    assert "rusk-dean" in ps and not ps["rusk-dean"].get("reg")


def test_a_name_as_written_is_one_man(register):
    ps = by_key(register("le-duan: {name: Lê Duẩn}\n"))
    p = ps["le-duan"]                                           # Part III's, the register's row joined to it
    assert not p.get("reg") and {r for _, r in p["ranks"]} == {0, 4}


def test_the_linker_settles_a_token_by_its_tag(register):
    series = register(ROWS)
    lk = Linker(series)
    hit = lk.names_resolved(["Yang Shangkun"], {"yang-shangkun"})[0]
    assert hit and hit[1].endswith("#yang-shangkun")
    assert lk.names_resolved(["Feng Xuan"], {"feng-xuan-2"})[0][1].endswith("#feng-xuan-2")
    assert lk.names_resolved(["Yang Shangkun"], set())[0] is None      # untagged: not guessed


def problems(series):
    return [m for w, m in lives.register_problems(series)]


def test_a_good_register_passes(register):
    assert problems(register(ROWS.replace(", polity: prc", ""))) == []


@pytest.mark.parametrize("text,want", [
    ("kong-yuan: {name: Kong Yuan}\nkong-yuan: {name: Kong Yuan}\n", "kong-yuan: the key 2 times"),
    ("kong: {name: Kong Yuan}\n", "kong: the key is the name's own (kong-yuan)"),
    ("kong-yuan-2: {name: Kong Yuan}\n", None),                        # a second man's key needs no first here
    ("suzuki-kazuo: {name: '\"Lingmu Yifu\"', chars: 铃木一夫}\n", None),   # ruling 77: quoted Pinyin keeps the old key
    ("kong-yuan: {name: 'Kong, Yuan'}\n", "kong-yuan: the name as the calendar writes it, in its own order"),
    ("kong-yuan: {name: Kong Yuan, chars: Kong 孔原}\n", "kong-yuan: chars: his characters alone"),
    ("kong-yuan: {name: Kong Yuan, polity: nowhere}\n", "kong-yuan: polity 'nowhere' is not in sources/polities.yaml"),
    ("kong-yuan: {name: Kong Yuan, born: 1906}\n", "kong-yuan: only name, chars, polity, apart, authority (born)"),
    ("kong-yuan: {name: Kong Yuan}\nkong-yuan-2: {name: Kong Yuan}\n", "kong-yuan-2: the same man as kong-yuan"),
    ("rusk: {name: Rusk}\n", "rusk: 'Rusk' is a form of rusk-dean"),        # a surname another source holds
    ("pham-van-dong: {name: Pham Van Dong}\n", "pham-van-dong: 'Pham Van Dong' is a form of pham-van-dong"),
    ("pham-van-dong: {name: Pham Van Dong}\n", "pham-van-dong: the key of another person"),
])
def test_problems(register, text, want):
    got = problems(register(text))
    if want is None:
        assert got == []
    else:
        assert any(m.startswith(want) for m in got), got


def test_apart_names_another_man(register):
    got = problems(register("pham-van-dong-2: {name: Pham Van Dong}\n"))
    assert got == ["pham-van-dong-2: 'Pham Van Dong' is a form of pham-van-dong, whom another source holds (one man: "
                   "leave the row out; another: apart)"]
    assert problems(register("pham-van-dong-2: {name: Pham Van Dong, apart: [pham-van-dong]}\n")) == []
    assert problems(register("pham-van-dong-2: {name: Pham Van Dong, apart: [pham-van-dong, nobody-zz]}\n")) == [
        "pham-van-dong-2: apart: nobody-zz names no person"]


# two men whose names are written with the same characters (Dec. 21, 2026: Zhang Wei 张维, Mao's old acquaintance, and
# Zhang Wei 张维, the scientist): lives.py, the register's STYLE
SAME = """zhang-wei: {name: Zhang Wei, chars: 张维}
zhang-wei-2: {name: Zhang Wei, chars: 张维, apart: [zhang-wei]}
"""


def test_same_characters_pass_only_marked_apart(register):
    assert problems(register(SAME)) == []
    assert problems(register(SAME.replace(", apart: [zhang-wei]", "").replace("张维}", "张维, apart: [zhang-wei-2]}", 1))) == []
    unmarked = problems(register(SAME.replace(", apart: [zhang-wei]", "")))
    assert [m.split(" (")[0] for m in unmarked] == ["zhang-wei-2: the same man as zhang-wei"]
    # a third man apart from the first alone is still the second
    third = problems(register(SAME + "zhang-wei-3: {name: Zhang Wei, chars: 张维, apart: [zhang-wei]}\n"))
    assert [m.split(" (")[0] for m in third] == ["zhang-wei-3: the same man as zhang-wei-2"]
    # no characters: one name is one man, `apart` or not, as before
    assert any(m.startswith("zhang-wei-2: the same man as zhang-wei") for m in
               problems(register(SAME.replace(", chars: 张维", ""))))


def test_same_characters_are_two_people(register):
    ps = by_key(register(SAME))
    assert ps["zhang-wei"]["names"] == {"Zhang Wei 张维 (1)"}
    assert ps["zhang-wei-2"]["names"] == {"Zhang Wei 张维 (2)"}
    assert lives.key_of("Zhang Wei 张维 (2)") == "zhang-wei-2"


def test_the_shared_characters_pick_neither(register):
    from bib import cjk, namelinks, nametags
    series = register(SAME)
    for name in ("Zhang Wei 张维", "Zhang Wei"):
        assert namelinks.url(series, name) is None
        assert Linker(series).names_resolved([name], set()) == [None]
        assert Linker(series).names_resolved([name], {"zhang-wei", "zhang-wei-2"}) == [None]
        for k in ("zhang-wei", "zhang-wei-2"):                  # his tag alone settles it
            assert Linker(series).names_resolved([name], {k})[0][1].endswith("#" + k)
    for n, k in (("Zhang Wei 张维 (1)", "zhang-wei"), ("Zhang Wei 张维 (2)", "zhang-wei-2")):
        assert namelinks.url(series, n).endswith("#" + k)       # the entry's own name, its own address
    assert not nametags.hits("Zhang Wei 张维 attends.", nametags.table(series)[0])
    known = cjk._name_chars(series)
    assert known["zhang-wei"] == known["zhang-wei-2"] == "张维"


# ---- the authority of a Latin form (rules/languages.md, L5; the owner, Dec. 19, 2026): lives.py, the register's STYLE
@pytest.mark.parametrize("a, ok", [
    ("wikidata:Q11626638", True), ("wikipedia:ja:野坂参三", True), ("https://www.ndl.go.jp/portrait/", True),
    ("wikidata:11626638", False), ("Wikidata", False), ("wikipedia:野坂参三", False), ("w.no-such-card, 12", False),
    ("w.no-such-card", False), ("'12'", False),
])
def test_the_form_of_an_authority(register, a, ok):
    got = problems(register(f"nosaka: {{name: Nosaka Sanzō, chars: 野坂参三, authority: '{a.strip(chr(39))}'}}\n"))
    assert (got == []) is ok, got
    assert ok or all(m.startswith("nosaka: authority") for m in got)


def test_an_authority_from_a_card(register):
    series = register(ROWS)
    cid = next(iter(series.works.cards))
    assert problems(register(f"kong-yuan: {{name: Kong Yuan, authority: '{cid}, 12'}}\n")) == []


def test_pinyin_in_quotation_marks_has_no_authority(register):
    row = "hakamada-satomi: {{name: {}, chars: 袴田里见, authority: 'wikidata:Q11626638'}}\n"
    assert any("quotation marks" in m for m in problems(register(row.format("'\"Kutian Lijian\"'"))))
    assert problems(register(row.format("Hakamada Satomi"))) == []


def test_a_key_older_than_the_name_needs_an_authority(register):
    row = "shukuya-eiichi: {name: Shukutani Eiichi, chars: 宿谷荣一}\n"
    assert any("the key is the name's own" in m for m in problems(register(row)))
    assert problems(register(row.replace("}", ", authority: 'wikidata:Q100454061'}"))) == []


def test_a_joined_key_still_resolves(register, tmp_path, monkeypatch):
    d = tmp_path / "names"
    d.mkdir()
    (d / "joined-1.tsv").write_text("# a comment\twith a tab\nkong-yuan\tkung-yuan\tKung Yuan\n"
                                    "kong-yuan\tfeng-xuan\tFeng Xuan\nno-one\tnobody\tNobody\n", encoding="utf-8")
    monkeypatch.setattr(lives, "joined_dir", lambda: str(d))
    ps = {lives.key_of(p["name"]): p for p in lives.everyone(register(ROWS))}
    alias = lives._CACHE["frus-alias"]
    assert alias["kung-yuan"] == "kong-yuan" and "Kung Yuan" in ps["kong-yuan"]["names"]
    assert "feng-xuan" not in alias and "nobody" not in alias      # a person's own key, and a kept key of no one
