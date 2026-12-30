"""The threads an entry's line calls for, by its words (the owner, Dec. 29, 2026: his notes on the threads; C4 [3d69]).

    python3 -I tools/threads/by_words.py --dry-run [--show N] [--only THREAD]   counts, and N examples of each thread
    python3 -I tools/threads/by_words.py [--only THREAD]                        the calendar's `thread:` and `also:` written

STYLE
 1. A rule is a row of RULES: the thread, the words, and the entries it may take (US: the entry's own thread, or the one
    over it, is a "U.S.:" thread; ABROAD: it is not; else a test). The words must be the entry's matter: twice in its
    line, or once in its first 90 characters (LOOSE rows: once anywhere; TWICE rows: twice). BLANK is passed over: a
    committee's name, a cotton coat, a central bank, an address "on radio and television", a station taken in a coup.
 2. A subthread takes the place of the thread over it (C4: a thread never sits beside one above it): where the parent
    was the entry's `thread:`, the subthread is; else it goes in `also:`. Any other thread is added at the end of `also:`.
 3. The Defense subthreads (missiles, air, sea, force levels) take the entries Defense itself holds. An entry whose line
    tells three or more of them is Defense's own (a budget, a posture statement).
 4. Press and broadcasting is an old name: each of its entries goes to Broadcasting, Press, or both, by its words; one
    with neither's goes to Press. An entry of another country's goes to "U.S.: Press" or "U.S.: Broadcasting" only
    where its line names an American paper, agency, network, newsman or official (AMERICAN) before any foreign
    paper (FOREIGN); else to Press and Radio and television, every country's.
 5. A Comecon entry that names one member and no other state, body or dealing abroad is that member's (one_state). An
    entry tagged state:ny in the States' and cities' threads is New York's too. Other countries' trade, aid and migration are
    in Trade, Foreign aid and Migration, not in "U.S.: Trade" and the rest (not_ours).
 6. A tag no-thread:SLUG on an entry keeps a thread off it.
 7. It was run once over the calendar (Dec. 30, 2026). Each rule was then read, a sample or the whole; the tags found wrong
    are in notes/threads/mended-2026-12-30.tsv, with the rates in notes/toolkit-2026-12-30.md, and the rules were made
    narrower. Do not run it over the calendar again: a second run puts back what a reader took off.
"""
import argparse
import collections
import os
import random
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))

URL = re.compile(r"\]\([^)]*\)")
_ON = r"(?:[Rr]adio|[Tt]elevision|TV)\b(?:(?:,| and) (?:radio|television))?"
BLANK = re.compile(
    r"(?:House|Senate) Banking(?: and Currency)?|Banking (?:and Currency|Subcommittee|Committee)|"
    r"[Aa]ntitrust(?: and [Mm]onopoly)? (?:[Ss]ubcommittee|[Cc]ommittee)(?![^.]{0,140}(?:drug|price|monopol))|"
    r"cotton(?:-padded)? (?:shoes|coats?|clothes|jackets?|quilts?|tunic)|blood[- ]sugar|sugar sifter|coal[- ]tar|"
    r"vice-minister of grain|Minister of (?:Grain|Textiles)|"
    # money's own banks: the central ones, the gold pool's, the lending ones, a river's, a surname
    r"(?:[Cc]entral|[Ww]orld|International|Inter-American Development|Asian Development|African Development|Export-Import|State|"
    r"Swiss|French|British|German|foreign|tissue|eye|blood|soil|West|left|right|north|south|east|river) [Bb]ank(?:s|ers?|ing)?\b|"
    r"[Bb]anks of the|(?:Ernie|Dennis|Willie) Banks|"
    # what is only said on the air, or by a station, or lost in a coup
    r"(?:on|by|over|for|via|through) (?:(?!the|a\b)[\w*'.-]+ ){0,3}?(?:the |a )?(?<!color )" + _ON +
    r"(?! (?:news|exchange|stations?|corporation|process|networks?|service|frequenc|time\b))|, radio and television(?=[,.;:]|$)|" + _ON +
    r" (?:talk|statement|address|interview|speech|appearance|reporters?|debate|call|programs?|sets?|cameras?|crews?|message|broadcast on|audience|viewers)\w*|"
    r"[Bb]roadcasts? to the (?:nation|people|country|troops)|"
    r"(?:interview with|told|tells|to|by) the Voice of America|Voice of America(?:,? (?:still |also )?(?:calls|gives|says|reports|quotes|from)\b)|"
    r"(?:seiz|tak|occup|attack|surround|captur|hold|guard|shell|storm)\w* (?:[^.;:]{0,50}\W)?radio stations?|"
    r"radio stations? (?:is |are |was |were )?(?:taken|seized|attacked|occupied|surrounded|captured|held)|"
    r"[A-Z]\w+ Broadcasting (?:Corporation|System|Company|Commission)|"
    r"(?:Information(?:,? and|,)|[Ii]nformation and) [Bb]roadcasting|"
    # the carriers that are not ships, and the ships that are not missiles
    r"(?:commercial|private|personnel|troop|armored|cargo|supplemental|certificated|air|common|contract|scheduled|motor|rail|"
    r"Air Fleet|M-113|worldwide) carriers?|(?<=waterway )carriers|guided[- ]missile(?= (?:cruisers?|frigates?|destroyers?|ships?))|[Mm]issile [Cc]risis|"
    r"[Nn]aval (?:[Pp]etroleum|[Oo]il|[Aa]ir [Ss]tation)|[Ww]atershed (?=where|in history|year)")
