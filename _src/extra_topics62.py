# Batch 62 (27 Dec): Closest round 36, eight brand-new subjects with exact or official figures. The number players see is the SECOND target.

BKN = _nl('booknum', """
Twenty Thousand Leagues Under the Sea|20000 leagues under the sea|20,000 leagues under the sea|twenty thousand leagues;20000
2001: A Space Odyssey|2001|2001 a space odyssey;2001
1984|nineteen eighty-four|nineteen eighty four;1984
1776 (David McCullough)|1776;1776
One Thousand and One Nights|1001 nights|arabian nights|a thousand and one nights|thousand and one nights;1001
Fahrenheit 451;451
One Hundred Years of Solitude|100 years of solitude|hundred years of solitude;100
The Hundred and One Dalmatians|101 dalmatians|hundred and one dalmatians;101
Around the World in Eighty Days|around the world in 80 days;80
Fifty Shades of Grey|50 shades of grey|fifty shades|50 shades;50
The Crying of Lot 49|crying of lot 49;49
The 48 Laws of Power|48 laws of power;48
Ali Baba and the Forty Thieves|ali baba and the 40 thieves|ali baba;40
The Thirty-Nine Steps|the 39 steps|39 steps|thirty nine steps;39
Catch-22|catch 22;22
Thirteen Reasons Why|13 reasons why;13
12 Rules for Life|twelve rules for life;12
Station Eleven|station 11;11
And Then There Were None (first sold as Ten Little Indians)|ten little indians|and then there were none;10
The 7 Habits of Highly Effective People|7 habits|seven habits|7 habits of highly effective people;7
The Seven Husbands of Evelyn Hugo|seven husbands of evelyn hugo|7 husbands of evelyn hugo;7
Snow White and the Seven Dwarfs|snow white;7
Six of Crows;6
Slaughterhouse-Five|slaughterhouse five|slaughterhouse 5;5
The Five People You Meet in Heaven|five people you meet in heaven;5
The 5 Love Languages|5 love languages|five love languages;5
The Sign of the Four|sign of the four|sign of four;4
The Four Agreements|four agreements;4
I Am Number Four;4
The 4-Hour Workweek|4 hour workweek|four hour workweek;4
The Three Musketeers|three musketeers|3 musketeers;3
The Three Little Pigs|three little pigs;3
Goldilocks and the Three Bears|goldilocks;3
A Tale of Two Cities|tale of two cities;2
The Two Towers|two towers;2
Ready Player One;1
One Flew Over the Cuckoo's Nest|one flew over the cuckoos nest;1
""", 'Books', ['A general word (name one book)|book|novel|a book'])
for _t in (10, 5, 50, 100, 1500):
    closest(f'Name a book with a number in its title, closest to {_t}', 'Books', 'k-booknum', 'booknum', _t, str(_t), BKN, lambda v: f'{int(v):,}', 'ratio', 3)

SBA = _nl('sbapps', """
New England Patriots|patriots|pats|new england;11
Pittsburgh Steelers|steelers|pittsburgh;8
Dallas Cowboys|cowboys|dallas;8
San Francisco 49ers|49ers|niners|san francisco;8
Denver Broncos|broncos|denver;8
Kansas City Chiefs|chiefs|kansas city;7
Green Bay Packers|packers|green bay;5
New York Giants|giants;5
Washington Commanders|commanders|washington|redskins;5
Las Vegas Raiders|raiders|oakland raiders;5
Miami Dolphins|dolphins|miami;5
Philadelphia Eagles|eagles|philadelphia|philly;5
Los Angeles Rams|rams|la rams;5
Buffalo Bills|bills|buffalo;4
Minnesota Vikings|vikings|minnesota;4
Indianapolis Colts|colts|indianapolis;4
Seattle Seahawks|seahawks|seattle;3
Cincinnati Bengals|bengals|cincinnati;3
Baltimore Ravens|ravens|baltimore;2
Tampa Bay Buccaneers|buccaneers|bucs|tampa bay|tampa;2
Chicago Bears|bears|chicago;2
Atlanta Falcons|falcons|atlanta;2
Carolina Panthers|panthers|carolina;2
Tennessee Titans|titans|tennessee;1
Los Angeles Chargers|chargers|san diego chargers;1
New York Jets|jets;1
New Orleans Saints|saints|new orleans;1
Arizona Cardinals|cardinals|arizona;1
Cleveland Browns (never)|browns|cleveland|cleveland browns;0.01
Detroit Lions (never)|lions|detroit|detroit lions;0.01
Jacksonville Jaguars (never)|jaguars|jacksonville|jags|jacksonville jaguars;0.01
Houston Texans (never)|texans|houston|houston texans;0.01
""", SP, ['A general word (name one team)|team|nfl|football team', 'Which New York team? (Giants or Jets)|new york|ny', 'Which Los Angeles team? (Rams or Chargers)|los angeles|la'])
for _t in (2, 5, 8, 1, 11):
    closest(f'Name an NFL team that has played in closest to {_t} Super Bowls, win or lose (through the February 2025 game)', SP, 'k-sbapps', 'sbapps', _t, f'{_t} Super Bowls', SBA,
            lambda v: 'no Super Bowls' if v < 1 else ('1 Super Bowl' if v == 1 else f'{int(v)} Super Bowls'), 'abs', 5)

