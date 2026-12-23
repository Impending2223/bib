# Russian and the other names in Cyrillic: what the script changed

Carried out on Dec. 23, 2026, under L9 [990a], L10 [0776] and L11 [a261] of `rules/languages.md`, on the branch `claude/russian-romanization`. The script is `tools/names/russian.py`. The parts below headed "Forty changes" and "How the names were found and checked" were written on Dec. 21 and 22, before the change, and their counts are of the tree as it then stood.

The full table is `notes/names/russian-romanization.tsv`: every old form and its new form, with the count of its uses by place; then the forms waiting for the owner; then the uses left as printed.

## The counts

The script changed 417 uses of 112 forms, in 233 entries, cards and rows.

| Kind of change | Forms | Uses |
|---|---|---|
| Names of people, places and bodies | 82 | 374 |
| Titles in italics the file lists (newspapers, journals, archive papers) | 22 | 35 |
| Titles written again from the Cyrillic beside them | 8 | 8 |

| Where | Uses |
|---|---|
| Calendar lines | 211 |
| Calendar notes | 171 |
| The lists | 6 |
| The cards | 14 |
| The people register | 15 |
| The gazetteer | 0 |

The gazetteer's row for Kiev also gained the alias `kyiv`, so that the old spelling still finds it.

The most used:

| Old | New | Uses |
|---|---|---|
| Tsedenbal | Tsėdėnbal | 108 |
| Kornienko | Korniyenko | 17 |
| Alekseev | Alekseyev | 13 |
| Kunaev | Kunayev | 13 |
| Kuzmin | Kuz'min | 13 |
| Dugersuren | Du̇gėrsu̇rėn | 12 |
| Zasyadko | Zasyad'ko | 11 |
| Emelyanov | Yemel'yanov | 10 |
| Molomjamts | Molomzhamts | 10 |
| Stoychev | Stoĭchev | 8 |
| Tsend | Tsėnd | 8 |
| Epishev | Yepishev | 7 |

Of the 18 cards with a Cyrillic title, 8 titles changed. The other 10 already stood as the table writes them.

"Kyiv" stood four times in three entries (cal.1965-10-25.soviet-union-leadership, cal.1966-09-19.soviet-union-leadership and cal.1968-12-06.soviet-union-leadership, twice). Each was looked at. All four are in the series' own words, not in a quotation or a title, so they become Kiev. The time zone name `Europe/Kyiv` is an address and stays.

## The owner's ruling of Dec. 21, 2026

"Keep the English forms as recommended, except the Mongolian, which should take the marks, keep the three names, including Ilyichev, and run the rest after the Laos merge."

How it is carried out:

- Forty-nine rows were added to `sources/romanized-names-kept.tsv`: the English forms that waited, Tajikistan, Bolshakov, Menshikov, Ilyichev and Georgi Bolshakov. The first report counted Bolshakov (200 uses), Menshikov (179) and most uses of Ilyichev (62) as changes. They now stay.
- "Ilichev" and "Il'ichev" become Ilyichev.
- Eight Mongolians take the table's form with its marks: Tsėdėnbal, Du̇gėrsu̇rėn, Molomzhamts, Zhargalsaĭkhan, Tsėvėgmid, Tsėnd, Shagdarsu̇rėn and Su̇khbaatar. Mongolian Wikipedia or Wikidata prints each name as the file has it. For Zhargalsaĭkhan and Tsėnd it prints the name of other men, not of these two.
- ė, ȯ and ĭ are single characters. Unicode has none for u̇, which is u followed by a dot.
- *Izvestiya* and *Izvestiia* become *Izvestia*.
- Melekh, Rembiyevskyi and Shirovskii stay as they are, for a reader (below).
- `./bib find` takes the old and the new spelling, with or without marks. The names table has a row for each spelling of a person the entries tag or the register holds. The page sorts by the letters without marks.

## The owner's ruling of Dec. 22, 2026

