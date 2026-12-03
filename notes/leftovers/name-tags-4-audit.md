# Name tags, list 4: the audit

Patch audited and corrected in place: `inbox/2026-12-03-name-tags-4.yaml`, against `notes/names/sweep-4.tsv`, the reader's note `notes/leftovers/name-tags-4.md` and the brief `notes/briefs/name-tags-4.md`. `./bib patch-check`: 0 errors; the 48 warnings are all "sets only n" on `edit` ops that replace a "Names:" line. `./bib check`: no error on any row of `sources/people.yaml`; the 43 errors it shows now are unresolved merge conflicts on September 1960 entries from another merge, none on this list.

## Counts

- The reader's patch: 144 `names` ops, 42 `edit` ops. After the audit: 161 `names`, 48 `edit`, 12 `check`.
- Tags: 186 in the reader's ops; 3 taken out as the wrong person; 79 added; 262 now.
- "Names:" tokens: 78 added, 6 taken out (5 "Castro Ruz", 1 "Richardson").
- Entries the audit changed: 50.
- Register rows: the reader's 6 kept as written; 41 added by the audit. `lives.register_problems` reports none. `sources/name-forms.yaml`: the reader added nothing and the audit added nothing.

## Wrong tags taken out (3)

- cal.1961-01-10.cuba: Castro. The line names him only inside the headline's "Anti-Castro"; the person the line names is the reporter, Paul Kennedy, now tagged (`paul-kennedy`).
- cal.1962-07.missile-crisis: Fidel Castro. The line names Raúl Castro alone, already tagged.
- cal.1963-09-27.vietnam-saigon: John H. Richardson. "R," in McNamara's title "Richardson," is a code name for Nguyễn Đình Thuần (FRUS 1961–63, IV, doc. 154 n.2), already tagged.

## "Names:" tokens corrected

- "Castro Ruz" to "Castro" on cal.1961-07-08.cuba, cal.1962-03-21.cuba-3, cal.1962-08-10.cuba: the FRUS form does not resolve; "Castro" does, with the tag.
- "Krishna Menon" to "Menon" on cal.1962-07-23, 1962-07-30 and 1962-10-18.china-leadership, by `edit` (`kind: correct`, base from `./bib show`): only "Menon" resolves to `menon-v-k-krishna`.
- "Segni" to "Antonio Segni, Signora Segni" on cal.1964-01-14.europe-and-the-alliance and cal.1964-01-15.europe-and-the-alliance ("the Segnis'"), and "Needham" to "Joseph Needham, Mrs. Needham" on cal.1964-10-02.china-leadership-3, by `edit`: with both persons tagged, the surname alone fits neither.

## Persons tagged but missing from "Names:" (6 entries)

Douglas and King (cal.1961-01-10.cuba-2), Kennedy (cal.1961-01-19.laos), Bissell (cal.1961-03-11.cuba), Castro (cal.1961-11-03.cuba), Johnson (cal.1964-06-01.middle-east): each named in the line and tagged, now in "Names:".

## Persons the line names, untagged by the reader, now tagged (79 tags on 42 entries, Paul Kennedy and Signora Segni among them)

The reader's note set these aside "for a later reader"; the brief and R0 give no such ground, so the audit tagged them. Examples:

- Persons with a key already: Palmer (`palmer-williston-b`, cal.1961-03-03.vietnam), Masferrer (`masferrer-rodolfo`), Critchfield (`critchfield-james-h`), Wang Bingnan (cal.1962-06-22.china-2), Stackhouse (`stackhouse-h-h`), Farmer (cal.1963-08-28.march-on-washington), Mrs. Kennedy and Walton (cal.1964-01-17.white-house), Fenoaltea and Reinhardt (cal.1964-01-14.europe-and-the-alliance-2), Al-Ghoussein and Lynda Bird Johnson (cal.1964-02-11.white-house), Chiang Kai-shek and Takasaki (cal.1964-05-14.china-leadership-2), Khrushchev (cal.1964-11-07.china-leadership-4), Chung Tấn Cang (cal.1964-12-20.vietnam-saigon), Diệm and Nhu (cal.1963-08-26.vietnam), Diệm (cal.1963-03-08.vietnam), Mao (cal.1962-07.china-leadership-5, cal.1964-10-04.china-leadership), Johnson and Erhard (cal.1963-12-28.europe-and-the-alliance-5, cal.1963-12-29.europe-and-the-alliance-6), Rusk (cal.1964-01-27.cyprus, "Ball for Rusk"), Kádár (cal.1963-09-27.vietnam-saigon, "like Kadar in Hungary").
- Novikov, on cal.1961-12-03, 1962-03-22 and 1962-08-20.soviet-union-leadership: V. N. Novikov (`v-n-novikov`), chairman of Gosplan from May 1960 to July 1962. The *Prezidium* volume's index gives V. N. Novikov for pp. 529–30, 550–51 and 575, the pages of the three sessions; I. T. Novikov's pages begin at 651. The reader had dropped K. V. Novikov rightly but tagged no one.
- Zhukov, on cal.1963-06-07.soviet-union-leadership: Marshal G. K. Zhukov (`zhukov-georgii-konstantinovich`). The page (I, 720) reads "Вызвать в ЦК Жукова Г.К." (call G. K. Zhukov to the Central Committee); the editors' note cites Semichastny's note of May 27, 1963 on his mood.
- Biryuzov, Ivanov and Shcherbitsky on cal.1962-05-24.missile-crisis: the *Prezidium* volume's index gives S. S. Biryuzov, S. P. Ivanov (at p. 1100, the note to May 24) and V. V. Shcherbitsky. The index's entry for S. P. Ivanov carries a biography of a man born in 1940; the pages are the general's.
- Hoover on cal.1962-10-22.missile-crisis-18: Herbert Hoover, the former President, a register row with `apart: [hoover-herbert-jr]` (FRUS 1961–63, XI, doc. 41: "former Presidents, Eisenhower, Truman and Hoover").
- Titles that stand for one person, where the record names him: the four new ambassadors of cal.1964-02-11.white-house (the diary, 68–69: José A. Bonilla, Fathi Abidia, Celso Pastor, Hubert de Besche); the Kings and Queens of cal.1964-03-11.cyprus-3 whom the diary names (86–87: the King of Denmark, Queen Ingrid, Gustaf VI Adolf, Olav V, Baudouin, Queen Juliana); Morocco's and the UAR's ambassadors on cal.1964-03-24.china-leadership-2 (Zniber; Zakaria Adli Imam).
- Persons named in passing: Lenin (cal.1961-12-11.soviet-union-leadership, "Lenin's principles") and Mayakovsky (cal.1964-05-11.soviet-union-leadership), as the reader tagged Stalin on both; Philip Mazzei, whose 1774 letter was the gift (cal.1964-01-14.europe-and-the-alliance-2).

## Register rows added (41)

From the record, full name: `paul-kennedy`, `li-jusheng` (李菊生), `john-e-clark` (FRUS 1961–63, X, persons: Rear Admiral John E. Clark), `allen-l-pope`, `s-s-biryuzov`, `s-p-ivanov`, `v-v-shcherbitsky`, `herbert-hoover` (apart `hoover-herbert-jr`), `philip-mazzei`, `david-dubinsky`, `robert-merrill`, `john-walker`, `leonard-carmichael`, `mary-lasker`, `james-rorimer`, `theodore-rousseau`, `james-fosburgh`, `princess-irene`, `john-govatos`, `prince-philip`, `prince-rainier`, `kitamura-tokutaro`, `kawasaki-hideji`, `matsumoto-shunichi`, `tokuda-yokichiro`, `douglas-kiker`, `nellie-connally`, `vladimir-mayakovsky`, `vladimir-lenin`, `hubert-de-besche`, `queen-ingrid`, `gustaf-vi-adolf`, `araujo-hidalgo` (the Peng Zhen nianpu, IV, 210).

A title with the surname, where the record gives no given name: `commander-mcgriffin`, `general-rowland`, `ambassador-amin`, `ambassador-zniber`, `chairman-mather`, `signora-segni`, `mrs-needham`, `king-of-denmark`. Each of the first five carries a `check` op on its entry.

## Check ops added (12)

