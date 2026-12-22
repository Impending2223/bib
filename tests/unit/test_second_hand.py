"""second_hand.py: the works the calendar cites through another work, read from the cites (the owner, Dec. 19, 2026: "works
cited second-hand, uncarded"). The six examples are the owner's, the notes as they stood Dec. 22, 2026; the script must find
each of them in the calendar."""
import pytest

from works import second_hand as S

BY = "(cited by [[w.yang-jisheng-mubei]], I, 587 n.5)"
SIX = [      # the entry, the kind, the pinyin, the characters, the authors, the place, the publisher, the year
    ("cal.1960.china-famine-18", "Lin Furui 林福瑞 and Chen Daiguang 陳代光, *Henan renkou dili* 《河南人口地理》 (Zhengzhou: Henan "
     "renmin chubanshe, 1983), 115 (cited by [[w.qian-xiangli-lishi-de-bianju]], 46 n.53)",
     [("book", "Henan renkou dili", "河南人口地理", [("Lin Furui", "林福瑞"), ("Chen Daiguang", "陳代光")], "Zhengzhou",
       "Henan renmin chubanshe", "1983")]),
    ("cal.1960.china-9", "Leishan xian zhi 《雷山縣志》 (Guiyang: Guizhou renmin chubanshe, 1992), p. 26 " + BY,
     [("book", "Leishan xian zhi", "雷山縣志", [], "Guiyang", "Guizhou renmin chubanshe", "1992")]),
    ("cal.1960.china-leadership-114", "Ningde City Committee Party History Research Office 寧德市委黨史研究室, ed., Zhongguo "
     "Gongchandang Ningde lishi dashiji, 1926.11–1995.12 《中國共產黨寧德歷史大事記1926.11-1995.12》 (Beijing: Zhongyang wenxian "
     "chubanshe, 1997), p. 193 " + BY,
     [("book", "Zhongguo Gongchandang Ningde lishi dashiji, 1926.11–1995.12", "中國共產黨寧德歷史大事記1926.11-1995.12",
       [("Ningde City Committee Party History Research Office", "寧德市委黨史研究室")], "Beijing", "Zhongyang wenxian chubanshe",
       "1997")]),
    ("cal.1960.china-leadership-29", "Li Shujie 李樹杰, 《談「中寧事件」》; Su Zhongshen 蘇忠深, 《我在「中寧事件」上接觸到高指標問題》; "
     "Ren Shanyi 任善藝, 《「中寧事件」前後的幾點零星回憶》; Ye Guangcai 葉光彩, 《農民蕭漢興上書毛澤東》, all in *Ningxia wenshi "
     "ziliao* 寧夏文史資料 no. 21 (Ningxia renmin chubanshe, May 1998) " + BY,
     [("article", "", "談「中寧事件」", [("Li Shujie", "李樹杰")], "", "", "1998"),
      ("article", "", "我在「中寧事件」上接觸到高指標問題", [("Su Zhongshen", "蘇忠深")], "", "", "1998"),
      ("article", "", "「中寧事件」前後的幾點零星回憶", [("Ren Shanyi", "任善藝")], "", "", "1998"),
      ("article", "", "農民蕭漢興上書毛澤東", [("Ye Guangcai", "葉光彩")], "", "", "1998")]),
    ("cal.1960.china-leadership-100", "Shuai Hao 帥好, 《以酒為天：中國大饑荒中的茅台酒紀事》, online " + BY,
     [("online post", "", "以酒為天：中國大饑荒中的茅台酒紀事", [("Shuai Hao", "帥好")], "", "", "")]),
    ("cal.1960.china-famine-15", "*Zhongguo zhongda ziran zaihai yu shehui tuji* 《中國重大自然災害與社會圖集》 (Guangzhou: "
     "Guangdong keji chubanshe, 2004), 5 (cited by [[w.qian-xiangli-lishi-de-bianju]], 28 n.8)",
     [("book", "Zhongguo zhongda ziran zaihai yu shehui tuji", "中國重大自然災害與社會圖集", [], "Guangzhou",
       "Guangdong keji chubanshe", "2004")]),
]


def works(note):
    return [w for item, _ in S.cites(note) for w in S.read(item)[1]]


