"""tools/places/fromlines.py (ruling 88 as amended; rulings 92, 93): the place field from a line's opening, and new
gazetteer rows from the public gazetteers, on a gazetteer, threads and downloads of the test's own (no network)."""
import importlib.util
import io
import os
import zipfile

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = importlib.util.spec_from_file_location(
    "fromlines", os.path.join(os.path.dirname(os.path.dirname(HERE)), "tools", "places", "fromlines.py"))
fl = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(fl)

ROWS = [
    {"key": "hainan", "name": "Hainan", "zone": "Asia/Shanghai", "in": "prc"},
    {"key": "peking", "name": "Peking", "zone": "Asia/Shanghai", "in": "prc", "aliases": ["beijing"]},
    {"key": "guangdong", "name": "Guangdong", "zone": "Asia/Shanghai", "in": "prc"},
    {"key": "luoding", "name": "Luoding", "zone": "Asia/Shanghai", "in": "prc"},
    {"key": "heilongjiang", "name": "Heilongjiang", "zone": "Asia/Shanghai", "in": "prc"},
    {"key": "shandong", "name": "Shandong", "zone": "Asia/Shanghai", "in": "prc"},
    {"key": "sichuan", "name": "Sichuan", "zone": "Asia/Shanghai", "in": "prc"},
    {"key": "hanoi", "name": "Hanoi", "zone": "Asia/Bangkok", "in": "drv"},
    {"key": "charlotte", "name": "Charlotte", "zone": "America/New_York", "st": "NC"},
    {"key": "durham", "name": "Durham", "zone": "America/New_York", "st": "NC"},
    {"key": "raleigh", "name": "Raleigh", "zone": "America/New_York", "st": "NC"},
    {"key": "rock-hill", "name": "Rock Hill, S.C.", "zone": "America/New_York", "st": "SC"},
    {"key": "seattle", "name": "Seattle", "zone": "America/Los_Angeles", "st": "WA"},
    {"key": "los-angeles", "name": "Los Angeles", "zone": "America/Los_Angeles", "st": "CA"},
    {"key": "london", "name": "London", "zone": "Europe/London", "in": "uk"},
    {"key": "warsaw", "name": "Warsaw", "zone": "Europe/Warsaw", "in": "pl"},
    {"key": "berlin", "name": "Berlin", "zone": "Europe/Berlin", "in": ["de", "ddr"]},
    {"key": "houston", "name": "Houston", "zone": "America/Chicago", "st": "TX"},
    {"key": "pennsylvania", "name": "Pennsylvania", "zone": "America/New_York", "st": "PA", "kind": "state"},
    {"key": "buffalo", "name": "Buffalo", "zone": "America/New_York", "st": "NY"},
    {"key": "con-thien", "name": "Côn Thiên", "zone": "Asia/Ho_Chi_Minh", "in": "rvn"},
    {"key": "athens", "name": "Athens", "zone": "Europe/Athens", "in": "gr"},
    {"key": "athens-ga", "name": "Athens, Ga.", "zone": "America/New_York", "st": "GA"},
    {"key": "new-york-state", "name": "New York", "zone": "America/New_York", "st": "NY", "kind": "state"},
    {"key": "nyc", "name": "New York", "zone": "America/New_York", "st": "NY", "aliases": ["new-york"]},
    {"key": "marion-il", "name": "Marion, Ill.", "zone": "America/Chicago", "st": "IL"},
    {"key": "alabama", "name": "Alabama", "zone": "America/Chicago", "st": "AL", "kind": "state"},
]
THREADS = {"sit-ins": {"s": "Sit-ins"}, "vietnam": {"s": "Vietnam"},
           "vietnam-pennsylvania": {"s": "Pennsylvania", "parent": "vietnam"},
           "vietnam-operations": {"s": "Operations", "parent": "vietnam"}, "civil-rights": {"s": "Civil rights"},
           "china-leadership": {"s": "China's leadership"}, "laos": {"s": "Laos"}, "alabama": {"s": "Alabama"}}