AMERICAN = re.compile(
    r"\b(?:New York (?:\*?Times|\*?Herald|\*?Post|\*?Daily|\*?World|\*?Journal)|Herald Tribune|Washington (?:\*?Post|\*?Star|\*?Evening Star|\*?Daily News)|\*?Time\b\*|Newsweek|"
    r"Wall Street Journal|U\.S\. News|Saturday Evening Post|Saturday Review|New Republic|\*(?:The )?Nation\*|National (?:Review|Guardian|Observer)|"
    r"Reporter\*|Commentary\*|Ramparts|Esquire|Harper's|Atlantic\*|Fortune|Foreign Affairs|Aviation Week|Parade|Associated Press|AP|UPI|United Press|Hearst|Scripps|Luce|"
    r"CBS|NBC|ABC|Voice of America|USIA|Meet the Press|Face the Nation|Issues and Answers|National Press Club|"
    r"Murrow|Lippmann|Reston|Alsops?|Sulzberger|Krock|Pearson|Jack Anderson|Drummond|Childs|Kraft|Evans and Novak|Rowland Evans|Higgins|I\. F\. Stone|Theodore White|Sevareid|"
    r"Cronkite|Szulc|Halberstam|Sheehan|Browne|Bigart|Salisbury|Frankel|Arnett|Mohr|Schlesinger|Salinger|Hagerty|Moyers|Christian|Mecklin|Zorthian|MACV|"
    r"Kennedy|Johnson|Eisenhower|Nixon|Rusk|McNamara|Harriman|Bundy|Lodge|Westmoreland|Lincoln White|"
    r"the State Department|the White House|"
    r"(?:American|U\.S\.|US|Washington) (?:press|newspaper|reporter|correspondent|journalist|newsm[ea]n|news|columnist|publicist|television|network|radio|magazine|publisher|papers)\w*|"
    r"Christian Science Monitor|Miami (?:News|Herald)|Life|Look|Baltimore|Chicago|Los Angeles|Boston Globe|Denver Post|Louisville|St\. Louis Post)\b")
