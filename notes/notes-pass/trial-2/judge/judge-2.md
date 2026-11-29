# Items for judge 2

## Verdicts (judge 2, Nov. 29, 2026)

Borne out: 40. Wrong: 0. Not on the page: 0. Unread: 0.

No item fails. Every page was read, as an image for the scans and from the text layer where it is clean; each item's page and reason are in `judge-2-verdicts.tsv`.

Points a reader of the verdicts may want, none of them a failure:

- J41 and J42 set the same start, 3:30 p.m. (Yang, II, 158); J42 also sets the time zone, which the entry already has.
- J43: the Senate report (S. Rep. No. 94-465, 131) says "At 4:00", without a.m. or p.m.; it follows a 1:00 calendar entry the same day.
- J49: the entry it points to, `cal.1962-05-29.economy-3`, is not in the tree; only the order on the Record's pages was judged (Humphrey from 9508, McCarthy after him on 9515).
- J73: Yang writes 艰巨性 (the hardness of farm recovery); the line's "slowness" renders it loosely.
- J75: Yang has the leading cores of Party committees at every level, chiefly the county and below.
- J78: Zhu De's page (III, 1836) says he went to the Yinian Tang for a meeting at 5 p.m. and does not name the meeting; the Mao nianpu puts the Standing Committee at the Yinian Tang that afternoon.
- J48, J61, J68: the pages give no day, and the items add none.

The items as given follow.

40 items, grouped by the work they cite.

## J41: edit on `cal.1962-05-05.china-leadership`

```yaml
edit:
  id: cal.1962-05-05.china-leadership
  base: 95567d3e
  set:
    time: 1962-05-05T07:30Z
  unset:
  - time_range
  - time_band
```

## J42: edit on `cal.1962-05-05.china-leadership`

```yaml
edit:
  id: cal.1962-05-05.china-leadership
  base: 95567d3e
  set:
    time: 1962-05-05T07:30Z
    time_zone: Asia/Shanghai
  unset:
  - time_range
  - time_band
```

## J43: edit on `cal.1962-05-07.robert-kennedy`

```yaml
edit:
  id: cal.1962-05-07.robert-kennedy
  base: 765f72b6
  set:
    time: 1962-05-07T20:00Z
    time_zone: America/New_York
  unset:
  - time_range
  - time_band
  - range_basis
```

## J44: edit on `cal.1962-05-10.china-leadership`

```yaml
edit:
  id: cal.1962-05-10.china-leadership
  base: e1664eca
  set:
    time: 1962-05-10T01:00Z
    time_zone: Asia/Shanghai
```

## J45: edit on `cal.1962-05-12.china-leadership`

```yaml
edit:
  id: cal.1962-05-12.china-leadership
  base: 9ce09ee4
  set:
    time: 1962-05-12T07:00Z
  unset:
  - time_range
  - time_band
```

## J46: edit on `cal.1962-05-13.china-leadership`

```yaml
edit:
  id: cal.1962-05-13.china-leadership
  base: e0dcb28c
  set:
    time: 1962-05-13T07:00Z
    time_zone: Asia/Shanghai
```

## J47: check on `cal.1962-05-15.china-leadership-2`

```yaml
check:
  id: cal.1962-05-15.china-leadership-2
  text: 'Check: the Deng nianpu (III, 1705) and the Peng Zhen nianpu (IV, 196) name supply and marketing cooperatives; the line has fishing cooperatives, and the Peng Zhen nianpu has fishing.'
```

## J48: check on `cal.1962-05-20.soviet-union`

```yaml
check:
  id: cal.1962-05-20.soviet-union
  text: 'Check: Dobrynin (75) puts Khrushchev''s talk with Alekseev the day before a Sunday, the "cup of tea" at the dacha ([[cal.1962-05-27.missile-crisis]]).'
```

## J49: follows on `cal.1962-05-29.economy-2`

```yaml
follows:
  id: cal.1962-05-29.economy-2
  add:
  - cal.1962-05-29.economy-3
  basis: 'the Record''s pages: Humphrey 9508–11, McCarthy 9515'
```

## J50: edit on `cal.1962-05.laos-3`

```yaml
edit:
  id: cal.1962-05.laos-3
  base: fc8665cb
  set:
    when: May 8–11
    date: '1962-05-08'
```

## J51: add-words on `cal.1962-05-04.china-leadership-4`

```yaml
add-words:
  id: cal.1962-05-04.china-leadership-4
  after: end
  words: Chen Yi 陈毅 meets them at the station; Chen Shutong 陈叔通 and Zhang Zhizhong 张治中, deputy heads of the delegation, and its members return with Peng.
  item: '[[w.chen-yi-nianpu]], 916'
```

