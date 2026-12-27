# Batch 69 (27 Dec): Closest round 43, eight brand-new subjects (three of them not "by year"). The number players see is the SECOND target.

def _rows(pairs):
    return '\n' + '\n'.join(f'{n};{v}' for n, v in pairs) + '\n'

OLH = _nl('olyhosts', """
United States|usa|us|america;8
France;6
Japan;4
Italy;4
United Kingdom|uk|britain|great britain|england;3
Germany;3
Canada;3
Australia;2
Greece;2
Switzerland;2
Norway;2
Austria;2
South Korea|korea;2
China;2
Russia (with the Soviet Union)|russia|soviet union|ussr;2
Spain;1
Mexico;1
Brazil;1
Netherlands|holland;1
Belgium;1
Sweden;1
Finland;1
Bosnia (Sarajevo, then in Yugoslavia)|bosnia|yugoslavia|bosnia and herzegovina;1
""", SP, ['A general word (name one country)|country|a country|olympics', 'Has never hosted an Olympics|india|argentina|south africa|egypt|turkey|portugal|ireland|poland|denmark|new zealand|qatar|saudi arabia|kenya|jamaica|cuba|israel|thailand|indonesia|chile|colombia|nigeria|iceland|scotland|ukraine|hungary|czech republic|morocco|peru|philippines|vietnam|pakistan|iran'])
for _t in (2, 4, 1, 8, 6):
    closest(f'Name a country that has hosted closest to {_t} Olympic Games, Summer and Winter together (through the 2026 Winter Games)', SP, 'k-olyhosts', 'olyhosts', _t, f'{_t} Games', OLH, lambda v: '1 Games' if v == 1 else f'{int(v)} Games', 'abs', 4)

ARM = _nl('armyunit', """
Fire team|fireteam;4
Squad;9
Platoon;40
Roman century|century;80
Company|battery|troop;150
Roman cohort|cohort;480
Battalion;700
Regiment;2500
Brigade;4000
Roman legion|legion;5000
Division;15000
Corps;40000
""", 'Military', ['A general word (name one kind of unit)|unit|army|soldiers|group', 'A rank or a branch, not a unit|sergeant|general|private|captain|navy|marines|air force|colonel|major|lieutenant', 'A navy or air force unit (name an army one)|fleet|squadron|wing|flotilla|armada'])
for _t in (10, 100, 1000, 40, 10000):
    closest(f'Name a kind of army unit with closest to {_t:,} soldiers in it (typical US Army sizes, and Roman army units count too)', 'Military', 'k-armyunit', 'armyunit', _t, f'{_t:,} soldiers', ARM, lambda v: f'about {int(v):,} soldiers', 'ratio', 4)

GRD = _nl('gradeage', """
Preschool|pre school|nursery school;3
Pre-K|pre k|prek|pre kindergarten;4
Kindergarten|kindergarden;5
1st grade|first grade|grade 1;6
2nd grade|second grade|grade 2;7
3rd grade|third grade|grade 3;8
4th grade|fourth grade|grade 4;9
5th grade|fifth grade|grade 5;10
6th grade|sixth grade|grade 6;11
7th grade|seventh grade|grade 7;12
8th grade|eighth grade|grade 8;13
9th grade (high school freshman)|9th grade|ninth grade|grade 9|high school freshman|freshman year of high school;14
10th grade (high school sophomore)|10th grade|tenth grade|grade 10|high school sophomore;15
11th grade (high school junior)|11th grade|eleventh grade|grade 11|high school junior;16
12th grade (high school senior)|12th grade|twelfth grade|grade 12|high school senior;17
College freshman|freshman year of college|college freshman year;18
College sophomore;19
College junior;20
College senior;21
""", 'School', ['A general word (name one grade or class year)|grade|school|class|year', 'High school or college? (say which)|freshman|sophomore|junior|senior', 'Too broad (name one grade or year)|elementary school|middle school|high school|college|junior high|grad school'])
for _t in (10, 13, 6, 16, 19):
    closest(f'Name the school grade or class year that a student usually starts at closest to age {_t} (US schools)', 'School', 'k-gradeage', 'gradeage', _t, f'age {_t}', GRD, lambda v: f'age {int(v)}', 'abs', 5)

