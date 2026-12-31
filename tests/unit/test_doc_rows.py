"""tools/docreads/doc_rows.py: the numbers and the parties the DDF's headings give."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "docreads"))
import doc_rows as d  # noqa: E402


def test_ddf_numbers():
    for no, read, want in (("nos 79, 80", "", "nos. 79–80"), ("n° 266 à 270", "", "nos. 266–270"), ("n° 603 0", "T. n° 603 0). Tunis", "no. 603"),
                           ("nos 2734-2735; 1118-1119", "", "nos. 2734–2735 and 1118–1119"), ("nos 11", "T. nos 11.306, 11.307 0). Paris", "nos. 11306–11307"),
                           ("nos 1285 à 1281", "", ""), ("nos 189; 207; 1234; 881; 192; 40", "", "")):
        assert d.ddf_no(no, read) == want, no


class People:
    def show(self, k, s):
        return f"{k}|{s}|{k}"

    def find(self, sur, *a):
        return {"Kreisky": "kreisky-bruno", "Vinogradov": "vinogradov-s"}.get(sur)

    def near(self, *a):
        return None


def test_a_talk_of_two():
    p = People()
    two = lambda h: [t.split("|")[2] for t in d.fr_talk(p, h, "ddf-1960/I/67")]
    assert two("67 ENTRETIEN DU GÉNÉRAL DE GAULLE AVEC M. KREISKY, MINISTRE DES AFFAIRES ÉTRANGÈRES D’AUTRICHE C.R. Paris") == ["de-gaulle-charles", "kreisky-bruno"]
    assert two("COMPTE RENDU Entretien entre le général de Gaulle et M. Vinogradov à l’Élysée, le 23 novembre à 17 heures 45 C.R.") == ["de-gaulle-charles", "vinogradov-s"]
    assert two("COMPTE RENDU Entretien entre le général de Gaulle et l’ambassadeur de Tunisie, le 22 avril 1965 C.R.") == []
    assert two("ENTRETIENS FRANCO-ITALIENS DE ROME 26 NOVEMBRE 1960 C.R.") == []


def test_one_man_is_not_his_neighbour():
    p = People()
    assert d.french(p, "M. de Beausse, Ambassadeur de France à Phnom-Penh", "ddf-1961/I/196")[0].startswith("Jean de Beausse|")
    assert "georges-gorse" in d.french(p, "M. Gor.Se, Ambassadeur de France à Alger", "ddf-1964/I/272")[0]
    assert d.french(p, "M. du Gardier, Ambassadeur de France à La Havane", "ddf-1960/II/72")[0].endswith("|roger-robert-du-gardier")


def test_the_ministry_writes():
    p = People()
    assert d.french(p, "le Ministère des Aefaires Étrangères", "ddf-1960/I/72")[0].startswith("the Foreign Ministry|")
    assert d.french(p, "le Ministre des Affaires Étrangères", "ddf-1960/I/72")[0].startswith("the Foreign Minister|")


def test_talks_of_several_days():
    f = lambda h, y: d.fr_talks(People(), h, "", y)
    assert f("Entretiens du Général de Gaulle et de M. Khrouchtchev (23-25 mars; 1er-2 avril 1960.) I Entretien du 23 mars", "1960")[:2] == ("1960-03-23", "1960-04-02")
    a = f("Entretiens Franco-Allemands de Paris (2 1-23 Janvier 1963) I Tête-à-tête", "1963")
    assert a[:2] == ("1963-01-21", "1963-01-23") and a[3] == "German"
    assert f("Comptes Rendus des entretiens de Gaulle-Kennedy (31 mai-2 juin) I Entretien", "1961")[2][1].startswith("kennedy-john-f")
    assert f("Entretien du général de Gaulle et de M. Kennedy le 2 juin 1961", "1961") is None


def test_short_names_keep_their_marks():
    assert d.surnames("Satō Eisaku|Sato|sato-eisaku").split("|")[1] == "Satō"
    assert d.surnames("Ngô Đình Diệm|Diem|ngo-dinh-diem").split("|")[1] == "Diệm"
    assert d.surnames("Chiang Kai-shek|Kai-shek|chiang-kai-shek").split("|")[1] == "Chiang"


def test_an_office_run_together():
    assert d.french(People(), "Direction des Affaires Économiqueset Financières", "")[0].startswith("the Economic and Financial Department|")
    assert d.french(People(), "M. le Roy, Chargé d'Affaires de France à Rabat", "")[0] == "Le Roy|Le Roy|"
