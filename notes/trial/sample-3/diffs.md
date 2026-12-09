# sample-3: where audits A and B differ
73 differences. Each gives the reader's op as handed in (none: the reader had no such op), then A's and B's (none: that audit struck it or never made it). An audit may have made the same change under another id; look for it among the other differences before ruling.

## 1. add cal.1960-01-05.economy-2
Reader:
```yaml
add:
  entry:
    c: American motor makers built 1,349,641 more vehicles in 1959, the Chinese reports; the five companies together built 5,593,745 passenger cars, General Motors, as usual the largest, 2,555,247. AP, Detroit.
    date: '1960-01-05'
    id: cal.1960-01-05.economy-2
    n: '"美去年汽车产量增加" ("U.S. Auto Output Rose Last Year"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Check: the base of the increase of 1,349,641, which the Chinese does not give, and the total of the companies'' cars, which is for passenger cars only.'
    place: detroit
    tags:
    - polity:us
    thread: economy
    when: Jan. 5
```
A:
```yaml
add:
  entry:
    c: American motor makers built 1,349,641 more vehicles in 1959; the five companies together built 5,593,745 passenger cars, General Motors, as usual the largest, 2,555,247. AP, Detroit.
    date: '1960-01-05'
    id: cal.1960-01-05.economy-2
    n: '"美去年汽车产量增加" ("U.S. Auto Output Rose Last Year"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Check: the day; the base of the increase of 1,349,641, which the Chinese does not give.'
    place: detroit
    tags:
    - polity:us
    thread: economy
    when: By Jan. 5
```
B:
```yaml
add:
  entry:
    c: American motor makers built 1,349,641 more vehicles in 1959, the Chinese reports; the five companies together built 5,593,745 passenger cars, General Motors, as usual the largest, 2,555,247. AP, Detroit.
    date: '1960-01-05'
    id: cal.1960-01-05.economy-2
    n: '"U.S. Auto Output Rose Last Year" 《美去年汽车产量增加》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Check: the base of the increase of 1,349,641, which the Chinese does not give, and the total of the companies'' cars, which is for passenger cars only.'
    place: detroit
    tags:
    - polity:us
    thread: economy
    when: Jan. 5
```

## 2. add cal.1960-01-06.south-asia-7
Reader:
```yaml
add:
  entry:
    also:
    - china-foreign
    c: New Delhi, evening. Nehru, receiving reporters at his residence after China's 11,000-word note, says the basic position on the border is that both sides hold to their earlier stands; the note, published there on Sunday, is very long and deserves and will receive the Government's careful study; such matters must be seen in the right historical perspective. India and China now face each other directly, for the first time in over two thousand years, along a 2,600-mile border; India's border must be defended, but the matter cannot be settled in a sentence. India's independence and growth and China's rise as a military power are new facts in world affairs. *Washington Post*, Jan. 7, by its executive editor Wiggins 弗·金·维金斯.
    date: '1960-01-06'
    id: cal.1960-01-06.south-asia-7
    n: '"“纽约时报”评尼赫鲁8日谈话认为他对中印总理会谈的态度较前“缓和”" ("The New York Times, on Nehru''s Talk of the 8th, Finds His Attitude Toward a Meeting of the Chinese and Indian Premiers "Softer" Than Before"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. The words: 今晚 (at 1). Names: Nehru. Check: the author''s given names, which the Chinese prints 弗·金·维金斯.'
    place: new-delhi
    range_basis: record
    tags:
    - name:nehru-jawaharlal
    - polity:in
    - polity:prc
    thread: south-asia
    time_band: evening
    time_range:
    - 1960-01-06T13:30Z
    - 1960-01-06T16:30Z
    time_zone: Asia/Kolkata
    when: Jan. 6
```
A:
```yaml
add:
  entry:
    also:
    - china-foreign
    c: New Delhi, evening. Nehru, receiving reporters at his residence after China's 11,000-word note, says the basic position on the border is that both sides hold to their earlier stands; the note, published there on Sunday, is very long and deserves and will receive the Government's careful study; such matters must be seen in the right historical perspective. India and China now face each other directly, for the first time in over two thousand years, along a 2,600-mile border; India's border must be defended, but the matter cannot be settled in a sentence. India's independence and growth and China's rise as a military power are new facts in world affairs. *Washington Post*.
    date: '1960-01-06'
    id: cal.1960-01-06.south-asia-7
    n: '"“纽约时报”评尼赫鲁8日谈话认为他对中印总理会谈的态度较前“缓和”" ("The New York Times, on Nehru''s Talk of the 8th, Finds His Attitude Toward a Meeting of the Chinese and Indian Premiers "Softer" Than Before"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. The words: 今晚 (at 1). Names: Nehru. Check: the name of the *Post*''s writer, its executive editor, which the Chinese gives as 弗·金·维金斯.'
    place: new-delhi
    range_basis: record
    tags:
    - name:nehru-jawaharlal
    - polity:in
    - polity:prc
    thread: south-asia
    time_band: evening
    time_range:
    - 1960-01-06T13:30Z
    - 1960-01-06T16:30Z
    time_zone: Asia/Kolkata
    when: Jan. 6
```
B:
```yaml
add:
  entry:
    also:
    - china-foreign
    c: New Delhi, evening. Nehru, receiving reporters at his residence after China's 11,000-word note, says the basic position on the border is that both sides hold to their earlier stands; the note, published there on Sunday, is very long and deserves and will receive the Government's careful study; such matters must be seen in the right historical perspective. India and China now face each other directly, for the first time in over two thousand years, along a 2,600-mile border; India's border must be defended, but the matter cannot be settled in a sentence. India's independence and growth and China's rise as a military power are new facts in world affairs. *Washington Post*, Jan. 7, by its executive editor Wiggins 弗·金·维金斯.
    date: '1960-01-06'
    id: cal.1960-01-06.south-asia-7
    n: '"The New York Times, on Nehru''s Talk of the 8th, Finds His Attitude Toward a Meeting of the Chinese and Indian Premiers "Softer" Than Before" 《“纽约时报”评尼赫鲁8日谈话认为他对中印总理会谈的态度较前“缓和”》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. The words: 今晚 (at 1). Names: Nehru. Check: the author''s given names, which the Chinese prints 弗·金·维金斯.'
    place: new-delhi
    range_basis: record
    tags:
    - name:nehru-jawaharlal
    - polity:in
    - polity:prc
    thread: south-asia
    time_band: evening
    time_range:
    - 1960-01-06T13:30Z
    - 1960-01-06T16:30Z
    time_zone: Asia/Kolkata
    when: Jan. 6
```

## 3. add cal.1960-01-07.defense-5
Reader:
```yaml
add:
  entry:
    also:
    - defense-soviet-forces
    c: 'The *New York Post* prints Robert S. Allen and Paul Scott''s "Washington Report": a new intelligence report puts the Russian lead in missiles far beyond earlier estimates. The Soviet Union has fully established the reliability and accuracy of four ballistic missiles of from 1,000 to over 5,000 miles'' range and is producing them in large numbers. The Senate armaments committee and space committee under Johnson have called CIA Director Allen Dulles to question him on it. Russia, it says, built some 200 ICBMs of over 5,000 miles in 1959 and will build 500 with nuclear warheads this year; the United States built 48 Atlases last year and plans 60 this year and 10 Titans, still in testing, after the last two Cape Canaveral tests exploded on the pad. Russia made some 400 medium-range missiles in 1959, the United States some 100; Russia tests medium-range and intercontinental missiles at six a week, the United States at under three.'
    date: '1960-01-07'
    id: cal.1960-01-07.defense-5
    n: '"“纽约邮报”报道：美情报机关承认苏联在导弹方面遥遥领先" ("New York Post Reports: U.S. Intelligence Admits Soviet Far Ahead in Missiles"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-06.congress-6]]. Names: Johnson, Dulles.'
    place: washington
    tags:
    - name:johnson-lyndon-b
    - name:dulles-allen-w
    - polity:us
    - polity:ussr
    thread: defense
    when: Jan. 7
```
A:
```yaml
add:
  entry:
    also:
    - defense-soviet-forces
    c: 'The *New York Post* prints Robert S. Allen and Paul Scott''s "Washington Report": a new intelligence report puts the Russian lead in missiles far beyond earlier estimates. The Soviet Union has fully established the reliability and accuracy of four ballistic missiles of from 1,000 to over 5,000 miles'' range and is producing them in large numbers. The Senate armaments committee and space committee under Johnson have called CIA Director Allen Dulles to question him on it. Russia, it says, built some 200 ICBMs of over 5,000 miles in 1959 and will build 500 with nuclear warheads this year; the United States built 48 Atlases last year and plans 60 this year and 10 Titans, still in testing, after the last two Cape Canaveral tests exploded on the pad. Russia made some 400 medium-range missiles in 1959, the United States some 100; Russia tests medium-range and intercontinental missiles at six a week, the United States at under three.'
    date: '1960-01-07'
    id: cal.1960-01-07.defense-5
    n: '"“纽约邮报”报道：美情报机关承认苏联在导弹方面遥遥领先" ("New York Post Reports: U.S. Intelligence Admits Soviet Far Ahead in Missiles"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-06.congress-6]]. Names: Johnson, Dulles.'
    place: washington
    tags:
    - name:johnson-lyndon-b
    - name:dulles-allen-w
    - polity:us
    - polity:ussr
    thread: defense
    when: Jan. 7
```
B:
```yaml
add:
  entry:
    also:
    - defense-soviet-forces
    c: 'The *New York Post* prints Robert Allen 罗伯特·艾伦 and Paul Scott 保罗·斯科特''s "Washington Report": a new intelligence report puts the Russian lead in missiles far beyond earlier estimates. The Soviet Union has fully established the reliability and accuracy of four ballistic missiles of from 1,000 to over 5,000 miles'' range and is producing them in large numbers. The Senate armaments committee and space committee under Johnson have called CIA Director Allen Dulles to question him on it. Russia, it says, built some 200 ICBMs of over 5,000 miles in 1959 and will build 500 with nuclear warheads this year; the United States built 48 Atlases last year and plans 60 this year and 10 Titans, still in testing; the last two tests at Cape Canaveral exploded on the pad. Russia made some 400 medium-range missiles in 1959, the United States some 100; Russia tests medium-range and intercontinental missiles at six a week, the United States at under three.'
    date: '1960-01-07'
    id: cal.1960-01-07.defense-5
    n: '"New York Post Reports: U.S. Intelligence Admits Soviet Far Ahead in Missiles" 《“纽约邮报”报道：美情报机关承认苏联在导弹方面遥遥领先》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-06.congress-6]]. Names: Johnson, Dulles.'
    place: washington
    tags:
    - name:johnson-lyndon-b
    - name:dulles-allen-w
    - polity:us
    - polity:ussr
    thread: defense
    when: Jan. 7
```

## 4. add cal.1960-01-08.africa-2
Reader:
```yaml
add:
  entry:
    c: 'Nkrumah, at a mass rally of his Convention People''s Party at Accra, announces a new all-African plan against the danger of Africa being "Balkanized": consultations are to begin at once on a conference of all African parties devoted to African liberation, as his party''s central committee has decided; he does not say whether the existing All-African People''s Conference is to be dissolved. The conference''s purpose is to "forge an ideological chain" fitting Africa''s present political thought, hopes and way of life, strong enough to bind the parties in the unity for an irresistible force that will assure complete victory over colonialism and an African union. Political observers there think only parties backing his proposed United States of Africa, with a single central parliament, can attend. He tells African nationalists everywhere to stay alert to new forces of colonial rule, and denounces the imperialists, who, he says, persecute his party by beatings, prosecutions, imprisonment
      and dismissals; the speech comes on the day he lunches with Macmillan. AFP and UPI, Accra.'
    date: '1960-01-08'
    id: cal.1960-01-08.africa-2
    n: '"恩克鲁玛要求讨论“非洲合众国”计划" ("Nkrumah Calls for Discussion of the "United States of Africa" Plan"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. See [[cal.1960-01-07.africa-3]]. Names: Nkrumah, Macmillan.'
    place: accra
    tags:
    - name:nkrumah-kwame
    - name:macmillan-harold
    - polity:gh
    - polity:uk
    thread: africa
    when: Jan. 8
```
A:
```yaml
add:
  entry:
    c: 'Nkrumah, at a mass rally of his Convention People''s Party at Accra, announces a new all-African plan against the danger of Africa being "Balkanized": consultations are to begin at once on a conference of all African parties devoted to African liberation, as his party''s central committee has decided; he does not say whether the existing All-African People''s Conference is to be dissolved. The conference''s purpose is to "forge an ideological chain" fitting Africa''s present political thought, hopes and way of life, strong enough to bind the parties in the unity for an irresistible force that will assure complete victory over colonialism and an African union. Political observers there think only parties backing his proposed United States of Africa, with a single central parliament, can attend. He tells African nationalists everywhere to stay alert to new forces of colonial rule, and denounces the imperialists, who, he says, persecute his party by beatings, prosecutions, imprisonment
      and dismissals. AFP and UPI, Accra.'
    date: '1960-01-08'
    id: cal.1960-01-08.africa-2
    n: '"恩克鲁玛要求讨论“非洲合众国”计划" ("Nkrumah Calls for Discussion of the "United States of Africa" Plan"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. See [[cal.1960-01-07.africa-3]]. Names: Nkrumah.'
    place: accra
    tags:
    - name:nkrumah-kwame
    - polity:gh
    thread: africa
    when: Jan. 8
```
B:
```yaml
add:
  entry:
    c: 'Nkrumah, at a mass rally of his Convention People''s Party at Accra, announces a new all-African plan against the danger of Africa being "Balkanized": consultations are to begin at once on a conference of all African parties devoted to African liberation, as his party''s central committee has decided; he does not say whether the existing All-African People''s Conference is to be dissolved. The conference''s purpose is to "forge an ideological chain" fitting Africa''s present political thought, hopes and way of life, strong enough to bind the parties in the unity for an irresistible force that will assure complete victory over colonialism and an African union. Political observers there think only parties backing his proposed United States of Africa, with a single central parliament, can attend. He tells African nationalists to stay alert to new forces of colonial rule, and denounces the imperialists, who, he says, persecute his party by beatings, prosecutions, imprisonment and dismissals.
      AFP and UPI, Accra.'
    date: '1960-01-08'
    id: cal.1960-01-08.africa-2
    n: '"Nkrumah Calls for Discussion of the "United States of Africa" Plan" 《恩克鲁玛要求讨论“非洲合众国”计划》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. See [[cal.1960-01-07.africa-3]]. See [[cal.1960-01-08.africa-5]]. Names: Nkrumah.'
    place: accra
    tags:
    - name:nkrumah-kwame
    - polity:gh
    - polity:uk
    thread: africa
    when: Jan. 8
```

## 5. add cal.1960-01-08.africa-3
Reader:
```yaml
add:
  entry:
    c: The Council of Ministers of the Ivory Coast, under Houphouët-Boigny, adopts on Friday a draft decree of great importance establishing security forces of the Republic of the Ivory Coast, the seed of a national army, to include regular troops and gendarmes. AFP, Abidjan.
    date: '1960-01-08'
    id: cal.1960-01-08.africa-3
    n: '"象牙海岸决定建立军队" ("Ivory Coast Decides to Set Up an Army"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Names: Houphouët-Boigny.'
    place: abidjan
    tags:
    - name:houphouet-boigny-felix
    - polity:ci
    thread: africa
    when: Jan. 8
```
A:
```yaml
add:
  entry:
    c: The Council of Ministers of the Ivory Coast, under Houphouët-Boigny, adopts on Friday a draft decree of great importance establishing security forces of the Republic of the Ivory Coast, the seed of a national army, to include regular troops and gendarmes. AFP, Abidjan.
    date: '1960-01-08'
    id: cal.1960-01-08.africa-3
    n: '"象牙海岸决定建立军队" ("Ivory Coast Decides to Set Up an Army"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Names: Houphouët-Boigny.'
    place: abidjan
    tags:
    - name:houphouet-boigny-felix
    - polity:ci
    thread: africa
    when: Jan. 8
```
B:
```yaml
add:
  entry:
    c: The Council of Ministers of the Ivory Coast, under Houphouët-Boigny, adopts on Friday a draft decree of great importance establishing security forces of the Republic of the Ivory Coast, the seed of a national army, to include regular troops and gendarmes. AFP, Abidjan.
    date: '1960-01-08'
    id: cal.1960-01-08.africa-3
    n: '"Ivory Coast Decides to Set Up an Army" 《象牙海岸决定建立军队》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Names: Houphouët-Boigny.'
    place: abidjan
    tags:
    - name:houphouet-boigny-felix
    - polity:ci
    thread: africa
    when: Jan. 8
```

## 6. add cal.1960-01-08.africa-4
Reader:
(none)
A:
```yaml
add:
  entry:
    c: Nkrumah lunches with Macmillan at Accra. UPI.
    date: '1960-01-08'
    id: cal.1960-01-08.africa-4
    n: '"恩克鲁玛要求讨论“非洲合众国”计划" ("Nkrumah Calls for Discussion of the "United States of Africa" Plan"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. See [[cal.1960-01-06.africa-2]]. Names: Nkrumah, Macmillan. Check: whether the lunch is the occasion of the talks of [[cal.1960-01-08.africa]].'
    place: accra
    tags:
    - name:nkrumah-kwame
    - name:macmillan-harold
    - polity:gh
    - polity:uk
    thread: africa
    when: Jan. 8
```
B:
(none)

## 7. add cal.1960-01-08.africa-5
Reader:
(none)
A:
(none)
B:
```yaml
add:
  entry:
    c: Nkrumah lunches with Prime Minister Macmillan at Accra, the day of his rally speech. UPI, Accra.
    date: '1960-01-08'
    id: cal.1960-01-08.africa-5
    n: '"Nkrumah Calls for Discussion of the "United States of Africa" Plan" 《恩克鲁玛要求讨论“非洲合众国”计划》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. See [[cal.1960-01-06.africa-2]]. Names: Nkrumah, Macmillan.'
    place: accra
    tags:
    - name:nkrumah-kwame
    - name:macmillan-harold
    - polity:gh
    - polity:uk
    thread: africa
    when: Jan. 8
```

## 8. add cal.1960-01-08.defense-8
Reader:
```yaml
add:
  entry:
    also:
    - defense-soviet-forces
    c: 'The London *Daily Telegraph*, in an editorial, "Mutual Boasting," says it has long been known the Russians will hold a decisive lead over the Americans in long-range missiles from 1960 to 1964. From mutual fear the world''s two most powerful men boast of their peace hopes and of their incomparable power to destroy. The American leader, unlike the Soviet one, is not free of public criticism; with his successor to be chosen next fall he must avoid the charge of appeasing and neglecting NATO defense: the more he shows the peacemaker, the harder to rebut the charge of inept missile programs and false economy in the military budget, and the more he assures Americans of their strength, the less his peace hopes convince. America''s prestige and strategic standing may be badly hurt in the next nine months of political argument. Fears that the American deterrent could be destroyed by missile or atomic attack on bases will not last: the *George Washington* was taken into service last week
      and, though not usable until year''s end and with only three of her class launched, by 1964 America will far outstrip the Russians in Polaris missiles and equal them in others.'
    date: '1960-01-08'
    id: cal.1960-01-08.defense-8
    n: '"英“每日电讯报”认为：艾森豪威尔空谈和平毫无说服力" ("Britain''s Daily Telegraph Holds: Eisenhower''s Empty Talk of Peace Is Wholly Unconvincing"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Eisenhower.'
    place: london
    tags:
    - name:eisenhower-dwight-d
    - polity:uk
    - polity:us
    - polity:ussr
    thread: defense
    when: Jan. 8
```
A:
```yaml
add:
  entry:
    also:
    - defense-soviet-forces
    c: 'The London *Daily Telegraph*, in an editorial, "Mutual Boasting," says it has long been known the Russians will hold a decisive lead over the Americans in long-range missiles from 1960 to 1964. From mutual fear the world''s two most powerful men boast of their peace hopes and of their incomparable power to destroy. The American leader, unlike the Soviet one, is not free of public criticism; with his successor to be chosen next fall he must avoid the charge of appeasing and neglecting NATO defense: the more he shows the peacemaker, the harder to rebut the charge of inept missile programs and false economy in the military budget, and the more he assures Americans of their strength, the less his peace hopes convince. America''s prestige and strategic standing may be badly hurt in the next nine months of political argument. Fears that the American deterrent could be destroyed by missile or atomic attack on bases will not last: the *George Washington* was taken into service last week
      and, though not usable until year''s end and with only three of her class launched, by 1964 America will far outstrip the Russians in Polaris missiles and equal them in others.'
    date: '1960-01-08'
    id: cal.1960-01-08.defense-8
    n: '"英“每日电讯报”认为：艾森豪威尔空谈和平毫无说服力" ("Britain''s Daily Telegraph Holds: Eisenhower''s Empty Talk of Peace Is Wholly Unconvincing"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Eisenhower.'
    place: london
    tags:
    - name:eisenhower-dwight-d
    - polity:uk
    - polity:us
    - polity:ussr
    thread: defense
    when: Jan. 8
```
B:
```yaml
add:
  entry:
    also:
    - defense-soviet-forces
    c: 'The London *Daily Telegraph*, in an editorial, "Mutual Boasting," says it has long been known the Russians will hold a decisive lead over the Americans in long-range missiles from 1960 to 1964. From mutual fear the two most powerful men boast of their peace hopes and of their power to destroy. The American leader, unlike the Soviet one, is open to public criticism; with his successor to be chosen next fall, the more he shows the peacemaker, the harder to rebut charges of inept missile programs and false economy in the military budget. Fears for the American deterrent will not last: the *George Washington* was taken into service last week, and by 1964 America will far outstrip the Russians in Polaris missiles and equal them in others.'
    date: '1960-01-08'
    id: cal.1960-01-08.defense-8
    n: '"Britain''s Daily Telegraph Holds: Eisenhower''s Empty Talk of Peace Is Wholly Unconvincing" 《英“每日电讯报”认为：艾森豪威尔空谈和平毫无说服力》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Eisenhower.'
    place: london
    tags:
    - name:eisenhower-dwight-d
    - polity:uk
    - polity:us
    - polity:ussr
    thread: defense
    when: Jan. 8
```

