# Batch 64 (27 Dec): Closest round 38, eight brand-new subjects. The number players see is the SECOND target.

WCW = _nl('wcwin', """
Uruguay;1930,1950
Italy;1934,1938,1982,2006
Germany (West Germany until 1990)|germany|west germany;1954,1974,1990,2014,2003,2007
Brazil;1958,1962,1970,1994,2002
England;1966
Argentina;1978,1986,2022
France;1998,2018
Spain;2010,2023
United States (the women)|united states|usa|us|america|uswnt;1991,1999,2015,2019
Norway (the women)|norway;1995
Japan (the women)|japan;2011
""", SP, ['A general word (name one country)|country|a country|soccer|team', 'Had not won a World Cup through 2023|netherlands|holland|portugal|croatia|mexico|belgium|sweden|hungary|canada|morocco|south korea|korea|colombia|chile|australia|nigeria|china|russia|ireland|scotland|denmark|poland|switzerland', 'England is the one with a title (1966)|uk|united kingdom|britain|great britain'])
for _t in (1990, 2010, 1970, 2020, 1950):
    closest(f"Name a country that won the soccer World Cup closest to {_t} (men's or women's, 1930 through 2023)", SP, 'k-wcwin', 'wcwin', _t, str(_t), WCW, lambda v: str(int(v)), 'abs', 16)

NCA = _nl('ncaachamp', """
Louisville;1980,1986,2013
Indiana;1981,1987
North Carolina|unc|carolina|tar heels;1982,1993,2005,2009,2017
NC State|north carolina state|n.c. state|wolfpack;1983
Georgetown;1984
Villanova|nova;1985,2016,2018
Kansas|ku|jayhawks;1988,2008,2022
Michigan;1989
UNLV;1990
Duke;1991,1992,2001,2010,2015
Arkansas;1994
UCLA;1995
Kentucky|uk;1996,1998,2012
Arizona;1997
UConn|connecticut;1999,2004,2011,2014,2023,2024
Michigan State|msu;2000
Maryland;2002
Syracuse|cuse;2003
Florida|gators;2006,2007,2025
Virginia|uva;2019
Baylor;2021
""", SP, ['A general word (name one school)|school|college|team|a school', 'Has not won it since 1980|gonzaga|purdue|houston|memphis|butler|texas|auburn|alabama|ohio state|illinois|tennessee|iowa|wisconsin|xavier|notre dame|oklahoma|west virginia|virginia tech|vcu|richmond|wake forest|georgia|lsu|oregon|marquette|creighton|san diego state|florida state|texas tech|iowa state'])
for _t in (2000, 1990, 2015, 1982, 2024):
    closest(f"Name a school that won the NCAA men's basketball tournament (March Madness) closest to {_t} (1980 or later)", SP, 'k-ncaachamp', 'ncaachamp', _t, str(_t), NCA, lambda v: str(int(v)), 'abs', 14)

SWY = _nl('swyear', """
A New Hope (the original Star Wars)|a new hope|new hope|star wars|episode 4|episode iv;1977
The Star Wars Holiday Special|holiday special|star wars holiday special;1978
The Empire Strikes Back|empire strikes back|empire|episode 5|episode v;1980
Return of the Jedi|episode 6|episode vi;1983
The Ewok Adventure|ewok adventure|caravan of courage|ewoks;1984
The Phantom Menace|phantom menace|episode 1|episode i;1999
Attack of the Clones|episode 2|episode ii;2002
Revenge of the Sith|episode 3|episode iii;2005
The Clone Wars|clone wars;2008
Star Wars Rebels|rebels;2014
The Force Awakens|force awakens|episode 7|episode vii;2015
Rogue One;2016
The Last Jedi|last jedi|episode 8|episode viii;2017
Solo;2018
The Rise of Skywalker|rise of skywalker|episode 9|episode ix;2019
The Mandalorian|mandalorian|mando;2019
The Bad Batch|bad batch;2021
The Book of Boba Fett|book of boba fett|boba fett;2021
Obi-Wan Kenobi|obi wan kenobi|obi wan|kenobi;2022
Andor;2022
Ahsoka;2023
The Acolyte|acolyte;2024
Skeleton Crew;2024
""", 'Movies', ['A general word (name one movie or show)|movie|show|film|prequel|sequel|original trilogy', 'Not Star Wars|star trek|spaceballs|dune|avatar|guardians of the galaxy|battlestar galactica'])
for _t in (1980, 2000, 2015, 2022, 1990):
    closest(f'Name a Star Wars movie or TV series that first came out closest to {_t}', 'Movies', 'k-swyear', 'swyear', _t, str(_t), SWY, lambda v: str(int(v)), 'abs', 15)

