# Russian and the other names in Cyrillic: what the script would change

A job of Dec. 22, 2026, under L9 [990a], L10 [0776] and L11 [a261] of `rules/languages.md`. Nothing in the calendar, the cards, the lists or the register has been changed. The script `tools/names/russian.py` was run dry on the tree, and with `--write` on a copy.

The full table is `notes/names/russian-romanization.tsv`: every old form and its new form, with the count of its uses by place; then the forms waiting for the owner; then the uses left as printed.

## The counts

The script would change 684 uses of 100 forms, in 324 entries, cards and rows.

| Kind of change | Forms | Uses |
|---|---|---|
| Names of people, places and bodies | 72 | 647 |
| Titles in italics the file lists (newspapers, journals, archive papers) | 20 | 29 |
| Titles written again from the Cyrillic beside them | 8 | 8 |

| Where | Uses |
|---|---|
| Calendar lines | 329 |
| Calendar notes | 318 |
| The lists | 8 |
| The cards | 15 |
| The people register | 14 |
| The gazetteer | 0 |

The most used:

| Old | New | Uses |
|---|---|---|
| Bolshakov | Bol'shakov | 200 |
| Menshikov | Men'shikov | 179 |
| Ilyichev | Il'ichev | 62 |
| Kornienko | Korniyenko | 17 |
| Alekseev | Alekseyev | 13 |
| Kunaev | Kunayev | 13 |
| Kuzmin | Kuz'min | 13 |
| Zasyadko | Zasyad'ko | 11 |
| Emelyanov | Yemel'yanov | 10 |
| Stoychev | Stoĭchev | 8 |
| Epishev | Yepishev | 7 |
| Traykov | Traĭkov | 7 |

Of the 18 cards with a Cyrillic title, 8 titles change. The other 10 already stand as the table writes them.

"Kyiv" stood four times in three entries (cal.1965-10-25.soviet-union-leadership, cal.1966-09-19.soviet-union-leadership and cal.1968-12-06.soviet-union-leadership, twice). Each was looked at. All four are in the series' own words, not in a quotation or a title, so they become Kiev. The time zone name `Europe/Kyiv` is an address and stays.

## For the owner: forms to keep

L11 keeps a form that is familiar in English, or that a person used for himself in English, when the owner puts it on the list. The six on the list now are Gorky, Trotsky, Kiev, Lvov, Kharkov and Odessa. The forms below look as if they belong there too. The script leaves every one of them as it is until the owner rules. The number is the count of uses in the calendar, the lists and the cards' listings, outside quotations and links.

To keep a form, add a row to `sources/romanized-names-kept.tsv` with its Cyrillic. To let the table change it, clear the word "ask" from its rows in `sources/cyrillic-names.tsv`. Then run the script again.

