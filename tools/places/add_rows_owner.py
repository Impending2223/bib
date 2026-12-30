#!/usr/bin/env python3
"""Add the gazetteer rows of the owner's notes on places (Dec. 30, 2026) and set the regions of existing rows.

STYLE
 1. Edits sources/places.yaml as text: a new row is put before the first row whose key sorts after its own; an existing
    row keeps its lines and takes only the fields set here. Nothing else is rewritten.
 2. A row whose key is there already is left as it is, so a second run changes nothing.
 3. Indonesia's provinces (dates): Jakarta split from West Java Aug. 28, 1961, Central Sulawesi from the north Apr.
    13, 1964 (en.wikipedia, West_Java, Central_Sulawesi); Lampung from South Sumatra Mar. 18, 1964 (id.wikipedia,
    Lampung: Law 14/1964); Southeast Sulawesi Apr. 27, 1964 (en.wikipedia, Southeast_Sulawesi); Bengkulu Nov. 18,
    1968 (en.wikipedia, Bengkulu).
 4. Romania: regions until Feb. 16, 1968, counties from the 17th (en.wikipedia, Counties_of_Romania, gives the year;
    the day is unsourced).
"""
import os
import re
import sys

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sources", "places.yaml")


def q(v):
    v = str(v)
    return "'" + v.replace("'", "''") + "'" if re.search(r"^['\"\[*]|: | #", v) else v


def dated(spans):
    """`region:` lines: a key, or [(key, from, until)]."""
    if isinstance(spans, str):
        return [f"  region: {spans}"]
    out = ["  region:"]
    for k, a, b in spans:
        out.append(f"    - key: {k}")
        if a:
            out.append(f"      from: '{a}'")
        if b:
            out.append(f"      until: '{b}'")
    return out


def row(key, name, zone, st=None, in_=None, region=None, kind=None, aliases=None):
    out = [f"- key: {key}", f"  name: {q(name)}", f"  zone: {zone}"]
    if st:
        out.append(f"  st: {st}")
    if isinstance(in_, list):
        out += ["  in:"] + [f"    - {x}" for x in in_]
    elif in_:
        out.append(f"  in: {in_}")
    if region:
        out += dated(region)
    if kind:
        out.append(f"  kind: {kind}")
    if aliases:
        out += ["  aliases:"] + [f"    - {x}" for x in aliases]
    return key, out


NEW = []


def add(*a, **k):
    NEW.append(row(*a, **k))


# The United States
for key, name, st, zone in [
        ("altus", "Altus, Okla.", "OK", "America/Chicago"), ("downey", "Downey, Calif.", "CA", "America/Los_Angeles"),
        ("dyess-afb", "Dyess Air Force Base, Tex.", "TX", "America/Chicago"),
        ("glenview-il", "Glenview, Ill.", "IL", "America/Chicago"),
        ("lake-tahoe", "Lake Tahoe", "CA", "America/Los_Angeles"),
        ("marin-county-ca", "Marin County, Calif.", "CA", "America/Los_Angeles"),
        ("orinda", "Orinda, Calif.", "CA", "America/Los_Angeles"),
        ("pensacola", "Pensacola, Fla.", "FL", "America/Chicago"),
        ("plattsburgh", "Plattsburgh, N.Y.", "NY", "America/New_York"),
        ("richardton", "Richardton, N.D.", "ND", "America/Denver"),
        ("roswell", "Roswell, N.M.", "NM", "America/Denver"),
        ("san-fernando-valley", "the San Fernando Valley", "CA", "America/Los_Angeles"),
        ("south-gate", "South Gate, Calif.", "CA", "America/Los_Angeles"),
        ("walker-afb", "Walker Air Force Base, N.M.", "NM", "America/Denver"),
        ("watts", "Watts", "CA", "America/Los_Angeles")]:
    add(key, name, zone, st=st)

