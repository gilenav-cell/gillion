# Batch 63 (27 Dec): Closest round 37, eight brand-new subjects with exact figures. The number players see is the SECOND target.

NBC = _nl('nbachamp', """
Boston Celtics|celtics|boston;1957,1959,1960,1961,1962,1963,1964,1965,1966,1968,1969,1974,1976,1981,1984,1986,2008,2024
Atlanta Hawks (as the St. Louis Hawks)|hawks|atlanta|atlanta hawks;1958
Philadelphia 76ers|76ers|sixers|philadelphia|philly;1967,1983
New York Knicks|knicks|new york;1970,1973
Milwaukee Bucks|bucks|milwaukee;1971,2021
Los Angeles Lakers|lakers|la lakers;1972,1980,1982,1985,1987,1988,2000,2001,2002,2009,2010,2020
Golden State Warriors|warriors|golden state;1975,2015,2017,2018,2022
Portland Trail Blazers|trail blazers|blazers|portland;1977
Washington Wizards (as the Bullets)|wizards|bullets|washington|washington wizards;1978
Seattle SuperSonics|supersonics|sonics|seattle;1979
Detroit Pistons|pistons|detroit;1989,1990,2004
Chicago Bulls|bulls|chicago;1991,1992,1993,1996,1997,1998
Houston Rockets|rockets|houston;1994,1995
San Antonio Spurs|spurs|san antonio;1999,2003,2005,2007,2014
Miami Heat|heat|miami;2006,2012,2013
Dallas Mavericks|mavericks|mavs|dallas;2011
Cleveland Cavaliers|cavaliers|cavs|cleveland;2016
Toronto Raptors|raptors|toronto;2019
Denver Nuggets|nuggets|denver;2023
Oklahoma City Thunder|thunder|okc|oklahoma city;2025
""", SP, ['A general word (name one team)|team|nba|basketball team', 'Has never won an NBA title (through 2025)|suns|phoenix|jazz|utah|nets|brooklyn|clippers|pacers|indiana|magic|orlando|hornets|charlotte|timberwolves|minnesota|grizzlies|memphis|pelicans|new orleans|kings|sacramento'])
for _t in (2005, 1995, 1978, 2020, 1960):
    closest(f'Name a team that won the NBA championship closest to {_t} (1957 or later)', SP, 'k-nbachamp', 'nbachamp', _t, str(_t), NBC, lambda v: str(int(v)), 'abs', 16)

_IDL = ['Kelly Clarkson', 'Ruben Studdard', 'Fantasia Barrino', 'Carrie Underwood', 'Taylor Hicks', 'Jordin Sparks', 'David Cook', 'Kris Allen', 'Lee DeWyze', 'Scotty McCreery', 'Phillip Phillips', 'Candice Glover',
        'Caleb Johnson', 'Nick Fradiani', 'Trent Harmon', 'Maddie Poppe', 'Laine Hardy', 'Just Sam', 'Chayce Beckham', 'Noah Thompson', 'Iam Tongi', 'Abi Carter', 'Jamal Roberts']
_IAL = {'Kelly Clarkson': 'kelly|clarkson', 'Ruben Studdard': 'ruben', 'Fantasia Barrino': 'fantasia', 'Carrie Underwood': 'carrie|underwood', 'Jordin Sparks': 'jordin', 'Scotty McCreery': 'scotty', 'Phillip Phillips': 'philip phillips|phil phillips'}
IDL = _nl('idol', '\n' + '\n'.join(n + ('|' + _IAL[n] if n in _IAL else '') + ';' + str(i + 1) for i, n in enumerate(_IDL)) + '\n', POP,
          ['A general word (name one winner)|winner|singer|american idol', 'On the show, but did not win|adam lambert|clay aiken|jennifer hudson|chris daughtry|daughtry|katharine mcphee|david archuleta|kellie pickler|simon cowell|ryan seacrest|paula abdul|randy jackson|william hung|sanjaya|gabby barrett|lauren alaina|bo bice|justin guarini|katy perry'])