## 9. add cal.1960-01-08.middle-east-3
Reader:
```yaml
add:
  entry:
    c: Empress Farah, for the first time, attends the ceremony for the 24th anniversary of the liberation of Iranian women. The women's movement committee adopts a resolution demanding equal rights for Iranian women under the Declaration of Human Rights. AP, Tehran.
    date: '1960-01-08'
    id: cal.1960-01-08.middle-east-3
    n: '"伊朗妇女要求享有平等权" ("Iranian Women Demand Equal Rights"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4.'
    place: tehran
    tags:
    - polity:ir
    - ok:name-untagged
    thread: middle-east
    when: Jan. 8
```
A:
```yaml
add:
  entry:
    c: Empress Farah, for the first time, attends the ceremony for the 24th anniversary of the liberation of Iranian women. The women's movement committee adopts a resolution demanding equal rights for Iranian women under the Declaration of Human Rights. AP, Tehran.
    date: '1960-01-08'
    id: cal.1960-01-08.middle-east-3
    n: '"伊朗妇女要求享有平等权" ("Iranian Women Demand Equal Rights"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4.'
    place: tehran
    tags:
    - polity:ir
    - ok:name-untagged
    thread: middle-east
    when: Jan. 8
```
B:
```yaml
add:
  entry:
    c: Empress Farah, for the first time, attends the ceremony for the 24th anniversary of the liberation of Iranian women. The women's movement committee adopts a resolution demanding equal rights for Iranian women under the Declaration of Human Rights. AP, Tehran.
    date: '1960-01-08'
    id: cal.1960-01-08.middle-east-3
    n: '"Iranian Women Demand Equal Rights" 《伊朗妇女要求享有平等权》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4.'
    place: tehran
    tags:
    - polity:ir
    - ok:name-untagged
    thread: middle-east
    when: Jan. 8
```

## 10. add cal.1960-01-09.africa-2
Reader:
```yaml
add:
  entry:
    c: Sékou Touré, secretary-general of the Democratic Party of Guinea and President of the Republic, says in his New Year broadcast that 1960 will be the year of further consolidating revolutionary consciousness and starting planned economy. He says other African states too are now investing in manpower and mobilizing women and peasants, and that they are watching how Guinea organizes its foreign trade; any agreement that removes an African state's supreme control of its own currency or army is against the people's interest and without future. AFP, Conakry.
    date: '1960-01-09'
    id: cal.1960-01-09.africa-2
    n: '"杜尔在新年广播中说：几内亚今年将实行「计划经济」" ("Touré Says in New Year Broadcast: Guinea Will Adopt "Planned Economy" This Year"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Names: Touré. Check: the day of the broadcast.'
    place: conakry
    tags:
    - name:toure-ahmed-sekou
    - polity:gn
    thread: africa
    when: By Jan. 9
```
A:
```yaml
add:
  entry:
    c: Sékou Touré, secretary-general of the Democratic Party of Guinea and President of the Republic, says in his New Year broadcast that 1960 will be the year of further consolidating revolutionary consciousness and starting planned economy. He says other African states too are now investing in manpower and mobilizing women and peasants, and that they are watching how Guinea organizes its foreign trade; any agreement that removes an African state's supreme control of its own currency or army is against the people's interest and without future. AFP, Conakry.
    date: '1960-01-09'
    id: cal.1960-01-09.africa-2
    n: '"杜尔在新年广播中说：几内亚今年将实行「计划经济」" ("Touré Says in New Year Broadcast: Guinea Will Adopt "Planned Economy" This Year"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Names: Touré. Check: the day of the broadcast.'
    place: conakry
    tags:
    - name:toure-ahmed-sekou
    - polity:gn
    thread: africa
    when: By Jan. 9
```
B:
```yaml
add:
  entry:
    c: Sékou Touré, secretary-general of the Democratic Party of Guinea and President of the Republic, says in his New Year broadcast that 1960 will be the year of further consolidating revolutionary consciousness and starting planned economy. He says other African states too are now investing in manpower and mobilizing women and peasants, and that they are watching how Guinea organizes its foreign trade; any agreement that removes an African state's supreme control of its own currency or army is against the people's interest and without future. AFP, Conakry.
    date: '1960-01-09'
    id: cal.1960-01-09.africa-2
    n: '"Touré Says in New Year Broadcast: Guinea Will Adopt "Planned Economy" This Year" 《杜尔在新年广播中说：几内亚今年将实行「计划经济」》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Names: Touré. Check: the day of the broadcast.'
    place: conakry
    tags:
    - name:toure-ahmed-sekou
    - polity:gn
    thread: africa
    when: By Jan. 9
```

## 11. add cal.1960-01-09.cambodia
Reader:
(none)
A:
```yaml
add:
  entry:
    also:
    - yugoslavia
    c: Sihanouk 西哈努克 writes in the weekly *Nationalist* 民族主义 that Tito has lately told him the giants of the two blocs, once reconciled, may join hands "to the harm of small states"; Yugoslavia does not believe a reconciliation of the great powers will bring happiness to weak, neutral and nationalist states. He holds Tito's fear not without sense, since the giants' armies still press states that will not obey; nationalist states like Cambodia must unite the large and small states of Asia, Africa, Europe and Latin America in their own defense, so ties with the UAR and Yugoslavia are "very important." Of Asia he says quarrels spring first from border or territorial disputes, second from differences of ideology, third from white men working behind some Asian states for their own interests; the old powers' basic policy is still "divide and rule"; some Asian states, forgetting their own suffering, now imitate the old imperialists. Xinhua.
    date: '1960-01-09'
    id: cal.1960-01-09.cambodia
    n: '"西哈努克宣传同南、阿发展关系“非常重要”" ("Sihanouk Says Developing Relations With Yugoslavia and the UAR Is "Very Important""), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Names: Sihanouk, Tito. Check: the day of the article, the Chinese putting it ''yesterday'' to a dispatch of the 10th.'
    place: phnom-penh
    tags:
    - name:norodom-sihanouk
    - name:tito-josip-broz
    - polity:kh
    - polity:yu
    - polity:uar
    thread: cambodia
    when: Jan. 9
```
B:
(none)

## 12. add cal.1960-01-09.cambodia-2
Reader:
(none)
A:
(none)
B:
```yaml
add:
  entry:
    also:
    - yugoslavia
    - china-foreign
    c: Sihanouk 西哈努克 writes in the weekly *Nationalist* 民族主义 that Tito has lately told him the giants of the two blocs, once reconciled, may join hands "to the harm of small states"; Yugoslavia does not believe a reconciliation of the great powers will bring happiness to weak, neutral and nationalist states. He holds Tito's fear not without sense, since the giants' armies still press states that will not obey; nationalist states like Cambodia must unite the large and small states of Asia, Africa, Europe and Latin America in their own defense, so ties with the UAR and Yugoslavia are "very important." Of Asia he says quarrels spring first from border or territorial disputes, second from differences of ideology, third from white men working behind some Asian states for their own interests; the old powers' basic policy is still "divide and rule"; some Asian states, forgetting their own suffering, now imitate the old imperialists. Xinhua.
    date: '1960-01-09'
    id: cal.1960-01-09.cambodia-2
    n: '"Sihanouk Says Developing Relations With Yugoslavia and the UAR Is "Very Important"" 《西哈努克宣传同南、阿发展关系“非常重要”》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Names: Sihanouk, Tito. Check: the day of the article, which the Chinese puts "yesterday" under a dispatch of the 10th.'
    place: phnom-penh
    tags:
    - name:norodom-sihanouk
    - name:tito-josip-broz
    - polity:kh
    - polity:yu
    - polity:uar
    thread: cambodia
    when: Jan. 9
```

## 13. add cal.1960-01-09.congo
Reader:
```yaml
add:
  entry:
    c: Eight Congolese leaders of the alliance of African nationalist parties arrive at Brussels for the round table to open in January; Kasa-Vubu is in Paris. The delegation's head, Kalonji 卡隆吉, says on landing that its position is that fixed by the Kisangani congress of December, immediate independence for the Congo on a federal basis. AFP, Brussels.
    date: '1960-01-09'
    id: cal.1960-01-09.congo
    n: '"刚果民族主义政党领袖要求刚果在联邦基础上立即独立" ("Congolese Nationalist Party Leaders Demand Immediate Independence for the Congo on a Federal Basis"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Names: Kasa-Vubu. Check: the name of the delegation''s head, which the Chinese gives as 卡隆吉; the alliance''s name, given as 非洲民族主义政党联盟.'
    place: brussels
    tags:
    - name:kasavubu-joseph
    - polity:zr
    - polity:be
    thread: congo
    when: Jan. 9
```
A:
```yaml
add:
  entry:
    c: Eight Congolese leaders of the alliance of African nationalist parties arrive at Brussels for the round table to open in January; Kasa-Vubu is in Paris. The delegation's head, Kalonji 卡隆吉, says on landing that its position is that fixed by the Kisantu congress of December, immediate independence for the Congo on a federal basis. AFP, Brussels.
    date: '1960-01-09'
    id: cal.1960-01-09.congo
    n: '"刚果民族主义政党领袖要求刚果在联邦基础上立即独立" ("Congolese Nationalist Party Leaders Demand Immediate Independence for the Congo on a Federal Basis"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Names: Kasa-Vubu. Check: the name of the delegation''s head, which the Chinese gives as 卡隆吉; the alliance''s name, given as 非洲民族主义政党联盟.'
    place: brussels
    tags:
    - name:kasavubu-joseph
    - polity:zr
    - polity:be
    thread: congo
    when: Jan. 9
```
B:
```yaml
add:
  entry:
    c: Eight Congolese leaders of the alliance of African nationalist parties arrive at Brussels for the round table to open in January; Kasa-Vubu is in Paris. The delegation's head, Kalonji 卡隆吉, says on landing that its position is that fixed by the Kisantu congress of December, immediate independence for the Congo on a federal basis. AFP, Brussels.
    date: '1960-01-09'
    id: cal.1960-01-09.congo
    n: '"Congolese Nationalist Party Leaders Demand Immediate Independence for the Congo on a Federal Basis" 《刚果民族主义政党领袖要求刚果在联邦基础上立即独立》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Names: Kasa-Vubu, Kalonji. Check: the name of the delegation''s head, which the Chinese gives as 卡隆吉; the alliance''s name, given as 非洲民族主义政党联盟.'
    place: brussels
    tags:
    - name:kasavubu-joseph
    - polity:zr
    - polity:be
    - name:kalonji-albert
    thread: congo
    when: Jan. 9
```

## 14. add cal.1960-01-10.africa-2
Reader:
```yaml
add:
  entry:
    c: Dahomey is to hold the first international conference of experts on the education of women in tropical Africa (primary, secondary and technical), at Cotonou from May 24 to June 2, with delegates from most tropical African countries and from the United Nations, WHO and the ILO. AFP, Cotonou.
    date: '1960-01-10'
    id: cal.1960-01-10.africa-2
    n: '"达荷美将举行国际会议研究非洲妇女教育问题" ("Dahomey to Hold International Conference on African Women''s Education"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Check: the day of the announcement.'
    place: cotonou
    tags:
    - polity:dy
    - polity:un
    thread: africa
    when: Jan. 10
```
A:
```yaml
add:
  entry:
    c: Dahomey is to hold the first international conference of experts on the education of women in tropical Africa (primary, secondary and technical), at Cotonou from May 24 to June 2, with delegates from most tropical African countries and from the United Nations, WHO and the ILO. AFP, Cotonou.
    date: '1960-01-10'
    id: cal.1960-01-10.africa-2
    n: '"达荷美将举行国际会议研究非洲妇女教育问题" ("Dahomey to Hold International Conference on African Women''s Education"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Check: the day.'
    place: cotonou
    tags:
    - polity:dy
    - polity:un
    thread: africa
    when: By Jan. 10
```
B:
```yaml
add:
  entry:
    c: Dahomey is to hold the first international conference of experts on the education of women in tropical Africa (primary, secondary and technical), at Cotonou from May 24 to June 2, with delegates from most tropical African countries and from the United Nations, WHO and the ILO. AFP, Cotonou.
    date: '1960-01-10'
    id: cal.1960-01-10.africa-2
    n: '"Dahomey to Hold International Conference on African Women''s Education" 《达荷美将举行国际会议研究非洲妇女教育问题》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Check: the day of the announcement.'
    place: cotonou
    tags:
    - polity:dy
    - polity:un
    thread: africa
    when: Jan. 10
```

## 15. add cal.1960-01-10.africa-3
Reader:
```yaml
add:
  entry:
    c: Mboya, the Kenyan nationalist leader, tells reporters on Sunday night that the African elected members will demand full independence for Kenya in 1960 at the coming London constitutional conference. He speaks after he and the well-known American Negro lawyer Marshall, a leader of the NAACP, who is to be the African members' special adviser at the London conference, have been barred by the authorities from attending a private political meeting near Nairobi. AP, Nairobi.
    date: '1960-01-10'
    id: cal.1960-01-10.africa-3
    n: '"姆博亚对记者说：怯尼亚将要求今年完全独立" ("Mboya Tells Reporters: Kenya Will Demand Full Independence This Year"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. The words: 星期天晚间 (at 4). Names: Marshall. Check: that Marshall is Thurgood Marshall, whom the Chinese calls only ''the well-known American Negro lawyer Marshall''; and the spelling of Mboya, given as 姆博亚.'
    place: nairobi
    range_basis: record
    tags:
    - name:marshall-thurgood
    - polity:ke
    - polity:us
    - polity:uk
    thread: africa
    time_band: evening
    time_range:
    - 1960-01-10T16:00Z
    - 1960-01-10T19:00Z
    time_zone: Africa/Nairobi
    when: Jan. 10
```
A:
```yaml
add:
  entry:
    c: Mboya, the Kenyan nationalist leader, tells reporters on Sunday night that the African elected members will demand full independence for Kenya in 1960 at the coming London constitutional conference. He speaks after he and Marshall have been barred from a political meeting. AP, Nairobi.
    date: '1960-01-10'
    follows:
    - cal.1960-01-10.africa-4
    id: cal.1960-01-10.africa-3
    n: '"姆博亚对记者说：怯尼亚将要求今年完全独立" ("Mboya Tells Reporters: Kenya Will Demand Full Independence This Year"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. The words: 星期天晚间 (at 4). See [[cal.1960-01-10.africa-4]]. Names: Marshall. Check: that Marshall is Thurgood Marshall, whom the Chinese calls only ''the well-known American Negro lawyer Marshall''.'
    place: nairobi
    range_basis: record
    tags:
    - name:marshall-thurgood
    - polity:ke
    - polity:us
    - polity:uk
    thread: africa
    time_band: evening
    time_range:
    - 1960-01-10T16:00Z
    - 1960-01-10T19:00Z
    time_zone: Africa/Nairobi
    when: Jan. 10
```
B:
```yaml
add:
  entry:
    c: Mboya, the Kenyan nationalist leader, tells reporters on Sunday night that the African elected members will demand full independence for Kenya in 1960 at the coming London constitutional conference. AP, Nairobi.
    date: '1960-01-10'
    id: cal.1960-01-10.africa-3
    n: '"Mboya Tells Reporters: Kenya Will Demand Full Independence This Year" 《姆博亚对记者说：怯尼亚将要求今年完全独立》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. The words: 星期天晚间 (at 4). See [[cal.1960-01-10.africa-5]]. Check: the spelling of Mboya, given as 姆博亚.'
    place: nairobi
    range_basis: record
    tags:
    - polity:ke
    - polity:us
    - polity:uk
    thread: africa
    time_band: evening
    time_range:
    - 1960-01-10T16:00Z
    - 1960-01-10T19:00Z
    time_zone: Africa/Nairobi
    when: Jan. 10
```

## 16. add cal.1960-01-10.africa-4
Reader:
(none)
A:
```yaml
add:
  entry:
    c: The Kenya authorities bar Mboya, the Kenyan nationalist leader, and Marshall, the well-known American Negro lawyer and NAACP leader who is to be the African elected members' special adviser at the London constitutional conference, from a private political meeting near Nairobi. AP, Nairobi.
    date: '1960-01-10'
    id: cal.1960-01-10.africa-4
    n: '"姆博亚对记者说：怯尼亚将要求今年完全独立" ("Mboya Tells Reporters: Kenya Will Demand Full Independence This Year"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Names: Marshall. Check: the day; that Marshall is Thurgood Marshall, whom the Chinese calls only ''the well-known American Negro lawyer Marshall''.'
    place: nairobi
    tags:
    - name:marshall-thurgood
    - polity:ke
    - polity:uk
    - polity:us
    thread: africa
    when: By Jan. 10
```
B:
(none)

## 17. add cal.1960-01-10.africa-5
Reader:
(none)
A:
(none)
B:
```yaml
add:
  entry:
    c: The Kenya authorities bar Mboya, the Kenyan nationalist leader, and Marshall, the American lawyer and NAACP leader who is to be the African members' special adviser at the London constitutional conference, from attending a private political meeting near Nairobi. AP, Nairobi.
    date: '1960-01-10'
    id: cal.1960-01-10.africa-5
    n: '"Mboya Tells Reporters: Kenya Will Demand Full Independence This Year" 《姆博亚对记者说：怯尼亚将要求今年完全独立》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Names: Marshall. Check: that Marshall is Thurgood Marshall, whom the Chinese calls only "the well-known American Negro lawyer Marshall"; the day, which the Chinese gives only as before Sunday night.'
    place: nairobi
    tags:
    - name:marshall-thurgood
    - polity:ke
    - polity:uk
    - polity:us
    thread: africa
    when: Jan. 10
```

## 18. add cal.1960-01-10.burma
Reader:
```yaml
add:
  entry:
    also:
    - south-asia
    c: A delegation of seven Indian journalists, invited by the Psychological Warfare Directorate of the Burmese Defense Services, arrives at Rangoon by air for about two weeks in Burma. Xinhua, Rangoon.
    date: '1960-01-10'
    id: cal.1960-01-10.burma
    n: '"印新闻工作者代表团访缅" ("Indian Journalists'' Delegation Visits Burma"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4.'
    place: rangoon
    tags:
    - polity:in
    - polity:bu
    thread: burma
    when: Jan. 10
```
A:
```yaml
add:
  entry:
    also:
    - south-asia
    c: A delegation of seven Indian journalists, invited by the Psychological Warfare Directorate of the Burmese Defense Services, arrives at Rangoon by air for about two weeks in Burma. Xinhua, Rangoon.
    date: '1960-01-10'
    id: cal.1960-01-10.burma
    n: '"印新闻工作者代表团访缅" ("Indian Journalists'' Delegation Visits Burma"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4.'
    place: rangoon
    tags:
    - polity:in
    - polity:bu
    thread: burma
    when: Jan. 10
```
B:
```yaml
add:
  entry:
    also:
    - south-asia
    c: A delegation of seven Indian journalists, invited by the Psychological Warfare Directorate of the Burmese Defense Services, arrives at Rangoon by air for about two weeks in Burma. Xinhua, Rangoon.
    date: '1960-01-10'
    id: cal.1960-01-10.burma
    n: '"Indian Journalists'' Delegation Visits Burma" 《印新闻工作者代表团访缅》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4.'
    place: rangoon
    tags:
    - polity:in
    - polity:bu
    thread: burma
    when: Jan. 10
```