# China (the province of each locality is the map's: tools/cnmap/places.py)
for key, name in [("changge", "Changge"), ("fenggang", "Fenggang"), ("huangcai-reservoir", "the Huangcai Reservoir"),
                  ("liujiaxia", "Liujiaxia"), ("liulangdong", "Liulangdong"), ("qiubei", "Qiubei"),
                  ("tongzi", "Tongzi"), ("yiquan", "Yiquan"), ("yuqing", "Yuqing")]:
    add(key, name, "Asia/Shanghai", in_="prc")
add("taojiang-gannan", "Taojiang", "Asia/Shanghai", in_="prc")
add("tibet", "Tibet", "Asia/Shanghai", in_="prc")
add("xinan-river", "the Xin'an River", "Asia/Shanghai", in_="prc")
add("matsu", "Matsu", "Asia/Taipei", in_="roc")

# Burma's frontier with China
add("banhong", "Banhong", "Asia/Shanghai", in_=["bu", "prc"])
add("banlao", "Banlao", "Asia/Shanghai", in_=["bu", "prc"])
add("jiangao-shan", "Jiangao Shan", "Asia/Yangon", in_=["bu", "prc"])
for key, name in [("gawlum", "Gawlum"), ("hpimaw", "Hpimaw"), ("kangfang", "Kangfang"), ("lufang", "Lufang")]:
    add(key, name, "Asia/Yangon", in_="bu")
add("namwan-tract", "the Namwan Assigned Tract", "Asia/Yangon", in_="bu")
add("kachin-state", "Kachin State", "Asia/Yangon", in_="bu", kind="region")
add("shan-state", "Shan State", "Asia/Yangon", in_="bu", kind="region")

# Laos, and the DRV's border
for key, name in [("haut-mekong", "Haut-Mékong"), ("houa-khong", "Houa Khong"), ("khammouane", "Khammouane"),
                  ("phongsaly", "Phongsaly"), ("sam-neua", "Sam Neua"), ("saravane", "Saravane")]:
    add(key, name, "Asia/Vientiane", in_="la")
add("keo-tu", "Keo Tu", "Asia/Bangkok", in_="drv")
add("pieng-phat", "Pieng Phat", "Asia/Bangkok", in_="drv")
add("tua-hai", "Tua Hai", "Asia/Ho_Chi_Minh", in_="rvn")
add("truong-son-range", "the Trường Sơn range", "Asia/Vientiane", in_=["la", "drv", "rvn"])

# South Asia
add("barrackpur", "Barrackpur", "Asia/Kolkata", in_="in", region="west-bengal")
add("benares", "Benares", "Asia/Kolkata", in_="in", region="uttar-pradesh", aliases=["varanasi"])
add("ferozepur", "Ferozepur", "Asia/Kolkata", in_="in", region="punjab-india")
add("gonda", "Gonda", "Asia/Kolkata", in_="in", region="uttar-pradesh")
add("kutch", "Kutch", "Asia/Kolkata", in_="in",
    region=[("bombay-state", None, "1960-04-30"), ("gujarat", "1960-05-01", None)])
add("pattambi", "Pattambi", "Asia/Kolkata", in_="in", region="kerala")
add("sutlej-river", "the Sutlej River", "Asia/Kolkata", in_=["in", "pk"])
add("karakoram", "the Karakoram", "Asia/Kolkata", in_=["in", "pk", "prc"])
add("sindh", "Sindh", "Asia/Karachi", in_="pk", kind="region", aliases=["sind"])
add("kandahar", "Kandahar", "Asia/Kabul", in_="af")

# Southeast and East Asia
add("songkhla", "Songkhla", "Asia/Bangkok", in_="th")
add("sarawak", "Sarawak", "Asia/Kuching", in_="uk")
add("sea-of-japan", "the Sea of Japan", "Asia/Tokyo")
add("south-hamgyong", "South Hamgyong", "Asia/Pyongyang", in_="dprk", kind="region")