- Choibalsan, Maidar, Tumur-Ochir and Delgerjav take the marks: Choĭbalsan, Maĭdar, Tȯmȯr-Ochir and Dėlgėrzhav. Their Cyrillic in `sources/cyrillic-names.tsv` was written from knowledge; Wikipedia and Wikidata refused the lookup on Dec. 23, so no source has been compared.
- Byelorussia and Tchaikovsky are written so throughout. "Belorussian" became "Byelorussian" in two entries (cal.1963-05-16.soviet-union-leadership and cal.1968-12-26.soviet-union-leadership). The owner's words name the country, and the adjective was taken to follow it.
- *Komsomol'skaya Pravda*, the Komsomolskaya station and Bolshakov's "Georgi" stay as they are. The Belorussky station in Moscow, by the table already, stays too.
- The note of cal.1960-07-04.soviet-union-3 says "as the paper spells them (Tumur-Ochir, ...)". The names in such a parenthesis are left as the paper prints them.

Still open: Sükhbaatar Square (one use). It is the square's name in English. The man is now written Su̇khbaatar.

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
   - Lubsan, Luvsorravdan, Balzhiniam, Zhagvaral and Otgonbayar, Mongolians. Mongolian Wikipedia has a Нямын Жагварал, whose name the table gives as Zhagvaral, as it stands.
   - Chizh, Pereshchepko and Bartulis (cal.1960-01-09.soviet-union-12 to 14).
   - Igor Y. Melekh, Rembiyevskyi and Shirovskii. These three have rows in the file, marked "reader". Their Cyrillic there was made from the Latin letters, and no source was found that prints it.
3. Two register rows and FRUS's lists hold one man under two spellings: `sokolovsky` and FRUS's Sokolovskii, Vasili Danilovich; `yakubovsky` and FRUS's Yakubovski, Ivan Ignatievich. They can be joined in `sources/frus-joins.yaml`. (Yepishev was joined there in this job, since his new form is FRUS's own.)
4. The uses the script left: 18 (a document as the citing book prints it); 2 (quotation, title or link). They are listed at the end of the tsv, each with its first entry. Most are in "To check" sentences that give a document as the citing book prints it.
5. `daybook/` writes Kornienko once. The script does not read those files.