On the given name or the person: Masferrer (cal.1961-04-06.cuba-bay-of-pigs: Gray's notes write "Mas Farer"), McGriffin (cal.1961-05-01.cuba-3), Araujo Hidalgo (cal.1962-08-08.china-leadership), Rowland (cal.1964-12-20.vietnam-saigon), Amin and Zniber, with the unnamed ambassadors of Kenya and Ghana and Syria's chargé (cal.1964-03-24.china-leadership-2), the chairman of Mather & Platt (cal.1964-11-15.china-leadership). Whom the record does not identify: Bacon of the Communist Party of Australia (cal.1961-10-04.china-leadership-6, cal.1961-12-04.china-leadership-3: Yang's diary gives "Bacon, of its Politburo"), Okazaki (cal.1964-05-14.china-leadership-2), the Spanish ambassador (cal.1964-02-11.white-house: the diary does not name him), the air force commander and his deputy (cal.1964-05-02.china-leadership). On the line against the record: cal.1964-03-11.cyprus-3, where the diary names no queen of Sweden, Norway or Belgium, and names the exiled kings, pretenders and German princes the line counts by kind.

## The reader's work confirmed

Tested against the record and kept: the 42 `edit` ops (kind `correct`, bases current at patch-check); Robert Anderson and Gordon Gray for FRUS's wrong George W. Anderson and David W. Gray (cal.1961-01-03.cuba, FRUS X, docs. 2–3); Frederic H. Smith, Jr. (cal.1962-01-03.defense); the Dillon Round drop; Vasily Grossman; the Zorin `edit` on cal.1962-10-25.missile-crisis-4; Yuri Zhukov of *Pravda* as `zhukov-georgi-a`; `huang-chen` for Huang Zhen; Péter, Asanuma, Takasaki, Kōno, Ishibashi, Alekseyev, Pahlavi, U. Alexis Johnson, W. E. B. Du Bois; "the President" and "the Vice President" as Kennedy and Johnson. The reader's six register rows pass `./bib check`.

## Persons named in a line and not tagged, with the ground

- Authors cited as the source of an account, not actors in the event: Mann (cal.1961-04-27.laos-2, "By Mann's account"), White (cal.1961-03-09.laos, "White calls it ... in his account"), Friedman (cal.1963-06-07.soviet-union-leadership), Risen (cal.1964-07.civil-rights-bill), Perlstein (cal.1964-09-07.elections-1964). A default taken by analogy with R21 (a justice is named for his opinion only where the entry quotes it or is about him); it is the owner's question, for `notes/owner-rulings.md`.
- A person's name inside the name of a thing: the Dillon Round (the reader's ground, kept), the Warren Court (cal.1964-09-11.goldwater). The reader tagged Mansfield for "the Mansfield report" (cal.1963-03-08.vietnam); kept, since the report was his own.
- Persons the line names only by relation, with no name: "his wife" (cal.1963-10-01.china-leadership-6, Ishibashi's; cal.1964-05-17.china-leadership-2, Huang Zhen's); "our leader" (cal.1964-11-07.china-leadership-4, Mao, whom Zhou does not name).
- Persons the line counts by kind, not one by one: the exiled and pretender kings and the German princes (cal.1964-03-11.cyprus-3), carried by the `check` op there.
- Bacon and Okazaki: no full name in the record held; the `check` ops carry them.

## For a later reader

- FRUS's lists of persons give the wrong person of a surname often (Anderson, Gray, Smith, Richardson, Cleveland, Bourguiba, Grossman, Needham, Okazaki Katsuo for the trade negotiator): a prefilled key is a lead to test.
- A "Names:" token resolves only in the form the tag's person carries: "Menon", not "Krishna Menon"; "Ghoussein", not "Al-Ghoussein"; "Castro", not "Castro Ruz"; "Jacqueline Kennedy", not "Mrs. Kennedy"; "Hubert de Besche", not "de Besche". Where two tagged persons share a surname (the Segnis, the Needhams), each takes a fuller token.
- "Aden" on cal.1964-02-02.china-leadership resolves to `aden-abdullah-osman` because FRUS files him under "Aden"; "Osman", his surname, does not resolve.
- `rowland-j-r` (FRUS) may or may not be the General Rowland of cal.1964-12-20; the title row stands until the check is met.
- Matsumoto Shun'ichi is not `matsumoto-shichiro` or `matsumoto-takizo`; the row is his own.