for _t in (10, 4, 1, 16, 22):
    closest(f'Name the "American Idol" winner from the season closest to season {_t}', POP, 'k-idol', 'idol', _t, f'season {_t}', IDL, lambda v: f'season {int(v)}', 'abs', 10)

BTL = _nl('battleyear', """
Marathon;-490
Thermopylae;-480
Cannae;-216
Actium;-31
Tours;732
Hastings;1066
Agincourt;1415
Bosworth Field|bosworth;1485
Lepanto;1571
The Spanish Armada|spanish armada|armada;1588
Culloden;1746
Lexington and Concord|lexington|concord;1775
Bunker Hill;1775
Trenton;1776
Saratoga;1777
Yorktown;1781
Trafalgar;1805
Austerlitz;1805
Borodino;1812
New Orleans;1815
Waterloo;1815
The Alamo|alamo;1836
Fort Sumter|sumter;1861
Bull Run (Manassas)|bull run|manassas;1861
Shiloh;1862
Antietam;1862
Fredericksburg;1862
Chancellorsville;1863
Gettysburg;1863
Vicksburg;1863
Appomattox;1865
Little Bighorn|little big horn|custers last stand;1876
San Juan Hill;1898
Gallipoli;1915
The Somme|somme;1916
Verdun;1916
Dunkirk;1940
The Battle of Britain|battle of britain|britain;1940
Pearl Harbor;1941
Midway;1942
Stalingrad;1942
Guadalcanal;1942
El Alamein;1942
D-Day (Normandy)|d-day|d day|normandy|omaha beach;1944
The Battle of the Bulge|battle of the bulge|bulge;1944
Iwo Jima;1945
Okinawa;1945
Inchon;1950
Dien Bien Phu;1954
The Tet Offensive|tet offensive|tet;1968
Khe Sanh;1968
Mogadishu (Black Hawk Down)|mogadishu|black hawk down;1993
Fallujah;2004
""", 'History', ['A general word (name one battle)|battle|war|fight|a battle', 'A whole war, not a battle (name one battle from it)|civil war|world war 2|world war ii|ww2|world war 1|ww1|vietnam|vietnam war|revolutionary war|korean war|war of 1812|iraq war|cold war|trojan war'])
for _t in (1863, 1800, 1945, 1500, 1970):
    closest(f'Name a famous battle fought closest to the year {_t}', 'History', 'k-battleyear', 'battleyear', _t, str(_t), BTL, lambda v: f'{int(-v)} BC' if v < 0 else str(int(v)), 'abs', 150)

PLN = _nl('planenum', """
Boeing 787|787|dreamliner;787
Boeing 777|777|triple seven;777
Boeing 767|767;767
Boeing 757|757;757
Boeing 747|747|jumbo jet;747
Boeing 737|737;737
Boeing 727|727;727
Boeing 707|707;707
Airbus A380|a380|380;380
Airbus A350|a350|350;350
Airbus A330|a330|330;330
Airbus A320|a320|320;320
Cessna 172|cessna|172;172
C-130 Hercules|c-130|c130|hercules;130
SR-71 Blackbird|sr-71|sr71|blackbird;71
UH-60 Black Hawk|black hawk|blackhawk|uh-60;60
B-52 Stratofortress|b-52|b52;52
P-51 Mustang|p-51|p51;51
F-35 Lightning|f-35|f35;35
B-29 Superfortress|b-29|b29|enola gay;29
F-22 Raptor|f-22|f22;22
V-22 Osprey|osprey|v-22;22
F/A-18 Hornet|f-18|f18|fa-18|hornet;18
B-17 Flying Fortress|b-17|b17|flying fortress;17
F-16 Fighting Falcon|f-16|f16;16
F-15 Eagle|f-15|f15;15
F-14 Tomcat|f-14|f14|tomcat;14
A-10 Warthog|a-10|a10|warthog;10
DC-10|dc10;10
DC-3|dc3;3
B-2 Spirit (the stealth bomber)|b-2|b2|stealth bomber;2
U-2 (the spy plane)|u-2|u2|spy plane;2
Air Force One|air force one;1
""", 'Aircraft', ['A general word (name one aircraft)|plane|jet|airplane|fighter jet|bomber|helicopter', 'Not known by a number|concorde|spitfire|spirit of st louis|hindenburg|learjet|zero|air force two'])
for _t in (15, 50, 300, 2, 750):
    closest(f'Name an aircraft known by a number, closest to {_t}', 'Aircraft', 'k-planenum', 'planenum', _t, str(_t), PLN, lambda v: str(int(v)), 'ratio', 3)

