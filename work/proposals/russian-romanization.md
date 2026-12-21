# Russian in the Library of Congress's romanization, with named departures and exceptions

For the owner, Dec. 20, 2026, from the queue session. Sent to the workspace reorganization session for its view.

## The issue

The series has no rule for writing Russian in Latin letters. The cards mix systems, sometimes within one title: *Istoriia* (Library of Congress), *Sobytiya*, *Pamyatnoe* and *Kholodnaya voina* ("ya" in the popular style, "-i" for й as the Library of Congress writes it). The names table has columns for Cyrillic forms but no rows, and Russian names are spelled variously across the entries. The new card check, [script-card] (`tools/bib/zhcite.py`, STYLE 6), asks each Russian card for its title in Cyrillic, in transliteration and in English. It can only hold the transliteration to a system once the series names one.

There are 21 Russian cards. 18 of them carry the Cyrillic, so their transliteration can be written by script.

## The systems considered

- **BGN/PCGN (1947)**, the U.S. Board on Geographic Names and the U.K. Permanent Committee on Geographical Names. It is the source of the common English spellings ("ya", "yu", Yeltsin, Tolstoy). Its surprises: endings in "-iy" and "-yy" (Dostoyevskiy, Trotskiy, *Krovavyy sneg*, *Koreyskiy*); ë where the source prints ё (Khrushchëv, Gorbachëv); middle dots between letters that would otherwise read as one sound (*det·skiy*); "ye" after a vowel (Andreyev).
- **ALA-LC Romanization Tables: Russian** (Library of Congress). This is the form library catalogues and WorldCat give Russian titles in, so a title written in it can be looked up as cited. It is the common base of English-language scholarship on Russia, with familiar names kept in their familiar forms. Its surprises are in names (El'tsin, Iurii, Iakovlev, Ezhov). In titles it gives "ia" and "iu" (*Istoriia*, *Kholodnaia voina*) and plain endings (*Krovavyi*, *Koreiskii*). As published it has tie-bars and diacritics (t͡s, i͡a, ĭ, ė, ʹ, ʺ), which nearly every publication drops. "Simplified LC" names that practice, not a standard: which marks go varies, so the series has to state its own.

## The owner's words, in order (Dec. 20, 2026)

1. "Is there an authority we could name and point to for the "common spelling" transliteration? (I assume the Library of Congress system is set out in an authority we could name and point to; is the same true for the "common spelling" transliteration? I do prefer the latter.)"
2. "Would the BGN/PCGN lead to any "surprising" results? Could we not adopt the "LOC with named exceptions"? (Or BGN/PCGN with named exceptions?) The former seems not-uncommon in practice. (Don't we do something similar with Hepburn?)"
3. "What's "simplified" about our "simplified LC"? Is that a determinate reference to a "simplified LC" standard or something else?"
4. (On ALA-LC with stated departures and two named exceptions:) "This sounds good to me. Write up the proposal and send it to repository workspace reorganization. Tell it to answer the questions we've asked about prior rule change proposals."

(On the owner's question about Hepburn: the guides name Hepburn as the romanization for Japanese but write no exceptions for it. The pattern of a named system with named exceptions is C14's for Pinyin: "Kept by the owner's word: Peking, Tsinghua, the Yangtze, Quemoy".)

## The proposal

Revised twice on Dec. 20, 2026:
- after the workspace reorganization session's first answer and the owner's "Add the two other changes" ("ya/yu" for я/ю, and "-y" for a final -ий/-ый);
- after the owner's questions on the other Cyrillic languages, below.

**C14 [684f], five sentences added** after "Other languages as the tree writes them (Vietnamese with diacritics).":

> Russian is romanized by the Library of Congress's table (ALA-LC Romanization Tables: Russian) with these departures: no tie-bars or diacritics; я written ya and ю yu; й written i, and a word's final -ий or -ый written -y; э and ё written e; the soft sign ь written ', the hard sign ъ left out. Another language in Cyrillic is romanized by its own ALA-LC table, without tie-bars, its other marks kept (Bulgarian ŭ for ъ; Serbian č, ć, đ, š, ž). A name or place of a Soviet republic not written in Latin letters keeps its Russian form, as the span's documents and English sources wrote it (Kiev, Lvov, Podgorny, Shelest). A title or name printed in Cyrillic is romanized so; one printed in Latin letters stays as printed (Đilas, Ranković). Kept: a person who published in English under their own spelling keeps it, and a name familiar in English keeps its familiar form, as listed in `sources/romanized-names-kept.tsv`, to which the owner adds.

What the Russian departures give:

| Cyrillic | ALA-LC as published | This rule |
|---|---|---|
| Холодная война | Kholodnai͡a voĭna | Kholodnaya voina |
| История КПСС | Istorii͡a KPSS | Istoriya KPSS |
| Памятное | Pami͡atnoe | Pamyatnoe |
| Кровавый снег | Krovavyĭ sneg | Krovavy sneg |
| Корейский полуостров | Koreĭskiĭ poluostrov | Koreisky poluostrov |
| Достоевский, Горький | Dostoevskiĭ, Gorʹkiĭ | Dostoevsky, Gor'ky |
| Толстой, Время. Люди. Власть | Tolstoĭ, Vremi͡a. Li͡udi. Vlastʹ | Tolstoi, Vremya. Lyudi. Vlast' |

A final -ой stays -oi (Tolstoi) unless the name is on the kept list (Tolstoy).

From the workspace session's first answer:
- (b), (c), (e): taken. The kept names are in a list the owner controls; a sentence covers Cyrillic against Latin print; the rule carries no attribution.
- (a): falls away. With "ya/yu" and "-y" the system is no longer LC without diacritics, so Shaw's System II (unchecked) would not describe it.
- (d): answered by the second and third sentences.

**The other Cyrillic languages: why their own LC tables, and not the national systems.** The other standards considered:
- the countries' own official romanizations, now taken over by BGN/PCGN and the UN: Ukraine 2010, Bulgaria's Streamlined System of 2009, Belarus 2007, Mongolia 2012, Serbian's own Latin alphabet;
- ISO 9, one letter for one with heavy diacritics, not meant for prose.

The national systems were set aside on the owner's question (below). They date from after independence and carry a present-day national position: the Ukrainian system is behind "Kyiv, not Kiev". A series of 1961–74, in which Ukrainian names and places reached English in Russian forms, would be put in that position by adopting them. C14 already writes places outside the People's Republic "as they were written there" in the span. The data mostly does the same now: Kiev 20 times against Kyiv 4, Odessa 7, Lvov 3, Kharkov 1, and no Lviv, Kharkiv or Odesa. The LC tables date from the mid-twentieth century and were the scholarly standard in the span and since.

The series holds no text in another Cyrillic language today: no Ukrainian, Belarusian, Serbian, Macedonian or Mongolian letter in the entries, cards or names table, and no Bulgarian known.

**The owner's words on the other languages** (Dec. 20, 2026, in order):
5. "Add the two other changes. What's at stake as regards the other Cyrillic languages? Is a rule that they "follow their own LC tables" (or, rather, "follow their own ALA-LC tables with the same departures") the standard?"
6. "Claude! Tell me what the standard is/standards are for non-Russian languages in Cyrillic script! If we can take care of them in this rule I would like to do so; I don't expect to have developed a refined view on non-Russian languages in Cyrillic script before we encounter this issue in the series."
7. (On the national systems:) "Isn't adopting post-1989 standards here a bit... I don't know how to phrase this, but... the Ukrainian national system in particular..."
8. (On the revision: Russian forms for the Soviet republics' names and places, each other Cyrillic language by its own LC table.) "Yes, please do. Well, run your revised language by the workspace reorganization session again first, with the same questions."

**The guide** (`notes/guide/entries.md`) gets the table and the departures. It also gets the note that ' is doubled inside single-quoted YAML (`'Gor''ky'`) and curled by the build. `./bib find` should match both ' and ’.

**Carrying it out** (after the rule is merged; an Opus code job, S11):
- a romanizer for Russian in `tools/` by the table and departures above, reading `sources/romanized-names-kept.tsv`, with tests from the table;
- the 18 cards that carry Cyrillic rewritten from it (a script that rewrites many entries runs alone, S13);
- the 3 without Cyrillic left for a reader to supply it;
- the four "Kyiv" written Kiev;
- [script-card] extended to warn where a card's transliteration differs from the romanizer's;
- `notes/guide/entries.md` given the table and the departures;
- the names table's Cyrillic rows taken up under its queue item.

**Same commit as the rule:** `./bib rules stamp`, then `./bib rules`. Under S16 it goes to main alone, in its own pull request, ahead of the data.

## Open, and not part of this rule

- The kept list's first names (Yeltsin, Trotsky, Gorky, Tolstoy and the like; Khrushchev needs none, the rule gives it): the owner's to settle.