## J52: add-words on `cal.1962-05-08.china-leadership-6`

```yaml
add-words:
  id: cal.1962-05-08.china-leadership-6
  after: end
  words: Chen Yi is with them.
  item: '[[w.chen-yi-nianpu]], 917'
```

## J53: add-words on `cal.1962-05-18.china-leadership-4`

```yaml
add-words:
  id: cal.1962-05-18.china-leadership-4
  after: end
  words: The member is 福雷耳·阿曼特. Lunch follows.
  item: '[[w.chen-yi-nianpu]], 918'
```

## J54: add-words on `cal.1962-05-28.china-leadership-2`

```yaml
add-words:
  id: cal.1962-05-28.china-leadership-2
  after: end
  words: Chen Yi 陈毅 speaks, on the two countries' friendship.
  item: '[[w.chen-yi-nianpu]], 919'
```

## J55: add-words on `cal.1962-05-20.soviet-union`

```yaml
add-words:
  id: cal.1962-05-20.soviet-union
  after: end
  words: 'Mikoyan: "with this approach we risk provoking an attack."'
  item: '[[w.fursenko-khrushchevs-cold-war]], 435'
```

## J56: add-words on `cal.1962-05.china-leadership-8`

```yaml
add-words:
  id: cal.1962-05.china-leadership-8
  after: Tian Jiaying reports orally to Mao, who seems not to have read his report and listens coolly.
  words: Tian says even the peasants of Shaoshan, Mao's home village, favor household responsibility.
  item: '[[w.jian-zhou-enlai]], 466'
```

## J57: add-words on `cal.1962-05.china-leadership-8`

```yaml
add-words:
  id: cal.1962-05.china-leadership-8
  after: end
  words: Even Shaoshan's peasants, Tian tells him, want household responsibility.
  item: '[[w.jian-zhou-enlai]], 466'
```

## J58: edit on `cal.1962-05-31.soviet-union-leadership`

```yaml
edit:
  id: cal.1962-05-31.soviet-union-leadership
  base: 7f1d26c4
  set:
    gloss:
      title: Commentary
      text:
      - 'Wu Lengxi (1999): the answer of May 31 in effect a refusal of a conference of the brother parties, since it makes better Albanian relations with the USSR a precondition, the Albanian party to give up its position and yield to the CPSU''s leaders; a refusal too of the five steps of the Chinese letter of Apr. 7 ([[w.lengxi-shinian-lunzhan-1956-1966]], 494).'
```

## J59: add-words on `cal.1962-05-11.china-leadership`

```yaml
add-words:
  id: cal.1962-05-11.china-leadership
  after: end
  words: 'By MacFarquhar, the plan Zhou presents: 10 million fewer workers and 20 million fewer town people in all, over two years.'
  item: '[[w.macfarquhar-origins-of-the-cultural]], III, 204–05'
```

## J60: add-words on `cal.1962-05-11.china-leadership`

```yaml
add-words:
  id: cal.1962-05-11.china-leadership
  after: end
  words: 'He repeats Liu''s estimate in his written report to the Seven Thousand conference: for the country as a whole the hardest time mostly past, the time still one of severe difficulty. The adjustment to be long; the third five-year plan probably a time of adjustment too.'
  item: '[[w.mao-zedong-zhuan]], V, ch. 69'
```

## J61: add on `cal.1962-05.elections-1962-3`

```yaml
add:
  entry:
    id: cal.1962-05.elections-1962-3
    when: May
    date: 1962-05
    thread: elections-1962
    also:
    - opinion
    - governors
    c: 'The Field Poll: Brown ahead of Nixon for the first time.'
    n: '[[w.novak-agony-of-the-g]], 84–85. See [[cal.1962-05.elections-1962]]. Names: Brown, Nixon. Check: the day.'
    tags:
    - name:brown-edmund-g
    - name:nixon-richard-m
    - state:ca
```

## J62: add-words on `cal.1962-05-15.china-leadership-2`

```yaml
add-words:
  id: cal.1962-05-15.china-leadership-2
  after: end
  words: Peng Zhen 彭真 is there; the 321st meeting.
  item: '[[w.peng-zhen-nianpu-1902]], IV, 196'
```

## J63: add-words on `cal.1962-05-17.china-leadership`

```yaml
add-words:
  id: cal.1962-05-17.china-leadership
  after: end
  words: 'Peng Zhen there. It also decides: the United Front Department to write a report from the discussion; the rules for the pastoral communes of minority areas to go back to the Nationalities Commission for revision; Xie Fuzhi, with the departments concerned, to settle the placing and return of people moved or drifted into Qinghai. Peng Zhen: autonomous prefectures and counties not lightly abolished; dead rightists who reformed well to lose the label, the living too.'
  item: '[[w.peng-zhen-nianpu-1902]], IV, 196'
```