# Indonesia: the provinces (STYLE 3); "bali" is an existing row, made a region below
for key, name, zone in [
        ("aceh", "Aceh", "Asia/Jakarta"), ("north-sumatra", "North Sumatra", "Asia/Jakarta"),
        ("west-sumatra", "West Sumatra", "Asia/Jakarta"), ("riau", "Riau", "Asia/Jakarta"),
        ("jambi", "Jambi", "Asia/Jakarta"), ("south-sumatra", "South Sumatra", "Asia/Jakarta"),
        ("lampung", "Lampung", "Asia/Jakarta"), ("bengkulu", "Bengkulu", "Asia/Jakarta"),
        ("west-java", "West Java", "Asia/Jakarta"), ("central-java", "Central Java", "Asia/Jakarta"),
        ("east-java", "East Java", "Asia/Jakarta"),
        ("yogyakarta-special-region", "the Yogyakarta Special Region", "Asia/Jakarta"),
        ("jakarta-special-capital-region", "the Jakarta Special Capital Region", "Asia/Jakarta"),
        ("west-kalimantan", "West Kalimantan", "Asia/Pontianak"),
        ("central-kalimantan", "Central Kalimantan", "Asia/Pontianak"),
        ("south-kalimantan", "South Kalimantan", "Asia/Makassar"),
        ("east-kalimantan", "East Kalimantan", "Asia/Makassar"),
        ("west-nusa-tenggara", "West Nusa Tenggara", "Asia/Makassar"),
        ("east-nusa-tenggara", "East Nusa Tenggara", "Asia/Makassar"),
        ("north-sulawesi", "North Sulawesi", "Asia/Makassar"),
        ("central-sulawesi", "Central Sulawesi", "Asia/Makassar"),
        ("south-sulawesi", "South Sulawesi", "Asia/Makassar"),
        ("southeast-sulawesi", "Southeast Sulawesi", "Asia/Makassar"),
        ("maluku", "Maluku", "Asia/Jayapura")]:
    add(key, name, zone, in_="id", kind="region")
add("pasar-baru", "Pasar Baru", "Asia/Jakarta", in_="id")
add("nusantara-jakarta", "Nusantara", "Asia/Jakarta", in_="id")
add("majapahit-jakarta", "Majapahit", "Asia/Jakarta", in_="id")

# The Middle East and Africa
add("abadan", "Abadan", "Asia/Tehran", in_="ir")
add("bahrain", "Bahrain", "Asia/Bahrain", in_="uk")
add("mutawa", "Mutawa", "Asia/Baghdad", in_="iq")
add("shatt-al-arab", "the Shatt al-Arab", "Asia/Baghdad", in_=["iq", "ir"])
add("qattara-depression", "the Qattara Depression", "Africa/Cairo", in_="uar")
add("hassi-zerzour", "Hassi-Zerzour", "Africa/Casablanca", in_="ma")
add("constantine", "Constantine", "Africa/Algiers", in_="dz")
add("oran-department", "Oran Department", "Africa/Algiers", in_="dz", kind="region")
add("angola", "Angola", "Africa/Luanda", in_="angola")
add("dembos", "the Dembos", "Africa/Luanda", in_="angola")

# Europe, the Soviet Union, the Americas
add("corsica", "Corsica", "Europe/Paris", in_="fr", kind="region")
add("eisenhuttenstadt", "Eisenhüttenstadt", "Europe/Berlin", in_="ddr", region="bezirk-frankfurt-oder")
add("liverpool", "Liverpool", "Europe/London", in_="uk")
add("halifax-uk", "Halifax", "Europe/London", in_="uk")
add("northamptonshire", "Northamptonshire", "Europe/London", in_="uk", kind="region")
add("harrington-northamptonshire", "Harrington", "Europe/London", in_="uk", region="northamptonshire")
add("leiria-district", "Leiria District", "Europe/Lisbon", in_="pt", kind="region")
add("peniche", "Peniche", "Europe/Lisbon", in_="pt", region="leiria-district")
add("ukraine", "Ukraine", "Europe/Kyiv", in_="ussr", kind="region")
add("yakutia", "Yakutia", "Asia/Yakutsk", in_="ussr", kind="region")
add("georgian-ssr", "the Georgian SSR", "Asia/Tbilisi", in_="ussr", kind="region")
add("zaporizhzhia", "Zaporizhzhia", "Europe/Kyiv", in_="ussr", region="ukraine", aliases=["zaporozhye"])
add("chernyshevsky", "Chernyshevsky", "Asia/Yakutsk", in_="ussr", region="yakutia")
add("stavropol", "Stavropol", "Europe/Moscow", in_="ussr")
add("suriname", "Surinam", "America/Paramaribo", in_="nl")
add("west-indies", "West Indies", "America/Port_of_Spain", in_="uk")
add("bahamas", "the Bahamas", "America/Nassau", in_="uk")

