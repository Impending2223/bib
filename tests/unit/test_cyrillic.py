"""Cyrillic in Latin letters (tools/bib/cyrillic.py; rules/languages.md, L9 to L11): the rule's own examples, names and
titles of the tree, the two files, the titles written again, and the places a name is left as printed."""
import os
import sys
from types import SimpleNamespace

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "names"))
from bib import cyrillic as C, store  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


@pytest.fixture(autouse=True)
def the_real_files(monkeypatch):
    monkeypatch.setattr(store, "ROOT", REPO)             # its two files, small and kept by hand

RULE = {"Холодная война": "Kholodnaya voina", "История КПСС": "Istoriya KPSS", "Достоевский": "Dostoyevsky",
        "Евтушенко": "Yevtushenko", "Подгорный": "Podgorny", "Власть": "Vlast'"}
TREE = {
    # each departure of L9 in names the calendar and the lists write
    "Хрущев": "Khrushchev", "Хрущёв": "Khrushchev", "Брежнев": "Brezhnev", "Микоян": "Mikoyan", "Громыко": "Gromyko",
    "Добрынин": "Dobrynin", "Малиновский": "Malinovsky", "Алексеев": "Alekseyev", "Беляев": "Belyayev",
    "Плиев": "Pliyev", "Корниенко": "Korniyenko", "Емельянов": "Yemel'yanov", "Епишев": "Yepishev",
    "Большаков": "Bol'shakov", "Меньшиков": "Men'shikov", "Кузьмин": "Kuz'min", "Соловьев": "Solov'yev",
    "Дементьева": "Dement'yeva", "Ильичев": "Il'ichev", "Чуйков": "Chuikov", "Челомей": "Chelomei",
    "Андрей Громыко": "Andrei Gromyko", "Анатолий": "Anatoly", "Юрий": "Yury", "Георгий": "Georgy", "Петр": "Petr",
    "Дымшиц": "Dymshits", "Щербицкий": "Shcherbitsky", "Бирюзов": "Biryuzov", "Фирюбин": "Firyubin",
    "Мухитдинов": "Mukhitdinov", "Эренбург": "Erenburg", "Мжаванадзе": "Mzhavanadze", "Аджубей": "Adzhubei",
    # places
    "Новосибирск": "Novosibirsk", "Байконур": "Baikonur", "Новая Земля": "Novaya Zemlya", "Алма-Ата": "Alma-Ata",
    "Беловежская Пуща": "Belovezhskaya Pushcha", "Харьков": "Khar'kov", "Киев": "Kiyev", "Сургут": "Surgut",
    # titles
    "Рабочие и дневниковые записи": "Rabochiye i dnevnikovyye zapisi", "Памятное": "Pamyatnoye",
    "Кровавый снег Даманского": "Krovavy sneg Damanskogo", "Свидетельство ее участника": "Svidetel'stvo yeye uchastnika",
    "Стенограммы пленума ЦК КПСС": "Stenogrammy plenuma TsK KPSS", "СССР и страны Африки": "SSSR i strany Afriki",
    "Советско-китайская дружба": "Sovetsko-kitaiskaya druzhba", "в объятиях семьи": "v obyatiyakh sem'i",
    "Холодная война в «сердце Африки»": 'Kholodnaya voina v "serdtse Afriki"',
}


@pytest.mark.parametrize("cyr,lat", [*RULE.items(), *TREE.items()])
def test_russian(cyr, lat):
    assert C.romanize(cyr) == lat


def test_capitals_and_numerals():
    assert C.romanize("ЦК, США, ЧССР, ЮНЕСКО, РСФСР") == "TsK, SShA, ChSSR, YUNESKO, RSFSR"
    assert C.romanize("ХХ съезд") == "XX syezd"
    assert C.romanize("Kiev, 1961") == "Kiev, 1961"
    assert C.romanize("Дом Pravda") == "Dom Pravda"