## Forty changes, before and after, drawn at random

    cal.1960-05-31.china-leadership-4 n
    before: ...(1993; marking not seen). See [[cal.1960-05-27.china-leadership-2]]. Names: Zhou Enlai, Tsedenbal.
    after:  ...(1993; marking not seen). See [[cal.1960-05-27.china-leadership-2]]. Names: Zhou Enlai, Tsėdėnbal.

    cal.1960-02-03.testing c
    before: ...posal, and sees that if it reached the Hill the bilaterals would be in trouble; he thinks Emelyanov's wish to talk worth exploring; he is interested in McCone's idea of matching a ...
    after:  ...posal, and sees that if it reached the Hill the bilaterals would be in trouble; he thinks Yemel'yanov's wish to talk worth exploring; he is interested in McCone's idea of matching ...

    cal.1965-10-25.soviet-union-leadership c
    before: ...ty and Chairman of the Council of Ministers, on an unofficial visit. Brezhnev, back from Kyiv, negotiates with him in the Kremlin Oct. 25, 4 to 8 p.m., and with the Bulgarian deleg...
    after:  ...ty and Chairman of the Council of Ministers, on an unofficial visit. Brezhnev, back from Kiev, negotiates with him in the Kremlin Oct. 25, 4 to 8 p.m., and with the Bulgarian deleg...

    frus-joins name
    before: Shelest, Pyotr Y.
    after:  Shelest, Petr Ye.

    cal.1963-09.china-leadership-5 n
    before: [[w.chen-yi-nianpu]], 987. The words: 9月底10月初 (987). The paper prints Dugersuren's cable apart, with no date line ([[w.renmin-ribao]], [Oct. 4, 1963, 3](https://c...
    after:  [[w.chen-yi-nianpu]], 987. The words: 9月底10月初 (987). The paper prints Du̇gėrsu̇rėn's cable apart, with no date line ([[w.renmin-ribao]], [Oct. 4, 1963, 3](https:/...

    cal.1960-05-28.soviet-union c
    before: *Sovetskaya Kultura* prints Galina Barinova's review of Isaac Stern.
    after:  *Sovetskaya Kul'tura* prints Galina Barinova's review of Isaac Stern.

    cal.1960-12-22.united-nations-12 c
    before: ... and Mrs. Cheng, not put forward by the legal Government of China; the Soviet Union's Makeev and Bulgaria's Tchobanov join him; China's Tsao calls the objections political and out ...
    after:  ... and Mrs. Cheng, not put forward by the legal Government of China; the Soviet Union's Makeyev and Bulgaria's Chobanov join him; China's Tsao calls the objections political and out ...

    cal.1960-05-31.china-leadership-3 n
    before: ...(1993; marking not seen). See [[cal.1960-05-27.china-leadership-2]]. Names: Zhou Enlai, Tsedenbal.
    after:  ...(1993; marking not seen). See [[cal.1960-05-27.china-leadership-2]]. Names: Zhou Enlai, Tsėdėnbal.

    stoychev name
    before: Stoychev
    after:  Stoĭchev

    cal.1962-06-10.soviet-union-leadership-2 n
    before: ...Ponomarev, Shelepin, Malinovsky, Grechko, Zakharov, Gromyko, Rashidov, Grishin, Ilyichev, Epishev.
    after:  ...Ponomarev, Shelepin, Malinovsky, Grechko, Zakharov, Gromyko, Rashidov, Grishin, Ilyichev, Yepishev.

    cal.1962-12-25.china-leadership-2 c
    before: Zhou Enlai with Tsedenbal, First Secretary of the Mongolian People's Revolutionary Party and Chairman of the...
    after:  Zhou Enlai with Tsėdėnbal, First Secretary of the Mongolian People's Revolutionary Party and Chairman of the...

    cal.1969-10-02.soviet-union-leadership c
    before: ... of vodka and beer raised; no butter, only margarine.{1} Kirilenko, Baibakov, Lesechko, Ilichev and Aristov are added to the Soviet side by the Politburo's decision of Sept. 30.{2}
    after:  ... of vodka and beer raised; no butter, only margarine.{1} Kirilenko, Baibakov, Lesechko, Ilyichev and Aristov are added to the Soviet side by the Politburo's decision of Sept. 30.{2...

    cal.1960-04-25.soviet-union-4 c
    before: Zhukov, with Volsky and Bolshakov of the Soviet Embassy, meets Lacy, O'Neill, Davis and Logofet at the Sta...
    after:  Zhukov, with Vol'sky and Bolshakov of the Soviet Embassy, meets Lacy, O'Neill, Davis and Logofet at the St...

    cal.1960-10-11.soviet-union-leadership c
    before: ...e paper now; Kozlov: "Либеральное решение" (a liberal decision). Aristov's Bureau and Kunaev to find and punish the guilty; Kosygin and Ignatov to rework the draft decree.
    after:  ...e paper now; Kozlov: "Либеральное решение" (a liberal decision). Aristov's Bureau and Kunayev to find and punish the guilty; Kosygin and Ignatov to rework the draft decree.

    cal.1960-01-09.soviet-union-8 n
    before: ...], [Jan. 11, 1960, 5](https://cn.govopendata.com/renminribao/1960/01/11/5/). Names: Zasyadko. Check: the Latin spellings of the names, which the page gives in Chinese; the Academy'...
    after:  ...], [Jan. 11, 1960, 5](https://cn.govopendata.com/renminribao/1960/01/11/5/). Names: Zasyad'ko. Check: the Latin spellings of the names, which the page gives in Chinese; the Academy...

    cal.1962-12-25.china-leadership-5 n
    before: ...962, evening; the Great Hall of the People; Peng Zhen at Zhou Enlai's banquet welcoming Tsedenbal). Made public: [[w.zhou-enlai-waijiao-huodong]], 345 (1993; marking not seen). See...
    after:  ...962, evening; the Great Hall of the People; Peng Zhen at Zhou Enlai's banquet welcoming Tsėdėnbal). Made public: [[w.zhou-enlai-waijiao-huodong]], 345 (1993; marking not seen). See...

    cal.1962-10-05.soviet-union n
    before: *Zapiska Pervogo sekretarya TsK KPSS ... N. S. Khrushcheva v svyazi s ego poezdkoi v Tadzhikskuyu i Uzbekskuyu SSR*, Oct. 5, 1962 (RGANI, f. 3, op. 16, d. 158),...
    after:  *Zapiska Pervogo sekretarya TsK KPSS ... N. S. Khrushcheva v svyazi s yego poyezdkoi v Tadzhikskuyu i Uzbekskuyu SSR*, Oct. 5, 1962 (RGANI, f. 3, op. 16, d. 158...

    cal.1960-01-17.soviet-union n
    before: ...ee [[cal.1960-01-14.soviet-union]]. Names: Khrushchev, Thompson, Mikoyan, Kirichenko, Kunaev, Belyayev, Kozlov, Eisenhower.
    after:  ...ee [[cal.1960-01-14.soviet-union]]. Names: Khrushchev, Thompson, Mikoyan, Kirichenko, Kunayev, Belyayev, Kozlov, Eisenhower.

    cal.1965-05-30.china-leadership-4 c
    before: Mao, Liu Shaoqi 刘少奇, Zhu De 朱德 and Zhou Enlai 周恩来 telegraph Tsedenbal 泽登巴尔 and Sambuu 桑布 on the fifth anniversary of the Sino-Mongolian treaty of friend...
    after:  Mao, Liu Shaoqi 刘少奇, Zhu De 朱德 and Zhou Enlai 周恩来 telegraph Tsėdėnbal 泽登巴尔 and Sambuu 桑布 on the fifth anniversary of the Sino-Mongolian treaty of friend...

    cal.1962-07-10.china-leadership-9 c
    before: Chen Yi 陈毅 cables Shagdarsüren, the Mongolian Foreign Minister, on the forty-first anniversary of the Mongolian peop...
    after:  Chen Yi 陈毅 cables Shagdarsu̇rėn, the Mongolian Foreign Minister, on the forty-first anniversary of the Mongolian peo...

    cal.1960-01-05.soviet-union-2 c
    before: ...者报 prints a letter from Soviet medical academicians, Vinogradov, Vasilenko, Vovsi and Tareev among them, protesting that U.S. authorities refused to let the ill Foster 福斯特, honorar...
    after:  ...者报 prints a letter from Soviet medical academicians, Vinogradov, Vasilenko, Vovsi and Tareyev among them, protesting that U.S. authorities refused to let the ill Foster 福斯特, honora...

    cal.1960-01-13.soviet-union-leadership n
    before: ... 420–21 (Malin's notes), 1070 nn.1, 3; III, 74–75 (P 259/I). Made public: 2003. Names: Kuzmin, Kosygin, Khrushchev, Kozlov, Voroshilov.
    after:  ... 420–21 (Malin's notes), 1070 nn.1, 3; III, 74–75 (P 259/I). Made public: 2003. Names: Kuz'min, Kosygin, Khrushchev, Kozlov, Voroshilov.

    cal.1960-01-07.soviet-union-leadership c
    before: ...report untruthful, his conduct wrong in the Temirtau events; if Brezhnev is not sent, Kunaev first secretary, Rodionov second. Resolved: a plenum of the Kazakh Central Committee, B...
    after:  ...report untruthful, his conduct wrong in the Temirtau events; if Brezhnev is not sent, Kunayev first secretary, Rodionov second. Resolved: a plenum of the Kazakh Central Committee, ...

    cal.1962-10-03.china-leadership-2 n
    before: ...nted from [[w.renmin-ribao]], Oct. 4, 1962). Names: Mao Zedong, Liu Shaoqi, Zhou Enlai, Tsedenbal, Sambuu.
    after:  ...nted from [[w.renmin-ribao]], Oct. 4, 1962). Names: Mao Zedong, Liu Shaoqi, Zhou Enlai, Tsėdėnbal, Sambuu.

    cal.1963-09-09.china-leadership-5 c
    before: Chen Yi 陈毅 toasts at the reception of Stoychev 斯托伊切夫, the Bulgarian Ambassador, for the nineteenth anniversary of the socialist rev...
    after:  Chen Yi 陈毅 toasts at the reception of Stoĭchev 斯托伊切夫, the Bulgarian Ambassador, for the nineteenth anniversary of the socialist rev...

    cal.1970-11-10.soviet-union-leadership c
    before: Moscow. Pelshe, Postovalov and Melnikov of the Party Control Committee call in Khrushchev, on the Politburo's instruction, o...
    after:  Moscow. Pelshe, Postovalov and Mel'nikov of the Party Control Committee call in Khrushchev, on the Politburo's instruction, ...

    cal.1960-09.foreign-aid-2 c
    before: McCone, AEC Chairman, and Emelyanov, his Soviet counterpart, talk at Vienna; an exchange of visits on radioactive wa...
    after:  McCone, AEC Chairman, and Yemel'yanov, his Soviet counterpart, talk at Vienna; an exchange of visits on radioactive ...

    cal.1960-08-11.berlin-and-vienna-2 c
    before: ... tells State that General Cassels goes to Berlin Aug. 20 and may call on General Yakubovski, commander of the Soviet forces in Germany. At the Foreign Secretary's suggestion he wil...
    after:  ... tells State that General Cassels goes to Berlin Aug. 20 and may call on General Yakubovsky, commander of the Soviet forces in Germany. At the Foreign Secretary's suggestion he wil...

    cal.1960-12-21.united-nations-3 n
    before: ...the number). See [[cal.1960-12-21.united-nations]]. Names: Wright, Kakitsubo, Hassan, Makeev, Cheng Paonan, Pazhwak, Shanahan.
    after:  ...the number). See [[cal.1960-12-21.united-nations]]. Names: Wright, Kakitsubo, Hassan, Makeyev, Cheng Paonan, Pazhwak, Shanahan.

    zuev name
    before: Zuev
    after:  Zuyev

    cal.1960-08-12.berlin-and-vienna c
    before: ...ons lack. Dowling and Norstad found a verbal warning weak. Defense: no threat to Yakubovski, but actual reciprocal harassment as needed, coordinated by the three commanders. Herter...
    after:  ...ons lack. Dowling and Norstad found a verbal warning weak. Defense: no threat to Yakubovsky, but actual reciprocal harassment as needed, coordinated by the three commanders. Herter...

    cal.1960-01-07.mongolia-2 c
    before: ...l of Ministers gives a banquet for the East German government delegation in Ulan Bator. Tsedenbal 泽登巴尔, Sambuu 桑布, Tsend and Molomjamts attend with foreign envoys; Tsedenbal and Ra...
    after:  ...l of Ministers gives a banquet for the East German government delegation in Ulan Bator. Tsėdėnbal 泽登巴尔, Sambuu 桑布, Tsėnd and Molomzhamts attend with foreign envoys; Tsėdėnbal and R...

    cal.1965-07-08.soviet-union-leadership c
    before: ... the delegation to the Romanian party's congress approved, Brezhnev, Andropov, Komyakhov, Egorychev and Zhigalin; a 50 percent bonus on the purchase prices of wheat and rye.
    after:  ... the delegation to the Romanian party's congress approved, Brezhnev, Andropov, Komyakhov, Yegorychev and Zhigalin; a 50 percent bonus on the purchase prices of wheat and rye.

    cal.1964-11-26.soviet-union-leadership c
    before: ...The editors read the Rostov and Kuban item as Solomentsev for Skryabin at Rostov and Vorobyev confirmed at Krasnodar, and Kazakhstan as Yusupov's request to be relieved.{2} Also li...
    after:  ...The editors read the Rostov and Kuban item as Solomentsev for Skryabin at Rostov and Vorob'yev confirmed at Krasnodar, and Kazakhstan as Yusupov's request to be relieved.{2} Also l...

    tsend name
    before: Tsend
    after:  Tsėnd

    cal.1960-01-04.space-2 c
    before: ...oscow. Kirzin, a Soviet candidate of technical sciences, writes in the Navy paper *Sovetskii Flot* on Monday that a manned Soviet earth satellite this year is not impossible. As co...
    after:  ...oscow. Kirzin, a Soviet candidate of technical sciences, writes in the Navy paper *Sovetsky Flot* on Monday that a manned Soviet earth satellite this year is not impossible. As con...

    cal.1962-12-26.china-leadership n
    before: ...-nianpu-chronology]], II, 567 (Dec. 26, 1962; Liu, with Dong Biwu and Zhou Enlai, meets Tsedenbal, chairman of the Mongolian Council of Ministers; on settling the boundary: it is f...
    after:  ...-nianpu-chronology]], II, 567 (Dec. 26, 1962; Liu, with Dong Biwu and Zhou Enlai, meets Tsėdėnbal, chairman of the Mongolian Council of Ministers; on settling the boundary: it is f...

    cal.1963-02-15.soviet-union-leadership n
    before: ..., 439 n.д). See [[cal.1963-02-07.soviet-union]]. Made public: 2003. Names: Khrushchev, Kuzmin, Mazzolini, Alekseyev, Castro.
    after:  ..., 439 n.д). See [[cal.1963-02-07.soviet-union]]. Made public: 2003. Names: Khrushchev, Kuz'min, Mazzolini, Alekseyev, Castro.

    cal.1963-09-09.china-foreign-5 c
    before: Peking 北京, the reception. Stoychev 斯托伊切夫, the Bulgarian Ambassador, toasts China's achievements in building socialism, ...
    after:  Peking 北京, the reception. Stoĭchev 斯托伊切夫, the Bulgarian Ambassador, toasts China's achievements in building socialism, ...

    cal.1960-02-02.testing n
    before: ...hrushchevs-cold-war]], 257 (the words). Names: Eisenhower, Herter, McCone, Reston, Lloyd, Emelyanov.
    after:  ...hrushchevs-cold-war]], 257 (the words). Names: Eisenhower, Herter, McCone, Reston, Lloyd, Yemel'yanov.