_PA = [('George Washington', 'washington', 57), ('John Adams', '', 61), ('Thomas Jefferson', 'jefferson', 57), ('James Madison', 'madison', 57), ('James Monroe', 'monroe', 58), ('John Quincy Adams', 'jqa|quincy adams', 57),
       ('Andrew Jackson', 'jackson', 61), ('Martin Van Buren', 'van buren', 54), ('William Henry Harrison', 'william harrison', 68), ('John Tyler', 'tyler', 51), ('James K. Polk', 'polk|james polk', 49),
       ('Zachary Taylor', 'taylor', 64), ('Millard Fillmore', 'fillmore', 50), ('Franklin Pierce', 'pierce', 48), ('James Buchanan', 'buchanan', 65), ('Abraham Lincoln', 'lincoln|abe lincoln|abe', 52),
       ('Andrew Johnson', '', 56), ('Ulysses S. Grant', 'grant|ulysses grant', 46), ('Rutherford B. Hayes', 'hayes|rutherford hayes', 54), ('James Garfield', 'garfield', 49), ('Chester A. Arthur', 'arthur|chester arthur', 51),
       ('Grover Cleveland', 'cleveland', '47,55'), ('Benjamin Harrison', '', 55), ('William McKinley', 'mckinley', 54), ('Theodore Roosevelt', 'teddy roosevelt|teddy|tr', 42), ('William Howard Taft', 'taft', 51),
       ('Woodrow Wilson', 'wilson', 56), ('Warren G. Harding', 'harding|warren harding', 55), ('Calvin Coolidge', 'coolidge', 51), ('Herbert Hoover', 'hoover', 54), ('Franklin D. Roosevelt', 'fdr|franklin roosevelt', 51),
       ('Harry Truman', 'truman', 60), ('Dwight Eisenhower', 'eisenhower|ike', 62), ('John F. Kennedy', 'jfk|kennedy|john kennedy', 43), ('Lyndon B. Johnson', 'lbj|lyndon johnson', 55), ('Richard Nixon', 'nixon', 56),
       ('Gerald Ford', 'ford', 61), ('Jimmy Carter', 'carter', 52), ('Ronald Reagan', 'reagan', 69), ('George H. W. Bush', 'george bush sr|bush sr|bush senior|george hw bush|bush 41|hw bush', 64), ('Bill Clinton', 'clinton', 46),
       ('George W. Bush', 'george bush jr|bush jr|w|dubya|bush 43|george w bush', 54), ('Barack Obama', 'obama', 47), ('Donald Trump', 'trump', '70,78'), ('Joe Biden', 'biden', 78)]
PAG = _nl('inaugage', '\n' + '\n'.join(n + ('|' + a if a else '') + ';' + str(v) for n, a, v in _PA) + '\n', 'Presidents',
          ['A general word (name one president)|president|a president', 'Which one? (give a first name)|adams|harrison|johnson|roosevelt|bush|george bush', 'Never president|hillary clinton|al gore|kamala harris|ben franklin|benjamin franklin|alexander hamilton|hamilton|john mccain|mitt romney'])
for _t in (55, 45, 65, 50, 75):
    closest(f'Name a US president who was closest to age {_t} when he took the oath of office (a president with two separate stretches in office counts for both)', 'Presidents', 'k-inaugage', 'inaugage', _t, f'age {_t}', PAG, lambda v: f'age {int(v)}', 'abs', 12)