# Romania: the regions of 1960-68 and the counties after (STYLE 4)
for key, name in [("arges-region", "Argeș Region"), ("bacau-region", "Bacău Region"), ("banat", "Banat"),
                  ("brasov-region", "Brașov Region"), ("dobrogea", "Dobrogea"),
                  ("hunedoara-region", "Hunedoara Region"), ("oltenia", "Oltenia"),
                  ("ploiesti-region", "Ploiești Region"), ("arges-county", "Argeș County"),
                  ("bacau-county", "Bacău County"), ("brasov-county", "Brașov County"),
                  ("caras-severin", "Caraș-Severin County"), ("constanta-county", "Constanța County"),
                  ("dambovita", "Dâmbovița County"), ("dolj", "Dolj County"), ("hunedoara-county", "Hunedoara County"),
                  ("neamt", "Neamț County"), ("olt", "Olt County"), ("prahova", "Prahova County")]:
    add(key, name, "Europe/Bucharest", in_="ro", kind="region")


def ro(region, county):
    return [(region, None, "1968-02-16"), (county, "1968-02-17", None)]


for key, name, spans in [("hunedoara", "Hunedoara", ro("hunedoara-region", "hunedoara-county")),
                         ("otelu-rosu", "Oțelu Roșu", ro("banat", "caras-severin")),
                         ("bacau", "Bacău", ro("bacau-region", "bacau-county")),
                         ("bicaz", "Bicaz", ro("bacau-region", "neamt"))]:
    add(key, name, "Europe/Bucharest", in_="ro", region=spans)

# Existing rows: their regions
PUNJAB = [("punjab-india", None, "1966-10-31")]
REGIONS = {
    "constanta": ro("dobrogea", "constanta-county"), "craiova": ro("oltenia", "dolj"),
    "doftana": ro("ploiesti-region", "prahova"), "pitesti": ro("arges-region", "arges-county"),
    "ploiesti": ro("ploiesti-region", "prahova"), "predeal": ro("brasov-region", "brasov-county"),
    "slatina": ro("arges-region", "olt"), "targoviste": ro("ploiesti-region", "dambovita"),
    "amritsar": "punjab-india", "chandigarh": PUNJAB, "sirsa": PUNJAB + [("haryana", "1966-11-01", None)],
    "bhagalpur": "bihar", "bodh-gaya": "bihar", "gaya": "bihar", "gorakhpur": "uttar-pradesh",
    "kanpur": "uttar-pradesh", "bhopal": "madhya-pradesh", "indore": "madhya-pradesh",
    "hyderabad": "andhra-pradesh", "kurnool": "andhra-pradesh", "madras": "tamil-nadu", "madurai": "tamil-nadu",
    "ambon": "maluku", "balikpapan": "east-kalimantan", "bandung": "west-java", "banjarmasin": "south-kalimantan",
    "bedugul": "bali", "bogor": "west-java", "cianjur": "west-java", "cirebon": "west-java", "denpasar": "bali",
    "gowa": "south-sulawesi", "makassar": "south-sulawesi", "malang": "east-java", "medan": "north-sumatra",
    "palembang": "south-sumatra", "pemangkat": "west-kalimantan", "semarang": "central-java",
    "situbondo": "east-java", "surabaya": "east-java", "tampaksiring": "bali",
    "tanjung-redeb": "east-kalimantan",
    "teluk-betung": [("south-sumatra", None, "1964-03-17"), ("lampung", "1964-03-18", None)],
}