## 19. add cal.1960-01-10.congress
Reader:
```yaml
add:
  entry:
    also:
    - europe-and-the-alliance
    - foreign-aid
    c: 'Six members of the House Foreign Affairs Committee, headed by Kelly of New York, report on a trip through Europe last year that the Soviet bloc, Communist China included, may judge this the time for a military adventure, since the risk that America will react is at a minimum while the Presidential campaign draws attention: the President "should make it plain before the campaign begins that domestic political considerations will not stop us from meeting our international obligations." They are uneasy at Europe''s "relaxed atmosphere," and call for renewed anti-Communist education and for caution in trade with the Soviet bloc; they ask Western Europe, now recovered, and perhaps Japan, to bear more of the burden of aid to underdeveloped countries. On the U.S. Information Agency they find the work in Britain too broad; the American Houses in sixteen German cities the most successful, to be set up in every country; the exchange programs to be centralized; broadcasts to the Soviet peoples
      to be in the local languages, not Russian; the libraries sound; and military relations with local communities satisfactory. Bowles of Connecticut adds a statement: the nation is "timid, hesitant, self-doubting," and "tired and pessimistic" before Soviet economic competition. AP, Washington, Sunday; DPA, USIS, Reuters.'
    date: '1960-01-10'
    id: cal.1960-01-10.congress
    n: '"美众院外委会西欧调查小组提出报告" ("House Foreign Affairs Committee''s West Europe Study Group Submits Report"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Kelly, Bowles. Check: the members'' given names, which the Chinese does not give ("Kelly of New York"), and the date of the DPA and USIS pieces, which are of the 11th.'
    place: washington
    tags:
    - name:kelly-edna-f
    - name:bowles-chester
    - polity:us
    - polity:ussr
    - polity:prc
    thread: congress
    when: Jan. 10
```
A:
```yaml
add:
  entry:
    also:
    - europe-and-the-alliance
    - foreign-aid
    c: 'Six members of the House Foreign Affairs Committee, headed by Kelly of New York, report on a trip through Europe last year that the Soviet bloc, Communist China included, may judge this the time for a military adventure, since the risk that America will react is at a minimum while the Presidential campaign draws attention: the President "should make it plain before the campaign begins that domestic political considerations will not stop us from meeting our international obligations." They are uneasy at Europe''s "relaxed atmosphere," and call for renewed anti-Communist education and for caution in trade with the Soviet bloc; they ask Western Europe, now recovered, and perhaps Japan, to bear more of the burden of aid to underdeveloped countries. On the U.S. Information Agency they find the work in Britain too broad; the American Houses in sixteen German cities the most successful, to be set up in every country; the exchange programs to be centralized; broadcasts to the Soviet peoples
      to be in the local languages, not Russian; the libraries sound; and military relations with local communities satisfactory. Bowles of Connecticut adds a statement: the nation is "timid, hesitant, self-doubting," and "tired and pessimistic" before Soviet economic competition. AP, Washington, Sunday; DPA, USIS, Reuters.'
    date: '1960-01-10'
    id: cal.1960-01-10.congress
    n: '"美众院外委会西欧调查小组提出报告" ("House Foreign Affairs Committee''s West Europe Study Group Submits Report"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Kelly, Bowles. Check: the members'' given names, which the Chinese does not give ("Kelly of New York"), and the date of the DPA and USIS pieces, which are of the 11th.'
    place: washington
    tags:
    - name:kelly-edna-f
    - name:bowles-chester
    - polity:us
    - polity:ussr
    - polity:prc
    thread: congress
    when: Jan. 10
```
B:
```yaml
add:
  entry:
    also:
    - europe-and-the-alliance
    - foreign-aid
    c: 'Six members of the House Foreign Affairs Committee, headed by Kelly of New York, report on a trip through Europe last year: the Soviet bloc, Communist China included, may judge this a good time for a military adventure, with America''s attention on the Presidential campaign; the President "should make it plain before the campaign begins that domestic political considerations will not stop us from meeting our international obligations." They are uneasy at Europe''s "relaxed atmosphere" and ask for renewed anti-Communist education, caution in trade with the bloc, and a larger share of aid to poorer countries from Western Europe and perhaps Japan. On the U.S. Information Agency: American Houses, as in sixteen German cities, in every country; exchange programs centralized; broadcasts to the Soviet peoples in local languages, not Russian. Bowles of Connecticut adds that the nation is "timid, hesitant, self-doubting." AP, Washington, Sunday; DPA, USIS, Reuters.'
    date: '1960-01-10'
    id: cal.1960-01-10.congress
    n: '"House Foreign Affairs Committee''s West Europe Study Group Submits Report" 《美众院外委会西欧调查小组提出报告》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Kelly, Bowles. Check: the members'' given names, which the Chinese does not give ("Kelly of New York"), and the date of the DPA and USIS pieces, which are of the 11th.'
    place: washington
    tags:
    - name:kelly-edna-f
    - name:bowles-chester
    - polity:us
    - polity:ussr
    - polity:prc
    thread: congress
    when: Jan. 10
```

## 20. add cal.1960-01-10.south-asia-8
Reader:
```yaml
add:
  entry:
    c: 'UPI, New Delhi: a senior Indian official holds that no strong opposition can exist while Nehru is in power, and that the Congress, much criticized, will keep its hold on Indian politics. Nehru''s standing, it says, was at its lowest in mid-1959, after his timid policy on the Tibetan revolt and his plan for 200,000 farm cooperatives; Chinese activity on the northern border changed that, and the votes of confidence were large. Indira Gandhi led the Congress in 1959 and proved a shrewd anti-Communist; this year Sanjiva Reddy 桑伊伐·雷迪, 48, Chief Minister of Mysore, is to become its president. The Communist Party remains the strongest opposition though its prestige has suffered badly; the new right-wing Swatantra Party, hoped to hit Nehru''s socialist policies, has made little progress, since China, not the economy, is the first issue.'
    date: '1960-01-10'
    id: cal.1960-01-10.south-asia-8
    n: '"合众国际社谈印度政党情况" ("UPI on Indian Political Parties"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Names: Nehru, Indira Gandhi. Check: the office given Reddy, Mysore''s Chief Minister in the Chinese, and the party''s name, which the Chinese gives as 自由党.'
    place: new-delhi
    tags:
    - name:nehru-jawaharlal
    - name:gandhi-indira
    - polity:in
    thread: south-asia
    when: Jan. 10
```
A:
```yaml
add:
  entry:
    c: 'UPI, New Delhi: a senior Indian official holds that no strong opposition can exist while Nehru is in power, and that the Congress, much criticized, will keep its hold on Indian politics. Nehru''s standing, it says, was at its lowest in mid-1959, after his timid policy on the Tibetan revolt and his plan for 200,000 farm cooperatives; Chinese activity on the northern border changed that, and the votes of confidence were large. Indira Gandhi led the Congress in 1959 and proved a shrewd anti-Communist; this year Sanjiva Reddy 桑伊伐·雷迪, 48, Chief Minister of Mysore, is to become its president. The Communist Party remains the strongest opposition though its prestige has suffered badly; the new right-wing Swatantra Party, hoped to hit Nehru''s socialist policies, has made little progress, since China, not the economy, is the first issue.'
    date: '1960-01-10'
    id: cal.1960-01-10.south-asia-8
    n: '"合众国际社谈印度政党情况" ("UPI on Indian Political Parties"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Names: Nehru, Indira Gandhi. Check: the office given Reddy, Mysore''s Chief Minister in the Chinese, and the party''s name, which the Chinese gives as 自由党.'
    place: new-delhi
    tags:
    - name:nehru-jawaharlal
    - name:gandhi-indira
    - polity:in
    thread: south-asia
    when: Jan. 10
```
B:
```yaml
add:
  entry:
    c: 'UPI, New Delhi: a senior Indian official holds that no strong opposition can exist while Nehru is in power, and that the Congress, much criticized, will keep its hold on Indian politics. Nehru''s standing, it says, was at its lowest in mid-1959, after his timid policy on the Tibetan revolt and his plan for 200,000 farm cooperatives; Chinese activity on the northern border changed that, and the votes of confidence were large. Indira Gandhi led the Congress in 1959 and proved a shrewd anti-Communist; this year Sanjiva Reddy 桑伊伐·雷迪, 48, Chief Minister of Mysore, is to become its president. The Communist Party remains the strongest opposition though its prestige has suffered badly; the new right-wing Swatantra Party, hoped to hit Nehru''s socialist policies, has made little progress, since China, not the economy, is the first issue.'
    date: '1960-01-10'
    id: cal.1960-01-10.south-asia-8
    n: '"UPI on Indian Political Parties" 《合众国际社谈印度政党情况》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Names: Nehru, Indira Gandhi. Check: the office given Reddy, Mysore''s Chief Minister in the Chinese, and the party''s name, which the Chinese gives as 自由党.'
    place: new-delhi
    tags:
    - name:nehru-jawaharlal
    - name:gandhi-indira
    - polity:in
    thread: south-asia
    when: Jan. 10
```

## 21. add cal.1960-01-10.trade
Reader:
```yaml
add:
  entry:
    also:
    - japan
    - africa
    c: Japan's senior diplomats in Africa open a three-day conference in London on Sunday to draw up a new plan for Japanese trade with the awakening continent; the Foreign Ministry calls it an exchange of views among officials of Japan's missions in the African territories on recent developments, with Africa largely to come to independence from Western rule and trade chances never so great. AP, London.
    date: '1960-01-10'
    id: cal.1960-01-10.trade
    n: '"日本驻非洲外交官在伦敦开会策划发动贸易攻势积极打入非洲" ("Japanese Diplomats in Africa Meet in London to Plan a Trade Offensive and Press Into Africa"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Check: the day, which the AP gives as ''Sunday'' under a dispatch of the 8th.'
    place: london
    tags:
    - polity:jp
    thread: trade
    when: Jan. 10
```
A:
```yaml
add:
  entry:
    also:
    - japan
    - africa
    c: Japan's senior diplomats in Africa open a three-day conference in London to draw up a new plan for Japanese trade with the awakening continent; the Foreign Ministry calls it an exchange of views among officials of Japan's missions in the African territories on recent developments, with Africa largely to come to independence from Western rule and trade chances never so great. AP, London.
    date: '1960-01-10'
    id: cal.1960-01-10.trade
    n: '"日本驻非洲外交官在伦敦开会策划发动贸易攻势积极打入非洲" ("Japanese Diplomats in Africa Meet in London to Plan a Trade Offensive and Press Into Africa"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4.'
    place: london
    tags:
    - polity:jp
    thread: trade
    when: Jan. 10
```
B:
```yaml
add:
  entry:
    also:
    - japan
    - africa
    c: Japan's senior diplomats in Africa open a three-day conference in London on Sunday to draw up a new plan for Japanese trade with the awakening continent; the Foreign Ministry calls it an exchange of views among officials of Japan's missions in the African territories on recent developments, with Africa largely to come to independence from Western rule and trade chances never so great. AP, London.
    date: '1960-01-10'
    id: cal.1960-01-10.trade
    n: '"Japanese Diplomats in Africa Meet in London to Plan a Trade Offensive and Press Into Africa" 《日本驻非洲外交官在伦敦开会策划发动贸易攻势积极打入非洲》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Check: the day, which the AP gives as ''Sunday'' under a dispatch of the 8th.'
    place: london
    tags:
    - polity:jp
    thread: trade
    when: Jan. 10
```

## 22. add cal.1960-01-11.africa-2
Reader:
```yaml
add:
  entry:
    also:
    - united-nations
    c: Lodge, the U.S. permanent representative at the United Nations, tells a press conference that the African peoples demand progress and want help through the United Nations, not from individual states. He has just returned from Cameroon, Libya and Senegal. Multilateral aid programs, he says, cannot be mixed with programs with political aims, above all at a time when Communist penetration is found throughout Africa. AFP, United Nations.
    date: '1960-01-11'
    id: cal.1960-01-11.africa-2
    n: '"为使美国资本进一步侵入非洲洛奇鼓吹利用联合国的旗号" ("To Open Africa Further to American Capital, Lodge Urges Use of the UN Flag"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Names: Lodge. Check: the countries Lodge visited; the Chinese gives 利比亚, Libya, where Liberia may be meant.'
    place: new-york-city
    tags:
    - name:lodge-henry-cabot
    - polity:us
    - polity:un
    thread: africa
    when: Jan. 11
```
A:
```yaml
add:
  entry:
    also:
    - united-nations
    c: Lodge, the U.S. permanent representative at the United Nations, tells a press conference that the African peoples demand progress and want help through the United Nations, not from individual states. He has just returned from Cameroon, Libya and Senegal. Multilateral aid programs, he says, cannot be mixed with programs with political aims, above all at a time when Communist penetration is found throughout Africa. AFP, United Nations.
    date: '1960-01-11'
    id: cal.1960-01-11.africa-2
    n: '"为使美国资本进一步侵入非洲洛奇鼓吹利用联合国的旗号" ("To Open Africa Further to American Capital, Lodge Urges Use of the UN Flag"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Names: Lodge. Check: the countries Lodge visited; the Chinese gives 利比亚, Libya, where Liberia may be meant.'
    place: new-york-city
    tags:
    - name:lodge-henry-cabot
    - polity:us
    - polity:un
    thread: africa
    when: Jan. 11
```
B:
```yaml
add:
  entry:
    also:
    - united-nations
    c: Lodge, the U.S. permanent representative at the United Nations, tells a press conference that the African peoples demand progress and want help through the United Nations, not from individual states. He has just returned from Cameroon, Libya and Senegal. Multilateral aid programs, he says, cannot be mixed with programs with political aims, above all at a time when Communist penetration is found throughout Africa. AFP, United Nations.
    date: '1960-01-11'
    id: cal.1960-01-11.africa-2
    n: '"To Open Africa Further to American Capital, Lodge Urges Use of the UN Flag" 《为使美国资本进一步侵入非洲洛奇鼓吹利用联合国的旗号》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Names: Lodge. Check: the countries Lodge visited; the Chinese gives 利比亚, Libya, where Liberia may be meant.'
    place: new-york-city
    tags:
    - name:lodge-henry-cabot
    - polity:us
    - polity:un
    thread: africa
    when: Jan. 11
```

## 23. add cal.1960-01-11.china-foreign-10
Reader:
```yaml
add:
  entry:
    also:
    - defense
    c: The Nationalist Defense Ministry says guns at Xiamen 厦门 fired 99 rounds at the Quemoy (Jinmen 金门) islands between 8:30 a.m. and 8:30 p.m. CNA, Taipei.
    date: '1960-01-11'
    id: cal.1960-01-11.china-foreign-10
    n: '"蒋帮说：11日我曾炮击金门" ("Chiang''s Gang Says: On the 11th We Shelled Jinmen"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. The words: 上午八时三十分至下午八时三十分 (at 1). The time is the start of the twelve hours.'
    place: quemoy
    tags:
    - polity:roc
    - polity:prc
    thread: china-foreign
    time: 1960-01-11T00:30Z
    time_zone: Asia/Taipei
    when: Jan. 11
```
A:
```yaml
add:
  entry:
    also:
    - defense
    c: The Nationalist Defense Ministry says guns at Xiamen 厦门 fired 99 rounds at the Quemoy (Jinmen 金门) islands between 8:30 a.m. and 8:30 p.m. CNA, Taipei.
    date: '1960-01-11'
    id: cal.1960-01-11.china-foreign-10
    n: '"蒋帮说：11日我曾炮击金门" ("Chiang''s Gang Says: On the 11th We Shelled Jinmen"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. The words: 上午八时三十分至下午八时三十分 (at 1). The time is the start of the twelve hours.'
    place: quemoy
    tags:
    - polity:roc
    - polity:prc
    thread: china-foreign
    time: 1960-01-11T00:30Z
    time_zone: Asia/Taipei
    when: Jan. 11
```
B:
```yaml
add:
  entry:
    also:
    - defense
    c: The Nationalist Defense Ministry says guns at Xiamen 厦门 fired 99 rounds at the Quemoy (Jinmen 金门) islands between 8:30 a.m. and 8:30 p.m. CNA, Taipei.
    date: '1960-01-11'
    id: cal.1960-01-11.china-foreign-10
    n: '"Chiang''s Gang Says: On the 11th We Shelled Jinmen" 《蒋帮说：11日我曾炮击金门》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. The words: 上午八时三十分至下午八时三十分 (at 1).'
    place: quemoy
    range_basis: record
    tags:
    - polity:roc
    - polity:prc
    thread: china-foreign
    time_range:
    - 1960-01-11T00:30Z
    - 1960-01-11T12:30Z
    time_zone: Asia/Taipei
    when: Jan. 11
```

## 24. add cal.1960-01-11.china-foreign-11
Reader:
```yaml
add:
  entry:
    also:
    - defense
    c: Brucker, the Secretary of the Army, in talks with Chiang Kai-shek 蒋介石, again assures the Nationalist Government of continued American support. He visits the U.S. Taiwan Defense Command and the Nationalist Defense Ministry for briefings. AFP, Taipei.
    date: '1960-01-11'
    id: cal.1960-01-11.china-foreign-11
    n: '"美陆军部长同蒋介石会谈" ("U.S. Secretary of the Army Holds Talks With Chiang Kai-shek"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. See [[cal.1960-01-10.china-foreign-8]]. Names: Brucker, Chiang.'
    place: taipei
    tags:
    - name:brucker-wilber-m
    - name:chiang-kai-shek
    - polity:us
    - polity:roc
    thread: china-foreign
    when: Jan. 11
```
A:
```yaml
add:
  entry:
    also:
    - defense
    c: Brucker, the Secretary of the Army, in talks with Chiang Kai-shek 蒋介石, again assures the Nationalist Government of continued American support. He visits the U.S. Taiwan Defense Command and the Nationalist Defense Ministry for briefings. AFP, Taipei.
    date: '1960-01-11'
    id: cal.1960-01-11.china-foreign-11
    n: '"美陆军部长同蒋介石会谈" ("U.S. Secretary of the Army Holds Talks With Chiang Kai-shek"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. See [[cal.1960-01-10.china-foreign-8]]. Names: Brucker, Chiang.'
    place: taipei
    tags:
    - name:brucker-wilber-m
    - name:chiang-kai-shek
    - polity:us
    - polity:roc
    thread: china-foreign
    when: Jan. 11
```
B:
```yaml
add:
  entry:
    also:
    - defense
    c: Brucker, the Secretary of the Army, in talks with Chiang Kai-shek 蒋介石, again assures the Nationalist Government of continued American support. He visits the U.S. Taiwan Defense Command and the Nationalist Defense Ministry for briefings. AFP, Taipei.
    date: '1960-01-11'
    id: cal.1960-01-11.china-foreign-11
    n: '"U.S. Secretary of the Army Holds Talks With Chiang Kai-shek" 《美陆军部长同蒋介石会谈》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. See [[cal.1960-01-10.china-foreign-8]]. Names: Brucker, Chiang.'
    place: taipei
    tags:
    - name:brucker-wilber-m
    - name:chiang-kai-shek
    - polity:us
    - polity:roc
    thread: china-foreign
    when: Jan. 11
```