NFB = _nl('nflborn', """
Chicago Bears|bears|chicago;1920
Arizona Cardinals|cardinals|arizona;1920
Green Bay Packers|packers|green bay;1921
New York Giants|giants;1925
Detroit Lions|lions|detroit;1930
Washington Commanders|commanders|washington|redskins;1932
Philadelphia Eagles|eagles|philadelphia|philly;1933
Pittsburgh Steelers|steelers|pittsburgh;1933
Los Angeles Rams|rams|la rams;1937
Cleveland Browns|browns|cleveland;1946
San Francisco 49ers|49ers|niners|san francisco;1946
Indianapolis Colts|colts|indianapolis;1953
Dallas Cowboys|cowboys|dallas;1960
Buffalo Bills|bills|buffalo;1960
Denver Broncos|broncos|denver;1960
Los Angeles Chargers|chargers|san diego chargers;1960
Kansas City Chiefs|chiefs|kansas city;1960
New England Patriots|patriots|pats|new england;1960
New York Jets|jets;1960
Las Vegas Raiders|raiders|oakland raiders;1960
Tennessee Titans|titans|tennessee;1960
Minnesota Vikings|vikings|minnesota;1961
Atlanta Falcons|falcons|atlanta;1966
Miami Dolphins|dolphins|miami;1966
New Orleans Saints|saints|new orleans;1967
Cincinnati Bengals|bengals|cincinnati;1968
Seattle Seahawks|seahawks|seattle;1976
Tampa Bay Buccaneers|buccaneers|bucs|tampa bay|tampa;1976
Carolina Panthers|panthers|carolina;1995
Jacksonville Jaguars|jaguars|jacksonville|jags;1995
Baltimore Ravens|ravens|baltimore;1996
Houston Texans|texans|houston;2002
""", SP, ['A general word (name one team)|team|nfl|football team', 'Which New York team? (Giants or Jets)|new york|ny', 'Which Los Angeles team? (Rams or Chargers)|los angeles|la'])
for _t in (1960, 1935, 1995, 1975, 1920):
    closest(f'Name an NFL team that played its very first season closest to {_t} (seasons in the old AFL and AAFC count)', SP, 'k-nflborn', 'nflborn', _t, str(_t), NFB, lambda v: str(int(v)), 'abs', 25)

_DEX = [('Bulbasaur', 1), ('Charmander', 4), ('Charizard', 6), ('Squirtle', 7), ('Blastoise', 9), ('Caterpie', 10), ('Butterfree', 12), ('Pidgey', 16), ('Rattata', 19), ('Ekans', 23), ('Pikachu', 25), ('Raichu', 26), ('Vulpix', 37),
        ('Jigglypuff', 39), ('Zubat', 41), ('Oddish', 43), ('Meowth', 52), ('Psyduck', 54), ('Growlithe', 58), ('Abra', 63), ('Machop', 66), ('Geodude', 74), ('Slowpoke', 79), ('Gengar', 94), ('Onix', 95), ('Cubone', 104),
        ('Koffing', 109), ('Mr. Mime', 122), ('Scyther', 123), ('Magikarp', 129), ('Gyarados', 130), ('Lapras', 131), ('Ditto', 132), ('Eevee', 133), ('Snorlax', 143), ('Articuno', 144), ('Zapdos', 145), ('Moltres', 146),
        ('Dragonite', 149), ('Mewtwo', 150), ('Mew', 151), ('Chikorita', 152), ('Cyndaquil', 155), ('Totodile', 158), ('Pichu', 172), ('Togepi', 175), ('Wobbuffet', 202), ('Lugia', 249), ('Ho-Oh', 250), ('Celebi', 251),
        ('Treecko', 252), ('Torchic', 255), ('Mudkip', 258), ('Rayquaza', 384), ('Piplup', 393), ('Garchomp', 445), ('Lucario', 448), ('Greninja', 658), ('Mimikyu', 778)]
DEX = _nl('dexnum', '\n' + '\n'.join(f'{n};{v}' for n, v in _DEX) + '\n', 'Gaming',
          ['A general word (name one Pokémon)|pokemon|a pokemon|starter|legendary', 'A trainer, not a Pokémon|ash|ash ketchum|misty|brock|team rocket|professor oak|jessie|james'])
for _t in (25, 100, 150, 5, 400):
    closest(f'Name a Pokémon whose Pokédex number is closest to {_t}', 'Gaming', 'k-dexnum', 'dexnum', _t, f'number {_t}', DEX, lambda v: f'number {int(v)}', 'ratio', 3)