WOL = _nl('winterhost', """
Chamonix;1924
St. Moritz|st moritz|saint moritz;1928,1948
Lake Placid;1932,1980
Garmisch-Partenkirchen|garmisch;1936
Oslo;1952
Cortina d'Ampezzo|cortina;1956,2026
Squaw Valley (now Palisades Tahoe)|squaw valley|palisades tahoe|lake tahoe|tahoe;1960
Innsbruck;1964,1976
Grenoble;1968
Sapporo;1972
Sarajevo;1984
Calgary;1988
Albertville;1992
Lillehammer;1994
Nagano;1998
Salt Lake City|salt lake|slc;2002
Turin|torino;2006
Vancouver|whistler;2010
Sochi;2014
Pyeongchang|pyeong chang;2018
Beijing;2022
Milan|milano;2026
""", SP, ['A general word (name one city)|city|a city|winter olympics', 'Name the host city, not the country|usa|united states|canada|japan|italy|france|norway|russia|china|south korea|korea|switzerland|austria|germany', 'Hosted the Summer Games only (or never hosted)|london|paris|los angeles|tokyo|atlanta|sydney|rio|athens|barcelona|montreal|moscow|seoul|denver|stockholm|helsinki|munich|rome|mexico city|new york'])
for _t in (2000, 1980, 2015, 1960, 1930):
    closest(f'Name a city that hosted a Winter Olympics closest to {_t}', SP, 'k-winterhost', 'winterhost', _t, str(_t), WOL, lambda v: str(int(v)), 'abs', 20)

WMB = _nl('wimbledon', """
Rod Laver|laver;1961,1962,1968,1969
Chuck McKinley|mckinley;1963
Roy Emerson|emerson;1964,1965
Manuel Santana|santana;1966
John Newcombe|newcombe;1967,1970,1971
Stan Smith;1972
Jan Kodes|kodes;1973
Jimmy Connors|connors;1974,1982
Arthur Ashe|ashe;1975
Bjorn Borg|borg|björn borg;1976,1977,1978,1979,1980
John McEnroe|mcenroe;1981,1983,1984
Boris Becker|becker;1985,1986,1989
Pat Cash|cash;1987
Stefan Edberg|edberg;1988,1990
Michael Stich|stich;1991
Andre Agassi|agassi;1992
Pete Sampras|sampras;1993,1994,1995,1997,1998,1999,2000
Richard Krajicek|krajicek;1996
Goran Ivanisevic|ivanisevic|goran;2001
Lleyton Hewitt|hewitt;2002
Roger Federer|federer;2003,2004,2005,2006,2007,2009,2012,2017
Rafael Nadal|nadal|rafa;2008,2010
Novak Djokovic|djokovic|novak;2011,2014,2015,2018,2019,2021,2022
Andy Murray|murray;2013,2016
Carlos Alcaraz|alcaraz;2023,2024
Jannik Sinner|sinner;2025
""", SP, ['A general word (name one player)|tennis player|player|champion', 'Never won the Wimbledon singles title for men|andy roddick|roddick|ivan lendl|lendl|jim courier|courier|medvedev|zverev|kyrgios|nick kyrgios|serena williams|serena|venus williams|steffi graf|michael chang|wawrinka'])
for _t in (2000, 1985, 2015, 1970, 2024):
    closest(f"Name a man who won the Wimbledon singles title closest to {_t} (1961 or later)", SP, 'k-wimbledon', 'wimbledon', _t, str(_t), WMB, lambda v: str(int(v)), 'abs', 16)