## J64: add-words on `cal.1962-05-21.china-leadership-4`

```yaml
add-words:
  id: cal.1962-05-21.china-leadership-4
  after: end
  words: 'Peng Zhen 彭真 and Zhou Enlai 周恩来 are there; the 323rd meeting. The Propaganda Department to draft the points for cadres and peasants. Peng on the Education Ministry''s report: good; few of the very big schools run well, rules needed; quality raised, teachers examined.'
  item: '[[w.peng-zhen-nianpu-1902]], IV, 196'
```

## J65: add-words on `cal.1962-05-22.china-leadership-4`

```yaml
add-words:
  id: cal.1962-05-22.china-leadership-4
  after: end
  words: 'Peng Zhen 彭真 and Zhou Enlai 周恩来 are there; the 324th meeting. The decision on cutting staff and town population adopted, Ma Wenrui to revise it for Zhou. Peng: why count teachers'' service only from 1949? Zhou: it should count.'
  item: '[[w.peng-zhen-nianpu-1902]], IV, 196–197'
```

## J66: variant on `cal.1962-03-20.laos`

```yaml
variant:
  id: cal.1962-03-20.laos
  true: China sends 2,149 PLA soldiers, 1,772 workers, 203 vehicles, 639 horses and mules from Kunming toward Nam Tha.
  witness: w.poole-joint-chiefs-of-staff
  reads: 2,149 soldiers, 1,772 civilian workers, 203 vehicles and 609 horses and mules
  at: '135'
```

## J67: add-words on `cal.1962-05-11.laos-2`

```yaml
add-words:
  id: cal.1962-05-11.laos-2
  after: end
  words: The memorandum is JCSM-376-62. The Service Chiefs oppose State's steps to undermine Phoumi; they want the battle group in Thailand moved to the Laotian border, and intervention with willing SEATO members unless the cease-fire line is restored.
  item: '[[w.poole-joint-chiefs-of-staff]], 135 & n.50'
```

## J68: add-words on `cal.1962-05-06.laos`

```yaml
add-words:
  id: cal.1962-05-06.laos
  after: end
  words: Seven North Vietnamese battalions, of the 316th, 335th and 330th Brigades, are in the attack.
  item: '[[w.vietnam-victory-in-vietnam]], 106–7, 458 n.26'
```

## J69: add-words on `cal.1962-05-02.republican-party-congress`

```yaml
add-words:
  id: cal.1962-05-02.republican-party-congress
  after: end
  words: Questions from Cotton, Curtis, Bennett, Miller, Hickenlooper, Mundt, Bush, Dworshak and Allott.
  item: '[[w.wolff-minutes-of-the-senate]], 913'
```

## J70: add-words on `cal.1962-05-04.china-leadership`

```yaml
add-words:
  id: cal.1962-05-04.china-leadership
  after: end
  words: 'By Yang''s notes: the Central-South to cut a fifth of the national figure; factories closed or halted, those laid off on 70 percent of their wages, their grain ration a little above town residents''; 10.54 to 10.70 million to go, among them 5 million from industry, 2 to 2.3 million from construction, 0.9 to 1.2 million from state offices.'
  item: '[[w.yang-shangkun-riji]], II, 156–157'
```

## J71: add-words on `cal.1962-05-04.china-leadership`

```yaml
add-words:
  id: cal.1962-05-04.china-leadership
  after: end
  words: 'At Zhou''s, 10 a.m. to 2 p.m. By Yang''s notes: the Central-South to cut a fifth of the national figure; factories closed or halted, those laid off on 70 percent of their wages; 10.54 to 10.70 million to go, by sector.'
  item: '[[w.yang-shangkun-riji]], II, 156–157'
```

## J72: add-words on `cal.1962-05-05.china-leadership`

```yaml
add-words:
  id: cal.1962-05-05.china-leadership
  after: end
  words: Gu Mu's outline and a paper on materials control are to go to the work conference.
  item: '[[w.yang-shangkun-riji]], II, 158'
```

## J73: add-words on `cal.1962-05-08.china-leadership-2`

```yaml
add-words:
  id: cal.1962-05-08.china-leadership-2
  after: end
  words: 'In Yang Shangkun''s group, by his notes: the difficulties and the slowness of farm recovery underrated; private plots to be enlarged, land lent in the stricken areas; cadres to lead the cuts and go down.'
  item: '[[w.yang-shangkun-riji]], II, 163–164'
```

## J74: add-words on `cal.1962-05-10.china-leadership`