# a paper or an agency of another country: its word on America is not the American press
FOREIGN = re.compile(
    r"\b(?:Xinhua|New China News|Renmin|Reuters|AFP|Agence France|Kyodo|NHK|TASS|Tass|Tanjug|DPA|dpa|ANSA|Pravda|Izvestia|Le Monde|Figaro|Humanit|"
    r"Die Welt|Die Zeit|Spiegel|Bild|Frankfurter|Allgemeine|Zeitung|Anzeiger|Ta Kung|Wen Wei|Wen Hui|Guardian|Observer|Economist|Financial Times|Daily Telegraph|Daily Express|"
    r"Daily Mail|Daily Herald|Daily Mirror|Sunday Times|Times\*? of London|London \*?Times|The Times\*? (?:lays|says|of)|New Statesman|Hindu\w*|Times\*? of India|Statesman|Asahi|"
    r"Mainichi|Yomiuri|Nhan Dan|Nhân Dân|Al[- ]Ahram|Politika|Borba|Trybuna|Scînteia|Rude Pravo|Rudé Právo|Neues Deutschland|Granma|Revoluci|Hoy\*|"
    r"(?:foreign|Soviet|British|French|German|Japanese|Indian|Italian|Polish|Danish|Swedish|Chinese|Yugoslav|Egyptian|Cuban|Saigon|Vietnamese|Belgian|Dutch|Israeli|Arab|Canadian|"
    r"Czech\w*|Hungarian|Pakistani|Thai|Korean|Indonesian|Turkish|Greek) (?:press|newspaper|paper|correspondent|journalist|reporter|news|weekly|daily|magazine|editor)\w*)")
STATES = {"states-and-cities", "state-and-city-finance", "governors", "mayors", "state-constitutions", "legislatures",
          "state-legislatures", "cities-and-housing", "labor-disputes", "states-and-cities-ocean-hill"}
PEOPLE = ("king", "elections", "robert-kennedy", "transition", "civil-rights", "march-on", "sit-ins", "freedom-rides",
          "assassination", "students", "voting-rights", "desegregation", "mississippi", "alabama", "black-nationalism")


def us(t):
    return t["us"]


def abroad(t):
    return not t["us"]


def us_not(*heads):
    return lambda t: t["us"] and not t["own"].startswith(heads)


def not_in(*heads):
    return lambda t: not t["own"].startswith(heads)


def foreign_grain(t):
    """China's own grain is its Famine's and its Agriculture's; its purchases abroad are Grains'."""
    return not t["own"].startswith(PEOPLE) and (not t["own"].startswith("china") or t["own"].startswith("china-foreign"))


