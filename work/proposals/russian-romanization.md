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

**C14 [684f], two sentences added** after "Other languages as the tree writes them (Vietnamese with diacritics).":

> Russian is romanized by the Library of Congress's table (ALA-LC Romanization Tables: Russian) with these departures: no tie-bars; й written i, э written e, ё written e; the soft sign ь written ', the hard sign ъ left out (the owner, Dec. 20, 2026). Kept: a person who published in English under their own spelling keeps it (Sergei Khrushchev, Andrei Gromyko); and, by the owner's word, names familiar in English in their familiar form (Yeltsin, Trotsky, Gorky).

The list of familiar names is the owner's to settle; the three given are placeholders. The sentence "Titles of works and words inside quotations stay as printed" stands: a title printed in Latin letters, such as an English-language edition's own transliteration, is not re-romanized.

**Carrying it out** (after the rule is merged; an Opus code job, S11):
- a romanizer for Russian in `tools/` by the table and departures above, with tests from the table;
- the 18 cards that carry Cyrillic rewritten from it (a script that rewrites many entries runs alone, S13);
- the 3 without Cyrillic left for a reader to supply it;
- [script-card] extended to warn where a card's transliteration differs from the romanizer's;
- `notes/guide/entries.md` given the table and the departures;
- the names table's Cyrillic rows taken up under its queue item.

**Same commit as the rule:** `./bib rules stamp`, then `./bib rules`. Under S16 it goes to main alone, in its own pull request, ahead of the data.

## Open, and not part of this rule

- J. Thomas Shaw, *The Transliteration of Modern Russian for English-Language Publications* (1967), may already set out Library of Congress without diacritics as one of its systems. If a reader confirms its table matches the departures above, the rule could cite it in their place. Unchecked, so not cited.
- Other Cyrillic languages (Ukrainian, Bulgarian, Serbian) have tables of their own. None is in the series yet.
