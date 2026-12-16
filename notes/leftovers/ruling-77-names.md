# Ruling 77: Japanese and Korean names given in characters (Dec. 10, 2026)

The owner's word: a Japanese or Korean person whom a Chinese source names only in characters is written in quoted Pinyin, with a Check asking for the name in Latin letters, unless an authority gives his reading. A reading worked out from the characters is no authority. The owner's further word: an authority may give the name in kana or hangul instead of Latin letters. I searched the tree, the patches and the register for kana and hangul and found none, so that test added no authority.

## Where the work is

- Patches edited in place (each passes `./bib patch-check`, 0 errors): waiting-other-6, -7, -8, -9, -10, -11 and `inbox/held/2026-12-10-cuhk-waiting-other-11-held.yaml` (this one had no name to change). The `ckxx-19600115` patch has none. Not touched: other-12, frus-8, ckxx-19600116, the FRUS January 1961 patches. None of the patches was merged.
- Tree corrections: `inbox/2026-12-10-ruling-77-names.yaml`, 102 `edit` ops with `kind: correct`; `patch-check` 0 errors, 0 warnings. Not merged, not built.
- Each changed line has its Latin name replaced by the quoted Pinyin and the characters, on a first mention, and a sentence "Check: the Latin form of "X" 汉字." added to the note. The same replacement is made in the note's own prose. The `Names:` sentences and the `name:` tags are left as they were. Old Checks that asked for the same name "read from the characters" are removed in other-11; in the tree patch the edit lists the Checks it settles.
- The surname alone in a line (Hakamada, Anzai, Saionji and the like) became the quoted Pinyin of the surname.

## Names changed (Latin reading to quoted Pinyin)

Japanese:

- Furuya Sadao 古屋贞雄 to "Guwu Zhenxiong"; Hatada Shigeo 畑田重夫 to "Tiantian Zhongfu" (waiting-other-9, `cal.1963-09-01.china-foreign`).
- Hakamada Satomi 袴田里见 to "Kutian Lijian" (23 tree entries; other-8, `cal.1963-09-30.china-foreign-7`).
- Kuroda Hisao 黑田寿男 to "Heitian Shounan" (9 tree entries; other-8).
- Anzai Kuji 安斋库治 (also Anzai Kuraji, Ansai Kuraji) to "Anzhai Kuzhi" (7 tree entries; other-8).
- Saionji Kinkazu 西园寺公一 to "Xiyuansi Gongyi" (7 tree entries; other-6, -8, -10).
- Miyazaki Seimin 宫崎世民 to "Gongqi Shimin" (7 tree entries; other-8).
- Nakajima Kenzō 中岛健藏 to "Zhongdao Jiancang" (6 tree entries; other-8).
- Suzuki Kazuo 铃木一雄 to "Lingmu Yixiong" (9 tree entries; other-8, -10).
- Shukuya Eiichi (and Yadoya Eiichi) 宿谷荣一 to "Sugu Rongyi" (4 tree entries; other-10).
- Suzuki Mosaburo 铃木茂三郎 to "Lingmu Maosanlang" (3 tree entries).
- Nosaka Sanzō 野坂参三 to "Yeban Cansan" (5 tree entries, one more with the surname alone, "Yeban" 野坂; other-8, other-11).
- Takenaka Tsunesaburo 竹中恒三郎 to "Zhuzhong Hengsanlang" (3 tree entries; other-7).
- Matsumoto Jiichirō 松本治一郎 to "Songben Zhiyilang" (2 tree entries; other-8).
- Hiratsuka Tsunejiro 平塚常次郎 to "Pingzhong Changcilang" (2 tree entries; other-8).
- Hirano Yoshitarō 平野义太郎 to "Pingye Yitailang" (2 tree entries; other-10).
- Yoshida Hōsei 吉田法晴 to "Jitian Faqing" (2 tree entries; other-8).
- Takano Yoshihisa 高野好久 to "Gaoye Haojiu" (2 tree entries); Takano Minoru 高野实 to "Gaoye Shi" (2 tree entries).
- Sunama Ichiro 砂间一良 to "Shajian Yiliang" (tree, `cal.1965-09-13.china-leadership`: the old Check "the Latin form of 砂间一良 (Sunama Ichiro)" is settled).
- Iwama Masao 岩间正男 to "Yanjian Zhengnan" (other-11, and tree `cal.1960-01-10.japan-and-korea-treaty-2`).
- Takeuchi Shichirō 竹内七郎 to "Zhunei Qilang"; Fuwa Tetsuzō 不破哲三 to "Bupo Zhesan"; Akamatsu Isamu 赤松勇 to "Chisong Yong"; Hatanaka Masaharu 畑中政春 to "Tianzhong Zhengchun" (all other-11). The reader gave the last two without characters in the line; I took the characters from the paper's page (Renmin ribao, Sept. 11, 1963, 4).