## How the names were found and checked

A program listed the capitalized words outside quotations that end as Russian names do, or that stand mostly in entries naming the Soviet Union, its neighbours or its leaders. A second list held the titles in italics that look Russian. The agent that did this job read both lists and chose the names. A name the lists missed is not in the file, and the script says nothing of it.

The Cyrillic in `sources/cyrillic-names.tsv` was written by the agent from its own knowledge of the names, not from a page of a source. For the forms that change, it was then compared with the article titles of the Russian and Bulgarian Wikipedia and with Wikidata's family names. No match was found for Мелех, Рембиевский and Шировский, so those three are left as they are. Three more were found only as surnames, not as the man himself: Арутюнян, Гвишиани, Коломийченко.

The letters of the tables were read from the Library of Congress's own pages: Russian (2012), Bulgarian (2013), Serbian (2013), Macedonian (2021), and the table of non-Slavic languages, for Mongolian.

The proof on the copy, with the owner's ruling carried out:

- Before the write: 0 errors, 9,215 warnings. 83 of them were [cyrillic-form], one for each old form the calendar writes.
- After `--write` and a new names table: 0 errors, 9,132 warnings, none of them [cyrillic-form].
- A second `--write` changed nothing.
- Eight entries draw one more [name-untagged] warning than before. The person is named there without a tag, and the check can now tell who he is. They are cal.1960-03-12.cuba, cal.1960-05-04.soviet-union, cal.1962-05-27.missile-crisis, cal.1963-02-04.china-leadership-2, cal.1963-02-09.china-leadership-10, cal.1963-04-04.soviet-union, cal.1964-11-16.soviet-union-leadership-2 and cal.1968-04-02.vietnam-congress.
- `./bib find` on the copy gave the same entries for tsedenbal and Tsėdėnbal (44), for tsebegmid and tsevegmid (7), and for Dugersuren and Du̇gėrsu̇rėn (6).
- The site was not built. How the pages look with the new forms has not been seen.

The order for the real run, after the Laos merge: `python3 -I tools/names/russian.py --write`, then `python3 tools/names/table.py`, then `./bib check`. The counts are for the tree as this branch has it. Entries merged since will add to them.