## 25. add cal.1960-01-11.china-foreign-12
Reader:
```yaml
add:
  entry:
    also:
    - defense
    c: Brucker and his wife attend a dinner Chiang Kai-shek 蒋介石 gives for them, in the evening. AFP, Taipei.
    date: '1960-01-11'
    follows:
    - cal.1960-01-11.china-foreign-11
    id: cal.1960-01-11.china-foreign-12
    n: '"美陆军部长同蒋介石会谈" ("U.S. Secretary of the Army Holds Talks With Chiang Kai-shek"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. The words: 今天晚上 (at 1). See [[cal.1960-01-10.china-foreign-8]]. See [[cal.1960-01-11.china-foreign-11]]. Names: Brucker, Chiang.'
    place: taipei
    range_basis: record
    tags:
    - name:brucker-wilber-m
    - name:chiang-kai-shek
    - polity:us
    - polity:roc
    thread: china-foreign
    time_band: evening
    time_range:
    - 1960-01-11T11:00Z
    - 1960-01-11T14:00Z
    time_zone: Asia/Taipei
    when: Jan. 11
```
A:
```yaml
add:
  entry:
    also:
    - defense
    c: Brucker and his wife attend a dinner Chiang Kai-shek 蒋介石 gives for them, in the evening. AFP, Taipei.
    date: '1960-01-11'
    follows:
    - cal.1960-01-11.china-foreign-11
    id: cal.1960-01-11.china-foreign-12
    n: '"美陆军部长同蒋介石会谈" ("U.S. Secretary of the Army Holds Talks With Chiang Kai-shek"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. The words: 今天晚上 (at 1). See [[cal.1960-01-10.china-foreign-8]]. See [[cal.1960-01-11.china-foreign-11]]. Names: Brucker, Chiang.'
    place: taipei
    range_basis: record
    tags:
    - name:brucker-wilber-m
    - name:chiang-kai-shek
    - polity:us
    - polity:roc
    thread: china-foreign
    time_band: evening
    time_range:
    - 1960-01-11T11:00Z
    - 1960-01-11T14:00Z
    time_zone: Asia/Taipei
    when: Jan. 11
```
B:
```yaml
add:
  entry:
    also:
    - defense
    c: Brucker and his wife attend a dinner Chiang Kai-shek 蒋介石 gives for them, in the evening. AFP, Taipei.
    date: '1960-01-11'
    follows:
    - cal.1960-01-11.china-foreign-11
    id: cal.1960-01-11.china-foreign-12
    n: '"U.S. Secretary of the Army Holds Talks With Chiang Kai-shek" 《美陆军部长同蒋介石会谈》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. The words: 今天晚上 (at 1). See [[cal.1960-01-10.china-foreign-8]]. See [[cal.1960-01-11.china-foreign-11]]. Names: Brucker, Chiang.'
    place: taipei
    range_basis: record
    tags:
    - name:brucker-wilber-m
    - name:chiang-kai-shek
    - polity:us
    - polity:roc
    thread: china-foreign
    time_band: evening
    time_range:
    - 1960-01-11T11:00Z
    - 1960-01-11T14:00Z
    time_zone: Asia/Taipei
    when: Jan. 11
```

## 26. add cal.1960-01-11.china-foreign-13
Reader:
```yaml
add:
  entry:
    also:
    - defense
    c: The semi-official English-language *China Daily* 中国日报 of Taipei says, of Brucker, that while the Western world seems caught up in an atmosphere of peaceful settlement, if not appeasement, his stern warning to the Communists to keep quiet is held timely and effective. AFP.
    date: '1960-01-11'
    id: cal.1960-01-11.china-foreign-13
    n: '"美陆军部长同蒋介石会谈" ("U.S. Secretary of the Army Holds Talks With Chiang Kai-shek"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. See [[cal.1960-01-10.china-foreign-8]]. Names: Brucker. Check: the day, and the paper''s English name, which the Chinese gives as 中国日报.'
    place: taipei
    tags:
    - name:brucker-wilber-m
    - polity:us
    - polity:roc
    thread: china-foreign
    when: By Jan. 11
```
A:
```yaml
add:
  entry:
    also:
    - defense
    c: The semi-official English-language *China Daily* 中国日报 of Taipei says, of Brucker, that while the Western world seems caught up in an atmosphere of peaceful settlement, if not appeasement, his stern warning to the Communists to keep quiet is held timely and effective. AFP.
    date: '1960-01-11'
    id: cal.1960-01-11.china-foreign-13
    n: '"美陆军部长同蒋介石会谈" ("U.S. Secretary of the Army Holds Talks With Chiang Kai-shek"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. See [[cal.1960-01-10.china-foreign-8]]. Names: Brucker. Check: the day, and the paper''s English name, which the Chinese gives as 中国日报.'
    place: taipei
    tags:
    - name:brucker-wilber-m
    - polity:us
    - polity:roc
    thread: china-foreign
    when: By Jan. 11
```
B:
```yaml
add:
  entry:
    also:
    - defense
    c: The semi-official English-language *China Daily* 中国日报 says, of Brucker, that while the Western world seems caught up in an atmosphere of peaceful settlement, if not appeasement, his stern warning to the Communists to keep quiet is held timely and effective. AFP.
    date: '1960-01-11'
    id: cal.1960-01-11.china-foreign-13
    n: '"U.S. Secretary of the Army Holds Talks With Chiang Kai-shek" 《美陆军部长同蒋介石会谈》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. See [[cal.1960-01-10.china-foreign-8]]. Names: Brucker. Check: the day, and the paper''s English name, which the Chinese gives as 中国日报.'
    place: taipei
    tags:
    - name:brucker-wilber-m
    - polity:us
    - polity:roc
    thread: china-foreign
    when: By Jan. 11
```

## 27. add cal.1960-01-11.europe-and-the-alliance-britain
Reader:
```yaml
add:
  entry:
    also:
    - berlin-and-vienna
    c: 'British officials recall that British policy differs from the view Adenauer has voiced: the Western proposals made at Geneva are still on the table and have not been withdrawn. Reuters, London.'
    date: '1960-01-11'
    id: cal.1960-01-11.europe-and-the-alliance-britain
    n: '"英国官方人士说：英国西德对西柏林问题观点不同" ("British Officials Say: Britain and West Germany Differ on West Berlin"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Adenauer.'
    place: london
    tags:
    - name:adenauer-konrad
    - polity:uk
    - polity:de
    thread: europe-and-the-alliance-britain
    when: Jan. 11
```
A:
```yaml
add:
  entry:
    also:
    - berlin-and-vienna
    c: 'British officials recall that British policy differs from the view Adenauer has voiced: the Western proposals made at Geneva are still on the table and have not been withdrawn. Reuters, London.'
    date: '1960-01-11'
    id: cal.1960-01-11.europe-and-the-alliance-britain
    n: '"英国官方人士说：英国西德对西柏林问题观点不同" ("British Officials Say: Britain and West Germany Differ on West Berlin"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Adenauer.'
    place: london
    tags:
    - name:adenauer-konrad
    - polity:uk
    - polity:de
    thread: europe-and-the-alliance-britain
    when: Jan. 11
```
B:
```yaml
add:
  entry:
    also:
    - berlin-and-vienna
    c: 'British officials recall that British policy differs from the view Adenauer has voiced: the Western proposals made at Geneva are still on the table and have not been withdrawn. Reuters, London.'
    date: '1960-01-11'
    id: cal.1960-01-11.europe-and-the-alliance-britain
    n: '"British Officials Say: Britain and West Germany Differ on West Berlin" 《英国官方人士说：英国西德对西柏林问题观点不同》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Adenauer.'
    place: london
    tags:
    - name:adenauer-konrad
    - polity:uk
    - polity:de
    thread: europe-and-the-alliance-britain
    when: Jan. 11
```

## 28. add cal.1960-01-11.europe-and-the-alliance-britain-2
Reader:
(none)
A:
```yaml
add:
  entry:
    also:
    - china-foreign
    c: '*Newsweek*''s issue of Jan. 18, in its "Periscope" column, reports from London that Prime Minister Macmillan may visit Peking 北京 and talk with Mao Zedong 毛泽东; he will take it up with the Commonwealth prime ministers at the conference in London in May, but no action is to come until after the American election. AP, New York.'
    date: '1960-01-11'
    id: cal.1960-01-11.europe-and-the-alliance-britain-2
    n: '"美「新闻周刊」传麦克米伦想访问我国" ("American Newsweek Reports Macmillan Wants to Visit Our Country"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Macmillan, Mao.'
    place: new-york-city
    tags:
    - name:macmillan-harold
    - name:mao-zedong
    - polity:uk
    - polity:prc
    thread: europe-and-the-alliance-britain
    when: Jan. 11
```
B:
(none)

## 29. add cal.1960-01-11.europe-and-the-alliance-britain-91
Reader:
(none)
A:
(none)
B:
```yaml
add:
  entry:
    also:
    - china-foreign
    c: '*Newsweek*''s issue of Jan. 18, in its "Periscope" column, reports from London that Prime Minister Macmillan may visit Peking 北京 and talk with Mao Zedong 毛泽东; he will take it up with the Commonwealth prime ministers at the conference in London in May, but no action is to come until after the American election. AP, New York.'
    date: '1960-01-11'
    id: cal.1960-01-11.europe-and-the-alliance-britain-91
    n: '"American Newsweek Reports Macmillan Wants to Visit Our Country" 《美「新闻周刊」传麦克米伦想访问我国》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Macmillan, Mao. The words: 星期一 (at 3).'
    place: new-york-city
    tags:
    - name:macmillan-harold
    - name:mao-zedong
    - polity:uk
    - polity:prc
    - ok:fields-time
    thread: europe-and-the-alliance-britain
    when: Jan. 11
```

## 30. add cal.1960-01-11.indonesia-5
Reader:
```yaml
add:
  entry:
    also:
    - china-foreign
    c: The Jakarta paper *Indonesian Torch* 印度尼西亚火炬报 says in an editorial that Subandrio begins his West Java inspection today and will gather material not only to see the facts but to answer Chen Yi 陈毅's letter and to show Peking 北京 that its protests and charges have no basis, which can only hinder a friendly settlement; with a party of Indonesian and foreign newspapermen he will be stronger against his Peking counterpart. The paper says the Government, and its Foreign Minister above all, has held firm on the ban on alien retailers, with no compromise or concession.
    date: '1960-01-11'
    id: cal.1960-01-11.indonesia-5
    n: '"印尼报纸透露苏班德里约“视察”目的在于搜集材料为印尼排华辩解" ("Indonesian Paper Reveals Subandrio''s "Inspection" Aims at Gathering Material to Defend Indonesia''s Anti-Chinese Measures"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. See [[cal.1960-01-08.indonesia-5]]. Names: Subandrio, Chen Yi. Check: the paper''s name, which the Chinese gives as 印度尼西亚火炬报.'
    place: jakarta
    tags:
    - name:subandrio
    - name:chen-yi
    - polity:id
    - polity:prc
    thread: indonesia
    when: Jan. 11
```
A:
```yaml
add:
  entry:
    also:
    - china-foreign
    c: The Jakarta paper *Indonesian Torch* 印度尼西亚火炬报 says in an editorial that Subandrio begins his West Java inspection today and will gather material not only to see the facts but to answer Chen Yi 陈毅's letter and to show Peking 北京 that its protests and charges have no basis, which can only hinder a friendly settlement; with a party of Indonesian and foreign newspapermen he will be stronger against his Peking counterpart. The paper says the Government, and its Foreign Minister above all, has held firm on the ban on alien retailers, with no compromise or concession.
    date: '1960-01-11'
    id: cal.1960-01-11.indonesia-5
    n: '"印尼报纸透露苏班德里约“视察”目的在于搜集材料为印尼排华辩解" ("Indonesian Paper Reveals Subandrio''s "Inspection" Aims at Gathering Material to Defend Indonesia''s Anti-Chinese Measures"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. See [[cal.1960-01-08.indonesia-5]]. Names: Subandrio, Chen Yi. Check: the paper''s name, which the Chinese gives as 印度尼西亚火炬报.'
    place: jakarta
    tags:
    - name:subandrio
    - name:chen-yi
    - polity:id
    - polity:prc
    thread: indonesia
    when: Jan. 11
```
B:
```yaml
add:
  entry:
    also:
    - china-foreign
    c: The Jakarta paper *Indonesia Torch* 印度尼西亚火炬报 says in an editorial that Subandrio begins his West Java inspection today and will gather material not only to see the facts but to answer Chen Yi 陈毅's letter and to show Peking 北京 that its protests and charges have no basis, which can only hinder a friendly settlement; with a party of Indonesian and foreign newspapermen he will be stronger against his Peking counterpart. The paper says the Government, and its Foreign Minister above all, has held firm on the ban on alien retailers, with no compromise or concession.
    date: '1960-01-11'
    id: cal.1960-01-11.indonesia-5
    n: '"Indonesian Paper Reveals Subandrio''s "Inspection" Aims at Gathering Material to Defend Indonesia''s Anti-Chinese Measures" 《印尼报纸透露苏班德里约“视察”目的在于搜集材料为印尼排华辩解》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. See [[cal.1960-01-08.indonesia-5]]. Names: Subandrio, Chen Yi. Check: the paper''s name, which the Chinese gives as 印度尼西亚火炬报.'
    place: jakarta
    tags:
    - name:subandrio
    - name:chen-yi
    - polity:id
    - polity:prc
    thread: indonesia
    when: Jan. 11
```

## 31. add cal.1960-01-11.indonesia-6
Reader:
```yaml
add:
  entry:
    c: 'Three mass organizations send the Cabinet and its ministers protest telegrams and letters against the surge in prices and the Government''s decision to raise the prices of petrol and kerosene and electricity rates: the Indonesian Women''s Movement Association''s central committee, the Indonesian railway workers'' union''s central committee, and the Indonesian electricity and gas workers'' union. Antara; Xinhua.'
    date: '1960-01-11'
    id: cal.1960-01-11.indonesia-6
    n: '"印尼群众团体抗议政府抬高物价" ("Indonesian Mass Organizations Protest Government''s Price Rises"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Check: the day, which the Chinese gives only as ''recently''; the organizations'' names, which are given in Chinese.'
    place: jakarta
    tags:
    - polity:id
    thread: indonesia
    when: By Jan. 11
```
A:
```yaml
add:
  entry:
    c: 'Three mass organizations send the Cabinet and its ministers protest telegrams and letters against the surge in prices and the Government''s decision to raise the prices of petrol and kerosene and electricity rates: the Indonesian Women''s Movement Association''s central committee, the Indonesian railway workers'' union''s central committee, and the Indonesian electricity and gas workers'' union. Antara; Xinhua.'
    date: '1960-01-11'
    id: cal.1960-01-11.indonesia-6
    n: '"印尼群众团体抗议政府抬高物价" ("Indonesian Mass Organizations Protest Government''s Price Rises"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Check: the day, which the Chinese gives only as ''recently''; the organizations'' names, which are given in Chinese.'
    place: jakarta
    tags:
    - polity:id
    thread: indonesia
    when: By Jan. 11
```
B:
```yaml
add:
  entry:
    c: 'Three mass organizations send the Cabinet and its ministers protest telegrams and letters against the surge in prices and the Government''s decision to raise the prices of petrol and kerosene and electricity rates: the Indonesian Women''s Movement Association''s central committee, the Indonesian railway workers'' union''s central committee, and the Indonesian electricity and gas workers'' union. Antara; Xinhua.'
    date: '1960-01-11'
    id: cal.1960-01-11.indonesia-6
    n: '"Indonesian Mass Organizations Protest Government''s Price Rises" 《印尼群众团体抗议政府抬高物价》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Check: the day, which the Chinese gives only as ''recently''; the organizations'' names, which are given in Chinese.'
    place: jakarta
    tags:
    - polity:id
    thread: indonesia
    when: By Jan. 11
```

## 32. add cal.1960-01-11.italy
Reader:
```yaml
add:
  entry:
    also:
    - soviet-union
    c: The Quirinal Palace confirms that Gronchi will leave for Moscow on Feb. 5. AFP, Rome.
    date: '1960-01-11'
    id: cal.1960-01-11.italy
    n: '"格隆基下月访苏" ("Gronchi to Visit the Soviet Union Next Month"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. See [[cal.1960-01-09.soviet-union-16]]. Names: Gronchi.'
    place: rome
    tags:
    - name:gronchi-giovanni
    - polity:it
    - polity:ussr
    thread: italy
    when: Jan. 11
```
A:
```yaml
add:
  entry:
    also:
    - soviet-union
    c: The Quirinal Palace confirms that Gronchi will leave for Moscow on Feb. 5. AFP, Rome.
    date: '1960-01-11'
    id: cal.1960-01-11.italy
    n: '"格隆基下月访苏" ("Gronchi to Visit the Soviet Union Next Month"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. See [[cal.1960-01-09.soviet-union-16]]. Names: Gronchi.'
    place: rome
    tags:
    - name:gronchi-giovanni
    - polity:it
    - polity:ussr
    thread: italy
    when: Jan. 11
```
B:
```yaml
add:
  entry:
    also:
    - soviet-union
    c: The Quirinal Palace confirms that Gronchi will leave for Moscow on Feb. 5. AFP, Rome.
    date: '1960-01-11'
    id: cal.1960-01-11.italy
    n: '"Gronchi to Visit the Soviet Union Next Month" 《格隆基下月访苏》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. See [[cal.1960-01-09.soviet-union-16]]. Names: Gronchi.'
    place: rome
    tags:
    - name:gronchi-giovanni
    - polity:it
    - polity:ussr
    thread: italy
    when: Jan. 11
```

## 33. add cal.1960-01-11.japan-4
Reader:
(none)
A:
```yaml
add:
  entry:
    also:
    - trade
    - africa
    c: Foreign Ministry experts say at Tokyo that the survey of the African market is nearing a decisive stage; a year of exploring trips through Africa by businessmen and officials led to the London conference, whose chief aim is to study more exports of manufactures to Africa and to prepare Japan's part in its economic growth, shipbuilding and mining there; a mission of experts will go to Ghana and Nigeria right after it. AFP, Tokyo.
    date: '1960-01-11'
    id: cal.1960-01-11.japan-4
    n: '"日本驻非洲外交官在伦敦开会策划发动贸易攻势积极打入非洲" ("Japanese Diplomats in Africa Meet in London to Plan a Trade Offensive and Press Into Africa"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. See [[cal.1960-01-10.trade]].'
    place: tokyo
    tags:
    - polity:jp
    - polity:gh
    - polity:ng
    thread: japan
    when: Jan. 11
```
B:
(none)

## 34. add cal.1960-01-11.japan-91
Reader:
(none)
A:
(none)
B:
```yaml
add:
  entry:
    also:
    - africa
    - trade
    c: Foreign Ministry experts say at Tokyo that Japan's survey of the African market is nearing a decisive stage, and that a mission of experts will go to Ghana and Nigeria right after the London conference of Japan's diplomats in Africa. AFP, Tokyo.
    date: '1960-01-11'
    id: cal.1960-01-11.japan-91
    n: '"Japanese Diplomats in Africa Meet in London to Plan a Trade Offensive and Press Into Africa" 《日本驻非洲外交官在伦敦开会策划发动贸易攻势积极打入非洲》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4.'
    place: tokyo
    tags:
    - polity:jp
    - polity:gh
    - polity:ng
    thread: japan
    when: Jan. 11
```

## 35. add cal.1960-01-11.middle-east-2
Reader:
```yaml
add:
  entry:
    also:
    - middle-east-syria
    c: 'The Baghdad evening paper *Public Opinion* 舆论报 prints a letter from Syria''s former chief of staff, Bizri 比兹里, to Mahdawi 马赫达维, president of the special military court: he will not come to Iraq now as a political refugee, and prefers to wait, so as not to give Nasser and his agents in Iraq another pretext to accuse Iraq. He congratulates Mahdawi and the court on their success against imperialism and its agents; calls Cairo''s rulers fascists led by imperialism and Nasser the second great traitor of Arab history; and urges a national front in Iraq, the arming of the whole people, and open denunciation of imperialist plots; an organized people, he writes, can defend Iraq and its leader and stop the "hangmen" planning to kill Qasim. Xinhua.'
    date: '1960-01-11'
    id: cal.1960-01-11.middle-east-2
    n: '"叙利亚前总参谋长致函马赫达维" ("Former Syrian Chief of Staff Writes to Mahdawi"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Names: Nasser. Check: the day of the letter; the spelling of the names, which the Chinese gives as 比兹里, 马赫达维 and 卡塞姆.'
    place: baghdad
    tags:
    - name:nasser-gamal-abdel
    - polity:sy
    - polity:iq
    - polity:uar
    thread: middle-east
    when: By Jan. 11
```
A:
```yaml
add:
  entry:
    also:
    - middle-east-syria
    c: 'The Baghdad evening paper *Public Opinion* 舆论报 prints a letter from Syria''s former chief of staff, Bizri 比兹里, to Mahdawi 马赫达维, president of the special military court: he will not come to Iraq now as a political refugee, and prefers to wait, so as not to give Nasser and his agents in Iraq another pretext to accuse Iraq. He congratulates Mahdawi and the court on their success against imperialism and its agents; calls Cairo''s rulers fascists led by imperialism and Nasser the second great traitor of Arab history; and urges a national front in Iraq, the arming of the whole people, and open denunciation of imperialist plots; an organized people, he writes, can defend Iraq and its leader and stop the "hangmen" planning to kill Qasim. Xinhua.'
    date: '1960-01-11'
    id: cal.1960-01-11.middle-east-2
    n: '"叙利亚前总参谋长致函马赫达维" ("Former Syrian Chief of Staff Writes to Mahdawi"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Names: Nasser. Check: the day of the letter; the spelling of the names, which the Chinese gives as 比兹里, 马赫达维 and 卡塞姆.'
    place: baghdad
    tags:
    - name:nasser-gamal-abdel
    - polity:sy
    - polity:iq
    - polity:uar
    thread: middle-east
    when: By Jan. 11
```
B:
```yaml
add:
  entry:
    also:
    - middle-east-syria
    c: 'The Baghdad evening paper *Public Opinion* 舆论报 prints a letter from Syria''s former chief of staff, Bizri 比兹里, to Mahdawi 马赫达维, president of the special military court: he will not come to Iraq now as a political refugee, and prefers to wait, so as not to give Nasser and his agents in Iraq another pretext to accuse Iraq. He congratulates Mahdawi and the court on their success against imperialism and its agents; calls Cairo''s rulers fascists led by imperialism and Nasser the second great traitor of Arab history; and urges a national front in Iraq, the arming of the whole people, and open denunciation of imperialist plots; an organized people, he writes, can defend Iraq and its leader and stop the "hangmen" planning to kill Qasim. Xinhua.'
    date: '1960-01-11'
    id: cal.1960-01-11.middle-east-2
    n: '"Former Syrian Chief of Staff Writes to Mahdawi" 《叙利亚前总参谋长致函马赫达维》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Names: Nasser. Check: the day of the letter; the spelling of the names, which the Chinese gives as 比兹里, 马赫达维 and 卡塞姆.'
    place: baghdad
    tags:
    - name:nasser-gamal-abdel
    - polity:sy
    - polity:iq
    - polity:uar
    thread: middle-east
    when: By Jan. 11
```