def test_other_languages():
    assert C.romanize("Живков, Стойчев, Щерев, Български", "bg") == "Zhivkov, Stoĭchev, Shterev, Bŭlgarski"
    assert C.romanize("Градъ", "bg") == "Gradʺ"
    assert C.romanize("Ранковић, Ђилас, Његош, Живковић, Џемал", "sr") == "Ranković, Đilas, Njegoš, Živković, Džemal"
    assert C.romanize("Колишевски, Ќосе", "mk") == "Koliševski, Ḱose"
    assert C.romanize("Цэдэнбал, Сүхбаатар, Өндөр", "mn") == "Tsėdėnbal, Su̇khbaatar, Ȯndȯr"
    with pytest.raises(ValueError):
        C.romanize("Київ", "uk")
    with pytest.raises(ValueError):
        C.romanize("Київ")


def test_kept_forms_come_first():
    kept = {"Gorky", "Trotsky", "Kiev", "Lvov", "Kharkov", "Odessa"}
    assert kept <= set(C.kept().values())
    assert {C.settled(c) for c in C.kept()} == set(C.kept().values())
    assert C.settled("Максим Горький") == "Maksim Gorky"
    assert C.settled("Горький, Максим") == "Gorky, Maksim"
    assert C.settled("Киев", kind="title") == "Kiyev"                      # a title is romanized


def test_the_file_settles_at_once():
    """A settled form is no old form of another row: a second run changes nothing."""
    ch = C.changes()
    names = {f for f, k in ch if k != "title"}
    for (_, k), new in ch.items():
        if k == "title":
            assert C.write_in(f"*{new}*") == f"*{new}*"
        else:
            assert new not in names
            assert C.write_in(new) == new
    forms = [(r["form"], r["kind"]) for r in C.names()]
    assert len(forms) == len(set(forms))
    for r in C.names():
        assert r["lang"] in C.TABLES and r["kind"] in ("person", "place", "organ", "title") and r["state"] in ("", "ask")
        assert C.HAS.search(r["cyrillic"]) and not C.HAS.search(r["form"])


def test_the_owners_forms_wait(monkeypatch):
    assert C.write_in("Ehrenburg and Tchaikovsky in Moscow") == "Ehrenburg and Tchaikovsky in Moscow"
    row = next(r for r in C.names() if r["form"] == "Izvestiia")
    assert C.waiting(row)
    monkeypatch.setattr(C, "kept", lambda: {"Известия": "Izvestia"})
    assert not C.waiting(row)


def test_where_a_name_is_left():
    w = C.write_in
    assert w("Menshikov's cable; the Menshikovs; Kunaev") == "Men'shikov's cable; the Men'shikovs; Kunayev"
    assert w("He wrote \"Menshikov is ill\" to Kuzmin") == "He wrote \"Menshikov is ill\" to Kuz'min"
    assert w("[Menshikov's note](https://x.org/Menshikov)") == "[Menshikov's note](https://x.org/Menshikov)"
    assert w("[[cal.1961.x|the talk with Bolshakov]]") == "[[cal.1961.x|the talk with Bol'shakov]]"
    assert w("G. Kornienko, \"A View from Moscow\"") == "G. Kornienko, \"A View from Moscow\""
    assert w("Kornienko, \"a hard man\"", line=True) == "Korniyenko, \"a hard man\""
    assert w("To check: Zuev to Menshikov (cited by [[w.x]], 5). Names: Zuev.") == \
        "To check: Zuev to Menshikov (cited by [[w.x]], 5). Names: Zuyev."
    assert w("an odd \" mark, Menshikov") == "an odd \" mark, Menshikov"
    assert w("*Istoricheskii arkhiv*, no. 4") == "*Istorichesky arkhiv*, no. 4"
    assert w("Zuevich, O'Zuev") == "Zuevich, O'Zuev"