| Form now | By the table | Cyrillic | Uses | Why it may be kept |
|---|---|---|---|---|
| Moscow | Moskva | Москва | 2846 | the English name |
| Sofia | Sofiia | София | 53 | the English name |
| Ukraine | Ukraina | Украина | 18 | the English name |
| Siberia | Sibir' | Сибирь | 13 | the English name |
| Byelorussia | Belorussiya | Белоруссия | 6 | the English name |
| Crimea | Krym | Крым | 5 | the English name |
| Caucasus | Kavkaz | Кавказ | 3 | the English name |
| Kirghizia | Kirgiziya | Киргизия | 3 | the English name |
| Belorussia | Belorussiya | Белоруссия | 2 | the English name |
| Bashkiria | Bashkiriya | Башкирия | 1 | the English name |
| Karelia | Kareliya | Карелия | 1 | the English name |
| Turkmenia | Turkmeniya | Туркмения | 1 | the English name |
| Tsedenbal | Tsėdėnbal | Цэдэнбал | 107 | the table keeps marks that are not usual in English |
| Dugersuren | Du̇gėrsu̇rėn | Дүгэрсүрэн | 11 | the table keeps marks that are not usual in English |
| Molomjamts | Molomzhamts | Моломжамц | 10 | the table keeps marks that are not usual in English |
| Jargalsaikhan | Zhargalsaĭkhan | Жаргалсайхан | 7 | the table keeps marks that are not usual in English |
| Tsebegmid | Tsėvėgmid | Цэвэгмид | 7 | the table keeps marks that are not usual in English |
| Tsend | Tsėnd | Цэнд | 7 | the table keeps marks that are not usual in English |
| Shagdarsüren | Shagdarsu̇rėn | Шагдарсүрэн | 6 | the table keeps marks that are not usual in English |
| Shagdarsuren | Shagdarsu̇rėn | Шагдарсүрэн | 1 | the table keeps marks that are not usual in English |
| Ulan Bator | Ulaanbaatar | Улаанбаатар | 49 | the form known in English |
| Izvestia | Izvestiya | Известия | 31 | the form known in English |
| Ehrenburg | Erenburg | Эренбург | 13 | the form known in English |
| Bolshoi | Bol'shoi | Большой | 11 | the form known in English |
| Penkovsky | Pen'kovsky | Пеньковский | 8 | the form known in English |
| Alexandrov | Aleksandrov | Александров | 5 | the form known in English |
| Izvestiya | Izvestiya | Известия | 4 | the form known in English |
| Ilyushin | Il'yushin | Ильюшин | 3 | the form known in English |
| Izvestiia | Izvestiya | Известия | 3 | the form known in English |
| Ogonyok | Ogonek | Огонек | 3 | the form known in English |
| Sükhbaatar | Su̇khbaatar | Сүхбаатар | 2 | the form known in English |
| Intourist | Inturist | Интурист | 2 | the form known in English |
| Tchaikovsky | Chaikovsky | Чайковский | 1 | the form known in English |
| Tschaikovsky | Chaikovsky | Чайковский | 1 | the form known in English |
| Voutov | Vutov | Вутов | 23 | the form of the English sources of the span |
| Yugov | Iugov | Югов | 13 | the form of the English sources of the span |
| Pelshe | Pel'she | Пельше | 15 | a Latvian: his own Latin form is Pelše |
| Pelshe, Arvid Y. | Pel'she, Arvid Ya. | Пельше, Арвид Я. | 1 | a Latvian: his own Latin form is Pelše |
| Yuri Zhukov | Yury Zhukov | Юрий Жуков | 4 | Yuri, the usual English form of the given name |
| Yuri Andropov | Yury Andropov | Юрий Андропов | 2 | Yuri, the usual English form of the given name |
| Gagarin, Yuri | Gagarin, Yury | Гагарин, Юрий | 1 | Yuri, the usual English form of the given name |
| Yuri Gagarin | Yury Gagarin | Юрий Гагарин | 0 | Yuri, the usual English form of the given name |
| Kuban | Kuban' | Кубань | 4 | the table adds only the soft sign, as in Lvov and Kharkov, kept |
| Ryazan | Ryazan' | Рязань | 4 | the table adds only the soft sign, as in Lvov and Kharkov, kept |
| Stavropol | Stavropol' | Ставрополь | 4 | the table adds only the soft sign, as in Lvov and Kharkov, kept |
| Smolny | Smol'ny | Смольный | 3 | the table adds only the soft sign, as in Lvov and Kharkov, kept |
| Sevastopol | Sevastopol' | Севастополь | 2 | the table adds only the soft sign, as in Lvov and Kharkov, kept |
| Sheremetyevo | Sheremet'yevo | Шереметьево | 2 | the table adds only the soft sign, as in Lvov and Kharkov, kept |
| Arkhangelsk | Arkhangel'sk | Архангельск | 1 | the table adds only the soft sign, as in Lvov and Kharkov, kept |
| Khmelnitsky | Khmel'nitsky | Хмельницкий | 1 | the table adds only the soft sign, as in Lvov and Kharkov, kept |
| Komsomolskaya | Komsomol'skaya | Комсомольская | 1 | the table adds only the soft sign, as in Lvov and Kharkov, kept |
| Kotelnicheskaya | Kotel'nicheskaya | Котельническая | 1 | the table adds only the soft sign, as in Lvov and Kharkov, kept |
| Titov, Gherman | Titov, German | Титов, Герман | 1 | the form known in English; the table gives German Titov |
| Gherman Titov | German Titov | Герман Титов | 0 | the form known in English; the table gives German Titov |

These follow the rule and would be changed, but they are used often or are well known in another spelling. The owner may want to look at them before the script is run:

- Bolshakov becomes Bol'shakov, and Menshikov becomes Men'shikov: the soft sign, which the rule writes everywhere outside the kept list.
- Kornienko becomes Korniyenko: е after a vowel is ye.
- Pyotr becomes Petr (Demichev, Shelest): ё is written as е would be.
- *Rabochie i dnevnikovye zapisi* becomes *Rabochiye i dnevnikovyye zapisi*, and *Pamyatnoe* becomes *Pamyatnoye*: е after a vowel is ye, in every ending.
- Traykov and Stoychev, who are Bulgarians, become Traĭkov and Stoĭchev: L10 keeps the marks of the Bulgarian table.