THREAD_POL = {"sit-ins": ["us"], "vietnam": ["us", "rvn", "drv"], "civil-rights": ["us"], "china-leadership": ["prc"],
              "laos": ["la", "us"], "alabama": ["us"]}
PROVINCES = ["Guangdong", "Heilongjiang", "Shandong", "Sichuan", "Peking"]


@pytest.fixture
def gaz():
    return fl.Gaz(ROWS)


@pytest.fixture
def ctx(gaz):
    return fl.Ctx(THREADS, THREAD_POL, {"state:*": ["us"], "city:*": ["us"]}, gaz, {"dearborn", "harriman"})


def keys(text, gaz):
    return [[r["key"] for r in rows] for _, rows, _ in fl.lead(text, gaz, PROVINCES, ["Thailand", "China"])]


def entry(c, thread="sit-ins", tags=(), **kw):
    return dict(id="cal.1960-02-08." + thread, date="1960-02-08", thread=thread, c=c, tags=list(tags), **kw)


def ops(es, gaz, ctx):
    o, stopped = fl.place_ops(es, gaz, ctx, PROVINCES, ["Thailand", "China"])
    return [x["place"]["at"] for x in o], stopped


# ------------------------------------------------------------------------------------------------ STYLE 1: the lead

def test_the_three_forms_of_the_owners_examples(gaz):
    assert keys("Hainan Island, Feb. 6–10. Zhou Enlai inspects Yulin naval base.", gaz) == [["hainan"]]
    assert keys("Charlotte: some 150 students assemble.", gaz) == [["charlotte"]]
    assert keys("Peking, the Yinian Tang. Mao convenes the Standing Committee.", gaz) == [["peking"]]


def test_places_in_turn_after_a_bare_opening(gaz):
    c = ("The sit-ins spread.{1} Durham: seventeen students at the Woolworth counter.{2} Durham: again.{3} "
         "Raleigh: police arrest forty-one.")
    assert keys(c, gaz) == [["durham"], ["raleigh"]]


def test_a_states_abbreviation_ends_the_sentence(gaz):
    assert keys("Rock Hill, S.C. Students ask for service.", gaz) == [["rock-hill"]]


def test_places_in_turn_with_a_state_and_a_date(gaz):
    c = "Rock Hill, S.C.: about a hundred students.{1} Raleigh: arrests.{2}"
    assert keys(c, gaz) == [["rock-hill"], ["raleigh"]]
    c = 'Seattle: the United States "neither omnipotent nor omniscient." Nov. 18, Los Angeles: against extremism.'
    assert keys(c, gaz) == [["seattle"], ["los-angeles"]]


def test_a_run_of_places_and_its_last_subject(gaz):
    assert keys("Warsaw, Berlin. Brezhnev on a trip.", gaz) == [["warsaw"], ["berlin"]]
    assert keys("Heilongjiang, Shandong and Sichuan act as Fujian does.", gaz) == \
        [["heilongjiang"], ["shandong"], ["sichuan"]]
    assert keys("Hanoi and Peking radios denounce the strafing.", gaz) == [["hanoi"], ["peking"]]


def test_a_qualifier_is_not_another_place(gaz):
    assert keys("In Luoding, Guangdong 广东, a boy is tied up.", gaz) == [["luoding"]]


def test_no_lead_without_its_stop(gaz):
    assert keys("Bonn gives notice ending the trade agreement.", gaz) == []
    assert keys("Columbia Island: garden-club women plant daffodils.", gaz) == []


def test_a_colon_after_a_sentence_of_people_is_not_a_lead(gaz):
    assert keys("Kennedy and Macmillan by telephone, 11 p.m. London: U Thant's cease fire accepted.", gaz) == []


def test_an_alias_is_a_name(gaz):
    assert keys("Hanoi and Beijing reach a secret agreement.", gaz) == [["hanoi"], ["peking"]]


# ------------------------------------------------------------------------------------------ STYLE 2: what stops it

def test_a_persons_name(gaz, ctx):
    at, stopped = ops([entry("Houston, the CIA's General Counsel: no difficulty.", tags=["name:houston-lawrence"])],
                      gaz, ctx)
    assert at == [] and "a person's name" in stopped[0][2]