OLE = _nl('olyevents', """
Track and field (athletics)|track and field|athletics|track|running;48
Swimming;35
Cycling|biking;22
Gymnastics;18
Wrestling;18
Canoe and kayak|canoe|kayak|canoeing|kayaking;16
Judo;15
Shooting;15
Rowing;14
Boxing;13
Fencing;12
Weightlifting;10
Sailing;10
Taekwondo;8
Diving;8
Equestrian|horse riding|dressage;6
Archery;5
Badminton;5
Table tennis|ping pong;5
Tennis;5
Basketball (with 3x3)|basketball;4
Volleyball (with beach volleyball)|volleyball|beach volleyball;4
Skateboarding;4
Sport climbing|climbing|rock climbing;4
Triathlon;3
Golf;2
Soccer|football;2
Handball;2
Field hockey|hockey;2
Rugby sevens|rugby;2
Water polo;2
Surfing;2
Breaking|breakdancing;2
Modern pentathlon|pentathlon;2
Artistic swimming|synchronized swimming;2
""", SP, ['A general word (name one sport)|sport|a sport|olympics', 'Not on the Paris 2024 program|baseball|softball|karate|cricket|lacrosse|skiing|ice hockey|figure skating|bowling|american football|flag football|curling|snowboarding|squash|chess'])
for _t in (5, 15, 35, 2, 45):
    closest(f'Name a sport that handed out closest to {_t} gold medals at the 2024 Paris Olympics', SP, 'k-olyevents', 'olyevents', _t, f'{_t} events', OLE, lambda v: f'{int(v)} gold-medal events', 'ratio', 3)

TPK = _nl('parkopened', """
Cedar Point;1870
Coney Island's Luna Park|coney island|luna park;1903
Hersheypark|hershey park;1906
Knott's Berry Farm|knotts berry farm|knotts;1920
Disneyland;1955
Busch Gardens Tampa|busch gardens tampa bay;1959
Six Flags Over Texas;1961
Universal Studios Hollywood;1964
SeaWorld San Diego;1964
Magic Kingdom (Walt Disney World)|magic kingdom|disney world|walt disney world;1971
Six Flags Magic Mountain|magic mountain;1971
Kings Island;1972
SeaWorld Orlando|seaworld|sea world;1973
Carowinds;1973
Six Flags Great Adventure|great adventure;1974
Kings Dominion;1975
Busch Gardens Williamsburg|busch gardens;1975
Epcot;1982
Tokyo Disneyland;1983
Water Country USA;1984
Dollywood;1986
Disney's Hollywood Studios|hollywood studios|mgm studios|disney hollywood studios;1989
Universal Studios Florida|universal orlando|universal studios orlando|universal studios|universal;1990
Disneyland Paris|euro disney;1992
Disney's Animal Kingdom|animal kingdom;1998
Islands of Adventure;1999
Legoland California|legoland;1999
Disney California Adventure|california adventure;2001
Tokyo DisneySea|disneysea;2001
Hong Kong Disneyland;2005
The Wizarding World of Harry Potter (Orlando)|wizarding world of harry potter|wizarding world|harry potter world;2010
Legoland Florida;2011
Shanghai Disneyland|shanghai disney;2016
Star Wars: Galaxy's Edge|galaxys edge|star wars land;2019
Epic Universe;2025
""", POP, ['A general word (name one park)|park|theme park|amusement park|disney|six flags'])
for _t in (1960, 1975, 1995, 2015, 1900):
    closest(f'Name a theme park (or a big new land inside one) that opened closest to {_t}', POP, 'k-parkopened', 'parkopened', _t, str(_t), TPK, lambda v: str(int(v)), 'abs', 25)

BLD = _nl('bloodtype', """
O positive|o pos|o positive;37
A positive|a pos|a positive;36
B positive|b pos|b positive;9
O negative|o neg|o negative|universal donor;7
A negative|a neg|a negative;6
AB positive|ab pos|ab positive|universal recipient;3
B negative|b neg|b negative;2
AB negative|ab neg|ab negative;1
""", SCI, ['Spell out positive or negative (the game cannot read + and - signs)|o|a|b|ab|type o|type a|type b|type ab', 'A general word (name one blood type)|blood|blood type|rh'])
for _t in (35, 7, 2, 10, 40):
    closest(f'Name the blood type (spell out positive or negative) that closest to {_t} percent of Americans have', SCI, 'k-bloodtype', 'bloodtype', _t, f'{_t} percent', BLD, lambda v: f'about {int(v)} percent', 'abs', 20)