# The names the lines give most that the gazetteer lacked (the second search of Dec. 30, 2026). Another name of a
# place already there is an alias of its row: (row key, alias).
ALIASES = [("jakarta", "djakarta"), ("peking", "beijing"), ("peking", "peiping"), ("new-delhi", "delhi"),
           ("stanleyville", "kisangani"), ("da-nang", "danang"), ("da-nang", "tourane"), ("xinjiang", "sinkiang"),
           ("mogadishu", "mogadiscio"), ("thessaloniki", "salonika"), ("west-new-guinea", "west-irian"),
           ("gulf-of-tonkin", "tonkin-gulf")]

# (key, name, zone, st or None, in or None, kind or None)
FREQUENT = [
    # waters, mountains, deserts, rivers
    ("caribbean", "the Caribbean", "America/Puerto_Rico", None, None, "region"),
    ("mediterranean", "the Mediterranean", "Europe/Rome", None, None, "region"),
    ("indian-ocean", "the Indian Ocean", "Indian/Maldives", None, None, "region"),
    ("black-sea", "the Black Sea", "Europe/Moscow", None, None, "region"),
    ("red-sea", "the Red Sea", "Asia/Riyadh", None, None, "region"),
    ("south-china-sea", "the South China Sea", "Asia/Manila", None, None, "region"),
    ("persian-gulf", "the Persian Gulf", "Asia/Bahrain", None, None, "region"),
    ("taiwan-strait", "the Taiwan Strait", "Asia/Taipei", None, ["prc", "roc"], None),
    ("lake-tiberias", "Lake Tiberias", "Asia/Jerusalem", None, "il", None),
    ("sahara", "the Sahara", "Africa/Algiers", None, None, "region"),
    ("negev", "the Negev", "Asia/Jerusalem", None, "il", "region"),
    ("himalayas", "the Himalayas", "Asia/Kathmandu", None, None, "region"),
    ("urals", "the Urals", "Asia/Yekaterinburg", None, "ussr", "region"),
    ("mekong", "the Mekong", "Asia/Vientiane", None, ["la", "th", "kh", "rvn"], None),
    ("yangtze", "the Yangtze", "Asia/Shanghai", None, "prc", None),
    ("pearl-river", "the Pearl River", "Asia/Shanghai", None, "prc", None),
    ("rio-grande", "the Rio Grande", "America/Chicago", None, ["us", "mx"], None),
    ("colorado-river", "the Colorado River", "America/Denver", None, "us", None),
    ("rhine", "the Rhine", "Europe/Berlin", None, ["de", "fr", "ch", "nl"], None),
    # regions within a nation, and islands
    ("siberia", "Siberia", "Asia/Novosibirsk", None, "ussr", "region"),
    ("crimea", "the Crimea", "Europe/Simferopol", None, "ussr", "region"),
    ("kazakhstan", "Kazakhstan", "Asia/Almaty", None, "ussr", "region"),
    ("uzbekistan", "Uzbekistan", "Asia/Tashkent", None, "ussr", "region"),
    ("turkmenia", "Turkmenia", "Asia/Ashgabat", None, "ussr", "region"),
    ("manchuria", "Manchuria", "Asia/Shanghai", None, "prc", "region"),
    ("khuzistan", "Khuzistan", "Asia/Tehran", None, "ir", "region"),
    ("slovakia", "Slovakia", "Europe/Prague", None, "cs", "region"),
    ("south-tyrol", "South Tyrol", "Europe/Rome", None, "it", "region"),
    ("oriente", "Oriente", "America/Havana", None, "cu", "region"),
    ("las-villas", "Las Villas", "America/Havana", None, "cu", "region"),
    ("escambray", "the Escambray", "America/Havana", None, "cu", None),
    ("sierra-maestra", "the Sierra Maestra", "America/Havana", None, "cu", None),
    ("kivu", "Kivu", "Africa/Lubumbashi", None, "zr", "region"),
    ("south-kasai", "South Kasai", "Africa/Lubumbashi", None, "zr", "region"),
    ("kwilu", "Kwilu", "Africa/Kinshasa", None, "zr", "region"),
    ("ovamboland", "Ovamboland", "Africa/Windhoek", None, "south-west-africa", "region"),
    ("south-west-africa", "South West Africa", "Africa/Windhoek", None, "za", "region"),
    ("south-arabia", "South Arabia", "Asia/Aden", None, "uk", "region"),
    ("french-somaliland", "French Somaliland", "Africa/Djibouti", None, "fr", "region"),
    ("new-caledonia", "New Caledonia", "Pacific/Noumea", None, "fr", None),
    ("american-samoa", "American Samoa", "Pacific/Pago_Pago", None, "us", None),
    ("us-virgin-islands", "the Virgin Islands", "America/Port_of_Spain", None, "us", None),
    ("guadeloupe", "Guadeloupe", "America/Guadeloupe", None, "fr", None),
    ("greenland", "Greenland", "America/Nuuk", None, "dk", None),
    ("newfoundland", "Newfoundland", "America/St_Johns", None, "ca", "region"),
    ("tahiti", "Tahiti", "Pacific/Tahiti", None, "fr", None),
    ("wake-island", "Wake Island", "Pacific/Wake", None, "us", None),
    ("eritrea", "Eritrea", "Africa/Asmara", None, "et", "region"),
    ("ruanda-urundi", "Ruanda-Urundi", "Africa/Kigali", None, "be", "region"),
    ("borneo", "Borneo", "Asia/Kuching", None, None, "region"),
    ("sumatra", "Sumatra", "Asia/Jakarta", None, "id", "region"),
    ("java", "Java", "Asia/Jakarta", None, "id", "region"),
    ("new-guinea", "New Guinea", "Pacific/Port_Moresby", None, None, "region"),
    ("sabah", "Sabah", "Asia/Kuching", None, "uk", "region"),
    ("central-highlands", "the Central Highlands", "Asia/Ho_Chi_Minh", None, "rvn", "region"),
    ("central-luzon", "Central Luzon", "Asia/Manila", None, "ph", "region"),
    ("ryukyus", "the Ryukyus", "Asia/Tokyo", None, "us", "region"),
    ("goa", "Goa", "Asia/Kolkata", None, "pt", "region"),
    # towns, districts, bases
    ("aqaba", "Aqaba", "Asia/Amman", None, "jo", None),
    ("bajaur", "Bajaur", "Asia/Karachi", None, "pk", None),
    ("beersheba", "Beersheba", "Asia/Jerusalem", None, "il", None),
    ("brno", "Brno", "Europe/Prague", None, "cs", None),
    ("calais", "Calais", "Europe/Paris", None, "fr", None),
    ("chinaimo", "Chinaimo", "Asia/Vientiane", None, "la", None),
    ("colombey-les-deux-eglises", "Colombey-les-Deux-Églises", "Europe/Paris", None, "fr", None),
    ("dharamsala", "Dharamsala", "Asia/Kolkata", None, "in", None),
    ("dhekelia", "Dhekelia", "Asia/Nicosia", None, "uk", None),
    ("domodedovo", "Domodedovo", "Europe/Moscow", None, "ussr", None),
    ("eilat", "Eilat", "Asia/Jerusalem", None, "il", None),
    ("essen", "Essen", "Europe/Berlin", None, "de", None),
    ("haradh", "Haradh", "Asia/Riyadh", None, "sa", None),
    ("jadotville", "Jadotville", "Africa/Lubumbashi", None, "zr", None),
    ("kagnew", "Kagnew Station", "Africa/Asmara", None, "et", None),
    ("karlshorst", "Karlshorst", "Europe/Berlin", None, "ddr", None),
    ("katutura", "Katutura", "Africa/Windhoek", None, "south-west-africa", None),
    ("kenitra", "Kenitra", "Africa/Casablanca", None, "ma", None),
    ("kharkov", "Kharkov", "Europe/Kyiv", None, "ussr", None),
    ("kuibyshev", "Kuibyshev", "Europe/Samara", None, "ussr", None),
    ("kursk", "Kursk", "Europe/Moscow", None, "ussr", None),
    ("krasnoyarsk", "Krasnoyarsk", "Asia/Krasnoyarsk", None, "ussr", None),
    ("kuban", "the Kuban", "Europe/Moscow", None, "ussr", "region"),
    ("la-marsa", "La Marsa", "Africa/Tunis", None, "tn", None),
    ("magdeburg", "Magdeburg", "Europe/Berlin", None, "ddr", None),
    ("malaga", "Málaga", "Europe/Madrid", None, "es", None),
    ("matadi", "Matadi", "Africa/Kinshasa", None, "zr", None),
    ("mong-pa-liao", "Mong Pa Liao", "Asia/Yangon", None, "bu", None),
    ("muong-kassy", "Muong Kassy", "Asia/Vientiane", None, "la", None),
    ("nam-ca-dinh", "the Nam Ca Dinh", "Asia/Vientiane", None, "la", None),
    ("pankow", "Pankow", "Europe/Berlin", None, "ddr", None),
    ("pugwash", "Pugwash", "America/Halifax", None, "ca", None),
    ("riga", "Riga", "Europe/Riga", None, "ussr", None),
    ("rostov", "Rostov", "Europe/Moscow", None, "ussr", None),
    ("san-isidro", "San Isidro", "America/Santo_Domingo", None, "do", None),
    ("sattahip", "Sattahip", "Asia/Bangkok", None, "th", None),
    ("shalers-triangle", "Shaler's Triangle", "America/Panama", None, ["us", "pa"], None),
    ("sharm-el-sheikh", "Sharm el-Sheikh", "Africa/Cairo", None, "uar", None),
    ("sheremetyevo", "Sheremetyevo", "Europe/Moscow", None, "ussr", None),
    ("sukhumi", "Sukhumi", "Asia/Tbilisi", None, "ussr", None),
    ("tbilisi", "Tbilisi", "Asia/Tbilisi", None, "ussr", None),
    ("thysville", "Thysville", "Africa/Kinshasa", None, "zr", None),
    ("trombay", "Trombay", "Asia/Kolkata", None, "in", None),
    ("verdun", "Verdun", "Europe/Paris", None, "fr", None),
    ("vnukovo", "Vnukovo-2", "Europe/Moscow", None, "ussr", None),
    ("wheelus", "Wheelus", "Africa/Tripoli", None, "ly", None),
    ("yaroslavl", "Yaroslavl", "Europe/Moscow", None, "ussr", None),
    ("zarechye", "Zarechye", "Europe/Moscow", None, "ussr", None),
    ("vieques", "Vieques", "America/Puerto_Rico", None, "us", None),
    # China
    ("babaoshan", "Babaoshan", "Asia/Shanghai", None, "prc", None),
    ("chedong", "Chedong", "Asia/Shanghai", None, "prc", None),
    ("dishuidong", "Dishuidong", "Asia/Shanghai", None, "prc", None),
    ("fuyang", "Fuyang", "Asia/Shanghai", None, "prc", None),
    ("gaojing", "Gaojing", "Asia/Shanghai", None, "prc", None),
    ("guajiatun", "Guajiatun", "Asia/Shanghai", None, "prc", None),
    ("gushi", "Gushi", "Asia/Shanghai", None, "prc", None),
    ("jiangbei", "Jiangbei", "Asia/Shanghai", None, "prc", None),
    ("luhuitou", "Luhuitou", "Asia/Shanghai", None, "prc", None),
    ("western-hills", "the Western Hills", "Asia/Shanghai", None, "prc", None),
    ("xianyang", "Xianyang", "Asia/Shanghai", None, "prc", None),
    ("xiaozhan", "Xiaozhan", "Asia/Shanghai", None, "prc", None),
    ("yangcun", "Yangcun", "Asia/Shanghai", None, "prc", None),
    ("yongdingmen", "Yongdingmen", "Asia/Shanghai", None, "prc", None),
    ("zhangbagou", "Zhangbagou", "Asia/Shanghai", None, "prc", None),
    ("zhaogezhuang", "Zhaogezhuang", "Asia/Shanghai", None, "prc", None),
    ("zhenbao", "Zhenbao", "Asia/Shanghai", None, "prc", None),
    # the United States
    ("bernalillo-county", "Bernalillo County, N.M.", "America/Denver", "NM", None, None),
    ("bronx", "the Bronx", "America/New_York", "NY", None, None),
    ("brooklyn", "Brooklyn", "America/New_York", "NY", None, None),
    ("fort-greely", "Fort Greely, Alaska", "America/Anchorage", "AK", None, None),
    ("friendship-airport", "Friendship Airport, Md.", "America/New_York", "MD", None, None),
    ("hanford", "Hanford, Wash.", "America/Los_Angeles", "WA", None, None),
    ("harlem", "Harlem", "America/New_York", "NY", None, None),
    ("maxwell-afb", "Maxwell Air Force Base, Ala.", "America/Chicago", "AL", None, None),
    ("natick", "Natick, Mass.", "America/New_York", "MA", None, None),
    ("needles", "Needles, Calif.", "America/Los_Angeles", "CA", None, None),
    ("oak-ridge", "Oak Ridge, Tenn.", "America/New_York", "TN", None, None),
    ("orange-county-ca", "Orange County, Calif.", "America/Los_Angeles", "CA", None, None),
    ("quantico", "Quantico, Va.", "America/New_York", "VA", None, None),
]