RULES = [
    ("antitrust", r"\b[Aa]ntitrust\b|\bSherman (?:Antitrust )?Act|\bClayton Act|\bprice[- ]fixing|\bprice[- ]rigging|"
                  r"Federal Trade Commission", us_not(*PEOPLE)),
    ("banking", r"(?<!World )(?<!Export-Import )(?<!West )(?<!Development )(?<!food )(?<!river )(?<!blood )"
                r"\b(?:[Bb]ank(?:s|ing|ers)|(?:[Nn]ational|[Ss]tate|[Cc]ommercial|[Ss]avings) bank|[Bb]ank (?:holding|merger|credit|loan|failure)\w*)\b|"
                r"Comptroller of the Currency|\bFederal Deposit Insurance|[Ss]avings and loan", us_not(*PEOPLE)),
    ("balance-of-payments", r"\b[Bb]alance[- ]of[- ]payments\b|\bpayments deficit\b", us_not(*PEOPLE)),
    ("coal", r"\bcoal\b|\bUnited Mine Workers", us_not(*PEOPLE)),
    ("electric-power", r"\belectric(?:al|ity)? (?:power|utilit)\w*|\belectricity\b|\b(?:public|private) power\b|"
                       r"\bpower (?:companies|plants?|lines?|dams?|projects?)\b|Tennessee Valley Authority|\bTVA\b|Federal Power Commission|"
                       r"\bBonneville Power|\b[Hh]ydroelectric|\bkilowatts?\b", us_not("press", *PEOPLE)),
    ("federal-taxes", r"(?<!poll )(?<!poll-)\b(?:[Tt]ax(?:es|ation)?|[Ss]urcharge)\b|\bInternal Revenue|\bdepletion allowance",
     lambda t: t["us"] and t["own"].startswith(("economy", "congress", "program", "jobs-and-wages", "transportation",
                                                "lobbying", "social-security", "opinion", "oil", "labor", "vietnam-supp"))),
    ("state-and-local-taxes", r"(?<!poll )(?<!poll-)\b[Tt]ax(?:es|ation)?\b", lambda t: t["own"] in STATES),
    ("waters", r"\b(?:dams?|reservoirs?|[Rr]ivers? and [Hh]arbors|flood control|[Rr]eclamation|irrigation|"
               r"water (?:supply|pollution|resources?|projects?|rights?|shortage|bonds?)|[Dd]esalting|desalination|Seaway|"
               r"Columbia River|Colorado River|waterways?|watersheds?|navigable)\b", us_not("foreign-aid", "economy", "trade", *PEOPLE)),
    ("freedom-of-information", r"[Ff]reedom of information|[Ee]xecutive privilege|\bright to know|"
                               r"withh[eo]ld\w* (?:information|documents|papers) from", us),
    ("automobiles", r"\b(?:automobiles?|motor cars?|auto (?:makers?|workers?|industry|plants?|safety|sales|output)|General Motors|"
                    r"Chrysler|Volkswagen|Ford Motor|automakers?|passenger cars|car (?:makers?|sales|output))\b", not_in(*PEOPLE)),
    ("fisheries", r"\b(?:fisher(?:y|ies|men)|fishing (?:rights?|limits?|zones?|grounds?|industry|fleets?|agreement|dispute|treaty)|"
                  r"trawlers?|tuna|salmon|herring|whal(?:es?|ing)|shrimp\w*)\b", not_in("vietnam", "laos", "cuba-bay", *PEOPLE)),
    ("grains-rice", r"\brice\b", foreign_grain),
    ("grains", r"\b(?:grains?|wheat|corn|maize|barley|sorghum|feed grains?)\b", foreign_grain),
    ("sugar", r"\bsugar\b(?! (?:mill|cane) (?:strike|worker))", not_in(*PEOPLE)),
    ("textiles-and-fibers", r"\b(?:textiles?|cotton|wool(?:en)?|yarn|rayon|nylon|raw silk|jute|garments?|synthetic fib\w+)\b",
     not_in("china-mao", "china-leadership", "china-famine", *PEOPLE)),
    ("migration", r"\b(?:refugees?|(?:im|e)migrat\w+|(?:im|e)migrants?|migrants?|resettle\w*|repatriat\w+|guest workers?|foreign workers)\b",
     lambda t: not t["us"] and not {"immigration", "overseas-chinese"} & t["all"]),
    ("radio-and-television", r"\b(?:[Tt]elevision|[Bb]roadcasting|[Bb]roadcasts? to|[Rr]adio (?:stations?|networks?|and television|service)|"
                             r"transmitters?|jamming|Voice of America|Radio Free Europe|Radio Liberty)\b", abroad, "TWICE"),
    ("china-collectivization", r"\b(?:[Cc]anteens?|[Mm]ess halls?|[Cc]ollectiviz\w+|[Cc]ommunaliz\w+|[Cc]ommune (?:system|movement|management)|"
                               r"[Uu]rban communes|[Rr]ural communes|[Pp]eople's communes|unit of account(?:ing)?|collective (?:farms?|economy|ownership))\b",
     lambda t: t["own"].startswith("china") and not {"china-sixty-articles", "china-twelve-articles"} & t["all"]),
    ("collectivization", r"\b(?:[Cc]ollectiviz\w+|[Cc]ollective farms|agricultural cooperativ\w+)\b",
     lambda t: not t["own"].startswith("china") and not t["us"]),
    ("overseas-chinese", r"\b[Oo]verseas Chinese\b|\bChinese (?:nationals|residents|traders|minority) (?:in|of) (?!China)",
     lambda t: True),
    ("taiwan", r"\b(?:Taiwan|Formosa|Taipei|Nationalist China|Chiang Kai-shek|Republic of China(?! )|two Chinas?|two-China)\b",
     not_in("vietnam", "laos-", "china-mao", "china-leadership", "china-army", "foreign-aid", "economy")),
    ("steel", r"\b(?:steel(?!workers' Hall)|steelworkers|pig iron|iron ore|blast furnaces?)\b", us_not(*PEOPLE), "TWICE"),
    ("china-industry-steel", r"\b(?:steel|pig iron|iron ore|blast furnaces?|rolling mills?)\b",
     lambda t: t["own"].startswith(("china-industry", "china-economy", "china-third", "china-shanghai-1960")), "TWICE"),
    ("iron-and-steel", r"\b(?:steel|pig iron|iron ore|steelworks|ironworks|blast furnaces?|rolling mills?)\b",
     lambda t: not t["us"] and not t["own"].startswith(("china", "vietnam", "laos")), "TWICE"),
]
PARTIES = ("French|Italian|Indian|Indonesian|Japanese|British|Iraqi|Syrian|Egyptian|Greek|Spanish|Portuguese|Belgian|Finnish|Swedish|"
           "Austrian|West German|Swiss|Dutch|Danish|Norwegian|Cypriot|Israeli|Iranian|Sudanese|Algerian|Moroccan|Tunisian|Lebanese|"
           "Jordanian|Turkish|Burmese|Malayan|Philippine|Thai|Australian|New Zealand|Canadian|American|Ceylonese|Argentine|Brazilian|Chilean|"
           "Venezuelan|Colombian|Peruvian|Bolivian|Mexican|Uruguayan|Ecuadorian|Guatemalan|Salvadoran|Honduran|Costa Rican|Paraguayan|Dominican")