## What a reader has to settle

1. Cards with a Russian title and no Cyrillic. The script does not touch them, since the Cyrillic must come from a source that prints it. Once a card has its `script`, the script writes the title. The form in the last column is what the title would be if the Latin letters on the card are right.

| Card | Title now | Title by L9 |
|---|---|---|
| w.aleksandrov-agentov-ot-kollontay-do-gorbacheva | Ot Kollontay do Gorbacheva | Ot Kollontai do Gorbacheva |
| w.arbatov-chelovek-sistemy | Chelovek sistemy: Nabliudeniia i razmyshleniia ochevidtsa ee raspada | Chelovek sistemy: Nablyudeniya i razmyshleniya ochevidtsa yeye raspada |
| w.brutents-o-revoliutsionnoi-demokratii | O Revoliutsionnoi Demokratii (Mirovaia Ekonomika i Mezhdunarodnye Otnosheniia) | O Revolyutsionnoi Demokratii (Mirovaya Ekonomika i Mezhdunarodnyye Otnosheniya) |
| w.brutents-tridtsat-let-na-staroi | Tridtsat' let na Staroi ploshchadi | the same |
| w.bulygin-mir-i-natsionalnoe-osvobozhdenie | Mir i Natsional'noe Osvobozhdenie (Aziia i Afrika Segodnia) | Mir i Natsional'noye Osvobozhdeniye (Aziya i Afrika Segodnya) |
| w.chekhoslovatskiy-krizis | Chekhoslovatskiy krizis | Chekhoslovatsky krizis |
| w.galenovich-rossia-i-kitai-v | Rossia i Kitai v XX Veke: Granitsa | Rossiya i Kitai v XX Veke: Granitsa |
| w.genin-ekonomicheskie-meropriiatie-alzhirskogo-pravitelstva | Ekonomicheskie Meropriiatie Alzhirskogo Pravitel'stva | Ekonomicheskiye Meropriyatiya Alzhirskogo Pravitel'stva (the card's "Meropriiatie" is not grammatical: see the journal) |
| w.gerchuk-krovoizliyanie-v-moskh-ili | Krovoizliyanie v MOSKh ili Khrushchev v Manezhe | Krovoizliyaniye v MOSKh ili Khrushchev v Manezhe |
| w.khrushchev-za-novye-pobedy-mirovogo | Za Novye Pobedy Mirovogo Kommunisticheskogo Dvizheniia | Za Novyye Pobedy Mirovogo Kommunisticheskogo Dvizheniya |
| w.kramola | Kramola: Inakomyslie v SSSR pri Khrushcheve i Brezhneve ...; Rassekrechennye dokumenty Verkhovnogo suda i Prokuratury SSSR | Kramola: Inakomysliye v SSSR pri Khrushcheve i Brezhneve ...; Rassekrechennyye dokumenty Verkhovnogo suda i Prokuratury SSSR |
| w.kulik-sovetsko-kitaiskii-raskol | Sovetsko-kitaiskii raskol: prichiny i posledstviia | Sovetsko-kitaisky raskol: prichiny i posledstviya |
| w.kultura-i-vlast-ot | Kul'tura i vlast' ot Stalina do Gorbacheva. Apparat TsK KPSS i kul'tura 1965–1972 gg. | the same |
| w.landa-nekapitalisticheskii-put-razvitii-alzhira | Nekapitalisticheskii Put' Razvitii Alzhira | Nekapitalistichesky Put' Razvitiya Alzhira (the card's "Razvitii" is not grammatical: see the journal) |
| w.medvedev-chelovek-za-spinoy | Chelovek za spinoy | Chelovek za spinoi |
| w.nfamara-sozdanie-ekonomicheskikh-osnov-nezavisimoi | Sozdanie Ekonomicheskikh Osnov Nezavisimoĭ Gvineĭ | Sozdaniye Ekonomicheskikh Osnov Nezavisimoi Gvinei |
| w.pavlov-gosudarstvo-natsionalnoi-demokratii-i | Gosudarstvo Natsional’noĭ Demokratii i Perekhod k Nekapitalisticheskomu Razvitiiu | Gosudarstvo Natsional'noi Demokratii i Perekhod k Nekapitalisticheskomu Razvitiyu |
| w.ponomarev-istoriia-kpss-chinese-1974 | Istoriia Kommunisticheskoi partii Sovetskogo Soiuza | Istoriya Kommunisticheskoi partii Sovetskogo Soyuza |
| w.reabilitatsiya | Reabilitatsiya: kak eto bylo; Dokumenty Prezidiuma TsK KPSS i drugie materialy, vol. 2: Fevral' 1956 – nachalo 80-kh godov | Reabilitatsiya: kak eto bylo; Dokumenty Prezidiuma TsK KPSS i drugiye materialy, vol. 2: Fevral' 1956 – nachalo 80-kh godov |
| w.rossiya-i-afrika | Rossiya i Afrika: Dokumenty i materialy | the same |
| w.sbornik-osnovnykh-deistvuiushchikh-dogovorov | Sbornik osnovnykh deistvuiushchikh dogovorov i soglashenii mezhdu SSSR i KNR, 1949–1961 | Sbornik osnovnykh deistvuyushchikh dogovorov i soglasheny mezhdu SSSR i KNR, 1949–1961 (a final -ий is -y by the letter of L9, here in a noun's plural) |
| w.shelepin-istoriya-uchitel-surovyy | Istoriya – uchitel' surovyy | Istoriya – uchitel' surovy |
| w.sovetsko-vengerskie-ekonomicheskie-otnosheniya | Sovetsko-vengerskie ekonomicheskie otnosheniya, 1948–1973: Dokumenty | Sovetsko-vengerskiye ekonomicheskiye otnosheniya, 1948–1973: Dokumenty |
| w.tkachenko-koreiskii-poluostrov-i-interesy | Koreiskii poluostrov i interesy Rossii | Koreisky poluostrov i interesy Rossii |
| w.ulianovskii-nauchnyi-sotsializm-i-osvobodivshiesia | Nauchnyi Sotsializm i Osvobodivshiesia Strani | Nauchny Sotsializm i Osvobodivshiyesya Strany |
| w.vozvratit-domoi-druzyami-sssr | «Vozvratit' domoi druz'yami SSSR...»: Obuchenie inostrantsev v SSSR, 1949–1991 | "Vozvratit' domoi druz'yami SSSR...": Obucheniye inostrantsev v SSSR, 1949–1991 |
| w.vstrechi-i-peregovory-na | Vstrechi i peregovory na vysshem urovne rukovoditelei SSSR i Yugoslavii v 1946–1980 gg. | the same |

   A few titles cited in the calendar in italics, with no card, are in the same case and are left: *Ob ukazaniyakh sovposlu v Indii v svyazi s kitaisko-indiiskim pogranichnym konfliktom* and *KPSS i formirovanie sovetskoi politiki na Balkanakh* are two (the second would be *formirovaniye*).

2. Names whose Cyrillic is not certain. They have no row in the file and are not changed:
   - Goreglyad (cal.1964-09-25.soviet-union), Gorelyad (cal.1964-09-22.soviet-union-leadership, cal.1964-09-26.soviet-union-leadership) and Goryaglyad (cal.1968-01-29.soviet-union-leadership): the first two are perhaps one man, Горегляд. The volumes print the Cyrillic.
   - Stoichev (cal.1963-02-04.china-leadership-2, cal.1963-02-09.china-leadership-10): the new Bulgarian Ambassador in Peking of Feb. 1963, perhaps the Stoychev of cal.1963-03-09.china-leadership-10.
   - Kumbiliev, his predecessor, known from the Chinese 库姆比利耶夫. Rosibaev 罗西包夫 (cal.1960-01-05.china-economy-2). Yemamov 叶马莫夫 (cal.1960-01-20.south-asia).
   - Cherbakov, the Soviet chargé in Peking (cal.1964-03-01.china-leadership-4): perhaps Shcherbakov.
   - Yuri Ganovskii, of the Institute of the Peoples of Asia (cal.1963-10-25.soviet-union): perhaps Gankovsky.
   - Dokochaev (cal.1962-10-26.missile-crisis-4), Sutukov (cal.1961-09-29.soviet-union), Karpeschenko and Karpeshchenko (cal.1965-07-25 and 1966-12-16, soviet-union-leadership).
   - Lubsan, Luvsorravdan, Balzhiniam, Zhagvaral and Otgonbayar, Mongolians.
   - Chizh, Pereshchepko and Bartulis (cal.1960-01-09.soviet-union-12 to 14).
3. Two register rows and FRUS's lists hold one man under two spellings: `sokolovsky` and FRUS's Sokolovskii, Vasili Danilovich; `yakubovsky` and FRUS's Yakubovski, Ivan Ignatievich. They can be joined in `sources/frus-joins.yaml`. (Yepishev was joined there in this job, since his new form is FRUS's own.)
4. The uses the script left: 30 (a document as the citing book prints it); 11 (quotation, title or link). They are listed at the end of the tsv, each with its first entry. Most are in "To check" sentences that give a document as the citing book prints it.
5. `daybook/` writes Menshikov and Kornienko once each. The script does not read those files.

## Forty changes, before and after, drawn at random

    cal.1961-02-03.soviet-union-5 n
    before: ...961–63, V, doc. 21](https://history.state.gov/historicaldocuments/frus1961-63v05/d21) (Menshikov: "the things that he had discussed earlier with the Secretary and Ambassador Bruce"...
    after:  ...961–63, V, doc. 21](https://history.state.gov/historicaldocuments/frus1961-63v05/d21) (Men'shikov: "the things that he had discussed earlier with the Secretary and Ambassador Bruce...

    cal.1960-03-04.united-nations n
    before: ...FRUS 1958–60, II, doc. 131 n.3). See [[cal.1960-02-29.united-nations]]. Names: Wilcox, Menshikov, Boland, Merchant.
    after:  ...FRUS 1958–60, II, doc. 131 n.3). See [[cal.1960-02-29.united-nations]]. Names: Wilcox, Men'shikov, Boland, Merchant.

    w.bubenin-krovavyi-sneg-damanskogo author
    before: ['Vitalii Bubenin']
    after:  ['Vitaly Bubenin']

    cal.1963-03-09.china-leadership-10 c
    before: Stoychev 斯托伊切夫, Bulgaria's new Ambassador, calls on Chen Yi 陈毅.
    after:  Stoĭchev 斯托伊切夫, Bulgaria's new Ambassador, calls on Chen Yi 陈毅.

    cal.1961-01-10.laos-5 c
    before: Herter and Menshikov, the Soviet ambassador, talk about Laos; Menshikov denies a Soviet airlift.
    after:  Herter and Men'shikov, the Soviet ambassador, talk about Laos; Men'shikov denies a Soviet airlift.

    cal.1961-05-29.robert-kennedy c
    before: From Hyannis Port Robert Kennedy telephones Bolshakov: "The president would like to know whether he and the Chairman could meet privately...
    after:  From Hyannis Port Robert Kennedy telephones Bol'shakov: "The president would like to know whether he and the Chairman could meet privatel...

    cal.1961-02-03.soviet-union-3 c
    before: Menshikov: the President of Intourist has recently said that Soviet capacity to handle touris...
    after:  Men'shikov: the President of Intourist has recently said that Soviet capacity to handle touri...

    cal.1962-03-20.laos c
    before: ... Mar. 21, Hồ and Phạm Văn Đồng receive Abramov, back from Moscow in mid-March, with Tovmassyan; Abramov carries a CPSU letter to the Chinese, Vietnamese and Laotian parties accepti...
    after:  ... Mar. 21, Hồ and Phạm Văn Đồng receive Abramov, back from Moscow in mid-March, with Tovmasyan; Abramov carries a CPSU letter to the Chinese, Vietnamese and Laotian parties acceptin...

    cal.1962-06-19.laos c
    before: Robert Kennedy to the President: Khrushchev, by Bolshakov, "very pleased with the settlement in Laos," hopes the American troops can now leav...
    after:  Robert Kennedy to the President: Khrushchev, by Bol'shakov, "very pleased with the settlement in Laos," hopes the American troops can now lea...

    cal.1960-07-31.congo c
    before: Ottawa. Lumumba, the Canadian government no help, calls on Aroutunian, the Soviet Ambassador.
    after:  Ottawa. Lumumba, the Canadian government no help, calls on Arutyunyan, the Soviet Ambassador.

    cal.1961-05-09.berlin-and-vienna short
    before: Bolshakov
    after:  Bol'shakov

    cal.1960-01-27.soviet-union c
    before: The fourth and last lend-lease meeting. Menshikov reads a statement "clarifying" the Soviet position, much as on Jan. 11: a settlemen...
    after:  The fourth and last lend-lease meeting. Men'shikov reads a statement "clarifying" the Soviet position, much as on Jan. 11: a settleme...

    cal.1962-07-06.soviet-union-leadership-2 n
    before: ...hrushchev, Brezhnev, Kirilenko, Kosygin, Mikoyan, Suslov, Demichev, Ponomarev, Grishin, Ilyichev.
    after:  ...hrushchev, Brezhnev, Kirilenko, Kosygin, Mikoyan, Suslov, Demichev, Ponomarev, Grishin, Il'ichev.

    cal.1962-05-31.soviet-union-leadership-2 c
    before: ...lov, Kosygin, Kuusinen, Mikoyan, Polyansky, Suslov, Shvernik; the secretaries Demichev, Ilyichev, Shelepin.
    after:  ...lov, Kosygin, Kuusinen, Mikoyan, Polyansky, Suslov, Shvernik; the secretaries Demichev, Il'ichev, Shelepin.

    cal.1960-02-23.united-nations c
    before: Menshikov, the Soviet Ambassador, asks Merchant that the United States support Nosek, of Czec...
    after:  Men'shikov, the Soviet Ambassador, asks Merchant that the United States support Nosek, of Cze...

    cal.1969-03-02.china-leadership-5 n
    before: ...d (Damansky) on the Ussuri); [[w.friedman-shadow-cold-war]], 177 (the clashes over Damanskii/Zhenbao in March 1969 hurry Peking's return to the world for fear of Soviet attack); [[...
    after:  ...d (Damansky) on the Ussuri); [[w.friedman-shadow-cold-war]], 177 (the clashes over Damansky/Zhenbao in March 1969 hurry Peking's return to the world for fear of Soviet attack); [[w...

    cal.1962-04-17.soviet-union c
    before: ...ket weak and passive, the quarrels among its members and with the United States unused; Ilyichev and Ponomarev to work it out. The answer to the Chinese party's letter not to be de...
    after:  ...ket weak and passive, the quarrels among its members and with the United States unused; Il'ichev and Ponomarev to work it out. The answer to the Chinese party's letter not to be de...

    cal.1960-01-07.soviet-union-leadership n
    before: .... 7), 1068–69 nn.1–3, 8 (the editors: the Kazakh plenum of Jan. 19 relieved Belyayev, Kunaev elected first secretary, Rodionov second, Brezhnev there); III, 71 (P 258/I). Made publ...
    after:  .... 7), 1068–69 nn.1–3, 8 (the editors: the Kazakh plenum of Jan. 19 relieved Belyayev, Kunayev elected first secretary, Rodionov second, Brezhnev there); III, 71 (P 258/I). Made pub...

    cal.1960-02-03.testing c
    before: ...posal, and sees that if it reached the Hill the bilaterals would be in trouble; he thinks Emelyanov's wish to talk worth exploring; he is interested in McCone's idea of matching a ...
    after:  ...posal, and sees that if it reached the Hill the bilaterals would be in trouble; he thinks Yemel'yanov's wish to talk worth exploring; he is interested in McCone's idea of matching ...

    cal.1960-01-11.soviet-union-2 n
    before: ...: 11日晨 (3). Check: the length of the call, garbled in the copy ("20" minutes?). Names: Menshikov, Khrushchev, Eisenhower.
    after:  ...: 11日晨 (3). Check: the length of the call, garbled in the copy ("20" minutes?). Names: Men'shikov, Khrushchev, Eisenhower.

    w.fursenko-one-hell-of-a n
    before: From the Soviet archives. The Bolshakov back channel.
    after:  From the Soviet archives. The Bol'shakov back channel.

    cal.1962-05-29.missile-crisis gloss
    before: {'title': 'Commentary', 'text': ['Alekseev, interviewed by Fursenko (Feb. 16, 1994): the first and only time in eight years he saw...
    after:  {'title': 'Commentary', 'text': ['Alekseyev, interviewed by Fursenko (Feb. 16, 1994): the first and only time in eight years he sa...

    cal.1963.soviet-union-4 n
    before: ...: 2001 ([[w.kornienko-kholodnaya-voina]]; the first edition, 1994, not seen). Names: Kornienko. Check: the day; the place.
    after:  ...: 2001 ([[w.kornienko-kholodnaya-voina]]; the first edition, 1994, not seen). Names: Korniyenko. Check: the day; the place.

    cal.1961-04-18.cuba-2 n
    before: ...[[w.jones-bay-of-pigs]], 116 (the reply). See [[cal.1961-04-18.cuba]]. Names: Kennedy, Menshikov, Rusk, Stevenson.
    after:  ...[[w.jones-bay-of-pigs]], 116 (the reply). See [[cal.1961-04-18.cuba]]. Names: Kennedy, Men'shikov, Rusk, Stevenson.

    cal.1961-02-24.congo n
    before: ... public: FRUS 1961–63, V (1998). See [[cal.1961-02-24.soviet-union-3]]. Names: Bohlen, Menshikov, Hammarskjöld.
    after:  ... public: FRUS 1961–63, V (1998). See [[cal.1961-02-24.soviet-union-3]]. Names: Bohlen, Men'shikov, Hammarskjöld.

    cal.1961-05-24.robert-kennedy-2 c
    before: ...sident, given Thompson's cable in the morning, calls his brother.{1} Robert Kennedy to Bolshakov in his office a few hours later, by Bolshakov's report: the President has read the ...
    after:  ...sident, given Thompson's cable in the morning, calls his brother.{1} Robert Kennedy to Bol'shakov in his office a few hours later, by Bol'shakov's report: the President has read th...

    cal.1961-02-24.trade-2 n
    before: ...(cited by FRUS 1961–63, V, doc. 36 n.1). See [[cal.1961-02-24.soviet-union-3]]. Names: Menshikov, Rusk. Check: whether the letter was sent before or after the luncheon.
    after:  ...(cited by FRUS 1961–63, V, doc. 36 n.1). See [[cal.1961-02-24.soviet-union-3]]. Names: Men'shikov, Rusk. Check: whether the letter was sent before or after the luncheon.

    cal.1960-01-15.soviet-union n
    before: ...y FRUS 1958–60, X, pt. 1, doc. 142 n.4). See [[cal.1960-01-11.soviet-union-3]]. Names: Menshikov, Bohlen.
    after:  ...y FRUS 1958–60, X, pt. 1, doc. 142 n.4). See [[cal.1960-01-11.soviet-union-3]]. Names: Men'shikov, Bohlen.

    cal.1969-12-25.soviet-union-leadership c
    before: Lednëv, a "journalist" sent by the KGB, brings Bahr a copy of Brandt's letter of Nov. 19 to Ko...
    after:  Lednev, a "journalist" sent by the KGB, brings Bahr a copy of Brandt's letter of Nov. 19 to Ko...

    cal.1968.soviet-union-2 c
    before: Karen Brutents, of the CPSU's International Department, in *Mirovaia ekonomika i mezhdunarodnye otnosheniia* no. 4: the questions deciding the developing co...
    after:  Karen Brutents, of the CPSU's International Department, in *Mirovaya ekonomika i mezhdunarodnyye otnosheniya* no. 4: the questions deciding the developing c...

    cal.1960-01-05.soviet-union-3 c
    before: TASS reports that the steelmakers of one 185-ton open hearth of the Zaporozhstal 萨坡罗什 works, Ukraine, made 237,500 tons of steel in 1959, a world record, tens of thousand...
    after:  TASS reports that the steelmakers of one 185-ton open hearth of the Zaporozhstal' 萨坡罗什 works, Ukraine, made 237,500 tons of steel in 1959, a world record, tens of thousan...

    cal.1962-07.robert-kennedy c
    before: Hickory Hill, an evening by Theodore White's account. Bohlen of State and Bolshakov debate East-West relations in a corner. Robert Kennedy's push-up contest with O'Don...
    after:  Hickory Hill, an evening by Theodore White's account. Bohlen of State and Bol'shakov debate East-West relations in a corner. Robert Kennedy's push-up contest with O'Do...

    cal.1962-10-31.missile-crisis-settlement c
    before: Washington, the Rive Gauche. Salinger lunches with Yuri Zhukov of *Pravda* and Bolshakov. Salinger: the secret missiles and the lies to Kennedy a harsh blow; Khrushchev mus...
    after:  Washington, the Rive Gauche. Salinger lunches with Yuri Zhukov of *Pravda* and Bol'shakov. Salinger: the secret missiles and the lies to Kennedy a harsh blow; Khrushchev mu...

    cal.1963-02-15.soviet-union-leadership c
    before: ... to meet at any level. The Secretariat to rework it. The Balzan prize: instructions to Kuzmin, Mazzolini may come to Moscow, and to Alekseyev, to sound Castro, approved with amendm...
    after:  ... to meet at any level. The Secretariat to rework it. The Balzan prize: instructions to Kuz'min, Mazzolini may come to Moscow, and to Alekseyev, to sound Castro, approved with amend...

    cal.1960-02-29.united-nations n
    before: ...23.united-nations]]; [[cal.1960-02-03.united-nations]]. Names: Wilcox, Kohler, Boland, Menshikov, Nosek.
    after:  ...23.united-nations]]; [[cal.1960-02-03.united-nations]]. Names: Wilcox, Kohler, Boland, Men'shikov, Nosek.

    cal.1961-02-24.soviet-union-3 n
    before: ...on-3]] (Bohlen: "the abortive attempt last year" to settle lend-lease). Names: Bohlen, Menshikov, Smirnovsky, Thompson, McCloy, Rusk. Check: the place of the luncheon.
    after:  ...on-3]] (Bohlen: "the abortive attempt last year" to settle lend-lease). Names: Bohlen, Men'shikov, Smirnovsky, Thompson, McCloy, Rusk. Check: the place of the luncheon.

    cal.1968-04-09.soviet-union-leadership n
    before: ...[w.friedman-shadow-cold-war]], 171 n.109). Names: Brezhnev, Grishin, Shelest, Maurer, Kunaev, Katushev, Masherov, Rashidov.
    after:  ...[w.friedman-shadow-cold-war]], 171 n.109). Names: Brezhnev, Grishin, Shelest, Maurer, Kunayev, Katushev, Masherov, Rashidov.

    cal.1960-09-16.china-leadership-2 c
    before: ...cow time. At the airport Kuusinen 库西宁, Pospelov 波斯别洛夫, Ponomarev 波诺马廖夫, Andropov 安德罗波夫, Ilyichev 伊利切夫 and the delegation's first group; Suslov 苏斯洛夫 and Kozlov 科兹洛夫 absent.
    after:  ...cow time. At the airport Kuusinen 库西宁, Pospelov 波斯别洛夫, Ponomarev 波诺马廖夫, Andropov 安德罗波夫, Il'ichev 伊利切夫 and the delegation's first group; Suslov 苏斯洛夫 and Kozlov 科兹洛夫 absent.

    cal.1961-02-26.trade-2 n
    before: ...-02-21.trade-2]]. See [[cal.1961-02-26.trade]]. Names: Rusk, Kennedy, Dillon, Mikoyan, Kuzmin.
    after:  ...-02-21.trade-2]]. See [[cal.1961-02-26.trade]]. Names: Rusk, Kennedy, Dillon, Mikoyan, Kuz'min.

    cal.1961-06-26.soviet-union n
    before: ...eir visit"; see [[cal.1961-06-24.soviet-union]]). Names: Kennedy, Adzhubei, Kharlamov, Bolshakov, Salinger, Khrushchev.
    after:  ...eir visit"; see [[cal.1961-06-24.soviet-union]]). Names: Kennedy, Adzhubei, Kharlamov, Bol'shakov, Salinger, Khrushchev.