for _k, _n, _z, _st, _in, _kind in FREQUENT:
    add(_k, _n, _z, st=_st, in_=_in, kind=_kind, aliases={"colombey-les-deux-eglises": ["colombey"], "sabah": ["north-borneo"]}.get(_k))


def main():
    with open(PATH, encoding="utf-8") as f:
        lines = f.read().rstrip("\n").split("\n")
    head, blocks = [], []
    for l in lines:
        if l.startswith("- key: "):
            blocks.append([l[7:].strip().strip("'"), [l]])
        elif blocks:
            blocks[-1][1].append(l)
        else:
            head.append(l)
    have = {k: b for k, b in blocks}
    done = 0
    for key, spans in REGIONS.items():
        b = have[key]
        if not any(x.startswith("  region:") for x in b):
            b += dated(spans)
            done += 1

    def extra(key, line, *more):
        b = have[key]
        if not any(x.startswith(line) for x in b):
            b += [line, *more]

    extra("bali", "  kind: region")
    extra("nam-tha", "  aliases:", "    - namtha")
    extra("saarland", "  aliases:", "    - saar")
    for key, alias in ALIASES:
        b = have.get(key)
        if b is None or f"    - {alias}" in b:
            continue
        if "  aliases:" not in b:
            b.append("  aliases:")
        b.insert(b.index("  aliases:") + 1, f"    - {alias}")
    have["senayan"][:] = [x.replace("Asia/Makassar", "Asia/Jakarta") for x in have["senayan"]]
    new = 0
    for key, block in NEW:
        if key in have:
            continue
        i = next((n for n, (k, _) in enumerate(blocks) if k > key), len(blocks))
        blocks.insert(i, [key, block])
        have[key] = block
        new += 1
    with open(PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(head + [l for _, b in blocks for l in b]) + "\n")
    print(f"{new} rows added, {done} rows given a region")


if __name__ == "__main__":
    sys.exit(main())