def test_a_code_name(gaz, ctx):
    at, stopped = ops([entry("Pennsylvania. Hanoi refuses visas.", thread="vietnam-pennsylvania")], gaz, ctx)
    assert at == [] and "code name" in stopped[0][2]


def test_an_american_name_over_tags_abroad(gaz, ctx):
    at, _ = ops([entry("Buffalo. North of Côn Thiên, two companies.", thread="vietnam-operations",
                       tags=["place:con-thien"])], gaz, ctx)
    assert at == []
    at, _ = ops([entry("Hanoi and Peking radios denounce the strafing.", thread="laos", tags=["place:con-thien"])],
                gaz, ctx)
    assert at == [["hanoi", "peking"]]


def test_two_rows_of_one_name(gaz, ctx):
    at, stopped = ops([entry("Athens. Bootle dismisses the indictment.", thread="civil-rights")], gaz, ctx)
    assert at == [] and "without its State" in stopped[0][2]          # not Greece; Georgia wants its State
    at, _ = ops([entry("Athens. Bootle dismisses the indictment.", thread="civil-rights", tags=["state:ga"])], gaz,
                ctx)
    assert at == ["athens-ga"]
    at, _ = ops([entry("Athens. Papandreou wins.", thread="vietnam", tags=["polity:gr"])], gaz, ctx)
    assert at == ["athens"]
    at, _ = ops([entry("New York. Rockefeller's polls.", thread="civil-rights", tags=["state:ny"])], gaz, ctx)
    assert at == ["new-york-state"]
    at, _ = ops([entry("New York. Lindsay asks.", thread="civil-rights", tags=["state:ny", "city:nyc"])], gaz, ctx)
    assert at == ["nyc"]


def test_a_town_without_its_state(gaz, ctx):
    at, stopped = ops([entry("Marion. Kennedy speaks.", thread="civil-rights")], gaz, ctx)
    assert at == [] and "without its State" in stopped[0][2]
    at, _ = ops([entry("Marion. Kennedy speaks.", thread="civil-rights", tags=["state:il"])], gaz, ctx)
    assert at == ["marion-il"]


def test_a_placed_entry_is_left(gaz, ctx):
    at, _ = ops([entry("Charlotte: students assemble.", place="durham")], gaz, ctx)
    assert at == []


# ------------------------------------------------------------------------------------- STYLE 3: the names wanted

def cands(es, gaz, ctx, people=()):
    return fl.candidates(es, gaz, ctx, set(people), set(), PROVINCES, {"Thailand": "th"}, [], {"gas", "branch"})


def test_a_colon_place_among_places_in_turn(gaz, ctx):
    c = "The sit-ins spread.{1} Durham: seventeen students.{2} Winston-Salem: Carl Matthews sits in."
    assert list(cands([entry(c)], gaz, ctx)) == ["Winston-Salem"]
    assert list(cands([entry("Cosby: this is a lot.")], gaz, ctx)) == []


def test_the_forms(gaz, ctx):
    c = ("Anniston, Ala., a bus burned. Lowndes County, a fee. In Xiyang county, a brigade. At Takhli, Thailand, "
         "a squadron. CIA, a paper. Gas, a word. Mrs. Smith at Harvard.")
    got = cands([entry(c, thread="civil-rights")], gaz, ctx)
    assert set(got) == {"Anniston", "Lowndes County", "Xiyang county", "Takhli", "Harvard"}
    assert got["Anniston"][0]["st"] == "AL"
    assert got["Takhli"][0]["region"] == ("nation", "th")
    assert got["Xiyang county"][0]["region"] == ("nation", "prc")


def test_people_and_known_names_left_out(gaz, ctx):
    c = "Rock Hill, S.C., a sit-in. Dearborn, Mich., a meeting. Durham, N.C., students."
    assert list(cands([entry(c)], gaz, ctx, people={"dearborn"})) == []


# -------------------------------------------------------------------------------- STYLE 4-6: the lookup and the rows

def _zip(path, name, text):
    with zipfile.ZipFile(path, "w") as z:
        z.writestr(name, text)