## How the names were found and checked

A program listed the capitalized words outside quotations that end as Russian names do, or that stand mostly in entries naming the Soviet Union, its neighbours or its leaders. A second list held the titles in italics that look Russian. The agent that did this job read both lists and chose the names. A name the lists missed is not in the file, and the script says nothing of it.

The Cyrillic in `sources/cyrillic-names.tsv` was written by the agent from its own knowledge of the names, not from a page of a source. For the forms that change, it was then compared with the article titles of the Russian and Bulgarian Wikipedia and with Wikidata's family names. No match was found for Мелех, Рембиевский and Шировский; for those three the new form rests on the Latin spelling alone. Three more were found only as surnames, not as the man himself: Арутюнян, Гвишиани, Коломийченко.

The letters of the tables were read from the Library of Congress's own pages: Russian (2012), Bulgarian (2013), Serbian (2013), Macedonian (2021), and the table of non-Slavic languages, for Mongolian.

The proof on the copy:

- `./bib check` on the copy before the write: 0 errors, 9,210 warnings. 78 of them were the new warning [cyrillic-form], one for each old form the calendar writes.
- After `--write` and a new names table: 0 errors, 9,129 warnings, none of them [cyrillic-form]. No card's title differs from the table.
- A second `--write` changed nothing.
- The first try gave 6 errors. The names table took Korniyenko for a misspelling of Kornienko, the heading FRUS's lists give. The table's program now leaves a settled form alone, and the check was run again.
- Seven entries draw one more [name-untagged] warning than before. The person is named there without a tag, and the check can now tell who he is. They are cal.1960-03-12.cuba, cal.1960-05-04.soviet-union, cal.1962-05-27.missile-crisis, cal.1963-02-04.china-leadership-2, cal.1963-02-09.china-leadership-10, cal.1964-11-16.soviet-union-leadership-2 and cal.1968-04-02.vietnam-congress. Two entries draw one less.
- The site was not built. How the pages look with the new forms has not been seen.

The order for the real run: `python3 -I tools/names/russian.py --write`, then `python3 tools/names/table.py`, then `./bib check`. The counts above are for the tree as this branch has it. Entries merged since will add to them.