RULES += [
    ("communist-parties-abroad", rf"\b(?:{PARTIES}) (?:Communist(?:s\b| Party| Parties| leaders?)|CP\b)|"
     r"Communist Part(?:y|ies) (?:of|in) (?!China|the Soviet|Viet|Cuba|Czech|Bulg|Hung|Rom|Alb|Pol|Yug|Kor)[A-Z]\w+|\b(?:PKI|PCF|PCI|KKE|AKEL|Tudeh)\b",
     not_in("china-mao", *PEOPLE)),
    ("soviet-union-defense-missiles", r"\b(?:Soviets?'?|Russian|Khrushchev\S*|Malinovsky\S*) (?:[\w-]+ ){0,3}(?:missiles?|rocket tests?|ICBMs?)\b",
     lambda t: t["own"].startswith("soviet-union") and "defense-soviet-forces" not in t["all"]),
]
JOINT = re.compile(r"\b(?:[Cc]ooperat\w*|[Jj]oint\w*|exchange\w*|Dryden|Blagonravov|treaty|agree\w*|propos\w*|together|talks?|offer\w*|Webb)\b")
BLOC = {"romania": r"R[ou]*manian?s?|Bucharest", "hungary": r"Hungar(?:y|ians?)|Budapest", "poland": r"Poland|Polish|Poles|Warsaw(?! (?:Pact|Treaty))",
        "czechoslovakia": r"Czechoslovak\w*|Czechs?|Slovak\w*|Prague", "east-germany": r"East German\w*|GDR|Ulbricht",
        "bulgaria": r"Bulgarian?s?|Sofia", "albania": r"Albanian?s?|Tirana", "mongolia": r"Mongolian?s?|Ulan ?[Bb]ator"}
OTHERS = re.compile(r"\b(?:Comecon|CMEA|Council for Mutual|Warsaw (?:Pact|Treaty)|bloc|satellites?|Soviet\w*|Moscow|USSR|Khrushchev|Brezhnev|Chin\w+|Peking|"
                    r"American?s?|United States|Washington|U\.S\b|West\w* German\w*|Bonn|Austria\w*|Vienna|Yugoslav\w*|France|French|Paris|Brit\w+|London|"
                    r"Ital\w+|Rome|Japan\w*|India\w*|Turk\w+|Greek|Greece|Denmark|Danish|Swed\w+|Swiss|Vatican|Pope|Israel\w*|Egypt\w*|UAR|Cuba\w*|"
                    r"Korea\w*|Vietnam\w*|Indonesia\w*|Berlin|Germany|trade agreement|delegation|ambassador|[Ee]mbassy|minister of foreign|Foreign Minister|"
                    r"[Tt]reaty|[Aa]greement|exports?|imports?|visits?|arrives?)\b")