CSY = _nl('casesyear', """
Marbury v. Madison|marbury|marbury vs madison;1803
McCulloch v. Maryland|mcculloch|mcculloch vs maryland;1819
Gibbons v. Ogden|gibbons|gibbons vs ogden;1824
Dred Scott v. Sandford|dred scott|dred scott vs sandford;1857
Plessy v. Ferguson|plessy|plessy vs ferguson;1896
Lochner v. New York|lochner;1905
Schenck v. United States|schenck;1919
Korematsu v. United States|korematsu;1944
Brown v. Board of Education|brown|brown vs board|brown v board|brown vs board of education;1954
Mapp v. Ohio|mapp|mapp vs ohio;1961
Engel v. Vitale|engel|engel vs vitale;1962
Gideon v. Wainwright|gideon|gideon vs wainwright;1963
New York Times v. Sullivan|sullivan|nyt v sullivan|times v sullivan|new york times vs sullivan;1964
Griswold v. Connecticut|griswold|griswold vs connecticut;1965
Miranda v. Arizona|miranda|miranda vs arizona;1966
Loving v. Virginia|loving|loving vs virginia;1967
Tinker v. Des Moines|tinker|tinker vs des moines;1969
Roe v. Wade|roe|roe vs wade;1973
United States v. Nixon|us v nixon|nixon|united states vs nixon|us vs nixon;1974
Regents v. Bakke|bakke;1978
Texas v. Johnson|texas vs johnson;1989
Planned Parenthood v. Casey|casey|planned parenthood vs casey;1992
Bush v. Gore|bush vs gore;2000
Lawrence v. Texas|lawrence|lawrence vs texas;2003
District of Columbia v. Heller|heller|dc v heller;2008
Citizens United v. FEC|citizens united;2010
Shelby County v. Holder|shelby county|shelby;2013
Obergefell v. Hodges|obergefell;2015
Dobbs v. Jackson|dobbs;2022
""", 'Law', ['A general word (name one case)|case|court case|supreme court|lawsuit', 'A trial, not a Supreme Court ruling|oj simpson|oj|scopes|scopes trial|salem witch trials|nuremberg'])
for _t in (1960, 1900, 2000, 1970, 1820):
    closest(f'Name a famous US Supreme Court case decided closest to {_t}', 'Law', 'k-casesyear', 'casesyear', _t, str(_t), CSY, lambda v: str(int(v)), 'abs', 50)

BWT = _nl('ballwt', """
Table tennis ball|ping pong ball|ping pong|table tennis;0.095
Badminton shuttlecock|shuttlecock|birdie|badminton;0.18
Squash ball|squash;0.85
Pickleball;0.85
Racquetball;1.4
Golf ball|golf;1.62
Tennis ball|tennis;2
Polo ball|polo;4.5
Baseball;5.1
Lacrosse ball|lacrosse;5.1
Cricket ball|cricket;5.6
Hockey puck|puck|hockey|ice hockey;6
Pool ball (billiards)|pool ball|billiard ball|cue ball|billiards|pool|8 ball|eight ball;6
Softball;6.5
Volleyball;9.5
Football (NFL)|football|american football|nfl football;14.5
Soccer ball|soccer;15
Water polo ball|water polo;15
Rugby ball|rugby;15.5
Croquet ball|croquet;16
Basketball;22
Bocce ball|bocce;32
Bowling ball (the heaviest allowed)|bowling ball|bowling;256
Shot put (the men's shot)|shot put|shotput|shot;256
Curling stone|curling;672
""", SP, ['A general word (name one ball or puck)|ball|a ball|sport'])
def _bw(v):
    return f'{int(v / 16)} pounds' if v >= 32 else (f'{v:g} ounces' if v >= 1 else f'{v:g} ounce')
for _t in (5, 15, 1, 250, 2):
    closest(f'Name a ball, puck or stone used in a sport that weighs closest to {_t} ounces (official weight)', SP, 'k-ballwt', 'ballwt', _t, f'{_t} ounces', BWT, _bw, 'ratio', 4)
