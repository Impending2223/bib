"""Cyrillic in Latin letters (tools/bib/cyrillic.py; rules/languages.md, L9 to L11): the rule's own examples, names and
titles of the tree, the two files, the titles written again, and the places a name is left as printed."""
import os
import sys
import unicodedata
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
    kept = {"Gorky", "Trotsky", "Kiev", "Lvov", "Kharkov", "Odessa", "Moscow", "Bolshakov", "Menshikov", "Ilyichev",
            "Tajikistan", "Ulan Bator", "Izvestia", "Yuri Andropov"}       # the owner, Dec. 20 and 21, 2026
    assert kept <= C.kept_forms()
    assert {C.settled(c) for c in C.kept()} == set(C.kept().values())
    assert C.settled("Максим Горький") == "Maksim Gorky"
    assert C.settled("Горький, Максим") == "Gorky, Maksim"
    assert C.settled("Город Киев", kind="title") == "Gorod Kiyev"          # a title is romanized
    assert C.settled("Известия", kind="title") == "Izvestia"               # but where the list has the whole of it
    assert not {f for f, _ in C.changes()} & C.kept_forms()                # a kept form never changes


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
        assert r["lang"] in C.TABLES and r["kind"] in ("person", "place", "organ", "title") and r["state"] in ("", "ask", "reader")
        assert C.HAS.search(r["cyrillic"]) and not C.HAS.search(r["form"])


def test_forms_that_wait(monkeypatch):
    for state in ("ask", "reader"):
        row = {"form": "Shirovskii", "cyrillic": "Шировский", "state": state}
        assert C.waiting(row)
    monkeypatch.setattr(C, "kept", lambda: {"Шировский": "Shirovsky"})
    assert not C.waiting(row)
    monkeypatch.undo()
    assert C.write_in("Igor Y. Melekh, Rembiyevskyi and Shirovskii") == "Igor Y. Melekh, Rembiyevskyi and Shirovskii"


def test_the_owners_ruling_of_dec_21():
    """English forms kept, the Mongolians by the table with its marks, the strays of Izvestia brought to it."""
    t = "Ehrenburg and Tchaikovsky in Moscow; Bolshakov, Menshikov, Georgi Bolshakov; Byelorussia; Ulan Bator"
    assert C.write_in(t) == t
    assert C.write_in("Il'ichev, Ilichev, Ilyichev") == "Ilyichev, Ilyichev, Ilyichev"
    assert C.write_in("*Izvestiya* and *Izvestiia*; Izvestiya reacts") == "*Izvestia* and *Izvestia*; Izvestia reacts"
    assert C.write_in("*Izvestiya TsK KPSS*") == "*Izvestiya TsK KPSS*"
    for old, new in {"Tsedenbal": "Tsėdėnbal", "Dugersuren": "Du̇gėrsu̇rėn", "Molomjamts": "Molomzhamts",
                     "Jargalsaikhan": "Zhargalsaĭkhan", "Tsebegmid": "Tsėvėgmid", "Tsend": "Tsėnd",
                     "Shagdarsuren": "Shagdarsu̇rėn", "Shagdarsüren": "Shagdarsu̇rėn"}.items():
        assert C.write_in(old) == new == unicodedata.normalize("NFC", new)
        assert store.fold(new) in C.folded().get(store.fold(old), {store.fold(old)})     # ./bib find, both ways
    assert C.write_in("the Sükhbaatar–Choibalsan mausoleum") == "the Su̇khbaatar–Choĭbalsan mausoleum"
    assert C.write_in("Sükhbaatar Square") == "Sükhbaatar Square"


def test_the_owners_ruling_of_dec_22():
    """Four more Mongolians take the marks; one spelling of Byelorussia and of Tchaikovsky; three forms stay."""
    for old, new in {"Choibalsan": "Choĭbalsan", "Maidar": "Maĭdar", "Tumur-Ochir": "Tȯmȯr-Ochir",
                     "Delgerjav": "Dėlgėrzhav"}.items():
        assert C.write_in(old) == new == unicodedata.normalize("NFC", new)
    assert C.write_in("Belorussia, the Belorussian party; the Tschaikovsky Competition") == \
        "Byelorussia, the Byelorussian party; the Tchaikovsky Competition"
    t = "the Belorussky station; the Komsomolskaya station; Georgi Bolshakov; *Komsomol'skaya Pravda*"
    assert C.write_in(t) == t
    t = "Check: the names, as the paper spells them (Tumur-Ochir, Maidar)."
    assert C.write_in(t) == t


def test_where_a_name_is_left():
    w = C.write_in
    assert w("Melnikov's cable; the Melnikovs; Kunaev") == "Mel'nikov's cable; the Mel'nikovs; Kunayev"
    assert w("He wrote \"Melnikov is ill\" to Kuzmin") == "He wrote \"Melnikov is ill\" to Kuz'min"
    assert w("[Melnikov's note](https://x.org/Melnikov)") == "[Melnikov's note](https://x.org/Melnikov)"
    assert w("[[cal.1961.x|the talk with Kunaev]]") == "[[cal.1961.x|the talk with Kunayev]]"
    assert w("G. Kornienko, \"A View from Moscow\"") == "G. Kornienko, \"A View from Moscow\""
    assert w("Names: Kornienko, Rusk, \"Jin Yi\".") == "Names: Korniyenko, Rusk, \"Jin Yi\"."
    assert C.spans("*Izvestiya*, Feb. 9") == ([(1, 10, "Izvestia")], [])      # changed as a title, and not left as well
    assert w("Kornienko, \"a hard man\"", line=True) == "Korniyenko, \"a hard man\""
    assert w("To check: Zuev to Melnikov (cited by [[w.x]], 5). Names: Zuev.") == \
        "To check: Zuev to Melnikov (cited by [[w.x]], 5). Names: Zuyev."
    assert w("an odd \" mark, Melnikov") == "an odd \" mark, Melnikov"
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
    es = [{"id": "cal.1", "c": "Melnikov calls.", "n": "Names: Melnikov."}, {"id": "cal.2", "c": "\"Melnikov\"", "n": ""}]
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
    t = run.text("Kyiv. *Pamyatnoe* Памятное; Melnikov", "x", "lists")
    assert t == "Kiev. *Pamyatnoye* Памятное; Mel'nikov"
    assert run.text(t, "x", "lists") == t
    assert sum(sum(c.values()) for c in run.count.values()) == 3
    assert run.deep([{"witness": "w.melnikov", "reads": "Melnikov"}], "x", "lists") == \
        [{"witness": "w.melnikov", "reads": "Mel'nikov"}]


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
    assert {"Korniyenko", "Kunayev", "Yepishev", "Bolshakov", "Trotsky"} <= own
    assert not {"Kornienko", "Kunaev", "Epishev"} & own