PLACES = ("USPS\tGEOID\tANSICODE\tNAME\tLSAD\tFUNCSTAT\tALAND\tAWATER\tALAND_SQMI\tAWATER_SQMI\tINTPTLAT\tINTPTLONG\n"
          "NC\t3775000\t1\tWinston-Salem city\t25\tA\t1\t1\t1\t1\t36.10\t-80.26\n"
          "AL\t0101852\t1\tAnniston city\t25\tA\t1\t1\t1\t1\t33.66\t-85.82\n"
          "MO\t2901234\t1\tAnniston city\t25\tA\t1\t1\t1\t1\t36.83\t-89.33\n"
          "AR\t0523290\t1\tFayetteville city\t25\tA\t1\t1\t1\t1\t36.07\t-94.17\n"
          "NC\t3722920\t1\tFayetteville city\t25\tA\t1\t1\t1\t1\t35.08\t-78.97\n")
COUNTIES = ("USPS\tGEOID\tANSICODE\tNAME\tALAND\tAWATER\tALAND_SQMI\tAWATER_SQMI\tINTPTLAT\tINTPTLONG\n"
            "AL\t01085\t1\tLowndes County\t1\t1\t1\t1\t32.15\t-86.65\n"
            "MS\t28087\t1\tLowndes County\t1\t1\t1\t1\t33.47\t-88.44\n")
POP = ("SUMLEV,STATE,COUNTY,PLACE,COUSUB,CONCIT,PRIMGEO_FLAG,FUNCSTAT,NAME,STNAME,ESTIMATESBASE2020\n"
       "162,37,000,75000,00000,00000,0,A,Winston-Salem city,North Carolina,249545\n"
       "162,01,000,01852,00000,00000,0,A,Anniston city,Alabama,21564\n"
       "162,05,000,23290,00000,00000,0,A,Fayetteville city,Arkansas,93949\n"
       "162,37,000,22920,00000,00000,0,A,Fayetteville city,North Carolina,208501\n")


def geo(*rows):
    out = []
    for gid, name, ascii_, alts, lat, lon, cls, code, cc, a1, pop, tz in rows:
        out.append("\t".join([gid, name, ascii_, alts, lat, lon, cls, code, cc, "", a1, "", "", "", pop, "", "0", tz,
                              "2020-01-01"]))
    return "\n".join(out) + "\n"


@pytest.fixture
def world(tmp_path):
    d = tmp_path / "dl"
    d.mkdir()
    _zip(d / "2023_Gaz_place_national.zip", "2023_Gaz_place_national.txt", PLACES)
    _zip(d / "2023_Gaz_counties_national.zip", "2023_Gaz_counties_national.txt", COUNTIES)
    (d / "sub-est2023.csv").write_text(POP, encoding="latin-1")
    _zip(d / "cities500.zip", "cities500.txt", geo(
        ("1", "Takhli", "Takhli", "", "15.26", "100.34", "P", "PPL", "TH", "", "30000", "Asia/Bangkok"),
        ("2", "Qui Nhon", "Qui Nhon", "Quy Nhon,Quy Nhơn,Qui Nhơn", "13.77", "109.22", "P", "PPLA", "VN", "", "1",
         "Asia/Ho_Chi_Minh"),
        ("3", "Thành Phố Quy Nhơn", "Thanh Pho Quy Nhon", "", "13.78", "109.20", "A", "ADM2", "VN", "", "0",
         "Asia/Ho_Chi_Minh"),
        ("4", "Winston-Salem", "Winston-Salem", "", "36.10", "-80.24", "P", "PPL", "US", "NC", "1",
         "America/New_York")))
    want = {fl.ffold(n) for n in ("Winston-Salem", "Anniston", "Lowndes County", "Takhli", "Quy Nhơn",
                                  "Fayetteville")}
    return fl.World(str(d), want, {"qui nhon": {"rvn"}})


def occ(form, st=None, states=(), pol=("us",), region=None, ckind=None):
    return {"form": form, "st": st, "region": region, "id": "cal.x", "ckind": ckind, "states": list(states),
            "pol": list(pol)}