SRO = _nl('seriesorder', """
Harry Potter and the Sorcerer's Stone|sorcerers stone|philosophers stone|harry potter and the sorcerers stone;1
The Hunger Games|hunger games;1
Twilight;1
The Fellowship of the Ring|fellowship of the ring;1
The Lion, the Witch and the Wardrobe|lion the witch and the wardrobe;1
A Game of Thrones|game of thrones;1
The Lightning Thief|lightning thief;1
Divergent;1
The Bad Beginning|bad beginning;1
Harry Potter and the Chamber of Secrets|chamber of secrets;2
Catching Fire;2
New Moon;2
The Two Towers|two towers;2
Prince Caspian;2
A Clash of Kings|clash of kings;2
The Sea of Monsters|sea of monsters;2
Insurgent;2
Harry Potter and the Prisoner of Azkaban|prisoner of azkaban;3
Mockingjay;3
Eclipse;3
The Return of the King|return of the king;3
The Voyage of the Dawn Treader|voyage of the dawn treader|dawn treader;3
A Storm of Swords|storm of swords;3
The Titan's Curse|titans curse;3
Allegiant;3
Harry Potter and the Goblet of Fire|goblet of fire;4
Breaking Dawn;4
The Silver Chair|silver chair;4
A Feast for Crows|feast for crows;4
The Battle of the Labyrinth|battle of the labyrinth;4
Harry Potter and the Order of the Phoenix|order of the phoenix;5
The Horse and His Boy|horse and his boy;5
A Dance with Dragons|dance with dragons;5
The Last Olympian|last olympian;5
Harry Potter and the Half-Blood Prince|half-blood prince|half blood prince;6
The Magician's Nephew|magicians nephew;6
Harry Potter and the Deathly Hallows|deathly hallows;7
The Last Battle|last battle;7
The End (A Series of Unfortunate Events)|the end;13
""", 'Books', ['Which book in the series? (give the title)|harry potter|narnia|lord of the rings|percy jackson|chronicles of narnia|a song of ice and fire|series of unfortunate events', 'A general word (name one book)|book|sequel|a book'])
for _t in (2, 5, 7, 1, 4):
    closest(f'Name a book that is closest to book number {_t} in its famous series (in the order the books came out)', 'Books', 'k-seriesorder', 'seriesorder', _t, f'book {_t}', SRO, lambda v: f'book {int(v)}', 'abs', 5)

_INT = {95: 15, 90: 13, 80: 11, 70: 10, 10: 8, 40: 8, 94: 7, 75: 6, 20: 6, 81: 6, 64: 6, 35: 6, 55: 6, 15: 6, 85: 5, 77: 5, 65: 4, 59: 4, 24: 4, 29: 4, 5: 3, 25: 3, 26: 3, 44: 3, 49: 3, 91: 3, 93: 3, 78: 3,
        30: 2, 79: 2, 71: 2, 89: 2, 8: 2, 57: 3, 68: 2, 83: 2, 4: 1, 45: 1, 66: 1, 87: 1, 27: 1, 43: 1, 17: 1, 19: 1, 12: 1, 16: 1, 96: 1, 97: 1}
INT = _nl('interstates', '\n' + '\n'.join(f'Interstate {n}|i-{n}|i {n}|i{n}|{n};{v}' for n, v in _INT.items()) + '\n', GEO,
          ['A general word (name one Interstate by its number)|interstate|highway|freeway|road', 'Not an Interstate|route 66|us 1|route 1|pacific coast highway|blue ridge parkway|autobahn|turnpike|powhite parkway'])
for _t in (3, 8, 13, 1, 6):
    closest(f'Name an Interstate highway that runs through closest to {_t} states', GEO, 'k-interstates', 'interstates', _t, f'{_t} states', INT, lambda v: '1 state' if v == 1 else f'{int(v)} states', 'abs', 6)