_EMP = [('Augustus|octavian|caesar augustus', -27), ('Tiberius', 14), ('Caligula', 37), ('Claudius', 41), ('Nero', 54), ('Vespasian', 69), ('Titus', 79), ('Domitian', 81), ('Nerva', 96), ('Trajan', 98), ('Hadrian', 117),
        ('Antoninus Pius', 138), ('Marcus Aurelius|aurelius', 161), ('Commodus', 180), ('Septimius Severus|severus', 193), ('Caracalla', 211), ('Aurelian', 270), ('Diocletian', 284),
        ('Constantine the Great|constantine', 306), ('Julian the Apostate|julian', 361), ('Theodosius', 379), ('Romulus Augustulus|romulus', 475), ('Justinian (in the East)|justinian', 527)]
EMP = _nl('romeemperor', _rows(_EMP), 'History',
          ['A general word (name one emperor)|emperor|caesar|roman|an emperor', 'Ruled Rome as dictator, never as emperor|julius caesar|julius', 'Never a Roman emperor|mark antony|brutus|spartacus|cicero|pompey|cleopatra|hannibal|maximus|alexander the great|charlemagne|napoleon|pontius pilate|pilate|herod'])
for _t in (100, 50, 300, 1, 200):
    closest(f'Name a Roman emperor whose reign began closest to the year {_t} AD', 'History', 'k-romeemperor', 'romeemperor', _t, f'{_t} AD', EMP, lambda v: f'{int(-v)} BC' if v < 0 else f'{int(v)} AD', 'abs', 100)

_OSH = [('Bob Hope|hope', '1940,1953,1960,1966,1978'), ('Johnny Carson|carson', '1979,1980,1981,1982,1984'), ('Jack Lemmon|lemmon', 1985), ('Robin Williams', 1986), ('Jane Fonda|fonda', 1986), ('Alan Alda|alda', 1986),
        ('Chevy Chase', '1987,1988'), ('Goldie Hawn', 1987), ('Paul Hogan|crocodile dundee', 1987), ('Billy Crystal|crystal', '1990,1991,1992,1993,1997,1998,2000,2004,2012'), ('Whoopi Goldberg|whoopi', '1994,1996,1999,2002'),
        ('David Letterman|letterman', 1995), ('Steve Martin', '2001,2003,2010'), ('Chris Rock', '2005,2016'), ('Jon Stewart|john stewart', '2006,2008'), ('Ellen DeGeneres|ellen', '2007,2014'), ('Hugh Jackman|jackman', 2009),
        ('Alec Baldwin|baldwin', 2010), ('James Franco|franco', 2011), ('Anne Hathaway|hathaway', 2011), ('Seth MacFarlane|macfarlane', 2013), ('Neil Patrick Harris|nph', 2015), ('Jimmy Kimmel|kimmel', '2017,2018,2023,2024'),
        ('Amy Schumer|schumer', 2022), ('Regina Hall', 2022), ('Wanda Sykes|sykes', 2022), ("Conan O'Brien|conan|conan obrien", 2025)]
OSH = _nl('oscarhost', _rows(_OSH), 'Movies',
          ['A general word (name one host)|host|comedian|actor|a host', 'Never hosted the Oscars (through 2025)|ricky gervais|tina fey|amy poehler|kevin hart|jimmy fallon|stephen colbert|oprah|oprah winfrey|will smith|tom hanks|eddie murphy|jay leno|seth meyers|trevor noah|james corden|dwayne johnson|the rock|ryan reynolds|jerry seinfeld|adam sandler|jim carrey|nikki glaser'])
for _t in (2010, 2000, 2020, 1985, 1960):
    closest(f'Name someone who hosted the Oscars ceremony closest to {_t} (through 2025)', 'Movies', 'k-oscarhost', 'oscarhost', _t, str(_t), OSH, lambda v: str(int(v)), 'abs', 14)