```yaml
add-words:
  id: cal.1962-05-10.china-leadership
  after: end
  words: 'Xihuating, 9 to 11 a.m. Zhou''s instruction: 20 million to be cut. By Yang''s notes: workers 10.54 to 10.70 million, town population 20 million, over two years; commune industry cut; the local Party and government to wait a step.'
  item: '[[w.yang-shangkun-riji]], II, 165–166'
```

## J75: add-words on `cal.1962-05-11.china-leadership-3`

```yaml
add-words:
  id: cal.1962-05-11.china-leadership-3
  after: end
  words: The county committees' core is to be built.
  item: '[[w.yang-shangkun-riji]], II, 171'
```

## J76: add-words on `cal.1962-05-18.china-leadership-5`

```yaml
add-words:
  id: cal.1962-05-18.china-leadership-5
  after: end
  words: Zhang Qiong is of Shanghai's Hongkou district.
  item: '[[w.yang-shangkun-riji]], II, 174'
```

## J77: edit on `cal.1962-05-01.china-leadership`

```yaml
edit:
  id: cal.1962-05-01.china-leadership
  base: 9c82e9d0
  kind: correct
  set:
    c: 'Peking.{1} Mao reads the revised first part of the Central Finance Group''s draft report, with Zhou Enlai''s changes: closer to the facts, a base for the Center''s small meeting with the regional secretaries in early May.{2}'
    n: '[[w.zedong-mao-zedong-nianpu]], V, May 1, 1962; [[w.mao-zedong-zhuan]], V, ch. 69 n.46 (May 1: Mao finishes the report''s first part and writes his comment, "closer to the facts", as a base for the small Central meeting of early May; he leaves Peking south the next day, May 2, to return July 6). Made public: [[w.xianzhi-mao-zedong-zhuan-1949]] (2003), by the text of the second edition ([[w.mao-zedong-zhuan]], V, ch. 69). To check: Mao Zedong 毛泽东, comment on Zhou Enlai''s letter (manuscript 手稿), May 1, 1962: the report "closer to the facts", a base for the small meeting of early May (cited by [[w.mao-zedong-zhuan]], V, ch. 69 n.46). The Standing Committee''s meeting that afternoon, 5 p.m. by Zhu De''s chronology, is an entry of its own. Names: Mao Zedong, Zhou Enlai.'
    src:
      c: 2ea5704e
      rows:
      - 'w.zedong-mao-zedong-nianpu V, May 1, 1962: 1, 2'
      - 'w.mao-zedong-zhuan V, ch. 69 n.46: 2'
      - 'via w.mao-zedong-zhuan V, ch.69 n.46: 2'
```

## J78: add on `cal.1962-05-01.china-retreat-1962`

```yaml
add:
  entry:
    id: cal.1962-05-01.china-retreat-1962
    when: May 1
    date: '1962-05-01'
    time: 1962-05-01T09:00Z
    time_zone: Asia/Shanghai
    place: peking
    thread: china-retreat-1962
    also:
    - china-mao
    follows:
    - cal.1962-05-01.china-leadership
    c: Peking, the Yinian Tang 颐年堂, 5 p.m. The Standing Committee takes up the first part of the Central Finance Group's draft report; Mao agrees to its line. Zhu De attends.
    n: '[[w.zedong-mao-zedong-nianpu]], V, May 1, 1962 (the afternoon, the Yinian Tang, the Standing Committee); [[w.zhu-de-nianpu-xinbian]], III, 1836 (Zhu De to the Yinian Tang for a meeting, 5 p.m.); [[w.mao-zedong-zhuan]], V, ch. 69 (Zhou Enlai to Mao, May 19: at the May Day Standing Committee Mao agreed to the line). Made public: [[w.xianzhi-mao-zedong-zhuan-1949]] (2003), by the text of the second edition ([[w.mao-zedong-zhuan]], V, ch. 69). The order: after [[cal.1962-05-01.china-leadership]], [[w.mao-zedong-zhuan]], V, ch. 69 (Zhou''s letter asks Mao to read the first part and then meet the Standing Committee). See [[cal.1962-05-01.china-leadership]]. Names: Mao Zedong, Zhu De.'
    tags:
    - polity:prc
    - name:mao-zedong
    - name:zhu-de
    - vis:only:prc
```

## J79: add-words on `cal.1962-05-06.china-leadership-2`

```yaml
add-words:
  id: cal.1962-05-06.china-leadership-2
  after: Peking, Xihuating.
  words: 8:15 p.m.
  item: '[[w.zhou-enlai-waijiao-huodong]], 330'
```

## J80: add-words on `cal.1962-05-22.china-leadership`

```yaml
add-words:
  id: cal.1962-05-22.china-leadership
  after: Peking, Xihuating.
  words: 6:30 p.m.
  item: '[[w.zhou-enlai-waijiao-huodong]], 331'
```