ZONES = {"NC": ["America/New_York"], "AL": ["America/Chicago"], "AR": ["America/Chicago"], "MS": ["America/Chicago"]}


def rows_for(world, gaz, cands):
    return fl.new_rows(cands, world, gaz, ZONES, {"th", "rvn", "drv", "us"}, {})


def test_winston_salem_big_and_bare(world, gaz):
    rows, amb, _, _ = rows_for(world, gaz, {"Winston-Salem": [occ("colon")]})
    assert [(r["key"], r["name"], r["st"], r["zone"]) for r in rows] == \
        [("winston-salem", "Winston-Salem", "NC", "America/New_York")]


def test_a_small_town_takes_its_state_and_a_shared_name_its_code(world, gaz):
    rows, _, _, _ = rows_for(world, gaz, {"Anniston": [occ("state", st="AL")]})
    assert [(r["key"], r["name"]) for r in rows] == [("anniston-al", "Anniston, Ala.")]


def test_two_places_of_one_name_take_their_states(world, gaz):
    rows, _, _, _ = rows_for(world, gaz, {"Fayetteville": [occ("state", st="AR"), occ("state", st="NC")]})
    assert sorted(r["name"] for r in rows) == ["Fayetteville, Ark.", "Fayetteville, N.C."]


def test_ambiguous_names_go_to_the_list(world, gaz):
    rows, amb, _, _ = rows_for(world, gaz, {"Lowndes County": [occ("county", ckind="County")]})
    assert rows == [] and amb[0][0] == "Lowndes County" and len(amb[0][2]) == 2
    rows, amb, _, _ = rows_for(world, gaz, {"Lowndes County": [occ("county", ckind="County", st="AL")]})
    assert [(r["key"], r["name"], r["zone"]) for r in rows] == \
        [("lowndes-county-al", "Lowndes County, Ala.", "America/Chicago")]


def test_abroad_the_lines_form_and_the_series_zone(world, gaz):
    rows, _, _, _ = rows_for(world, gaz, {"Takhli": [occ("in", pol=("us",), region=("nation", "th"))]})
    assert [(r["key"], r["name"], r["in"], r["zone"]) for r in rows] == [("takhli", "Takhli", "th", "Asia/Bangkok")]


def test_another_spelling_of_a_row_is_no_new_row(world, gaz):
    g = fl.Gaz(ROWS + [{"key": "qui-nhon", "name": "Qui Nhơn", "zone": "Asia/Ho_Chi_Minh", "in": "rvn"}])
    rows, amb, spelled, _ = rows_for(world, g, {"Quy Nhơn": [occ("lead", pol=("us", "rvn", "drv"))]})
    assert rows == [] and spelled == [("Quy Nhơn", "qui nhon")]


def test_polity_and_keys():
    assert fl.polity_of({"cc": "VN", "lat": 21.0}) == "drv"
    assert fl.polity_of({"cc": "VN", "lat": 16.0}) == "rvn"
    assert fl.polity_of({"cc": "DE", "lat": 51.0, "admin1": "Saxony"}) == "ddr"
    assert fl.polity_of({"cc": "UA", "lat": 50.0}) == "ussr"
    assert fl.fold("Bodø") == "bodo" and fl.fold("Chang'an county") == "changan-county"


def test_the_patch_text():
    t = fl.render([{"key": "anniston-al", "name": "Anniston, Ala.", "zone": "America/Chicago", "st": "AL"},
                   {"key": "bodo", "name": "Bodø", "zone": "Europe/Oslo", "in": "no"}],
                  [{"place": {"id": "cal.1960-02-08.sit-ins", "at": ["durham", "winston-salem"], "basis": "c"}}])
    assert "- place-key: {key: anniston-al, name: 'Anniston, Ala.', zone: America/Chicago, st: AL}" in t
    assert "in: 'no'" in t
    assert "- place: {id: cal.1960-02-08.sit-ins, at: [durham, winston-salem], basis: c}" in t
    import yaml
    doc = yaml.safe_load(t)
    assert doc["patch"] == fl.PATCH_ID and doc["ops"][1]["place-key"]["in"] == "no"