ANY_US = re.compile(r"\b(?:America\w*|United States|US|Washington|State Department|Department of State|Congress(?:man|ional)?|Miami|Florida|Tampa|Voorhees|Dade|Commerce Department|Senat\w+|Eisenhower|"
                    r"Kennedy|Johnson|Nixon|Dillon|Herter|Rusk|Ball|Blumenthal|Roth|Rostow|Bundy|McNamara|Harriman|Clay Committee|AID|ICA|DLF|Export-Import|"
                    r"PL[- ]?480|P\.L\.|Public Law|Mutual Security|MAP|Peace Corps|CQ|the Embassy|dollars?|the House|House (?:passes|votes|Foreign)|Fulbright|Passman|conferees)\b|\$|\bU\.S\.|\bH\.R\.|\bS\. \d")
OUR_SOURCE = re.compile(r"history\.state\.gov|\[\[w\.(?:frus|cq-)|Pub\. Papers|govinfo|millercenter|jfklibrary|\bNARA\b|FRUS|\bStat\.|\b[HS]\. ?R(?:ep|ept|es)\b|\bCQ\b")
WORLD = {"trade": "trade-world", "foreign-aid": "foreign-aid-world", "immigration": "migration"}


def not_ours(lst, e, c):
    """An entry of other countries' trade, aid or migration, with no word of the United States in its line and no American
    record in its note, is in the thread of every country's, not in "U.S.: Trade" (threads.py, STYLE 11)."""
    all_ = [e["thread"]] + list(e.get("also") or [])
    if "immigration" in all_ and "cuba" in all_:              # the Cubans in Florida
        return []
    if not set(all_) & set(WORLD) or ANY_US.search(c) or OUR_SOURCE.search(str(e.get("n") or "")):
        return []
    tops = [str((lst.threads().get(lst.thread_line(t)[-1]) or {}).get("s")) for t in all_ if t not in WORLD]
    if not tops or any(s.startswith("U.S.: ") for s in tops):
        return []
    out = [WORLD.get(t, t) for t in all_]
    e["thread"] = out[0]
    put_also(e, out[1:])
    return [WORLD[t] for t in all_ if t in WORLD]


def one_state(lst, e, c):
    """A Comecon entry on one member's own affairs is that member's, not Comecon's (the owner, Dec. 29, 2026)."""
    all_ = [e["thread"]] + list(e.get("also") or [])
    if "comecon" not in all_:
        return []
    named = [k for k, rx in BLOC.items() if re.search(r"\b(?:" + rx + r")\b", c)]
    if len(named) != 1 or e["thread"] not in {"comecon", *BLOC} or OTHERS.search(c) or "keep-thread:comecon" in (e.get("tags") or []):
        return []
    out = [t for t in dict.fromkeys(named[0] if t == "comecon" else t for t in all_)]
    e["thread"] = out[0]
    put_also(e, out[1:])
    return named


DEFENSE = [
    ("defense-missiles", r"\b(?:[Mm]issiles?|ICBMs?|IRBMs?|Minuteman|Polaris|Atlas|Titan|Skybolt|Nike|Hound Dog|Pershing|Bomarc|"
                         r"Hawks?|Zeus|MIRV|Poseidon|Snark)\b"),
    ("defense-air", r"\b(?:B-(?!59\b|75\b)\d\d\w?|F-\d+\w?|RS-70|TFX|C-(?!19\b)\d+\w?|bombers?|fighter(?:s|-bombers?| planes?| squadrons?| wings?)|airlift|MATS|Military Air Transport|Civil Reserve Air Fleet|"
                    r"airborne alert|Strategic Air Command|SAC|manned aircraft|air (?:wings?|defense|transport))\b"),
    ("defense-sea", r"\b(?:the Navy|Navy's|[Nn]aval|(?:aircraft|attack) carriers?|carriers?|submarines?|destroyers?|frigates?|cruisers?|"
                    r"(?:Sixth|Seventh|Atlantic|Pacific) Fleet|shipyards?|shipbuilding|warships?)\b"),
    # American forces and bases only; another army's troops are not these
    ("defense-force-levels", r"\b(?:American|U\.S\.|US|United States|our) (?:[\w-]+ ){0,3}(?:troops?|forces|bases?|divisions?|dependents|garrison) "
                             r"(?:in|from|abroad|overseas|on Okinawa|at Gu)\b|\bAmerican divisions\b|overseas (?:bases|dependents)|bases (?:abroad|overseas)|"
                             r"\b(?:troops?|dependents|divisions?) (?:brought |sent |kept )?(?:home |back )?(?:from|in) (?:Europe|Germany|Korea|Japan|Okinawa|Thailand)\b|"
                             r"\bforce levels?\b|\b[Rr]edeploy\w* (?:from|of (?:American|U\.S\.))"),
]
AIRED = re.compile(r"\b(?:[Tt]elevis\w+|TV|[Bb]roadcast\w*|[Rr]adio|FCC|Federal Communications|CBS|NBC|ABC|[Nn]etworks?|on the air|"
                   r"Meet the Press|Face the Nation|Issues and Answers|Cronkite|Huntley|Brinkley|Murrow|Minow|"
                   r"(?:TV|television|radio) stations?|equal time)\b")