BST = _nl('birthstone', """
Garnet;1
Amethyst;2
Aquamarine;3
Diamond;4
Emerald;5
Pearl;6
Ruby;7
Peridot;8
Sapphire;9
Opal;10
Topaz|citrine;11
Turquoise|tanzanite;12
""", 'Jewels', ['A general word (name one gemstone)|gem|stone|birthstone|jewel|rock', 'Not a birthstone on the standard list|jade|onyx|quartz|gold|silver|amber|cubic zirconia|moonstone|lapis'])
for _t in (2, 7, 11, 4, 9):
    closest(f'Name the birthstone for the month closest to month number {_t} (January is 1, December is 12)', 'Jewels', 'k-birthstone', 'birthstone', _t, f'month {_t}', BST, lambda v: f'month {int(v)}', 'abs', 6)

AGY = _nl('agencyyear', """
The US Army|army;1775
The US Navy|navy;1775
The Marine Corps|marines|marine corps;1775
The Postal Service (as the Post Office)|postal service|post office|usps;1775
The State Department|state department;1789
The Treasury Department|treasury|treasury department;1789
The Coast Guard|coast guard;1790
The Library of Congress|library of congress;1800
The Smithsonian|smithsonian;1846
The Interior Department|interior|department of the interior|interior department;1849
The IRS (as the Bureau of Internal Revenue)|irs;1862
The Agriculture Department|usda|department of agriculture|agriculture;1862
The Secret Service|secret service;1865
The Justice Department|justice department|doj|department of justice;1870
The FDA|fda;1906
The FBI|fbi;1908
The Federal Reserve|federal reserve|the fed|fed;1913
The Labor Department|department of labor|labor department;1913
The National Park Service|national park service|park service|nps;1916
The FDIC|fdic;1933
The SEC|sec;1934
The FCC|fcc;1934
The Social Security Administration|social security|social security administration|ssa;1935
The CDC|cdc;1946
The CIA|cia;1947
The Air Force|air force;1947
The Defense Department|department of defense|defense department|pentagon|dod;1947
The NSA|nsa;1952
NASA;1958
The FAA|faa;1958
The Peace Corps|peace corps;1961
HUD|housing and urban development;1965
The Transportation Department|department of transportation|dot;1966
The EPA|epa;1970
NOAA;1970
Amtrak;1971
OSHA;1971
The DEA|dea;1973
The Energy Department|department of energy|energy department;1977
The Education Department|department of education|education department;1979
FEMA;1979
Veterans Affairs (as a cabinet department)|veterans affairs|va;1989
The TSA|tsa;2001
Homeland Security|department of homeland security|dhs|homeland security;2002
The Space Force|space force;2019
""", 'History', ['A general word (name one agency or department)|agency|government|department|military'])
for _t in (1900, 1950, 1975, 2000, 1800):
    closest(f'Name a US government agency, department or military branch created closest to {_t}', 'History', 'k-agencyyear', 'agencyyear', _t, str(_t), AGY, lambda v: str(int(v)), 'abs', 50)

STC = _nl('stanleyyear', """
Toronto Maple Leafs|maple leafs|toronto|leafs;1962,1963,1964,1967
Chicago Blackhawks|blackhawks|chicago;1961,2010,2013,2015
Boston Bruins|bruins|boston;1970,1972,2011
Philadelphia Flyers|flyers|philadelphia|philly;1974,1975
Montreal Canadiens|canadiens|montreal|habs;1965,1966,1968,1969,1971,1973,1976,1977,1978,1979,1986,1993
New York Islanders|islanders;1980,1981,1982,1983
Edmonton Oilers|oilers|edmonton;1984,1985,1987,1988,1990
Calgary Flames|flames|calgary;1989
Pittsburgh Penguins|penguins|pittsburgh|pens;1991,1992,2009,2016,2017
New York Rangers|rangers;1994
New Jersey Devils|devils|new jersey;1995,2000,2003
Colorado Avalanche|avalanche|colorado|avs;1996,2001,2022
Detroit Red Wings|red wings|detroit;1997,1998,2002,2008
Dallas Stars|stars|dallas;1999
Tampa Bay Lightning|lightning|tampa bay|tampa;2004,2020,2021
Carolina Hurricanes|hurricanes|carolina|canes;2006
Anaheim Ducks|ducks|anaheim|mighty ducks;2007
Los Angeles Kings|kings|la kings|los angeles;2012,2014
Washington Capitals|capitals|caps|washington;2018
St. Louis Blues|blues|st louis|saint louis;2019
Vegas Golden Knights|golden knights|vegas|las vegas|knights;2023
Florida Panthers|panthers|florida;2024,2025
""", SP, ['A general word (name one team)|team|nhl|hockey team', 'Which New York team? (Rangers or Islanders)|new york|ny', 'Has never won the Stanley Cup|sharks|san jose|canucks|vancouver|sabres|buffalo|wild|minnesota|predators|nashville|blue jackets|columbus|kraken|seattle|jets|winnipeg|senators|ottawa|coyotes|utah'])
for _t in (2000, 1985, 1970, 2015, 2024):
    closest(f'Name a team that won the Stanley Cup closest to {_t} (1961 or later)', SP, 'k-stanleyyear', 'stanleyyear', _t, str(_t), STC, lambda v: str(int(v)), 'abs', 16)
