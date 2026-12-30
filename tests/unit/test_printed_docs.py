"""tools/docreads/printed_docs.py: a printed document's kind, parties, place and message, from the series' own heading."""
from tools.docreads import printed_docs as p


def test_aapd_heading_ends_where_the_abstract_begins():
    head, kind, frm, to, place, sure = p.aapd("Aufzeichnung des Ministerialdirektors Jansen Jansen befaßt sich mit den Differenzen")
    assert (head, kind, frm, sure) == ("Aufzeichnung des Ministerialdirektors Jansen", "memorandum", "Ministerialdirektors Jansen", "")
    r = p.aapd("Botschafter von Walther, Paris (NATO), an das Auswärtige Amt Walther übermittelt eine Stellungnahme")
    assert r[1:5] == ("message", "Botschafter von Walther", "Auswärtige Amt", "Paris")


def test_aapd_spaced_letters_and_talks():
    r = p.aapd("Botschafter Grewe, Washington, a n das Auswärtige Amt Grewe berichtet")
    assert (r[2], r[3], r[5]) == ("Botschafter Grewe", "Auswärtige Amt", "")
    r = p.aapd("Gespräch des Bundeskanzlers Adenauer mit dem amerikanischen Botschafter Dowling in Rhöndorf Dowling kündigt an, daß")
    assert r[1:5] == ("talk", "Bundeskanzlers Adenauer", "amerikanischen Botschafter Dowling", "Rhöndorf")


def test_ddf_telegram():
    r = p.ddf("1 M. DEJEAN, AMBASSADEUR DE FRANCE À MOSCOU, À M. COUVE DE MURVILLE, MINISTRE DES AFFAIRES ÉTRANGÈRES. "
              "T. nos 12 à 21. Réservé. Moscou, 2 janvier 1960. (Reçu : 20 h.)")
    assert r[1] == "telegram" and r[2].startswith("M. Dejean") and r[3].startswith("M. Couve de Murville")
    assert r[4:] == ("Moscou", "nos 12 à 21", "")


def test_a_note_mark_run_into_the_last_message():
    assert p.message("nos 97 à 1001. Manille") == "nos 97 à 100"
    assert p.message("nos 9 à 10") == "nos 9 à 10"


def test_frus():
    r = p.frus("Telegram From the Mission to the United Nations to the Department of State", "")
    assert r[2:4] == ("the Mission to the United Nations", "the Department of State")
    assert p.frus("Memorandum of Conversation", "Katz")[1:4] == ("talk", "Katz", "")
