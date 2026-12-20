"""The Wikidata matching of names in characters (tools/names/wikidata.py; the owner, Dec. 19, 2026): the Checks taken,
the names read from a Check and from the characters column, the form an entry writes, the forms asked for
(traditional, Japanese, the dots), the reading of an answer, the dropping of the born after 1955, the status. No
network: the answer is written for the test."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                                "tools", "names"))
import wikidata as W  # noqa: E402

TRAD = {"见": "見", "岛": "島", "义": "義", "园": "園", "荣": "榮", "里": "裏", "谷": "穀", "泽": "澤", "东": "東",
        "宫": "宮", "库": "庫", "斋": "齋", "聪": "聰", "罗": "羅", "亚": "亞"}


def test_asks():
    assert W.asks('Check: the Latin form of "Kutian Lijian" 袴田里见.')
    assert W.asks("Check: the romanization of the minister's name.")
    assert W.asks("Check: Shabad's given names.")
    assert W.asks("Check: the leader's name in its Korean reading.")
    assert W.asks("Check: the readings of 相马常繁, 田中聪介 and 大和田佑次 as Soma Tsuneshige.")
    assert W.asks("Check: the colonel's name in Latin letters (Jacques Guillermaz?); the paper gives characters only.")
    assert not W.asks("Check: whether this is the Politburo's first reading of the letter.")
    assert not W.asks("Check: the day of each remark, which the book gives only within the reading, Dec.")


def test_check_names():
    assert W.check_names('Check: the Latin form of "Kutian Lijian" 袴田里见.') == ["袴田里见"]
    assert W.check_names('Check: the days of the visit; the Latin forms of "Sugu Rongyi" 宿谷荣一 and '
                         '"Yachuan Junfu" 押川俊夫.') == ["宿谷荣一", "押川俊夫"]
    assert W.check_names("Check: the book gives the minister as 阿卜杜勒·拉赫曼·穆罕默德·巴布; the Latin form is "
                         "back-converted.") == ["阿卜杜勒·拉赫曼·穆罕默德·巴布"]
    # titles, links, dates, papers and bodies are no names
    assert W.check_names("Check: 〈中日友好〉 in [[w.renmin-ribao]]; signed 七月十九日; the office 高崎办事处; "
                         "the paper 新晚报.") == []
    assert W.check_names("Check: the wife, 平野义太郎夫人.") == ["平野义太郎"]


def test_column_tokens():
    chars = "〈畑中政春和夫人、平野义太郎夫人到京〉 北京 平野义太郎 今天 二十九日晚 在午宴上 人民日报 日本人民不许复活日本军国主义"
    assert W.column_tokens(chars) == ["北京", "平野义太郎"]


def test_written_form():
    c = ('Wuchang 武昌, Hubei 湖北. Mao meets the delegation under "Kutian Lijian" 袴田里见, member of its Politburo; '
         "Liao Chengzhi 廖承志 and *Ben Haji* 本·哈吉 and Robert F. Williams 罗伯特·威廉 come; the minister 洪清基.")
    assert W.written_form(c, "袴田里见") == '"Kutian Lijian"'
    assert W.written_form(c, "廖承志") == "Liao Chengzhi"
    assert W.written_form(c, "本·哈吉") == "*Ben Haji*"
    assert W.written_form(c, "罗伯特·威廉") == "Robert F. Williams"
    assert W.written_form(c, "湖北") == "Hubei"
    assert W.written_form(c, "洪清基") == ""
    assert W.written_form("in Chinese (保罗·维尔纳)", "保罗·维尔纳") == ""
    assert W.written_form("He came. Then Tokyo. Hirano 平野", "平野") == "Hirano"
    assert W.written_form("nothing here", "平野") == ""
    assert W.written_form("Check: Wang's name in Pinyin, from the Chinese 王雨田.", "王雨田") == ""


def test_forms():
    assert W.traditional("袴田里见", TRAD) == "袴田里見"          # 里 kept: a name's 里 is no 裏
    assert W.japanese("袴田里见", TRAD) == "袴田里見"
    assert W.japanese("中岛健藏", TRAD) == "中島健蔵"            # 藏 to 蔵 by the table, not 藏
    assert W.japanese("宿谷荣一", TRAD) == "宿谷栄一"            # 谷 kept, 荣 to 栄
    assert W.japanese("黑田寿男", TRAD) == "黒田寿男"            # 寿 stays: the Japanese form is the simplified
    assert W.japanese("安斋库治", TRAD) == "安斎庫治"
    assert W.japanese("西园寺公一", TRAD) == "西園寺公一"
    assert W.japanese("广田重道", TRAD) == "広田重道"
    assert W.traditional("苏联", {"苏": "囌"}) == "蘇聯"


def test_variants():
    v = W.variants("中岛健藏", TRAD)
    assert v[0] == "中岛健藏" and "中島健藏" in v and "中島健蔵" in v and len(v) == len(set(v))
    v = W.variants("罗查·席尔瓦", TRAD)
    assert v[0] == "罗查·席尔瓦" and "罗查・席尔瓦" in v and "罗查‧席尔瓦" in v and "羅查·席尔瓦" in v
    assert "雅盖-弗朗西荣" in W.variants("雅盖─弗朗西荣", TRAD)
    assert W.variants("毛泽东", TRAD) == ["毛泽东", "毛澤東", "毛沢東"]
    assert W.variants("毛泽东", {}) == ["毛泽东", "毛沢東"]   # no traditional form: none asked twice


def _b(name, qid, en="", ja="", desc="", born=None, died=None, how="label", cit=None):
    b = {"item": {"value": "http://www.wikidata.org/entity/" + qid}}
    for k, v in (("name", name), ("how", how), ("en", en), ("ja", ja), ("desc", desc)):
        if v:
            b[k] = {"value": v}
    for k, v in (("born", born), ("died", died)):
        if v:
            b[k] = {"value": v[0]}
            b[k + "p"] = {"value": str(v[1])}
    if cit:
        b["cit"] = {"value": "http://www.wikidata.org/entity/" + cit[0]}
        b["citen"] = {"value": cit[1]}
    return b


def test_parse_and_status():
    data = {"results": {"bindings": [
        _b("袴田里見", "Q11626638", "Satomi Hakamada", "袴田里見", "Japanese politician",
           ("1904-08-11T00:00:00Z", 11), ("1990-05-10T00:00:00Z", 11), cit=("Q17", "Japan")),
        _b("袴田里见", "Q11626638", "Satomi Hakamada", born=("1904-08-11T00:00:00Z", 11), how="alias",
           cit=("Q188712", "Empire of Japan")),
        _b("中島健蔵", "Q1", "Kenzō Nakajima", born=("1903-01-01T00:00:00Z", 9)),
        _b("中島健蔵", "Q2", "Kenzo Nakajima (footballer)", born=("1980-06-01T00:00:00Z", 10)),
        _b("王一", "Q3", "Wang Yi"), _b("王一", "Q4", "Wang Yi", born=("1920-03-01T00:00:00Z", 10)),
        _b("王一", "Q5", "Wang Yi", born=("1304-01-01T00:00:00Z", 9), died=("1370-01-01T00:00:00Z", 9)),
        _b("王一", "Q6", "Wang Yi", born=("1820-01-01T00:00:00Z", 9)),
    ]}}
    back = {"袴田里見": ["袴田里见"], "袴田里见": ["袴田里见"], "中島健蔵": ["中岛健藏"], "王一": ["王一"]}
    found = W.parse_found(data) + [("王一", "Q99", "label")]      # Q99 no human: not in the details
    items, _ = W.parse_items(data)
    hits = W.parse_results(found, back, items)
    assert "Q99" not in hits["王一"]
    h = hits["袴田里见"]["Q11626638"]
    assert (h["en"], h["ja"], h["born"], h["died"]) == ("Satomi Hakamada", "袴田里見", ["1904-08-11"], ["1990-05-10"])
    assert h["description"] == "Japanese politician" and h["how"] == ["label", "alias"]
    assert dict(h["cit"]) == {"Q17": "Japan", "Q188712": "Empire of Japan"}
    kept = [x for x in hits["中岛健藏"].values() if W.keep_hit(x)[0]]
    assert [x["qid"] for x in kept] == ["Q1"] and kept[0]["born"] == ["1903"]
    assert W.keep_hit(hits["中岛健藏"]["Q2"])[1] == "born after 1955"
    assert W.status(kept) == "match"
    kept = [x for x in hits["王一"].values() if W.keep_hit(x)[0]]   # no birth date: kept; dead before 1950: not
    assert [x["qid"] for x in kept] == ["Q3", "Q4"] and W.status(kept) == "several"
    assert hits["王一"]["Q4"]["born"] == ["1920-03"]
    assert W.keep_hit(hits["王一"]["Q5"])[1] == W.keep_hit(hits["王一"]["Q6"])[1] == "died before 1950"
    assert W.status([]) == "none"


def test_citizenship():
    h = W.new_hit("Q1")
    h["cit"]["Q17"] = "Japan"
    nations = {"prc": ["thread china"], "jp": ["tag polity:jp"]}
    ok, why, said = W.keep_hit(h, nations)
    assert ok and said == "agrees with prc (thread china); jp (tag polity:jp)"
    ok, why, said = W.keep_hit(h, {"prc": ["thread china"], "us": ["thread china"]})
    assert not ok and why == "citizenship" and said.startswith("differs from prc")
    assert W.keep_hit(h, {"xx": ["thread x"]})[2] == "not compared: no item for xx"
    assert W.keep_hit(h, {})[2] == "not compared: no nation"
    assert W.keep_hit(W.new_hit("Q2"), nations)[2] == "not compared: no citizenship"


def test_nations_of():
    line = {"china-foreign": ["china-foreign", "china"], "china": ["china"], "communist-parties-abroad":
            ["communist-parties-abroad"]}.get
    e = {"thread": "china-foreign", "also": ["communist-parties-abroad"], "tags": ["polity:jp", "polity:un", "x:y"]}
    got = W.nations_of(e, line, {"china": ["prc", "roc"], "communist-parties-abroad": []},
                       {"communist-parties-abroad"}, {"un"})
    assert dict(got) == {"prc": ["thread china"], "roc": ["thread china"], "jp": ["tag polity:jp"]}


def test_wiki_items():
    data = {"query": {"normalized": [{"from": "a_b", "to": "A b"}],
                      "converted": [{"from": "袴田里见", "to": "袴田里見"}],
                      "redirects": [{"from": "黑田寿男", "to": "黑田壽男"}],
                      "pages": [{"title": "袴田里見", "pageprops": {"wikibase_item": "Q11626638"}},
                                {"title": "黑田壽男", "pageprops": {"wikibase_item": "Q11179318"}},
                                {"title": "无此人", "missing": True}, {"title": "A b"}]}}
    got = W.wiki_items(data, ["袴田里见", "黑田寿男", "无此人", "a_b"])
    assert got == {"袴田里见": ("Q11626638", "title"), "黑田寿男": ("Q11179318", "redirect")}


def test_is_japanese():
    d = {"nations": {}, "checks": ["Check: the Latin form."]}
    assert W.is_japanese("ひらがな", d)
    assert not W.is_japanese("袴田里见", d)
    assert W.is_japanese("袴田里见", {"nations": {"jp": []}, "checks": []})
    assert W.is_japanese("袴田里见", {"nations": {}, "checks": ["Check: the Japanese names."]})
    assert not W.is_japanese("保罗·维尔纳", {"nations": {"jp": []}, "checks": []})


def test_sparql():
    q = W.sparql(["袴田里见"])
    assert q.count('"袴田里见"@') == len(W.LANGS) and 'BIND("alias" AS ?how)' in q
    q = W.sparql_items(["Q1", "Q2"])
    assert "wd:Q1 wd:Q2" in q and "wdt:P31 wd:Q5" in q and "P569" in q and "P27" in q