def test_retitle():
    R = C.retitle
    assert R("Krovavyi sneg Damanskogo: Sobytiya 1966–1969 gg.", "Кровавый снег Даманского. События 1966–1969 гг.") == \
        "Krovavy sneg Damanskogo: Sobytiya 1966–1969 gg."
    assert R("Istoriia KPSS, tom 2", "История КПСС") == "Istoriya KPSS, tom 2"
    assert R("Mir i Voina", "Мир и война") == "Mir i Voina"                 # the capitals the tree writes
    assert R("Pamyatnoe", "Холодная война") is None
    assert R("Vremya. Lyudi. Vlast'", "Время. Люди. Власть.") == "Vremya. Lyudi. Vlast'"
    t = "A. Gromyko, *Pamyatnoe* Памятное (1988)"
    assert [(x[2], x[3]) for x in C.in_text(t)] == [("Pamyatnoe", "Pamyatnoye")]


def test_card_problems():
    cards = {"w.a": {"title": "Pamyatnoe", "script": "Памятное"}, "w.b": {"title": "Pamyatnoye", "script": "Памятное"},
             "w.c": {"c": "*Pamyatnoe* Памятное (1988)"}, "w.d": {"title": "Memories", "n": "Russian: *Pamyatnoe*"},
             "w.e": {"title": "Another", "script": "Памятное"}}
    out = dict(C.card_problems(SimpleNamespace(works=SimpleNamespace(cards=cards))))
    assert set(out) == {"w.a", "w.c", "w.e"} and "a reader's" in out["w.e"]


def test_line_problems_one_a_form():
    es = [{"id": "cal.1", "c": "Menshikov calls.", "n": "Names: Menshikov."}, {"id": "cal.2", "c": "\"Menshikov\"", "n": ""}]
    s = SimpleNamespace(lists={"cal": SimpleNamespace(entries=lambda: [(None, e) for e in es])})
    out = list(C.line_problems(s))
    assert len(out) == 1 and out[0][0] == "cal.1" and "2 times in 1 entries" in out[0][1]


def test_old_forms_find_the_person():
    assert "Kornienko, Georgy M." in C.variants("Korniyenko, Georgy M.")
    assert "Korniyenko, Georgy M." in C.variants("Kornienko, Georgy M.")
    assert C.variants("Rusk, Dean") == []
    assert {"kunaev", "kunayev"} <= C.folded()["kunaev"]
    assert C.keys()["Kunayev"] == "kunaev"


def test_run_text_and_gazetteer():
    import russian as T
    run = T.Run()
    t = run.text("Kyiv. *Pamyatnoe* Памятное; Menshikov", "x", "lists")
    assert t == "Kiev. *Pamyatnoye* Памятное; Men'shikov"
    assert run.text(t, "x", "lists") == t
    assert sum(sum(c.values()) for c in run.count.values()) == 3
    assert run.deep([{"witness": "w.menshikov", "reads": "Menshikov"}], "x", "lists") == \
        [{"witness": "w.menshikov", "reads": "Men'shikov"}]


def test_a_register_row_keeps_its_key():
    """Each row of the register whose name the script settles is found by its key still (STYLE 8)."""
    import re
    from bib import lives
    with open(os.path.join(REPO, "sources", "people.yaml"), encoding="utf-8") as f:
        rows = re.findall(r"(?m)^([a-z0-9-]+): \{name: ([^,}'\"]+)", f.read())
    ch, keys = C.changes(), C.keys()
    for k, name in rows:
        new = ch.get((name, "person"))
        assert not new or k in (keys.get(new), lives._plain_key(new)), (k, new)


def test_own_words():
    """What tools/names/table.py never fixes to another spelling."""
    own = C.own_words()
    assert {"Korniyenko", "Kunayev", "Bol'shakov", "Trotsky"} <= own
    assert not {"Kornienko", "Kunaev", "Bolshakov"} & own