## 36. add cal.1960-01-11.middle-east-3
Reader:
```yaml
add:
  entry:
    c: The Interior Ministry has set up a committee to study applications to form political parties, the weekly *Progress* 进步周刊 reports; it is expected to finish next week and give the Ministry its recommendations. Xinhua, Baghdad.
    date: '1960-01-11'
    id: cal.1960-01-11.middle-east-3
    n: '"伊成立研究政党申请机构" ("Iraq Sets Up Body to Study Party Applications"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Check: the day the committee was set up.'
    place: baghdad
    tags:
    - polity:iq
    thread: middle-east
    when: Jan. 11
```
A:
```yaml
add:
  entry:
    c: The Interior Ministry has set up a committee to study applications to form political parties, the weekly *Progress* 进步周刊 reports; it is expected to finish next week and give the Ministry its recommendations. Xinhua, Baghdad.
    date: '1960-01-11'
    id: cal.1960-01-11.middle-east-3
    n: '"伊成立研究政党申请机构" ("Iraq Sets Up Body to Study Party Applications"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. The words: 今晚 (at 4), of the weekly''s report. Check: the day.'
    place: baghdad
    tags:
    - polity:iq
    - ok:fields-time
    thread: middle-east
    when: By Jan. 11
```
B:
```yaml
add:
  entry:
    c: The Interior Ministry has set up a committee to study applications to form political parties, the weekly *Progress* 进步周刊 reports; it is expected to finish next week and give the Ministry its recommendations. Xinhua, Baghdad.
    date: '1960-01-11'
    id: cal.1960-01-11.middle-east-3
    n: '"Iraq Sets Up Body to Study Party Applications" 《伊成立研究政党申请机构》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. Check: the day the committee was set up.'
    place: baghdad
    tags:
    - polity:iq
    thread: middle-east
    when: Jan. 11
```

## 37. add cal.1960-01-11.soviet-union-10
Reader:
(none)
A:
```yaml
add:
  entry:
    also:
    - congress
    c: 'Mansfield, answering Case in the Senate: the Soviet setting aside of a test area in the Pacific, some 27,000 square miles, is arbitrary, "irresponsible and provocative": no prior consultation with the nations whose interests are involved; an area near other nations'' islands set apart and the world told to stay out; no ships or planes to patrol it; fishing and shipping not considered; the Arctic open instead; not "in the spirit of Camp David." American tests came after attempts at international control, near American territories, patrolled, with damage paid for. He asks that such matters be settled beforehand, by a special meeting of the United Nations if need be, or put high on the summit''s agenda, and for international rules on testing nuclear devices and missiles on the high seas. Case, yielded to, says Truman''s statement prompted his remarks, and that the State Department told him that morning the Russians propose what the United States did.'
    date: '1960-01-11'
    follows:
    - cal.1960-01-11.soviet-union-8
    id: cal.1960-01-11.soviet-union-10
    n: '"Rocket Tests in the Pacific," [106 Cong. Rec. 214–15](https://www.govinfo.gov/content/pkg/GPO-CRECB-1960-pt1/pdf/GPO-CRECB-1960-pt1-3-1.pdf#page=27) (1960). See [[cal.1960-01-10.soviet-union]]. Names: Mansfield, Case, Truman.'
    place: washington
    tags:
    - name:mansfield-mike
    - name:case-francis-h
    - name:truman-harry-s
    - polity:us
    - polity:ussr
    - ok:fields-time
    thread: soviet-union
    when: Jan. 11
```
B:
(none)

## 38. add cal.1960-01-11.soviet-union-4
Reader:
```yaml
add:
  entry:
    also:
    - south-asia
    - indonesia
    - china-moscow
    c: 'AP, Hong Kong: Khrushchev will go in his favorite role of peacemaker but has little chance to close the rift between Peking on one side and New Delhi and Jakarta on the other; the three governments have made their positions plain in recent weeks and any retreat means loss of face. In both capitals he will be pressed to play the honored guest and friend at Communist China''s expense. A senior diplomat there calls his evidently sudden decision to visit Indonesia "typical of the clever Soviet leader''s high skill." If, as some experts there think, he goes to help his ally out of a corner, he takes a large risk, for India and Indonesia have shown they will not bow to China''s harshness and a rough defense of Peking would go against him. Whatever he does he will do in the name of world peace and détente, and even that tells against China.'
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-4
    n: '"美联社妄评赫鲁晓夫将出国访问" ("AP Idly Comments on Khrushchev''s Coming Trip Abroad"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Names: Khrushchev.'
    place: hong-kong
    tags:
    - name:khrushchev-nikita-s
    - polity:ussr
    - polity:in
    - polity:id
    - polity:prc
    thread: soviet-union
    when: Jan. 11
```
A:
```yaml
add:
  entry:
    also:
    - south-asia
    - indonesia
    - china-moscow
    c: 'AP, Hong Kong: Khrushchev will go in his favorite role of peacemaker but has little chance to close the rift between Peking on one side and New Delhi and Jakarta on the other; the three governments have made their positions plain in recent weeks and any retreat means loss of face. In both capitals he will be pressed to play the honored guest and friend at Communist China''s expense. A senior diplomat there calls his evidently sudden decision to visit Indonesia "typical of the clever Soviet leader''s high skill." If, as some experts there think, he goes to help his ally out of a corner, he takes a large risk, for India and Indonesia have shown they will not bow to China''s harshness and a rough defense of Peking would go against him. Whatever he does he will do in the name of world peace and détente, and even that tells against China.'
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-4
    n: '"美联社妄评赫鲁晓夫将出国访问" ("AP Idly Comments on Khrushchev''s Coming Trip Abroad"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Names: Khrushchev.'
    place: hong-kong
    tags:
    - name:khrushchev-nikita-s
    - polity:ussr
    - polity:in
    - polity:id
    - polity:prc
    thread: soviet-union
    when: Jan. 11
```
B:
```yaml
add:
  entry:
    also:
    - south-asia
    - indonesia
    - china-moscow
    c: 'AP, Hong Kong: Khrushchev will go in his favorite role of peacemaker but has little chance to close the rift between Peking on one side and New Delhi and Jakarta on the other; the three governments have made their positions plain and any retreat means loss of face. In both capitals he will be pressed to play the honored guest and friend at Communist China''s expense. A senior diplomat there calls his evidently sudden decision to visit Indonesia "typical of the clever Soviet leader''s high skill." Whatever he does he will do in the name of world peace and détente.'
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-4
    n: '"AP Idly Comments on Khrushchev''s Coming Trip Abroad" 《美联社妄评赫鲁晓夫将出国访问》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Names: Khrushchev.'
    place: hong-kong
    tags:
    - name:khrushchev-nikita-s
    - polity:ussr
    - polity:in
    - polity:id
    - polity:prc
    thread: soviet-union
    when: Jan. 11
```

## 39. add cal.1960-01-11.soviet-union-5
Reader:
```yaml
add:
  entry:
    also:
    - south-asia
    c: The independent *Times of India*, in a report from Moscow, says India has invited Mrs. Khrushchev to come to Delhi next month with her husband and to rest at an Indian hill station while he is in Indonesia. Reuters, New Delhi.
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-5
    n: '"美联社妄评赫鲁晓夫将出国访问" ("AP Idly Comments on Khrushchev''s Coming Trip Abroad"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Names: Khrushchev. Check: the day of the report; whether the invitation is Mrs. Khrushchev''s alone or the Government''s.'
    place: new-delhi
    tags:
    - name:khrushchev-nikita-s
    - polity:ussr
    - polity:in
    thread: soviet-union
    when: Jan. 11
```
A:
```yaml
add:
  entry:
    also:
    - south-asia
    c: The independent *Times of India*, in a report from Moscow, says India has invited Mrs. Khrushchev to come to Delhi next month with her husband and to rest at an Indian hill station while he is in Indonesia. Reuters, New Delhi.
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-5
    n: '"美联社妄评赫鲁晓夫将出国访问" ("AP Idly Comments on Khrushchev''s Coming Trip Abroad"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Names: Khrushchev. Check: whether the invitation is Mrs. Khrushchev''s alone or the Government''s.'
    place: new-delhi
    tags:
    - name:khrushchev-nikita-s
    - polity:ussr
    - polity:in
    thread: soviet-union
    when: Jan. 11
```
B:
```yaml
add:
  entry:
    also:
    - south-asia
    c: The independent *Times of India*, in a report from Moscow, says India has invited Mrs. Khrushchev to come to Delhi next month with her husband and to rest at an Indian hill station while he is in Indonesia. Reuters, New Delhi.
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-5
    n: '"AP Idly Comments on Khrushchev''s Coming Trip Abroad" 《美联社妄评赫鲁晓夫将出国访问》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Names: Khrushchev. Check: the day of the report; whether the invitation is Mrs. Khrushchev''s alone or the Government''s.'
    place: new-delhi
    tags:
    - name:khrushchev-nikita-s
    - polity:ussr
    - polity:in
    thread: soviet-union
    when: Jan. 11
```

## 40. add cal.1960-01-11.soviet-union-6
Reader:
```yaml
add:
  entry:
    also:
    - congress
    c: State Department press officer White tells reporters the Department is studying Mansfield's telegram "very carefully." USIS, Washington.
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-6
    n: '"美国人士承认苏联有权在太平洋试验火箭议员凯斯说“抗议”也不能提高美国的“威信”" ("American Figures Admit Soviet Has the Right to Test Rockets in the Pacific; Senator Case Says "Protest" Cannot Raise America''s "Prestige""), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-10.soviet-union]]. Names: White, Mansfield.'
    place: washington
    tags:
    - name:white-lincoln-p
    - name:mansfield-mike
    - polity:us
    - polity:ussr
    thread: soviet-union
    when: Jan. 11
```
A:
```yaml
add:
  entry:
    also:
    - congress
    c: State Department press officer White tells reporters the Department is studying Mansfield's telegram "very carefully." USIS, Washington.
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-6
    n: '"美国人士承认苏联有权在太平洋试验火箭议员凯斯说“抗议”也不能提高美国的“威信”" ("American Figures Admit Soviet Has the Right to Test Rockets in the Pacific; Senator Case Says "Protest" Cannot Raise America''s "Prestige""), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-10.soviet-union]]. Names: White, Mansfield.'
    place: washington
    tags:
    - name:white-lincoln-p
    - name:mansfield-mike
    - polity:us
    - polity:ussr
    thread: soviet-union
    when: Jan. 11
```
B:
```yaml
add:
  entry:
    also:
    - congress
    c: State Department press officer White tells reporters the Department is studying Mansfield's telegram "very carefully." USIS, Washington.
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-6
    n: '"American Figures Admit Soviet Has the Right to Test Rockets in the Pacific; Senator Case Says "Protest" Cannot Raise America''s "Prestige"" 《美国人士承认苏联有权在太平洋试验火箭议员凯斯说“抗议”也不能提高美国的“威信”》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-10.soviet-union]]. Names: White, Mansfield.'
    place: washington
    tags:
    - name:white-lincoln-p
    - name:mansfield-mike
    - polity:us
    - polity:ussr
    thread: soviet-union
    when: Jan. 11
```

## 41. add cal.1960-01-11.soviet-union-7
Reader:
```yaml
add:
  entry:
    also:
    - congress
    c: Officials say the United States is unlikely to protest the Soviet plan to test rockets in the central Pacific. People in the State Department hold that the Soviet Union has the right to test new weapons and make scientific experiments on the high seas, so long as it takes adequate safety precautions. Reuters, Washington.
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-7
    n: '"美国人士承认苏联有权在太平洋试验火箭议员凯斯说“抗议”也不能提高美国的“威信”" ("American Figures Admit Soviet Has the Right to Test Rockets in the Pacific; Senator Case Says "Protest" Cannot Raise America''s "Prestige""), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-10.soviet-union]].'
    place: washington
    tags:
    - polity:us
    - polity:ussr
    thread: soviet-union
    when: Jan. 11
```
A:
```yaml
add:
  entry:
    also:
    - congress
    c: Officials say the United States is unlikely to protest the Soviet plan to test rockets in the central Pacific. People in the State Department hold that the Soviet Union has the right to test new weapons and make scientific experiments on the high seas, so long as it takes adequate safety precautions. Reuters, Washington.
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-7
    n: '"美国人士承认苏联有权在太平洋试验火箭议员凯斯说“抗议”也不能提高美国的“威信”" ("American Figures Admit Soviet Has the Right to Test Rockets in the Pacific; Senator Case Says "Protest" Cannot Raise America''s "Prestige""), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-10.soviet-union]].'
    place: washington
    tags:
    - polity:us
    - polity:ussr
    thread: soviet-union
    when: Jan. 11
```
B:
```yaml
add:
  entry:
    also:
    - congress
    c: Officials say the United States is unlikely to protest the Soviet plan to test rockets in the central Pacific. People in the State Department hold that the Soviet Union has the right to test new weapons and make scientific experiments on the high seas, so long as it takes adequate safety precautions. Reuters, Washington.
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-7
    n: '"American Figures Admit Soviet Has the Right to Test Rockets in the Pacific; Senator Case Says "Protest" Cannot Raise America''s "Prestige"" 《美国人士承认苏联有权在太平洋试验火箭议员凯斯说“抗议”也不能提高美国的“威信”》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-10.soviet-union]].'
    place: washington
    tags:
    - polity:us
    - polity:ussr
    thread: soviet-union
    when: Jan. 11
```

## 42. add cal.1960-01-11.soviet-union-8
Reader:
```yaml
add:
  entry:
    also:
    - congress
    c: Mansfield's call for a formal American protest against the Soviet missile tests in the Pacific is sharply criticized by Republican and Democratic members of Congress. Senator Case tells the Senate that a protest to Russia over missile tests in the quiet reaches of the Pacific cannot raise America's standing in world opinion, "because we have done the same"; "even when the Japanese protested we claimed we had the right." AFP, Washington.
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-8
    n: '"美国人士承认苏联有权在太平洋试验火箭议员凯斯说“抗议”也不能提高美国的“威信”" ("American Figures Admit Soviet Has the Right to Test Rockets in the Pacific; Senator Case Says "Protest" Cannot Raise America''s "Prestige""), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-10.soviet-union]]. Names: Mansfield, Case. Check: the senator''s given names, which the Chinese does not give ("Case").'
    place: washington
    tags:
    - name:mansfield-mike
    - name:case-clifford-p
    - polity:us
    - polity:ussr
    thread: soviet-union
    when: Jan. 11
```
A:
```yaml
add:
  entry:
    also:
    - congress
    c: 'Mansfield''s call for a formal protest against the Soviet missile tests in the Pacific is sharply criticized by Republican and Democratic members of Congress, AFP reports. Case of South Dakota, in the Senate: "we shall not improve our position in world opinion by protesting to the Russians against their making rocket tests over lonely spaces in the Pacific while we do the same thing"; what the Russians propose is what the United States has done and asserted its right to do "even when the Japanese protested."'
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-8
    n: '"Rocket Tests in the Pacific," [106 Cong. Rec. 214](https://www.govinfo.gov/content/pkg/GPO-CRECB-1960-pt1/pdf/GPO-CRECB-1960-pt1-3-1.pdf#page=27) (1960) (Case). "美国人士承认苏联有权在太平洋试验火箭议员凯斯说“抗议”也不能提高美国的“威信”" ("American Figures Admit Soviet Has the Right to Test Rockets in the Pacific; Senator Case Says "Protest" Cannot Raise America''s "Prestige""), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-10.soviet-union]]. Names: Mansfield, Case.'
    place: washington
    tags:
    - name:mansfield-mike
    - name:case-francis-h
    - polity:us
    - polity:ussr
    thread: soviet-union
    when: Jan. 11
```
B:
```yaml
add:
  entry:
    also:
    - congress
    c: Mansfield's call for a formal American protest against the Soviet missile tests in the Pacific is sharply criticized by Republican and Democratic members of Congress. Senator Case of South Dakota tells the Senate that a protest to Russia over missile tests in the quiet reaches of the Pacific cannot raise America's standing in world opinion, "because we have done the same"; "even when the Japanese protested we claimed we had the right." AFP, Washington.
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-8
    n: '"American Figures Admit Soviet Has the Right to Test Rockets in the Pacific; Senator Case Says "Protest" Cannot Raise America''s "Prestige"" 《美国人士承认苏联有权在太平洋试验火箭议员凯斯说“抗议”也不能提高美国的“威信”》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-10.soviet-union]]. Names: Mansfield, Case. Check: the Chinese gives only "Case"; the Congressional Record of Jan. 11 has Case of South Dakota (106 Cong. Rec. 214).'
    place: washington
    tags:
    - name:mansfield-mike
    - name:case-francis-h
    - polity:us
    - polity:ussr
    thread: soviet-union
    when: Jan. 11
```

## 43. add cal.1960-01-11.soviet-union-9
Reader:
```yaml
add:
  entry:
    also:
    - congress
    c: Brooks, chairman of the House Science and Astronautics Committee, says the United States cannot protest the Soviet Pacific missile tests, since it has used the Pacific for atomic and hydrogen bomb tests and the Atlantic and Pacific for missile tests. AFP, Washington.
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-9
    n: '"美国人士承认苏联有权在太平洋试验火箭议员凯斯说“抗议”也不能提高美国的“威信”" ("American Figures Admit Soviet Has the Right to Test Rockets in the Pacific; Senator Case Says "Protest" Cannot Raise America''s "Prestige""), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-10.soviet-union]]. Names: Brooks. Check: the member''s given names, which the Chinese does not give ("Brooks").'
    place: washington
    tags:
    - name:brooks-overton
    - polity:us
    - polity:ussr
    thread: soviet-union
    when: Jan. 11
```
A:
```yaml
add:
  entry:
    also:
    - congress
    c: Brooks, chairman of the House Science and Astronautics Committee, says the United States cannot protest the Soviet Pacific missile tests, since it has used the Pacific for atomic and hydrogen bomb tests and the Atlantic and Pacific for missile tests. AFP, Washington.
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-9
    n: '"美国人士承认苏联有权在太平洋试验火箭议员凯斯说“抗议”也不能提高美国的“威信”" ("American Figures Admit Soviet Has the Right to Test Rockets in the Pacific; Senator Case Says "Protest" Cannot Raise America''s "Prestige""), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-10.soviet-union]]. Names: Brooks. Check: the member''s given names, which the Chinese does not give ("Brooks").'
    place: washington
    tags:
    - name:brooks-overton
    - polity:us
    - polity:ussr
    thread: soviet-union
    when: Jan. 11
```
B:
```yaml
add:
  entry:
    also:
    - congress
    c: Brooks, chairman of the House Science and Astronautics Committee, says the United States cannot protest the Soviet Pacific missile tests, since it has used the Pacific for atomic and hydrogen bomb tests and the Atlantic and Pacific for missile tests. AFP, Washington.
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-9
    n: '"American Figures Admit Soviet Has the Right to Test Rockets in the Pacific; Senator Case Says "Protest" Cannot Raise America''s "Prestige"" 《美国人士承认苏联有权在太平洋试验火箭议员凯斯说“抗议”也不能提高美国的“威信”》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-10.soviet-union]]. Names: Brooks. Check: the member''s given names, which the Chinese does not give ("Brooks").'
    place: washington
    tags:
    - name:brooks-overton
    - polity:us
    - polity:ussr
    thread: soviet-union
    when: Jan. 11
```