PRINT = re.compile(r"\b(?:[Nn]ewspaper\w*|[Mm]agazines?|[Cc]olumn(?:s|ist|ists)?|[Ee]ditor\w*|[Rr]eporters?|[Pp]ress|[Jj]ournalis\w+|"
                   r"[Pp]ublish\w*|[Cc]orrespondents?|wire service|Associated Press|UPI|libel|\*[^*]*(?:Times|Post|Newsweek|Time|Life|Look|"
                   r"Tribune|News|Herald|Star|Journal|Republic|Nation|Review|Digest|World)\*?)\b")


def told(rx, line, how=""):
    m = rx.search(line)
    if not m:
        return False
    return how == "LOOSE" or how != "TWICE" and m.start() < 90 or bool(rx.search(line, m.end()))


def add(lst, e, slug):
    """STYLE 2; whether the entry changed."""
    if f"no-thread:{slug}" in (e.get("tags") or []):
        return False
    also = list(e.get("also") or [])
    have = {s for t in [e["thread"]] + also for s in lst.thread_line(t)}
    if slug in have:                                  # it, or a subthread of it
        return False
    over = set(lst.thread_line(slug)) - {slug}
    also = [t for t in also if t not in over]
    if e["thread"] in over:
        e["thread"] = slug
    else:
        also.append(slug)
    put_also(e, also)
    return True


def put_also(e, also):
    also = [t for t in dict.fromkeys(also) if t != e["thread"]]
    if also:
        e["also"] = also
    else:
        e.pop("also", None)


def about(lst, e):
    line = lst.thread_line(e["thread"])
    top = lst.threads().get(line[-1]) or {}
    return {"own": e["thread"], "us": str(top.get("s")).startswith("U.S.: "),
            "all": {s for t in [e["thread"]] + list(e.get("also") or []) for s in lst.thread_line(t)}}


def press(lst, e):
    """STYLE 4."""
    old, threads = "press-and-broadcasting", [e["thread"]] + list(e.get("also") or [])
    if old not in threads:
        return []
    c = URL.sub("]", str(e.get("c") or ""))
    aired, printed = bool(AIRED.search(c)), bool(PRINT.search(c))
    new = (["broadcasting"] if aired else []) + (["press"] if printed or not aired else [])
    if aired and printed and AIRED.search(c).start() > PRINT.search(c).start():
        new.reverse()
    tops = [str((lst.threads().get(lst.thread_line(t)[-1]) or {}).get("s")) for t in threads if t != old]
    ours = about(lst, e)["us"] and not (threads[0] == old and tops and not any(s.startswith("U.S.: ") for s in tops))
    here, there = AMERICAN.search(c), FOREIGN.search(c)
    if not ours and (not here or there and there.start() < here.start()):
        new = [{"press": "press-world", "broadcasting": "radio-and-television"}[t] for t in new]
    out = [t for x in threads for t in (new if x == old else [x])]
    out = [t for t in out if f"no-thread:{t}" not in (e.get("tags") or [])] or new
    e["thread"] = out[0]
    put_also(e, out[1:])
    return new