Korean:

- Han Su-dong 韩秀东 to "Han Xiudong" (other-6, -7, -10, -11; 4 tree entries).
- Chŏng Pong-gyu (also Jong Bong-gu) 郑凤珪 to "Zheng Fenggui" (other-6, -7; 13 tree entries).
- Han Tŏk-su 韩德铢 to "Han Dezhu" (other-11), the form other-8 already used.

Run other-10: the Warabiza head is now "Yuantailang" 原太郎, as run 12 writes him. The patch had "Yuan Tailang", with no row and no "Hara Taro" that I could find; I changed the spacing in four places.

## Names kept, with the authority

- Kim Il Sung 金日成: Latin texts in the series (the treaties of July 1961 as signed, the Wilson Center minutes of Apr. 19, 1965).
- Choe Yong-gon 崔庸健: Macfarquhar, *The Origins of the Cultural Revolution*, cited in `cal.1963-09-15.china-leadership-2`; `sources/name-forms.yaml` holds the Latin variants.
- Pak Song-chol 朴成哲 (and "Pak Song Chol" in other-6): the Wilson Center minutes of Apr. 19, 1965 give "Pak Seong-cheol" in Latin letters (witness `sources/witnesses/1965.yaml`).
- Kim Chang-bong 金昌凤: the Vietnamese Party volume, `w.van-kien-dang-toan`, XXV, in `cal.1964-12.vietnam-hanoi-2`, names General Kim Chang-bong in Latin letters.
- Ishibashi Tanzan 石桥湛山: FRUS 1958–60, vol. 18, document 154, "Ishibashi, Tanzan" (the entry `cal.1960-05-11.japan`).
- Takasaki Tatsunosuke 高碕达之助: FRUS 1958–60 names Takasaki in other entries (Latin source).
- Miyamoto Kenji 宫本显治 and other Japanese Communist Party names in the tree that Latin works also name (Kojima, Crankshaw, Guan, Khoo and others): not changed; see "Not swept".
- Takeuchi in the FRUS entries of July 1963 (Dillon with Takeuchi) is another man, the ambassador, and is not touched.

## Register rows

The register is `sources/people.yaml`. Rows made from guessed readings (the rows were added from the Names lines of Chinese-sourced entries, "Rows made from the names-unknown warnings of Nov. 22, 2026"; none rests on a source in Latin letters). I left them, as ordered, for others to use. The answer to the session's question:

- `suzuki-kazuo` (铃木一雄): no authority; made from Chinese-source lines (the zhou-enlai, chen-yi and renmin-ribao lines).
- `shukuya-eiichi` (宿谷荣一): no authority; the tree line of Dec. 17, 1962 also has the variant "Yadoya Eiichi".
- `hirano-yoshitaro` (平野义太郎): no authority.
- `saionji-kinkazu` (西园寺公一): no authority.
- Also guessed: `anzai-kuji` (the name-forms row lists Ansai Kuraji, Anzai Kuraji, no source), `hakamada-satomi`, `kuroda-hisao`, `suzuki-mosaburo`, `takano-minoru`, `takenaka-tsunesaburo`, `hiratsuka-tsunejiro`, `nosaka`, `fuwa-tetsuzo`, `takeuchi-shichiro`, `miyazaki-seimin`, `nakajima-kenzo`, `yoshida-hosei`, `matsumoto-jiichiro`, `han-su-dong`, `chong-pong-gyu`.
- Rows resting on a Latin source: `choe-yong-gon`, `kim-chang-bong`, `pak-song-chol`, `ishibashi-tanzan`.
- Furuya, Hatada, Iwama, Akamatsu, Hatanaka and Sunama have no row; none was added.

## Not swept (for the session)

- The tree has many more Japanese names given in a Latin reading with characters beside them and a Chinese source only (for example Arimitsu Jirō, Asanuma Inejirō, Ariyoshi Sawako, Miyamoto Kenji, Kōno Ichirō, Okada Haruo, Yonehara Itaru, Nishizawa Takuji, Kimura Ichizō). I changed the names the session and the registers' Japanese rows named, and those I found in the patches. A scan that finds Latin name plus characters where the Latin does not match the characters' Pinyin gives about 4,800 pairs for the tree, most of them Western names; it needs a person's eye. Some of these (Asanuma, Kōno, Miyamoto) have a Latin source in the tree that would count as an authority.
- Witness records (`sources/witnesses/`) print the Latin readings with characters (for example "Suzuki Kazuo 铃木一雄" in 1964, "Hakamada Satomi 袴田里见" in 1963). They are not changed.
- Western names read from characters (for example "the minister's name in Latin letters, from the characters" in other-11) were not part of this order.
- The `Names:` sentences still hold the Latin surnames (Hakamada, Suzuki Kazuo and the like) that the register keys use.