## 44. add cal.1960-01-11.soviet-union-space
Reader:
```yaml
add:
  entry:
    c: '*Le Figaro*''s New York correspondent, Léo Sauvage, reports that America is deeply shaken by the new Soviet space program. The Kremlin, he writes, is so skilled at using Sputnik and the moon rocket politically and diplomatically that no one thinks it will fail to profit from the more powerful rockets to be tested from January to February; the commonest expectation is a manned rocket. Political circles see that a new Soviet scientific success while Khrushchev visits India and Indonesia and shortly before the meeting with Western heads would greatly strengthen the Kremlin; scientists know the methods serve military ends, which shows Soviet missile superiority more decisive than the most pessimistic feared. AFP, Paris, for the Vietnam News Agency.'
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-space
    n: '"法“费加罗报”驻纽约记者报道：苏联新空间计划深深震撼了美国" ("Le Figaro''s New York Correspondent Reports: Soviet New Space Plan Deeply Shakes America"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Khrushchev. Check: the day of the dispatch; the writer''s name, which the Chinese gives as 利奥·索瓦日.'
    place: new-york-city
    tags:
    - name:khrushchev-nikita-s
    - polity:ussr
    - polity:us
    - polity:fr
    thread: soviet-union-space
    when: By Jan. 11
```
A:
```yaml
add:
  entry:
    c: '*Le Figaro*''s New York correspondent, Léo Sauvage, reports that America is deeply shaken by the new Soviet space program. The Kremlin, he writes, is so skilled at using Sputnik and the moon rocket politically and diplomatically that no one thinks it will fail to profit from the more powerful rockets to be tested from January to February; the commonest expectation is a manned rocket. Political circles see that a new Soviet scientific success while Khrushchev visits India and Indonesia and shortly before the meeting with Western heads would greatly strengthen the Kremlin; scientists know the methods serve military ends, which shows Soviet missile superiority more decisive than the most pessimistic feared. AFP, Paris, for the Vietnam News Agency.'
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-space
    n: '"法“费加罗报”驻纽约记者报道：苏联新空间计划深深震撼了美国" ("Le Figaro''s New York Correspondent Reports: Soviet New Space Plan Deeply Shakes America"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Khrushchev. Check: the day of the dispatch; the writer''s name, which the Chinese gives as 利奥·索瓦日.'
    place: new-york-city
    tags:
    - name:khrushchev-nikita-s
    - polity:ussr
    - polity:us
    - polity:fr
    thread: soviet-union-space
    when: By Jan. 11
```
B:
```yaml
add:
  entry:
    c: '*Le Figaro*''s New York correspondent, Léo Sauvage, reports that America is deeply shaken by the new Soviet space program. The Kremlin, he writes, is so skilled at using Sputnik and the moon rocket politically and diplomatically that no one thinks it will fail to profit from the more powerful rockets to be tested from January to February; the commonest expectation is a manned rocket. Political circles see that a new Soviet scientific success while Khrushchev visits India and Indonesia and shortly before the meeting with Western heads would greatly strengthen the Kremlin; scientists know the methods serve military ends, which shows Soviet missile superiority more decisive than the most pessimistic feared. AFP, Paris, for the Vietnam News Agency.'
    date: '1960-01-11'
    id: cal.1960-01-11.soviet-union-space
    n: '"Le Figaro''s New York Correspondent Reports: Soviet New Space Plan Deeply Shakes America" 《法“费加罗报”驻纽约记者报道：苏联新空间计划深深震撼了美国》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Khrushchev. Check: the day of the dispatch; the writer''s name, which the Chinese gives as 利奥·索瓦日.'
    place: new-york-city
    tags:
    - name:khrushchev-nikita-s
    - polity:ussr
    - polity:us
    - polity:fr
    thread: soviet-union-space
    when: By Jan. 11
```

## 45. add cal.1960-01-11.trade
Reader:
```yaml
add:
  entry:
    also:
    - japan
    - africa
    c: 'At the second day of the London conference, twelve or thirteen Japanese ambassadors and ministers spend over two and a half hours drafting recommendations to the Foreign Ministry: to promote trade and closer economic ties with Ghana and Ethiopia, and to launch a trade offensive in Africa, Japan seeing wide chances to raise its industrial exports to the fast-growing continent. Present are the heads of the missions in South Africa, the Belgian Congo, Ethiopia, Kenya, Nigeria and Ghana and the diplomats of the embassies in Belgium, France and Britain. Foreign Ministry experts say at Tokyo that a mission of experts will go to Ghana and Nigeria right after, and that the survey of the African market is nearing a decisive stage, the aim being to develop shipbuilding and mining there. AP, London; AFP, Tokyo.'
    date: '1960-01-11'
    id: cal.1960-01-11.trade
    n: '"日本驻非洲外交官在伦敦开会策划发动贸易攻势积极打入非洲" ("Japanese Diplomats in Africa Meet in London to Plan a Trade Offensive and Press Into Africa"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4.'
    place: london
    tags:
    - polity:jp
    - polity:gh
    - polity:et
    - polity:ng
    thread: trade
    when: Jan. 11
```
A:
```yaml
add:
  entry:
    also:
    - japan
    - africa
    c: 'London, the second day of the conference, ended in the afternoon: twelve or thirteen Japanese ambassadors and ministers spend over two and a half hours drafting recommendations to the Foreign Ministry: to promote trade and closer economic ties with Ghana and Ethiopia, and, informed sources say, to launch a trade offensive in Africa, Japan seeing wide chances to raise its industrial exports to the fast-growing continent. Present: the heads of the missions in South Africa, the Belgian Congo, Ethiopia, Kenya, Nigeria and Ghana, and diplomats of the embassies in Belgium, France and Britain. AP, London.'
    date: '1960-01-11'
    id: cal.1960-01-11.trade
    n: '"日本驻非洲外交官在伦敦开会策划发动贸易攻势积极打入非洲" ("Japanese Diplomats in Africa Meet in London to Plan a Trade Offensive and Press Into Africa"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4. The words: 今天下午 (at 4). See [[cal.1960-01-10.trade]].'
    place: london
    range_basis: record
    tags:
    - polity:jp
    - polity:gh
    - polity:et
    - polity:ng
    thread: trade
    time_band: afternoon
    time_range:
    - 1960-01-11T12:00Z
    - 1960-01-11T18:00Z
    time_zone: Europe/London
    when: Jan. 11
```
B:
```yaml
add:
  entry:
    also:
    - japan
    - africa
    c: 'At the second day of the London conference, twelve or thirteen Japanese ambassadors and ministers spend over two and a half hours drafting recommendations to the Foreign Ministry: to promote trade and closer economic ties with Ghana and Ethiopia, and to launch a trade offensive in Africa, Japan seeing wide chances to raise its industrial exports to the fast-growing continent. Present are the heads of the missions in South Africa, the Belgian Congo, Ethiopia, Kenya, Nigeria and Ghana and the diplomats of the embassies in Belgium, France and Britain. AP, London.'
    date: '1960-01-11'
    id: cal.1960-01-11.trade
    n: '"Japanese Diplomats in Africa Meet in London to Plan a Trade Offensive and Press Into Africa" 《日本驻非洲外交官在伦敦开会策划发动贸易攻势积极打入非洲》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/4/), at 4.'
    place: london
    tags:
    - polity:jp
    - polity:gh
    - polity:et
    - polity:ng
    thread: trade
    when: Jan. 11
```

## 46. add cal.1960-01-12.china-foreign-3
Reader:
```yaml
add:
  entry:
    also:
    - south-asia
    c: State Department press officer White calls Peking Radio's charge that the United States "kidnapped" a Chinese defector at Bombay a "gross distortion of the facts," no different from other recent Chinese Communist broadcasts. Asked about the claim that Zhang Qianyu 张谦豫 was seized by consulate staff, he says the Indian Government's inquiry into the defection of Nov. 26 shows American authorities cooperated "fully" with Bombay's and the Communist officials were "completely uncooperative"; the man first went to the American consulate asking asylum, then changed his mind and went to the Chinese consulate. The inquiry is not finished. USIS, Washington.
    date: '1960-01-12'
    id: cal.1960-01-12.china-foreign-3
    n: '"怀特就我驻孟买总领事馆的声明妄图抵赖美罪行、反噬我“歪曲事实”" ("White, on Our Bombay Consulate-General''s Statement, Tries to Deny America''s Crime and Counter-Charges That We "Distort the Facts""), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. Names: White. Check: the date of the defection, Nov. 26 here and Nov. 29 in the AP; the spelling of the name, which the Chinese gives as 张谦豫.'
    place: washington
    tags:
    - name:white-lincoln-p
    - polity:us
    - polity:prc
    - polity:in
    thread: china-foreign
    when: Jan. 12
```
A:
```yaml
add:
  entry:
    also:
    - south-asia
    c: State Department press officer White calls Peking Radio's charge that the United States "kidnapped" a Chinese defector at Bombay a "gross distortion of the facts," no different from other recent Chinese Communist broadcasts. Asked about the claim that Zhang Qianyu 张谦豫 was seized by consulate staff, he says the Indian Government's inquiry into the defection of Nov. 26 shows American authorities cooperated "fully" with Bombay's and the Communist officials were "completely uncooperative"; the man first went to the American consulate asking asylum, then changed his mind and went to the Chinese consulate. The inquiry is not finished. USIS, Washington.
    date: '1960-01-12'
    follows:
    - cal.1960-01-12.china-foreign-5
    id: cal.1960-01-12.china-foreign-3
    n: '"怀特就我驻孟买总领事馆的声明妄图抵赖美罪行、反噬我“歪曲事实”" ("White, on Our Bombay Consulate-General''s Statement, Tries to Deny America''s Crime and Counter-Charges That We "Distort the Facts""), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. Names: White. Check: the date of the defection, Nov. 26 here and Nov. 29 in the AP; the spelling of the name, which the Chinese gives as 张谦豫.'
    place: washington
    tags:
    - name:white-lincoln-p
    - polity:us
    - polity:prc
    - polity:in
    thread: china-foreign
    when: Jan. 12
```
B:
```yaml
add:
  entry:
    also:
    - south-asia
    c: State Department press officer White calls Peking Radio's charge that the United States "kidnapped" a Chinese defector at Bombay a "gross distortion of the facts," no different from other recent Chinese Communist broadcasts. Asked about the claim that Zhang Qianyu 张谦豫 was seized by consulate staff, he says the Indian Government's inquiry into the defection of Nov. 26 shows American authorities cooperated "fully" with Bombay's and the Communist officials were "completely uncooperative." The dispatch adds that the man first went to the American consulate asking asylum, then changed his mind and went to the Chinese consulate. White says the inquiry is not finished. USIS, Washington.
    date: '1960-01-12'
    id: cal.1960-01-12.china-foreign-3
    n: '"White, on Our Bombay Consulate-General''s Statement, Tries to Deny America''s Crime and Counter-Charges That We "Distort the Facts"" 《怀特就我驻孟买总领事馆的声明妄图抵赖美罪行、反噬我“歪曲事实”》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. Names: White. Check: the date of the defection, Nov. 26 here and Nov. 29 in the AP; the spelling of the name, which the Chinese gives as 张谦豫.'
    place: washington
    tags:
    - name:white-lincoln-p
    - polity:us
    - polity:prc
    - polity:in
    thread: china-foreign
    when: Jan. 12
```

## 47. add cal.1960-01-12.china-foreign-4
Reader:
```yaml
add:
  entry:
    also:
    - south-asia
    c: 'New Delhi, evening. An American Embassy spokesman denies the Chinese charge of kidnapping: a formal complaint has been laid against the Chinese Consulate-General, so the case is with the Indian police and courts, and the Embassy awaits their findings with pleasure. Reuters.'
    date: '1960-01-12'
    id: cal.1960-01-12.china-foreign-4
    n: '"怀特就我驻孟买总领事馆的声明妄图抵赖美罪行、反噬我“歪曲事实”" ("White, on Our Bombay Consulate-General''s Statement, Tries to Deny America''s Crime and Counter-Charges That We "Distort the Facts""), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. The words: 今晚 (at 1).'
    place: new-delhi
    range_basis: record
    tags:
    - polity:us
    - polity:prc
    - polity:in
    thread: china-foreign
    time_band: evening
    time_range:
    - 1960-01-12T13:30Z
    - 1960-01-12T16:30Z
    time_zone: Asia/Kolkata
    when: Jan. 12
```
A:
```yaml
add:
  entry:
    also:
    - south-asia
    c: 'New Delhi, evening. An American Embassy spokesman denies the Chinese charge of kidnapping: a formal complaint has been laid against the Chinese Consulate-General, so the case is with the Indian police and courts, and the Embassy awaits their findings with pleasure. Reuters.'
    date: '1960-01-12'
    follows:
    - cal.1960-01-12.china-foreign-5
    id: cal.1960-01-12.china-foreign-4
    n: '"怀特就我驻孟买总领事馆的声明妄图抵赖美罪行、反噬我“歪曲事实”" ("White, on Our Bombay Consulate-General''s Statement, Tries to Deny America''s Crime and Counter-Charges That We "Distort the Facts""), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. The words: 今晚 (at 1).'
    place: new-delhi
    range_basis: record
    tags:
    - polity:us
    - polity:prc
    - polity:in
    thread: china-foreign
    time_band: evening
    time_range:
    - 1960-01-12T13:30Z
    - 1960-01-12T16:30Z
    time_zone: Asia/Kolkata
    when: Jan. 12
```
B:
```yaml
add:
  entry:
    also:
    - south-asia
    c: 'New Delhi, evening. An American Embassy spokesman denies the Chinese charge of kidnapping: a formal complaint has been laid against the Chinese Consulate-General, so the case is with the Indian police and courts, and the Embassy is glad to await their judgment. Reuters.'
    date: '1960-01-12'
    id: cal.1960-01-12.china-foreign-4
    n: '"White, on Our Bombay Consulate-General''s Statement, Tries to Deny America''s Crime and Counter-Charges That We "Distort the Facts"" 《怀特就我驻孟买总领事馆的声明妄图抵赖美罪行、反噬我“歪曲事实”》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. The words: 今晚 (at 1).'
    place: new-delhi
    range_basis: record
    tags:
    - polity:us
    - polity:prc
    - polity:in
    thread: china-foreign
    time_band: evening
    time_range:
    - 1960-01-12T13:30Z
    - 1960-01-12T16:30Z
    time_zone: Asia/Kolkata
    when: Jan. 12
```

## 48. add cal.1960-01-12.china-foreign-5
Reader:
```yaml
add:
  entry:
    also:
    - south-asia
    c: The Chinese Consulate-General at Bombay holds a press conference on Tuesday. Consul-General Zhang Jiping 张吉平 reads a statement of several thousand words, drawn from Zhang Qianyu 张谦豫's report, that American consulate staff kidnapped a Chinese diplomat in the apparent defection and threatened his life unless he agreed to cooperate; the affair led to a U.S. Marine being beaten in November. He declines to say how China treated the American. Xinhua broadcasts the statement from Bombay and Peking Radio 北平电台 carries it. AP, Tokyo; UPI, London and Bombay.
    date: '1960-01-12'
    id: cal.1960-01-12.china-foreign-5
    n: '"美国通讯社报道：我驻孟买总领事馆发表声明" ("American Agencies Report: Our Bombay Consulate-General Issues a Statement"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. Check: the date of the incident, Nov. 29 in these agencies and Nov. 26 in the State Department''s account.'
    place: bombay
    tags:
    - polity:prc
    - polity:us
    - polity:in
    thread: china-foreign
    when: Jan. 12
```
A:
```yaml
add:
  entry:
    also:
    - south-asia
    c: The Chinese Consulate-General at Bombay holds a press conference on Tuesday. Consul-General Zhang Jiping 张吉平 reads a statement of several thousand words, drawn from Zhang Qianyu 张谦豫's report, that American consulate staff kidnapped a Chinese diplomat in the apparent defection and threatened his life unless he agreed to cooperate; the affair led to a U.S. Marine being beaten in November. He declines to say how China treated the American. Xinhua broadcasts the statement from Bombay and Peking Radio 北平电台 carries it. AP, Tokyo; UPI, London and Bombay.
    date: '1960-01-12'
    id: cal.1960-01-12.china-foreign-5
    n: '"美国通讯社报道：我驻孟买总领事馆发表声明" ("American Agencies Report: Our Bombay Consulate-General Issues a Statement"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. Check: the date of the incident, Nov. 29 in these agencies and Nov. 26 in the State Department''s account.'
    place: bombay
    tags:
    - polity:prc
    - polity:us
    - polity:in
    thread: china-foreign
    when: Jan. 12
```
B:
(none)

## 49. add cal.1960-01-12.china-foreign-6
Reader:
```yaml
add:
  entry:
    also:
    - defense
    c: 'Brucker leaves Taipei on Tuesday for Okinawa, apparently untroubled by Washington''s concern over what he said, that the United States would defend the coastal islands against aggression. Unlike the State Department he does not set Formosa and the Pescadores apart from the coastal islands outside the treaty. Asked about the Department''s statement, issued after his remarks to clarify U.S. policy, he says: "That talk is all I have to say." AP, Taipei.'
    date: '1960-01-12'
    id: cal.1960-01-12.china-foreign-6
    n: '"美陆军部长同蒋介石会谈" ("U.S. Secretary of the Army Holds Talks With Chiang Kai-shek"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. See [[cal.1960-01-10.china-foreign-8]]. Names: Brucker.'
    place: taipei
    tags:
    - name:brucker-wilber-m
    - polity:us
    - polity:roc
    thread: china-foreign
    when: Jan. 12
```
A:
```yaml
add:
  entry:
    also:
    - defense
    c: 'Brucker leaves Taipei on Tuesday for Okinawa, apparently untroubled by Washington''s concern over what he said, that the United States would defend the coastal islands against aggression. Unlike the State Department he does not set Formosa and the Pescadores apart from the coastal islands outside the treaty. Asked about the Department''s statement, issued after his remarks to clarify U.S. policy, he says: "That talk is all I have to say." AP, Taipei.'
    date: '1960-01-12'
    id: cal.1960-01-12.china-foreign-6
    n: '"美陆军部长同蒋介石会谈" ("U.S. Secretary of the Army Holds Talks With Chiang Kai-shek"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. See [[cal.1960-01-10.china-foreign-8]]. Names: Brucker.'
    place: taipei
    tags:
    - name:brucker-wilber-m
    - polity:us
    - polity:roc
    thread: china-foreign
    when: Jan. 12
```
B:
```yaml
add:
  entry:
    also:
    - defense
    c: 'Brucker leaves Taipei on Tuesday for Okinawa, apparently untroubled by Washington''s concern over what he said, that the United States would defend the coastal islands against aggression. Unlike the State Department he does not set Formosa and the Pescadores apart from the coastal islands outside the treaty. Asked about the Department''s statement, issued after his remarks to clarify U.S. policy, he says: "That talk is all I have to say." AP, Taipei.'
    date: '1960-01-12'
    id: cal.1960-01-12.china-foreign-6
    n: '"U.S. Secretary of the Army Holds Talks With Chiang Kai-shek" 《美陆军部长同蒋介石会谈》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. See [[cal.1960-01-10.china-foreign-8]]. Names: Brucker.'
    place: taipei
    tags:
    - name:brucker-wilber-m
    - polity:us
    - polity:roc
    thread: china-foreign
    when: Jan. 12
```