_AIR = [('KLM', 1919), ('Avianca', 1919), ('Qantas', 1920), ('Aeroflot', 1923), ('Finnair', 1923), ('Delta|delta air lines', '1925,1929'), ('United|united airlines', 1926), ('American|american airlines', '1926,1930'),
        ('Northwest', 1926), ('Eastern', 1926), ('Pan Am|pan american', 1927), ('Iberia', 1927), ('Braniff', 1928), ('Hawaiian|hawaiian airlines', 1929), ('TWA', 1930), ('Alaska|alaska airlines', 1932), ('Air India', 1932),
        ('Air France', 1933), ('Turkish Airlines|turkish', 1933), ('Continental', 1934), ('Aer Lingus', 1936), ('Air Canada', 1937), ('Icelandair', 1937), ('Air New Zealand', 1940), ('Cathay Pacific|cathay', 1946),
        ('El Al', 1948), ('Japan Airlines|jal', 1951), ('ANA|all nippon', 1952), ('Lufthansa', 1953), ('Southwest|southwest airlines', '1967,1971'), ('Singapore Airlines|singapore', '1947,1972'), ('British Airways|ba', 1974),
        ('People Express', 1981), ('Sun Country', 1982), ('Spirit|spirit airlines', '1983,1992'), ('Ryanair', 1984), ('Virgin Atlantic|virgin', 1984), ('Emirates', 1985), ('Qatar Airways|qatar', 1993), ('Frontier|frontier airlines', 1994),
        ('easyJet|easy jet', 1995), ('WestJet|west jet', 1996), ('Allegiant', 1997), ('JetBlue|jet blue', '1998,2000'), ('Etihad', 2003), ('Virgin America', 2007), ('Breeze|breeze airways', 2021), ('Avelo', 2021)]
AIR = _nl('airlineborn', _rows(_AIR), 'Travel', ['A general word (name one airline)|airline|an airline|plane|airways', 'A plane maker, not an airline|boeing|airbus|cessna|lockheed|gulfstream|embraer'])
for _t in (1930, 1980, 2000, 1950, 2020):
    closest(f'Name an airline that was founded (or flew its first passengers) closest to {_t}', 'Travel', 'k-airlineborn', 'airlineborn', _t, str(_t), AIR, lambda v: str(int(v)), 'abs', 25)

_ANI = [('Shrek', 2002), ('Spirited Away', 2003), ('Finding Nemo|nemo', 2004), ('The Incredibles|incredibles', 2005), ('Wallace & Gromit: The Curse of the Were-Rabbit|wallace and gromit|wallace & gromit|curse of the were-rabbit', 2006),
        ('Happy Feet', 2007), ('Ratatouille', 2008), ('WALL-E|wall e|walle', 2009), ('Up', 2010), ('Toy Story 3', 2011), ('Rango', 2012), ('Brave', 2013), ('Frozen', 2014), ('Big Hero 6|big hero six', 2015), ('Inside Out', 2016),
        ('Zootopia', 2017), ('Coco', 2018), ('Spider-Man: Into the Spider-Verse|into the spider-verse|into the spiderverse|spider verse|spiderverse|spider-man into the spider-verse', 2019), ('Toy Story 4', 2020), ('Soul', 2021),
        ('Encanto', 2022), ("Guillermo del Toro's Pinocchio|pinocchio|guillermo del toros pinocchio", 2023), ('The Boy and the Heron|boy and the heron', 2024), ('Flow', 2025)]
