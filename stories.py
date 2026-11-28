# -*- coding: utf-8 -*-
"""
Story data for the news-image-20261127 remake: one image summing up
Friday 27 November 2026 (UTC).

Every story below happened, or was first reported, on 27 November 2026.
Dates were checked against Reuters / AP / BBC / UN News reporting on the
day; items that failed the date check live in DATE_CHECK at the bottom
and are shown on the page as exclusions, never as news.

Fields:
  city     dateline city (kicker)
  region   region tag used for the region chips and counting
  field    beat (kicker)
  headline headline text
  summary  2-3 line summary with hard numbers (lead/small tiers)
  line     one-line text (list tier)
  why      WHY IT MATTERS line (lead tier)
  badge    OFFICIAL / CONFIRMED / REPORTED / CLAIM
  source   wire / outlet name printed on the page
  lon, lat map pin coordinates
  scene    illustration key (lead/small tiers)
  time     UTC time the story was reported (timeline strip, optional)
"""

STORIES = [
    # ---------------- LEADS (3, big illustrations) ----------------
    dict(tier="lead", scene="summit",
         city="BRUSSELS", region="EUROPE", field="POLITICS",
         headline="EU summit ends in deadlock: no budget, no Ukraine loan",
         summary="Leaders talked past midnight but could not agree the €1.58 trillion "
                 "2028–34 budget or the €45bn loan for Ukraine — the two items the "
                 "special summit was called to settle. They return in December.",
         why="Kyiv's financing and seven years of EU spending are now both hostage to December.",
         badge="OFFICIAL", source="Reuters", lon=4.35, lat=50.85),
    dict(tier="lead", scene="storm",
         city="US EAST COAST", region="N. AMERICA", field="WEATHER",
         headline="Thanksgiving storm: 980,000 lose power at the peak",
         summary="Wind and flooding knocked out power to more than 980,000 customers "
                 "at the peak. Hundreds of thousands were still dark on Friday, "
                 "Pennsylvania hardest hit, and 400+ flights were cancelled.",
         why="America's busiest travel weekend met its worst storm in years.",
         badge="CONFIRMED", source="AP / BBC", lon=-75.0, lat=40.0),
    dict(tier="lead", scene="stocks",
         city="SHANGHAI", region="ASIA-PACIFIC", field="MARKETS",
         headline="China stocks leap most in two years on state-buying push",
         summary="The Shanghai Composite rose 3.7% and the CSI 300 4.2% — the biggest "
                 "one-day gain in about two years — after a State Council meeting "
                 "chaired by Premier Li Qiang urged more state-backed investment.",
         why="Beijing is signalling a floor under equities after the AI-led selloff rattled savers.",
         badge="CONFIRMED", source="Reuters", lon=121.5, lat=31.2),

    # ---------------- SMALL (10, small illustrations) ----------------
    dict(tier="small", scene="checkpoint",
         city="BAGHDAD", region="MIDDLE EAST", field="POLITICS",
         headline="Trump backs Iraq PM's crackdown on militias",
         summary="Trump endorsed PM al-Zaidi's drive to assert state control, seizing two "
                 "Kurdistan border crossings from factions on Thursday.",
         badge="CONFIRMED", source="Reuters", lon=44.4, lat=33.3),
    dict(tier="small", scene="ship",
         city="GULF OF OMAN", region="MIDDLE EAST", field="SECURITY",
         headline="US disables ship running the Iran blockade",
         summary="US jets hit the stern of the Palau-flagged M/V Pacific Archer out of "
                 "Bandar Abbas; 15 blockade-runners disabled.",
         badge="REPORTED", source="Reuters / AP", lon=58.0, lat=24.5),
    dict(tier="small", scene="mic",
         city="KYIV", region="EUROPE", field="WAR",
         headline="Zelenskyy: Trump's 'friendship' with Putin is 'strange'",
         summary="In a BBC interview Ukraine's president called Putin 'an aggressor and "
                 "a killer' and urged Washington to press Moscow harder.",
         badge="CONFIRMED", source="BBC", lon=30.5, lat=50.4, time="12:00"),
    dict(tier="small", scene="scales",
         city="OTTAWA", region="N. AMERICA", field="LAW",
         headline="Top court mostly upholds Quebec's religious-symbols ban",
         summary="Canada's Supreme Court largely upheld Bill 21, barring teachers and "
                 "police from wearing hijabs, turbans or kippahs at work.",
         badge="CONFIRMED", source="BBC", lon=-75.7, lat=45.4),
    dict(tier="small", scene="parliament",
         city="WELLINGTON", region="ASIA-PACIFIC", field="POLITICS",
         headline="Final count: Luxon coalition falls one seat short",
         summary="New Zealand's final results give PM Christopher Luxon's centre-right "
                 "coalition 65 of 130 seats — one short of a majority.",
         badge="OFFICIAL", source="Reuters", lon=174.8, lat=-41.3),
    dict(tier="small", scene="gavel",
         city="MOMBASA", region="AFRICA", field="LAW",
         headline="Cult leader convicted over 123 Shakahola deaths",
         summary="A Kenyan court convicted Paul Mackenzie of manslaughter for the deaths "
                 "of 123 followers of his Shakahola Forest starvation cult.",
         badge="CONFIRMED", source="Reuters / BBC", lon=39.7, lat=-4.05, time="11:19"),
    dict(tier="small", scene="ballot",
         city="MADRID", region="EUROPE", field="POLITICS",
         headline="Spain's leaders make their final pitch",
         summary="After the last TV debate, Sánchez and his rivals made final rallies "
                 "before Sunday's snap election; housing dominated.",
         badge="CONFIRMED", source="BBC", lon=-3.7, lat=40.4, time="15:55"),
    dict(tier="small", scene="boat",
         city="CANARY ISLANDS", region="EUROPE", field="MIGRATION",
         headline="Eight dead on migrant boat as arrivals hit a record",
         summary="At least eight people were found dead aboard a boat of about 100 "
                 "rescued off the Canaries; daily arrivals hit a record.",
         badge="CONFIRMED", source="Reuters", lon=-15.6, lat=28.1),
    dict(tier="small", scene="jets",
         city="TAIPEI", region="ASIA-PACIFIC", field="SECURITY",
         headline="30 Chinese jets circle Taiwan on campaign's last day",
         summary="Taiwan tracked 30 PLA aircraft around the island, 26 crossing the "
                 "strait median line, on the eve of local elections.",
         badge="REPORTED", source="AP", lon=121.6, lat=25.0),
    dict(tier="small", scene="oil",
         city="DUBAI", region="MIDDLE EAST", field="MARKETS",
         headline="Brent climbs to $97.30 on Gulf supply fears",
         summary="Oil rose 0.8% to $97.30 a barrel, highest since 9 Nov, after tanker "
                 "attacks near Hormuz; Dubai shares gained 1.4%.",
         badge="CONFIRMED", source="Reuters", lon=55.3, lat=25.2, time="09:35"),

    # ---------------- LIST (numbered one-liners) ----------------
    dict(tier="list", city="ROME", region="AFRICA", field="AID",
         line="FAO & WFP warn hunger will worsen in 16 hotspots to May; famine risk in 13 areas of North Darfur and South Kordofan.",
         badge="CONFIRMED", source="UN News", lon=12.5, lat=41.9),
    dict(tier="list", city="JOS", region="AFRICA", field="SECURITY",
         line="Gunmen kill at least 17 villagers in Nigeria's Plateau State, police say.",
         badge="CONFIRMED", source="Reuters", lon=8.9, lat=9.9, time="12:15"),
    dict(tier="list", city="HANOI", region="ASIA-PACIFIC", field="TRADE",
         line="CPTPP agrees to open accession talks with the UAE, Indonesia and the Philippines.",
         badge="CONFIRMED", source="Reuters", lon=105.8, lat=21.0, time="09:25"),
    dict(tier="list", city="GAZA", region="MIDDLE EAST", field="WAR",
         line="Son of Hamas chief Khalil al-Hayya survives an Israeli dawn strike; relatives wounded, no deaths.",
         badge="REPORTED", source="Reuters", lon=34.3, lat=31.4),
    dict(tier="list", city="MEDITERRANEAN", region="EUROPE", field="WAR",
         line="Russian flotilla bound for Libya turns back after Ukrainian sea drones sank a corvette at Benghazi on 22 Nov.",
         badge="CONFIRMED", source="Reuters", lon=20.1, lat=32.1),
    dict(tier="list", city="BEIJING", region="ASIA-PACIFIC", field="ECONOMY",
         line="China's industrial profits jumped 20.1% in October, the fastest in five months; profits for Jan–Oct are up 16%.",
         badge="OFFICIAL", source="Reuters", lon=116.4, lat=39.9),
    dict(tier="list", city="WASHINGTON", region="N. AMERICA", field="SPACE",
         line="FCC clears SpaceX to deploy up to 1 million satellites as data centres in orbit.",
         badge="REPORTED", source="Reuters", lon=-77.0, lat=38.9),
    dict(tier="list", city="NEW YORK", region="N. AMERICA", field="RETAIL",
         line="Black Friday opens a holiday season forecast at $1.013 trillion in sales, up 4.2%; 126 million plan to shop.",
         badge="CONFIRMED", source="Reuters", lon=-74.0, lat=40.7),
    dict(tier="list", city="JERUSALEM", region="MIDDLE EAST", field="POLITICS",
         line="Eisenkot's Yashar signs up Golan's Democrats — a second partner in the bid to replace Netanyahu.",
         badge="REPORTED", source="France 24", lon=35.2, lat=31.8),
    dict(tier="list", city="BELGRADE", region="EUROPE", field="POLITICS",
         line="Student movement names professor Radomir Saicic as its candidate for the 27 December presidential vote.",
         badge="REPORTED", source="AP", lon=20.5, lat=44.8),
    dict(tier="list", city="BISSAU", region="AFRICA", field="POLITICS",
         line="Guinea-Bissau's military rulers delay the return to civilian rule until 2028.",
         badge="CONFIRMED", source="BBC", lon=-15.6, lat=11.9),
    dict(tier="list", city="KAMPALA", region="AFRICA", field="SECURITY",
         line="Uganda to withdraw its troops from DR Congo's Lubero town amid a diplomatic row.",
         badge="CONFIRMED", source="BBC", lon=32.6, lat=0.35),
    dict(tier="list", city="NAIROBI", region="AFRICA", field="LAW",
         line="Ex-governor Okoth Obado is jailed for 25 years for murdering his pregnant girlfriend.",
         badge="CONFIRMED", source="BBC", lon=36.8, lat=-1.3),
    dict(tier="list", city="TORONTO", region="N. AMERICA", field="LAW",
         line="Prosecutors seek 25 years for 'poison seller' Kenneth Law; he apologises to victims' families in court.",
         badge="CONFIRMED", source="BBC", lon=-79.4, lat=43.7, time="18:56"),
    dict(tier="list", city="THE HAGUE", region="EUROPE", field="LAW",
         line="ICC trial of former Philippine president Rodrigo Duterte, on crimes-against-humanity charges, opens Monday.",
         badge="REPORTED", source="Reuters", lon=4.3, lat=52.1),
    dict(tier="list", city="DALLAS", region="N. AMERICA", field="SPORT",
         line="Eagles erase a 21-point deficit to stun the Cowboys 39–38 — the biggest comeback in NFL Thanksgiving history; Joe Milton throws for 331 yards.",
         badge="CONFIRMED", source="AP", lon=-96.8, lat=32.8),
    dict(tier="list", city="MANCHESTER", region="EUROPE", field="SPORT",
         line="Manchester United trigger a one-year contract extension for captain Bruno Fernandes.",
         badge="CONFIRMED", source="BBC", lon=-2.2, lat=53.5),
    dict(tier="list", city="BRASILIA", region="LATIN AMERICA", field="TRADE",
         line="Brazil pushes back after France's president Macron calls its meat 'doped'.",
         badge="REPORTED", source="BBC", lon=-47.9, lat=-15.8),
    dict(tier="list", city="AMSTERDAM", region="EUROPE", field="WILDLIFE",
         line="Rare turtles found hidden inside baggage at Schiphol airport.",
         badge="CONFIRMED", source="BBC", lon=4.9, lat=52.4, time="02:13"),
    dict(tier="list", city="IBIZA", region="EUROPE", field="ENVIRONMENT",
         line="Capsized tanker carrying 7,000 tonnes of diesel is to be towed away from Ibiza.",
         badge="CONFIRMED", source="BBC", lon=1.4, lat=38.9),
    dict(tier="list", city="LAGOS", region="AFRICA", field="SCIENCE",
         line="Satellite imagery shows Lagos and Alexandria sinking faster than previously measured.",
         badge="REPORTED", source="BBC", lon=3.4, lat=6.5),
    dict(tier="list", city="WASHINGTON", region="N. AMERICA", field="OBITUARY",
         line="Strobe Talbott, Clinton's deputy secretary of state and later Brookings president, dies aged 80.",
         badge="REPORTED", source="AP", lon=-77.8, lat=39.3),
    dict(tier="list", city="ANTARCTICA", region="SCIENCE", field="CLIMATE",
         line="Antarctic sea ice is tracking at a record low for late November.",
         badge="CLAIM", source="J. of Occurrences", lon=90.0, lat=-80.0),
]

# Stories that look like 27 November but are NOT — checked and excluded.
DATE_CHECK = [
    ("Russia's record ₽50 trillion defence budget", "Duma's final reading was Tue 24 Nov"),
    ("Cairo fuel-tanker explosion that killed 31", "Wed 25 Nov"),
    ("Drone attack in Kuwait kills two Italian technicians", "Thu 26 Nov"),
    ("ECB succession settled on Spain's Hernández de Cos", "Thu 26 Nov"),
    ("Reuters exclusive: US chip curbs squeeze China's AI labs", "Thu 26 Nov"),
    ("Two MSF staff killed in strike on a Gaza clinic", "Sat 28 Nov"),
    ("Congo Ebola totals in Friday's headlines", "situation data as of 25 Nov — no new 27 Nov announcement"),
]

# Big numbers for the top strip: (value, caption)
BIG_NUMBERS = [
    ("€1.58TN", "EU budget blocked"),
    ("980K+", "peak US storm outages"),
    ("+4.2%", "CSI 300 in one day"),
    ("$97.30", "Brent crude, a barrel"),
    ("16", "UN hunger hotspots"),
    ("1M", "satellites cleared for SpaceX"),
]