## 50. add cal.1960-01-12.europe-and-the-alliance
Reader:
```yaml
add:
  entry:
    also:
    - europe-and-the-alliance-federal-republic
    - berlin-and-vienna
    c: Foreign Minister Brentano, after talks with the American and British ambassadors at Bonn, says the four Western foreign ministers will meet in Washington in mid-April for a last look at preparations for the East–West conference, and a second time in Istanbul in early May. DPA, Bonn.
    date: '1960-01-12'
    id: cal.1960-01-12.europe-and-the-alliance
    n: '"为弥补内部分歧西方四外长四月将再次举行会议" ("To Mend Internal Differences, Four Western Foreign Ministers to Meet Again in April"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Brentano.'
    place: bonn
    tags:
    - name:brentano-heinrich-von
    - polity:de
    - polity:us
    - polity:uk
    - polity:fr
    thread: europe-and-the-alliance
    when: Jan. 12
```
A:
```yaml
add:
  entry:
    also:
    - europe-and-the-alliance-federal-republic
    - berlin-and-vienna
    c: Foreign Minister Brentano, after talks with the American and British ambassadors at Bonn, says the four Western foreign ministers will meet in Washington in mid-April for a last look at preparations for the East–West conference, and a second time in Istanbul in early May. DPA, Bonn.
    date: '1960-01-12'
    id: cal.1960-01-12.europe-and-the-alliance
    n: '"为弥补内部分歧西方四外长四月将再次举行会议" ("To Mend Internal Differences, Four Western Foreign Ministers to Meet Again in April"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Brentano.'
    place: bonn
    tags:
    - name:brentano-heinrich-von
    - polity:de
    - polity:us
    - polity:uk
    - polity:fr
    thread: europe-and-the-alliance
    when: Jan. 12
```
B:
```yaml
add:
  entry:
    also:
    - europe-and-the-alliance-federal-republic
    - berlin-and-vienna
    c: Foreign Minister Brentano, after talks with the American and British ambassadors at Bonn, says the four Western foreign ministers will meet in Washington in mid-April for a last look at preparations for the East–West conference, and a second time in Istanbul in early May. DPA, Bonn.
    date: '1960-01-12'
    id: cal.1960-01-12.europe-and-the-alliance
    n: '"To Mend Internal Differences, Four Western Foreign Ministers to Meet Again in April" 《为弥补内部分歧西方四外长四月将再次举行会议》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Brentano.'
    place: bonn
    tags:
    - name:brentano-heinrich-von
    - polity:de
    - polity:us
    - polity:uk
    - polity:fr
    thread: europe-and-the-alliance
    when: Jan. 12
```

## 51. add cal.1960-01-12.europe-and-the-alliance-2
Reader:
```yaml
add:
  entry:
    also:
    - berlin-and-vienna
    c: Western diplomats say the Western agreement on summit tactics, won with trouble, is again in danger of being botched only three weeks later. Adenauer's words to the West Berlin members, whose warning against compromise on Berlin British officials call "a slap in the face" to the Western camp, seem to leave British officials troubled and bewildered. UPI, London.
    date: '1960-01-12'
    id: cal.1960-01-12.europe-and-the-alliance-2
    n: '"为弥补内部分歧西方四外长四月将再次举行会议" ("To Mend Internal Differences, Four Western Foreign Ministers to Meet Again in April"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Adenauer.'
    place: london
    tags:
    - name:adenauer-konrad
    - polity:de
    - polity:uk
    thread: europe-and-the-alliance
    when: Jan. 12
```
A:
```yaml
add:
  entry:
    also:
    - berlin-and-vienna
    c: Western diplomats say the Western agreement on summit tactics, won with trouble, is in danger of being botched again only three weeks later. British officials call Adenauer's speech of the day before to the West Berlin members, warning against compromise on Berlin, "a slap in the face" to the Western camp; it seems to leave them troubled and bewildered. UPI, London.
    date: '1960-01-12'
    id: cal.1960-01-12.europe-and-the-alliance-2
    n: '"为弥补内部分歧西方四外长四月将再次举行会议" ("To Mend Internal Differences, Four Western Foreign Ministers to Meet Again in April"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Adenauer.'
    place: london
    tags:
    - name:adenauer-konrad
    - polity:de
    - polity:uk
    thread: europe-and-the-alliance
    when: Jan. 12
```
B:
```yaml
add:
  entry:
    also:
    - berlin-and-vienna
    c: Western diplomats say the Western agreement on summit tactics, won with trouble, is again in danger of being botched only three weeks later. Adenauer's speech of Jan. 11 to the West Berlin members, in which he warned against compromise on Berlin, British officials call today "a slap in the face" to the Western camp; it seems to leave them troubled and bewildered. UPI, London.
    date: '1960-01-12'
    id: cal.1960-01-12.europe-and-the-alliance-2
    n: '"To Mend Internal Differences, Four Western Foreign Ministers to Meet Again in April" 《为弥补内部分歧西方四外长四月将再次举行会议》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Adenauer.'
    place: london
    tags:
    - name:adenauer-konrad
    - polity:de
    - polity:uk
    thread: europe-and-the-alliance
    when: Jan. 12
```

## 52. add cal.1960-01-12.europe-and-the-alliance-britain
Reader:
```yaml
add:
  entry:
    also:
    - berlin-and-vienna
    c: A British Foreign Office spokesman declines to comment on Adenauer's speech of the day before. Pressed by reporters, he says British policy on Berlin remains what Foreign Secretary Lloyd stated at the Geneva foreign ministers' conference on Aug. 5, 1959. Reuters, London.
    date: '1960-01-12'
    id: cal.1960-01-12.europe-and-the-alliance-britain
    n: '"英国官方人士说：英国西德对西柏林问题观点不同" ("British Officials Say: Britain and West Germany Differ on West Berlin"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Adenauer, Lloyd.'
    place: london
    tags:
    - name:adenauer-konrad
    - name:lloyd-selwyn
    - polity:uk
    - polity:de
    thread: europe-and-the-alliance-britain
    when: Jan. 12
```
A:
```yaml
add:
  entry:
    also:
    - berlin-and-vienna
    c: A British Foreign Office spokesman declines to comment on Adenauer's speech of the day before. Pressed by reporters, he says British policy on Berlin remains what Foreign Secretary Lloyd stated at the Geneva foreign ministers' conference on Aug. 5, 1959. Reuters, London.
    date: '1960-01-12'
    id: cal.1960-01-12.europe-and-the-alliance-britain
    n: '"英国官方人士说：英国西德对西柏林问题观点不同" ("British Officials Say: Britain and West Germany Differ on West Berlin"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Adenauer, Lloyd.'
    place: london
    tags:
    - name:adenauer-konrad
    - name:lloyd-selwyn
    - polity:uk
    - polity:de
    thread: europe-and-the-alliance-britain
    when: Jan. 12
```
B:
```yaml
add:
  entry:
    also:
    - berlin-and-vienna
    c: A British Foreign Office spokesman declines to comment on Adenauer's speech of the day before. Pressed by reporters, he says British policy on Berlin remains what Foreign Secretary Lloyd stated at the Geneva foreign ministers' conference on Aug. 5, 1959. Reuters, London.
    date: '1960-01-12'
    id: cal.1960-01-12.europe-and-the-alliance-britain
    n: '"British Officials Say: Britain and West Germany Differ on West Berlin" 《英国官方人士说：英国西德对西柏林问题观点不同》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. Names: Adenauer, Lloyd.'
    place: london
    tags:
    - name:adenauer-konrad
    - name:lloyd-selwyn
    - polity:uk
    - polity:de
    thread: europe-and-the-alliance-britain
    when: Jan. 12
```

## 53. add cal.1960-01-12.european-community-2
Reader:
```yaml
add:
  entry:
    c: '*The Times* of London says in an editorial on the Paris economic conference that the reconciliation of the Common Market Six and the outer Seven must be discussed. The harder question is the attitude to what the Americans seem to accept, an enlarged OEEC with the United States and Canada as full members: at first sight "more to gain than lose," but "do not expect too much"; as a body to ease trade it would be too big, lacking regional character and often usurping the GATT''s powers, and as a body to co-ordinate aid it is also too big. AFP, London.'
    date: '1960-01-12'
    id: cal.1960-01-12.european-community-2
    n: '"不甘听从美国控制“泰晤士报”反对改组欧洲经合局" ("Unwilling to Be Controlled by America, The Times Opposes Remaking the OEEC"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-12.european-community]].'
    place: london
    tags:
    - polity:uk
    - polity:us
    - polity:eec
    thread: european-community
    when: Jan. 12
```
A:
```yaml
add:
  entry:
    c: '*The Times* of London says in an editorial on the Paris economic conference that the reconciliation of the Common Market Six and the outer Seven must be discussed. The harder question is the attitude to what the Americans seem to accept, an enlarged OEEC with the United States and Canada as full members: at first sight "more to gain than lose," but "do not expect too much"; as a body to ease trade it would be too big, lacking regional character and often usurping the GATT''s powers, and as a body to co-ordinate aid it is also too big. AFP, London.'
    date: '1960-01-12'
    id: cal.1960-01-12.european-community-2
    n: '"不甘听从美国控制“泰晤士报”反对改组欧洲经合局" ("Unwilling to Be Controlled by America, The Times Opposes Remaking the OEEC"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-12.european-community]].'
    place: london
    tags:
    - polity:uk
    - polity:us
    - polity:eec
    thread: european-community
    when: Jan. 12
```
B:
```yaml
add:
  entry:
    c: '*The Times* of London says in an editorial on the Paris economic conference that the reconciliation of the Common Market Six and the outer Seven must be discussed. The harder question is the attitude to what the Americans seem to accept, an enlarged OEEC with the United States and Canada as full members: at first sight "more to gain than lose," but "do not expect too much"; as a body to ease trade it would be too big, lacking regional character and often usurping the GATT''s powers, and as a body to co-ordinate aid it is also too big. AFP, London.'
    date: '1960-01-12'
    id: cal.1960-01-12.european-community-2
    n: '"Unwilling to Be Controlled by America, The Times Opposes Remaking the OEEC" 《不甘听从美国控制“泰晤士报”反对改组欧洲经合局》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-12.european-community]].'
    place: london
    tags:
    - polity:uk
    - polity:us
    - polity:eec
    thread: european-community
    when: Jan. 12
```

## 54. add cal.1960-01-12.european-community-3
Reader:
(none)
A:
```yaml
add:
  entry:
    also:
    - trade
    c: The delegates of the Common Market Six go to the French Foreign Ministry straight after the evening session of the thirteen-nation committee to discuss Dillon's proposals. Reuters, Paris.
    date: '1960-01-12'
    follows:
    - cal.1960-01-12.european-community
    id: cal.1960-01-12.european-community-3
    n: '"西方十三国经济会议开幕美国提出加强控制西欧的三点建议" ("Western Thirteen-Nation Economic Conference Opens; U.S. Makes Three Proposals to Tighten Control of Western Europe"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. The words: 今晚会议结束以后 (at 3). See [[cal.1960-01-12.european-community]].'
    place: paris
    range_basis: record
    tags:
    - polity:fr
    - polity:eec
    thread: european-community
    time_band: evening
    time_range:
    - 1960-01-12T18:00Z
    - 1960-01-12T21:00Z
    time_zone: Europe/Paris
    when: Jan. 12
```
B:
(none)

## 55. add cal.1960-01-12.european-community-91
Reader:
(none)
A:
(none)
B:
```yaml
add:
  entry:
    c: After the evening session the delegates of the Common Market Six go straight to the French Foreign Ministry to discuss Dillon's proposals. Reuters, Paris.
    date: '1960-01-12'
    follows:
    - cal.1960-01-12.european-community
    id: cal.1960-01-12.european-community-91
    n: '"Western Thirteen-Nation Economic Conference Opens; U.S. Makes Three Proposals to Tighten Control of Western Europe" 《西方十三国经济会议开幕美国提出加强控制西欧的三点建议》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-12.european-community]]. Names: Dillon.'
    place: paris
    range_basis: record
    tags:
    - name:dillon-c-douglas
    - polity:eec
    - polity:us
    thread: european-community
    time_band: evening
    time_range:
    - 1960-01-12T18:00Z
    - 1960-01-12T21:00Z
    time_zone: Europe/Paris
    when: Jan. 12
```

## 56. add cal.1960-01-12.indonesia
Reader:
```yaml
add:
  entry:
    c: The Indonesian *Harian Rakjat* 人民日报 says in an editorial, "Indonesian-Style Socialism," that some demagogues play with the word socialism to blind the people. While they press their measures against overseas Chinese, it says, right-wing papers attack the Indonesian Communist Party and ask why it does not back Indonesian-style socialism, and urge the import of foreign monopoly capital; it asks if they back "the socialism of imperialist capital." True socialism is anti-capitalist; driving out alien retailers while fostering Indonesian capitalists, leaving imperialist oil capital alone and letting it raise oil prices is not socialism. On Presidential Decree No. 10 the Party agrees to guiding village capital into industry and cooperatives but not to forced removal. The Party holds that Indonesia is not yet ready for socialism, only for "people's democracy," so it should abolish imperialist capital and protect national capitalism. Xinhua.
    date: '1960-01-12'
    id: cal.1960-01-12.indonesia
    n: '"印尼“人民日报”剖析“印度尼西亚式的社会主义”" ("Indonesian Harian Rakjat Analyzes "Indonesian-Style Socialism""), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2.'
    place: jakarta
    tags:
    - polity:id
    thread: indonesia
    when: Jan. 12
```
A:
```yaml
add:
  entry:
    c: The Indonesian *Harian Rakjat* 人民日报 says in an editorial, "Indonesian-Style Socialism," that some demagogues play with the word socialism to blind the people. While they press their measures against overseas Chinese, it says, right-wing papers attack the Indonesian Communist Party and ask why it does not back Indonesian-style socialism, and urge the import of foreign monopoly capital; it asks if they back "the socialism of imperialist capital." True socialism is anti-capitalist; driving out alien retailers while fostering Indonesian capitalists, leaving imperialist oil capital alone and letting it raise oil prices is not socialism. On Presidential Decree No. 10 the Party agrees to guiding village capital into industry and cooperatives but not to forced removal. The Party holds that Indonesia is not yet ready for socialism, only for "people's democracy," so it should abolish imperialist capital and protect national capitalism. Xinhua.
    date: '1960-01-12'
    id: cal.1960-01-12.indonesia
    n: '"印尼“人民日报”剖析“印度尼西亚式的社会主义”" ("Indonesian Harian Rakjat Analyzes "Indonesian-Style Socialism""), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2.'
    place: jakarta
    tags:
    - polity:id
    thread: indonesia
    when: Jan. 12
```
B:
```yaml
add:
  entry:
    c: The Indonesian *Harian Rakjat* 人民日报 says in an editorial, "Indonesian-Style Socialism," that some demagogues play with the word socialism to blind the people. While they press their measures against overseas Chinese, it says, right-wing papers attack the Indonesian Communist Party and ask why it does not back Indonesian-style socialism, and urge the import of foreign monopoly capital; it asks if they back "the socialism of imperialist capital." True socialism is anti-capitalist; driving out alien retailers while fostering Indonesian capitalists, leaving imperialist oil capital alone and letting it raise oil prices is not socialism. On Presidential Decree No. 10 the Party agrees to guiding village capital into industry and cooperatives but not to forced removal. The Party holds that Indonesia is not yet ready for socialism, only for "people's democracy," so it should abolish imperialist capital and protect national capitalism. Xinhua.
    date: '1960-01-12'
    id: cal.1960-01-12.indonesia
    n: '"Indonesian Harian Rakjat Analyzes "Indonesian-Style Socialism"" 《印尼“人民日报”剖析“印度尼西亚式的社会主义”》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2.'
    place: jakarta
    tags:
    - polity:id
    thread: indonesia
    when: Jan. 12
```

## 57. add cal.1960-01-12.south-asia
Reader:
```yaml
add:
  entry:
    also:
    - china-foreign
    c: Bangalore. The Indian National Congress opens its 65th session. Its Working Committee, the highest body, discusses the international and domestic situation and in the afternoon adopts draft resolutions on international affairs and on the Indian border, for the Subjects Committee. The border draft welcomes the India–Pakistan agreement on the eastern and western borders; says the China border has become a danger zone, India's integrity has been broken, Chinese forces hold parts of Indian territory and Indians have died; backs the Government's stand and its policy of peaceful settlement, which cannot mean yielding to aggression; calls for a quick strengthening of the national defense organization and faster economic growth; and asks the people to face every challenge united, "with dignity and strength." Xinhua.
    date: '1960-01-12'
    id: cal.1960-01-12.south-asia
    n: '"印度国大党工作委员会通过关于印度边界的决议草案" ("Indian Congress Working Committee Passes Draft Resolution on the Indian Border"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. The words: 下午 (at 1).'
    place: bangalore
    range_basis: record
    tags:
    - polity:in
    - polity:prc
    thread: south-asia
    time_band: afternoon
    time_range:
    - 1960-01-12T06:30Z
    - 1960-01-12T12:30Z
    time_zone: Asia/Kolkata
    when: Jan. 12
```
A:
```yaml
add:
  entry:
    also:
    - china-foreign
    c: Bangalore. The Indian National Congress's Working Committee, its highest body, meets at the party's 65th session and discusses the international and domestic situation and in the afternoon adopts draft resolutions on international affairs and on the Indian border, for the Subjects Committee. The border draft welcomes the India–Pakistan agreement on the eastern and western borders; says the China border has become a danger zone, India's integrity has been broken, Chinese forces hold parts of Indian territory and Indians have died; backs the Government's stand and its policy of peaceful settlement, which cannot mean yielding to aggression; calls for a quick strengthening of the national defense organization and faster economic growth; and asks the people to face every challenge united, "with dignity and strength." Xinhua.
    date: '1960-01-12'
    id: cal.1960-01-12.south-asia
    n: '"印度国大党工作委员会通过关于印度边界的决议草案" ("Indian Congress Working Committee Passes Draft Resolution on the Indian Border"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. The words: 下午 (at 1).'
    place: bangalore
    range_basis: record
    tags:
    - polity:in
    - polity:prc
    thread: south-asia
    time_band: afternoon
    time_range:
    - 1960-01-12T06:30Z
    - 1960-01-12T12:30Z
    time_zone: Asia/Kolkata
    when: Jan. 12
```
B:
```yaml
add:
  entry:
    also:
    - china-foreign
    c: Bangalore. The Congress's Working Committee, the highest body, meets on the opening day of the 65th session and discusses the international and domestic situation and in the afternoon adopts draft resolutions on international affairs and on the Indian border, for the Subjects Committee. The border draft welcomes the India–Pakistan agreement on the eastern and western borders; says the China border has become a danger zone, India's integrity has been broken, Chinese forces hold parts of Indian territory and Indians have died; backs the Government's stand and its policy of peaceful settlement, which cannot mean yielding to aggression; calls for a quick strengthening of the national defense organization and faster economic growth; and asks the people to face every challenge united, "with dignity and strength." Xinhua.
    date: '1960-01-12'
    id: cal.1960-01-12.south-asia
    n: '"Indian Congress Working Committee Passes Draft Resolution on the Indian Border" 《印度国大党工作委员会通过关于印度边界的决议草案》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. The words: 下午 (at 1).'
    place: bangalore
    range_basis: record
    tags:
    - polity:in
    - polity:prc
    thread: south-asia
    time_band: afternoon
    time_range:
    - 1960-01-12T06:30Z
    - 1960-01-12T12:30Z
    time_zone: Asia/Kolkata
    when: Jan. 12
```

## 58. add cal.1960-01-12.south-asia-2
Reader:
(none)
A:
```yaml
add:
  entry:
    c: The Indian National Congress formally opens its 65th session at Bangalore. Xinhua.
    date: '1960-01-12'
    id: cal.1960-01-12.south-asia-2
    n: '"印度国大党工作委员会通过关于印度边界的决议草案" ("Indian Congress Working Committee Passes Draft Resolution on the Indian Border"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. See [[cal.1960-01-12.south-asia]].'
    place: bangalore
    tags:
    - polity:in
    thread: south-asia
    when: Jan. 12
```
B:
(none)

## 59. add cal.1960-01-12.south-asia-90
Reader:
(none)
A:
(none)
B:
```yaml
add:
  entry:
    c: Bangalore. The Indian National Congress opens its 65th session. Xinhua.
    date: '1960-01-12'
    id: cal.1960-01-12.south-asia-90
    n: '"Indian Congress Working Committee Passes Draft Resolution on the Indian Border" 《印度国大党工作委员会通过关于印度边界的决议草案》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1.'
    place: bangalore
    tags:
    - polity:in
    thread: south-asia
    when: Jan. 12
```