def entry(lst, e, only=None):
    """The threads the rules put on an entry, in place: their slugs."""
    did = [] if only and only not in ("press", "broadcasting") else press(lst, e)
    c = BLANK.sub(lambda m: "_" * len(m.group(0)), URL.sub("]", str(e.get("c") or "")))
    got = about(lst, e)
    for slug, rx, may, *how in RULES:
        if (not only or only == slug) and may(got) and told(re.compile(rx), c, *how) and add(lst, e, slug):
            did.append(slug)
    if not only:
        did += one_state(lst, e, c) + not_ours(lst, e, c)
        if [t for t in e.get("tags") or [] if t.startswith("state:")] == ["state:ny"] and got["own"] in STATES - {"labor-disputes"} and add(lst, e, "new-york"):
            did.append("new-york")
        if "soviet-union-space" in [e["thread"]] + list(e.get("also") or []) and JOINT.search(c) \
                and re.search(r"\b(?:America\w*|United States|U\.S\.|NASA|Kennedy|Eisenhower|Johnson|Washington|joint\w*|cooperat\w*)\b", c) \
                and add(lst, e, "soviet-union-space-cooperation"):
            did.append("soviet-union-space-cooperation")
    if "defense" in [e["thread"]] + list(e.get("also") or []):
        hits = [(s, len(re.findall(rx, c))) for s, rx in DEFENSE if told(re.compile(rx), c)]
        if 0 < len(hits) < 3:
            for s, _ in sorted(hits, key=lambda x: -x[1]):
                if (not only or only == s) and (add(lst, e, s) or s == e["thread"]):
                    did.append(s)
    return did


def by_list(lst, path):
    """A list of a reader's or the owner's: an entry a row, its id, then +SLUG (add), -SLUG (off), ^SLUG (first)."""
    for row in open(path, encoding="utf-8"):
        eid, _, ops = row.rstrip("\n").partition("\t")
        if not eid or eid.startswith("#"):
            continue
        yield "cal." + eid.removeprefix("cal."), ops.split()


def apply_ops(lst, e, ops):
    was = [e["thread"]] + list(e.get("also") or [])
    now = list(was)
    for op in ops:
        kind, slug = op[0], op[1:]
        if kind == "-":
            now = [t for t in now if t != slug]
        else:
            over = set(lst.thread_line(slug)) - {slug}
            first = now[:1] and now[0] in over
            now = [t for t in now if t not in over and t != slug or (kind == "+" and t == slug)]
            if slug not in now:
                now.insert(0 if kind == "^" or first else len(now), slug)
    if not now:
        raise SystemExit(f"{e['id']}: no thread left")
    e["thread"] = now[0]
    put_also(e, now[1:])
    return was != now


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--show", type=int, default=0)
    ap.add_argument("--part", default="1/1", help="2/3: the second third of the section files (parts may run at once)")
    ap.add_argument("--only")
    ap.add_argument("--list", help="apply this list (by_list) in place of the rules")
    a = ap.parse_args(argv)
    from bib import store
    series = store.Series(ROOT)
    cal = series.lists["cal"]
    if a.list:
        want, sections, bad = dict(by_list(cal, a.list)), set(), []
        for eid, ops in want.items():
            hit = series.get(eid)
            bad += [f"{eid}: no such entry"] if not hit else []
            bad += [f"{eid}: no thread {o[1:]}" for o in ops if o[1:] not in cal.threads()]
            if hit and not bad and apply_ops(cal, hit[2], ops):
                sections.add(hit[1])
        print("\n".join(bad) or f"{len(want)} rows; {len(sections)} sections")
        for sec in () if bad or a.dry_run else sections:
            series.save_section(sec)
        return
    ex, touched = collections.defaultdict(list), []
    k, n = map(int, a.part.split("/"))
    for i, sec in enumerate(cal.walk()):
        if i % n != k - 1:
            continue
        hit = False
        for e in sec.entries:
            if "when" in e:
                was = [e["thread"]] + list(e.get("also") or [])
                for s in entry(cal, e, a.only):
                    ex[s].append((e["id"], was, str(e.get("c") or "")))
                    hit = True
        if hit:
            touched.append(sec)
    random.seed(3)
    for s, x in sorted(ex.items()):
        print(f"{s}: {len(x)}")
        for i, was, c in random.sample(x, min(a.show, len(x))):
            print(f"   {i} [{', '.join(was)}] {c[:190]}")
    if not a.dry_run:
        for sec in touched:
            series.save_section(sec)


if __name__ == "__main__":
    main()