@pytest.mark.parametrize("entry,cite,want", SIX, ids=[r[0] for r in SIX])
def test_the_owners_six(entry, cite, want):
    note = "[[w.yang-jisheng-mubei]], I, 587. Made public: 1998. To check: " + cite + ". Check: the days."
    got = [(w["kind"], w["pinyin"], w["script"], w["authors"], w["place"], w["publisher"], w["year"]) for w in works(note)]
    assert got == want


KINDS = [
    ("telegram 581 from Taipei, Jan. 16, 1960, Central Files 793.5–MSP/1–1660", "telegram or letter"),
    ("Hunan Provincial Archives, June 30, 1961, 194-1-701, pp. 3–4", "archive file"),
    ("Clark Clifford, oral history interview by L. J. Hackman, Dec. 16, 1974, 23, JFK Library", "interview"),
    ("Int. Bob Moses, Feb. 15, 1991", "interview"),
    ("[*New York Times*, Jan. 6, 1960](https://timesmachine.nytimes.com/a.html), at 3", "newspaper or magazine item"),
    ('"The Poverty Issue," *Time*, Jan. 24, 1964, at 12–13', "newspaper or magazine item"),
    ("《北京晚報》,1987年2月23日", "newspaper or magazine item"),
    ("*Neibu cankao*, Feb. 27, 1960, p. 17", "internal bulletin"),
    ("Mao Zedong 毛泽东, revision of the draft of Sept. 5 《关于斯大林问题》 (manuscript 手稿), Sept. 1963",
     "speech, memorandum or other record"),
    ("[[w.luo-ronghuan-zhuan]], 576", "carded"),
    ("Dai Huang 戴煌, *Zhimian rensheng* 《直面人生》 (Zhongyang bianyi chubanshe, 1989), 315", "work"),
    ('Wang Yongqin 王永欽, 〈1969年——中美關係的轉折點〉, *Dang de wenxian* 《黨的文獻》, 1995, no. 6', "work"),
    ("杜鈞福:〈西糾的真相必須澄清〉,載《記憶》第58期", "work"),
    ("Whitehead, Attack on Terror, pp. 127–28", "?"),
]


@pytest.mark.parametrize("item,kind", KINDS)
def test_kinds(item, kind):
    assert S.read(item)[0] == kind


def test_an_item_takes_the_next_ones_citer_and_a_stray_quote_ends_with_it():
    got = list(S.cites('To check: *A* 5" (1990), 2 (cited by [[w.x]], 1); "D," *C* (1991), 3; *E* (1992), 4 (cited by [[w.y]], 2).'))
    assert [by for _, by in got] == [["w.x"], ["w.y"], ["w.y"]]


def book(**kw):
    return S.keys(S.blank(kind="book", **kw))


SAME = [
    (book(script="吳法憲回憶錄", pinyin="Wu Faxian huiyilu"), book(script="吴法宪回忆录"), True),              # simplified
    (book(script="吳法憲回憶錄"), book(pinyin="Wu Faxian huiyilu"), True),                                   # pinyin alone
    (book(script="我的父親鄧小平:「文革」歲月"), book(script="我的父親鄧小平「文革」歲月"), True),                    # the marks
    (book(title="Attack on Terror", authors=[("Whitehead", "")]),
     book(title="Attack on Terror: The FBI", authors=[("Don Whitehead", "")]), True),
    (book(title="Brezhnev", authors=[("L. Mlechin", "")]), book(title="Brezhnev", authors=[("W. Murphy", "")]), False),
    (book(title="CQ Almanac", year="1964"), book(title="CQ Almanac", year="1965"), False),                  # a yearbook
    (book(script="廣東省志·公安志"), book(script="安徽省志·公安志"), False),
]


@pytest.mark.parametrize("a,b,want", SAME)
def test_one_work(a, b, want):
    assert S.same(a, b) is want


def test_a_yearbook_and_pinyin():
    assert S.reads_as("Mubei", "墓碑") and not S.reads_as("Mubei", "碑墓")
    assert S.is_pinyin("Henan renkou dili") and S.is_pinyin("Xi'an shi zhi") and not S.is_pinyin("Reagan") and not S.is_pinyin("Attack on Terror")
    assert S.simplify("戰線上兩條道路鬥爭") == "战线上两条道路斗争"