## 60. add cal.1960-01-12.soviet-union
Reader:
```yaml
add:
  entry:
    also:
    - south-asia
    - indonesia
    - china-moscow
    c: '*U.S. News & World Report* says, AP reports from Washington, that the Far East does not take seriously talk of a Peking–Moscow split, the two seeking the same ends in Southeast Asia. On Khrushchev''s coming trip it expects him at most to urge Nehru and Sukarno to talk with Peking, not to mediate. In India he may offset part of Eisenhower''s visit of last month and persuade Nehru he has nothing to fear from China and needs no more arms, above all none from the United States; New Delhi seems sure Nehru will heed this. At Jakarta his aim is said to be prestige and Soviet influence; Eisenhower has not been to Indonesia and Khrushchev wants to go first; the Indonesian Communists will turn out great crowds.'
    date: '1960-01-12'
    id: cal.1960-01-12.soviet-union
    n: '"美联社妄评赫鲁晓夫将出国访问" ("AP Idly Comments on Khrushchev''s Coming Trip Abroad"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Names: Khrushchev, Nehru, Sukarno, Eisenhower. Check: the issue''s day, which the AP report does not give.'
    place: washington
    tags:
    - name:khrushchev-nikita-s
    - name:nehru-jawaharlal
    - name:sukarno
    - name:eisenhower-dwight-d
    - polity:ussr
    - polity:in
    - polity:id
    - polity:prc
    thread: soviet-union
    when: Jan. 12
```
A:
```yaml
add:
  entry:
    also:
    - south-asia
    - indonesia
    - china-moscow
    c: '*U.S. News & World Report* says, AP reports from Washington, that the Far East does not take seriously talk of a Peking–Moscow split, the two seeking the same ends in Southeast Asia. On Khrushchev''s coming trip it expects him at most to urge Nehru and Sukarno to talk with Peking, not to mediate. In India he may offset part of Eisenhower''s visit of last month and persuade Nehru he has nothing to fear from China and needs no more arms, above all none from the United States; New Delhi seems sure Nehru will heed this. At Jakarta his aim is said to be prestige and Soviet influence; Eisenhower has not been to Indonesia and Khrushchev wants to go first; the Indonesian Communists will turn out great crowds.'
    date: '1960-01-12'
    id: cal.1960-01-12.soviet-union
    n: '"美联社妄评赫鲁晓夫将出国访问" ("AP Idly Comments on Khrushchev''s Coming Trip Abroad"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Names: Khrushchev, Nehru, Sukarno, Eisenhower. Check: the day of the issue.'
    place: washington
    tags:
    - name:khrushchev-nikita-s
    - name:nehru-jawaharlal
    - name:sukarno
    - name:eisenhower-dwight-d
    - polity:ussr
    - polity:in
    - polity:id
    - polity:prc
    thread: soviet-union
    when: By Jan. 12
```
B:
```yaml
add:
  entry:
    also:
    - south-asia
    - indonesia
    - china-moscow
    c: 'AP, Washington: *U.S. News & World Report* says the Far East does not take seriously talk of a Peking–Moscow split, the two seeking the same ends in Southeast Asia. On Khrushchev''s coming trip it expects him at most to urge Nehru and Sukarno to talk with Peking, not to mediate. In India he may offset part of Eisenhower''s visit of last month and persuade Nehru he has nothing to fear from China and needs no more arms, above all none from the United States; New Delhi seems sure Nehru will heed this. At Jakarta his aim is said to be prestige and Soviet influence; Eisenhower has not been to Indonesia and Khrushchev wants to go first; the Indonesian Communists will turn out great crowds.'
    date: '1960-01-12'
    id: cal.1960-01-12.soviet-union
    n: '"AP Idly Comments on Khrushchev''s Coming Trip Abroad" 《美联社妄评赫鲁晓夫将出国访问》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/2/), at 2. Names: Khrushchev, Nehru, Sukarno, Eisenhower. Check: the issue''s day, which the AP report does not give.'
    place: washington
    tags:
    - name:khrushchev-nikita-s
    - name:nehru-jawaharlal
    - name:sukarno
    - name:eisenhower-dwight-d
    - polity:ussr
    - polity:in
    - polity:id
    - polity:prc
    thread: soviet-union
    when: Jan. 12
```

## 61. add cal.1960-01-13.european-community
Reader:
(none)
A:
```yaml
add:
  entry:
    also:
    - trade
    c: The ministers of the Outer Seven meet at the British Embassy in Paris in the morning, before the plenary session, as British officials announced on Jan. 12. Reuters, Paris.
    date: '1960-01-13'
    id: cal.1960-01-13.european-community
    n: '"西方十三国经济会议开幕美国提出加强控制西欧的三点建议" ("Western Thirteen-Nation Economic Conference Opens; U.S. Makes Three Proposals to Tighten Control of Western Europe"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. The words: 明天上午 (at 3). See [[cal.1960-01-12.european-community]]. Check: that the meeting was held, which the paper reports only in advance.'
    place: paris
    range_basis: record
    tags:
    - polity:uk
    thread: european-community
    time_band: morning
    time_range:
    - 1960-01-13T05:00Z
    - 1960-01-13T11:00Z
    time_zone: Europe/Paris
    when: Jan. 13
```
B:
(none)

## 62. add cal.1960-01-13.european-community-91
Reader:
(none)
A:
(none)
B:
```yaml
add:
  entry:
    c: The ministers of the Outer Seven are to meet at the British Embassy in the morning, before the plenary session. British officials, quoted by Reuters, Paris, Jan. 12.
    date: '1960-01-13'
    id: cal.1960-01-13.european-community-91
    n: '"Western Thirteen-Nation Economic Conference Opens; U.S. Makes Three Proposals to Tighten Control of Western Europe" 《西方十三国经济会议开幕美国提出加强控制西欧的三点建议》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. See [[cal.1960-01-12.european-community]]. Check: that the meeting was held; the paper gives it as planned.'
    place: paris
    range_basis: record
    tags:
    - polity:uk
    thread: european-community
    time_band: morning
    time_range:
    - 1960-01-13T05:00Z
    - 1960-01-13T11:00Z
    time_zone: Europe/Paris
    when: Jan. 13
```

## 63. add cal.1960-01-14.africa-algeria-morocco
Reader:
```yaml
add:
  entry:
    also:
    - china-foreign
    c: 'Jaquet-Francillon 雅盖—弗朗西荣, in the second part of "China Has Come to Africa," on Morocco: he buys *Morocco and the Maghreb: Problems of Construction, Four Conversations With Ben Barka*, the text of four recorded talks of Ben Barka, the Consultative Assembly''s former president and founder of the Union Nationale des Forces Populaires, with Raymond Jean 雷蒙·让, the Casablanca French cultural centre''s former head. Ben Barka: "the only path of progress for underdeveloped countries is the Chinese method"; "fascination" is the word for most peoples'' attitude toward China, whose past, lag and postwar mistakes most resemble Morocco''s. Ben Barka said the same to French radio and television on Nov. 16 and Moroccan papers printed it the next day. Politicians, officials and union leaders repeat it; Prime Minister Ibrahim''s chief of staff, Ouaddi 奥阿德, says Morocco should take China''s road sooner or later but offers only vague formulas on land reform, and seems never to have heard of the people''s
      commune; Jaquet-Francillon notes that land redistribution was a brief stage of the Chinese revolution.'
    date: '1960-01-14'
    id: cal.1960-01-14.africa-algeria-morocco
    n: '"雅盖─弗朗西荣：“中国来到了非洲”（续一）" ("Jaquet-Francillon: "China Has Come to Africa" (Continued, I)"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. Names: Ben Barka. Check: the day, the paper that printed the series, and the spelling of the names, which the Chinese gives as 雅盖─弗朗西荣, 雷蒙·让 and 奥阿德.'
    tags:
    - name:ben-barka-mehdi
    - polity:ma
    - polity:prc
    - ok:fields-place
    thread: africa-algeria-morocco
    when: By Jan. 14
```
A:
```yaml
add:
  entry:
    also:
    - china-foreign
    - press-and-broadcasting
    c: '*Cankao xiaoxi* 参考消息 prints the second part of Jaquet-Francillon 雅盖—弗朗西荣''s "China Has Come to Africa," under its own heading: he admits that China''s great achievements weigh heavily in Morocco, but tries to sow discord over land reform and the people''s communes. The part: Ben Barka''s book of four recorded talks with Raymond Jean 雷蒙·让, former head of the French cultural centre at Casablanca, and his words "the only path of progress for underdeveloped countries is the Chinese method"; China''s past, its lag and its mistakes since liberation most resemble Morocco''s. Prime Minister Ibrahim''s chief of staff, Ouaddi 奥阿德, tells the writer that Morocco should take China''s road sooner or later, but offers only vague formulas on land reform and seems never to have heard of the people''s commune.'
    date: '1960-01-14'
    id: cal.1960-01-14.africa-algeria-morocco
    n: '"雅盖─弗朗西荣：“中国来到了非洲”（续一）" ("Jaquet-Francillon: "China Has Come to Africa" (Continued, I)"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. See [[cal.1960-01-13.africa-algeria-morocco]]. Names: Ben Barka. Check: the spelling of the names, which the Chinese gives as 雅盖─弗朗西荣, 雷蒙·让 and 奥阿德.'
    place: peking
    tags:
    - name:ben-barka-mehdi
    - polity:ma
    - polity:prc
    thread: africa-algeria-morocco
    when: Jan. 14
```
B:
```yaml
add:
  entry:
    also:
    - china-foreign
    c: '*Cankao xiaoxi* 参考消息 prints the second part of "China Has Come to Africa," Jaquet-Francillon 雅盖—弗朗西荣''s report from Rabat in *Le Figaro*, Dec. 22–25, 1959. Its subhead: the author grants that China''s achievements have a great effect in Morocco but tries to stir trouble over land reform and the people''s communes. He buys *Morocco and the Maghreb: Problems of Construction, Four Conversations With Ben Barka*, the text of four recorded talks of Ben Barka, former president of the Consultative Assembly and founder of the Moroccan National Union of Popular Forces 摩洛哥人民力量全国联盟, with Raymond Jean 雷蒙·让, former head of the Casablanca French cultural centre. Ben Barka: "the only path of progress for underdeveloped countries is the Chinese method"; "fascination" is the word for most peoples'' attitude toward China, whose past, lag and postwar mistakes most resemble his country''s. On Nov. 16 he told French radio and television the same. Prime Minister Ibrahim''s chief of staff, Ouaddi 奥阿德, says
      Morocco should take China''s road sooner or later but offers only vague formulas on land reform, and seems never to have heard of the people''s commune; the author notes that land redistribution was a brief stage of the Chinese revolution.'
    date: '1960-01-14'
    id: cal.1960-01-14.africa-algeria-morocco
    n: '"Jaquet-Francillon: "China Has Come to Africa" (Continued, I)" 《雅盖─弗朗西荣：“中国来到了非洲”（续一）》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1. See [[cal.1960-01-13.africa-algeria-morocco]]. Names: Ben Barka. Check: the spelling of the names, which the Chinese gives as 雅盖─弗朗西荣, 雷蒙·让 and 奥阿德.'
    tags:
    - name:ben-barka-mehdi
    - polity:ma
    - polity:prc
    - ok:fields-place
    thread: africa-algeria-morocco
    when: Jan. 14
```

## 64. add cal.thread.cambodia
Reader:
(none)
A:
```yaml
add:
  after: cal.thread.burma
  entry:
    c: 'Cambodia: Sihanouk, the government, its neutrality and its neighbors.'
    id: cal.thread.cambodia
    s: Cambodia
  section: th
```
B:
(none)

## 65. add-words cal.1960-01-08.south-asia-3
Reader:
```yaml
add-words:
  after: end
  id: cal.1960-01-08.south-asia-3
  text: '"“纽约时报”评尼赫鲁8日谈话认为他对中印总理会谈的态度较前“缓和”" ("The New York Times, on Nehru''s Talk of the 8th, Finds His Attitude Toward a Meeting of the Chinese and Indian Premiers "Softer" Than Before"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1.'
  words: 'The New York Times, from New Delhi, reads this as a softening of his earlier condition that Peking first withdraw its troops from the occupied border areas: he will decline Zhou''s proposal to meet in the near future but not rule out a later meeting, and cannot say "when, where and on what conditions" a meeting with a good chance of results could be held.'
```
A:
```yaml
add-words:
  after: end
  id: cal.1960-01-08.south-asia-3
  text: '"“纽约时报”评尼赫鲁8日谈话认为他对中印总理会谈的态度较前“缓和”" ("The New York Times, on Nehru''s Talk of the 8th, Finds His Attitude Toward a Meeting of the Chinese and Indian Premiers "Softer" Than Before"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1.'
  words: He will decline Zhou's proposal of a meeting in the near future, and cannot say "when, where and on what conditions" a meeting with a chance of good results could be held; the *New York Times* sees in this a softening of his earlier stand that Peking must first meet conditions, chiefly the withdrawal of its troops from the border areas it holds.
```
B:
```yaml
add-words:
  after: end
  id: cal.1960-01-08.south-asia-3
  text: '"The New York Times, on Nehru''s Talk of the 8th, Finds His Attitude Toward a Meeting of the Chinese and Indian Premiers "Softer" Than Before" 《“纽约时报”评尼赫鲁8日谈话认为他对中印总理会谈的态度较前“缓和”》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1.'
  words: 'The New York Times, from New Delhi, reads this as a softening of his earlier condition that Peking first withdraw its troops from the occupied border areas: he will decline Zhou''s proposal to meet in the near future but not rule out a later meeting, and cannot say "when, where and on what conditions" a meeting with a good chance of results could be held.'
```

## 66. add-words cal.1960-01-11.europe-and-the-alliance-federal-republic-2
Reader:
(none)
A:
```yaml
add-words:
  after: end
  id: cal.1960-01-11.europe-and-the-alliance-federal-republic-2
  text: '"为弥补内部分歧西方四外长四月将再次举行会议" ("To Mend Internal Differences, Four Western Foreign Ministers to Meet Again in April"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3.'
  words: He warns against compromise on Berlin.
```
B:
```yaml
add-words:
  after: end
  id: cal.1960-01-11.europe-and-the-alliance-federal-republic-2
  text: '"To Mend Internal Differences, Four Western Foreign Ministers to Meet Again in April" 《为弥补内部分歧西方四外长四月将再次举行会议》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3. "British Officials Say: Britain and West Germany Differ on West Berlin" 《英国官方人士说：英国西德对西柏林问题观点不同》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3.'
  words: Adenauer tells West Berlin members that the course of last summer's Geneva conference is not valid as a basis for negotiation on Berlin at the coming East–West summit, and warns against compromise on Berlin; reported by Reuters and UPI from London on Jan. 12.
```

## 67. add-words cal.1960-01-11.indonesia-2
Reader:
```yaml
add-words:
  after: end
  id: cal.1960-01-11.indonesia-2
  text: '"印尼报纸透露苏班德里约“视察”目的在于搜集材料为印尼排华辩解" ("Indonesian Paper Reveals Subandrio''s "Inspection" Aims at Gathering Material to Defend Indonesia''s Anti-Chinese Measures"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1.'
  words: The tour is to last five days, not the two first set, with return to Jakarta on the 16th; eleven foreign correspondents go with him, among them reporters of leading Western agencies from the United States, West Germany and India, and Xinhua is the only agency of a socialist country.
```
A:
```yaml
add-words:
  after: end
  id: cal.1960-01-11.indonesia-2
  text: '"印尼报纸透露苏班德里约“视察”目的在于搜集材料为印尼排华辩解" ("Indonesian Paper Reveals Subandrio''s "Inspection" Aims at Gathering Material to Defend Indonesia''s Anti-Chinese Measures"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1.'
  words: The tour, first set for two days, now runs five, with the return to Jakarta on the 16th, Antara says; the eleven foreign correspondents with him include men of leading Western agencies, American, West German and Indian, and none of a socialist country but Xinhua's.
```
B:
```yaml
add-words:
  after: end
  id: cal.1960-01-11.indonesia-2
  text: '"Indonesian Paper Reveals Subandrio''s "Inspection" Aims at Gathering Material to Defend Indonesia''s Anti-Chinese Measures" 《印尼报纸透露苏班德里约“视察”目的在于搜集材料为印尼排华辩解》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1.'
  words: Antara says the tour is to last five days, not the two first set, with return to Jakarta on the 16th; eleven foreign correspondents go with him, among them reporters of leading Western agencies from the United States, West Germany and India, and Xinhua is the only agency of a socialist country.
```

## 68. add-words cal.1960-01-12.china
Reader:
(none)
A:
(none)
B:
```yaml
add-words:
  after: end
  id: cal.1960-01-12.china
  text: '"American Agencies Report: Our Bombay Consulate-General Issues a Statement" 《美国通讯社报道：我驻孟买总领事馆发表声明》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/1/), at 1.'
  words: At a press conference at Bombay on Tuesday Consul-General Zhang Jiping 张吉平 reads a statement of several thousand words, drawn from Zhang Qianyu 张谦豫's report, that American consulate staff kidnapped a Chinese diplomat in the apparent defection and threatened his life unless he agreed to cooperate; the affair led to a U.S. Marine being beaten in November. He declines to say how China treated the American. Xinhua broadcasts the statement and Peking Radio carries it. AP, Tokyo; UPI, London and Bombay.
```

## 69. add-words cal.1960-01-12.european-community
Reader:
```yaml
add-words:
  after: end
  id: cal.1960-01-12.european-community
  text: '"西方十三国经济会议开幕美国提出加强控制西欧的三点建议" ("Western Thirteen-Nation Economic Conference Opens; U.S. Makes Three Proposals to Tighten Control of Western Europe"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3.'
  words: 'Dutch Foreign Minister Luns is chosen chairman of the two-day meeting. Dillon''s proposals are procedural: a study of whether a successor to the OEEC is advisable, a matter for the twenty governments in or tied to the OEEC (the United States and Canada as observers or associates) after full discussion by senior officials, with working papers drafted by a group of three, one for the Seven, one for the Six and one for the other OEEC members and associates; for aid, in the eighteen months before the new body forms, an informal group of countries able to make effective, long-term, bilateral contributions, consulting the World Bank, the OEEC and others; and an agreement to meet on the European trade questions named in the Dec. 21 communiqué, the thirteen-nation committee to go on meeting for this. The Six meet at the French Foreign Ministry after the evening session; the Seven''s ministers at the British Embassy next morning.'
```
A:
```yaml
add-words:
  after: end
  id: cal.1960-01-12.european-community
  text: '"西方十三国经济会议开幕美国提出加强控制西欧的三点建议" ("Western Thirteen-Nation Economic Conference Opens; U.S. Makes Three Proposals to Tighten Control of Western Europe"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3.'
  words: 'Dutch Foreign Minister Luns is chosen chairman of the two-day meeting. Dillon''s proposals are procedural: a study of whether a successor to the OEEC is advisable, a matter for the twenty governments in or tied to the OEEC (the United States and Canada as observers or associates) after full discussion by senior officials, with working papers drafted by a group of three, one for the Seven, one for the Six and one for the other OEEC members and associates; for aid, in the eighteen months before the new body forms, an informal group of countries able to make effective, long-term, bilateral contributions, consulting the World Bank, the OEEC and others; and an agreement to meet on the European trade questions named in the Dec. 21 communiqué, the thirteen-nation committee to go on meeting for this.'
```
B:
```yaml
add-words:
  after: end
  id: cal.1960-01-12.european-community
  text: '"Western Thirteen-Nation Economic Conference Opens; U.S. Makes Three Proposals to Tighten Control of Western Europe" 《西方十三国经济会议开幕美国提出加强控制西欧的三点建议》, [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3.'
  words: 'Dutch Foreign Minister Luns is chosen chairman of the two-day meeting. Dillon''s proposals are procedural: a study of whether a successor to the OEEC is advisable, a matter for the twenty governments in or tied to the OEEC (the United States and Canada as observers or associates) after full discussion by senior officials, with working papers drafted by a group of three, one for the Seven, one for the Six and one for the other OEEC members and associates; for aid, in the eighteen months before the new body forms, an informal group of countries able to make effective, long-term, bilateral contributions, consulting the World Bank, the OEEC and others; and an agreement to meet on the European trade questions named in the Dec. 21 communiqué, the thirteen-nation committee to go on meeting for this.'
```

## 70. check cal.1960-01-12.china
Reader:
(none)
A:
(none)
B:
```yaml
check:
  id: cal.1960-01-12.china
  text: 'Check: the date of the incident, Nov. 29 in the AP and UPI reports and Nov. 26 in the State Department''s account (CKXX, Jan. 14, 1960, at 1).'
```

## 71. follows cal.1960-01-11.europe-and-the-alliance-britain
Reader:
(none)
A:
```yaml
follows:
  add:
  - cal.1960-01-11.europe-and-the-alliance-federal-republic-2
  id: cal.1960-01-11.europe-and-the-alliance-britain
```
B:
(none)

## 72. names cal.1960-01-12.european-community
Reader:
(none)
A:
(none)
B:
```yaml
names:
  add:
  - Dillon
  id: cal.1960-01-12.european-community
  tags:
  - name:dillon-c-douglas
```

## 73. primary cal.1960-01-11.europe-and-the-alliance-federal-republic-2
Reader:
(none)
A:
```yaml
primary:
  id: cal.1960-01-11.europe-and-the-alliance-federal-republic-2
  true: With the Geneva foreign ministers' conference ended ... where it stopped.
  text: '"英国官方人士说：英国西德对西柏林问题观点不同" ("British Officials Say: Britain and West Germany Differ on West Berlin"), [*Cankao xiaoxi* 参考消息, Jan. 14, 1960](https://cn.govopendata.com/cankaoxiaoxi/1960/01/14/3/), at 3.'
```
B:
(none)