ANI = _nl('bestanimated', _rows(_ANI), 'Movies',
          ['A general word (name one movie)|movie|cartoon|film|animated movie|pixar|disney', 'Never won Best Animated Feature (through 2025)|shrek 2|cars|kung fu panda|how to train your dragon|moana|the lego movie|lego movie|the lion king|lion king|minions|despicable me|monsters inc|lilo and stitch|tangled|wreck-it ralph|wreck it ralph|inside out 2|the wild robot|wild robot|luca|turning red|puss in boots|madagascar|ice age|sing|elemental|across the spider-verse|frozen 2|toy story|toy story 2|aladdin|beauty and the beast|the little mermaid|mulan|finding dory|incredibles 2|ralph breaks the internet|the simpsons movie|chicken run|polar express|bee movie|megamind|trolls|super mario bros movie|kpop demon hunters'])
for _t in (2010, 2020, 2003, 2015, 2025):
    closest(f'Name a movie that won the Oscar for Best Animated Feature at the ceremony closest to {_t} (the award began in 2002; through 2025)', 'Movies', 'k-bestanimated', 'bestanimated', _t, str(_t), ANI, lambda v: str(int(v)), 'abs', 8)

_LDR = [('Napoleon|napoleon bonaparte', 1799), ('Vladimir Lenin|lenin', 1917), ('Benito Mussolini|mussolini', 1922), ('Joseph Stalin|stalin', 1924), ('Adolf Hitler|hitler', 1933), ('Francisco Franco|franco', 1939),
        ('Winston Churchill|churchill', '1940,1951'), ('Juan Peron|perón|peron', 1946), ('Jawaharlal Nehru|nehru', 1947), ('Mao Zedong|mao|chairman mao', 1949), ('Fidel Castro|castro', 1959), ('Charles de Gaulle|de gaulle', 1959),
        ('Indira Gandhi|indira', 1966), ('Pierre Trudeau', 1968), ('Muammar Gaddafi|gaddafi|qaddafi', 1969), ('Augusto Pinochet|pinochet', 1973), ('Margaret Thatcher|thatcher', 1979), ('Saddam Hussein|saddam', 1979),
        ('Ayatollah Khomeini|khomeini|ayatollah', 1979), ('Robert Mugabe|mugabe', 1980), ('Mikhail Gorbachev|gorbachev', 1985), ('Vaclav Havel|havel', 1989), ('Lech Walesa|walesa', 1990), ('Boris Yeltsin|yeltsin', 1991),
        ('Nelson Mandela|mandela', 1994), ('Silvio Berlusconi|berlusconi', 1994), ('Benjamin Netanyahu|netanyahu|bibi', 1996), ('Tony Blair|blair', 1997), ('Hugo Chavez|chavez|chávez', 1999), ('Vladimir Putin|putin', 2000),
        ('Recep Tayyip Erdogan|erdogan', 2003), ('Angela Merkel|merkel', 2005), ('Kim Jong Un|kim jong-un', 2011), ('Xi Jinping|xi', 2012), ('Narendra Modi|modi', 2014), ('Justin Trudeau', 2015), ('Emmanuel Macron|macron', 2017),
        ('Jacinda Ardern|ardern', 2017), ('Volodymyr Zelensky|zelensky|zelenskyy', 2019), ('Boris Johnson', 2019), ('Giorgia Meloni|meloni', 2022), ('Javier Milei|milei', 2023), ('Keir Starmer|starmer', 2024), ('Mark Carney|carney', 2025)]
LDR = _nl('leaderyear', _rows(_LDR), 'History',
          ['A general word (name one leader)|leader|prime minister|dictator|president|a leader', 'An American (name a leader from another country)|trump|biden|obama|reagan|lincoln|washington|fdr|jfk|kennedy|clinton|bush|nixon|roosevelt|eisenhower', 'Which Trudeau? (Pierre or Justin)|trudeau', 'A monarch, not a head of government (kings and queens have their own question)|queen elizabeth|king charles|queen victoria|elizabeth ii', 'Which Gandhi? Indira was prime minister (Mahatma never held office)|gandhi|mahatma gandhi'])
for _t in (1990, 1940, 2015, 1970, 2000):
    closest(f'Name a leader of a country other than the US who first took power closest to {_t} (1799 or later)', 'History', 'k-leaderyear', 'leaderyear', _t, str(_t), LDR, lambda v: str(int(v)), 'abs', 30)
