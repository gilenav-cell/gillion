# Batch 55 (27 Dec): Closest round 29, eight brand-new subjects. The number players see is the SECOND target. Every "Name (note)" row has a plain alias.

CAR_ = _nl('countryarea', """
Russia;6600000
Canada;3850000
The United States|usa|us|america|united states;3800000
China;3700000
Brazil;3290000
Australia;2970000
India;1270000
Argentina;1070000
Kazakhstan;1050000
Algeria;920000
Greenland (a territory of Denmark)|greenland;836000
Saudi Arabia;830000
Mexico;760000
Indonesia;735000
Iran;636000
Mongolia;604000
Peru;496000
South Africa;471000
Colombia;441000
Ethiopia;426000
Egypt;387000
Nigeria;357000
Venezuela;353000
Pakistan;340000
Turkey|turkiye;303000
Chile;292000
Afghanistan;252000
Ukraine;233000
Kenya;224000
France;213000
Thailand;198000
Spain;195000
Sweden;174000
Morocco;172000
Iraq;169000
Norway;149000
Japan;146000
Germany;138000
Finland;131000
Vietnam;128000
Poland;121000
Italy;116000
The Philippines|philippines;116000
New Zealand;104000
The United Kingdom|uk|united kingdom|britain|great britain|england;94000
Greece;51000
North Korea;46500
Cuba;42000
Iceland;40000
South Korea|korea;38700
Hungary;36000
Portugal;35600
Austria;32000
Czechia|czech republic|czech;30000
Panama;29000
Ireland;27000
Costa Rica;19700
Denmark;16600
Switzerland;16000
The Netherlands|netherlands|holland;16000
Taiwan;14000
Belgium;11800
Haiti;10700
Israel;8500
Jamaica;4200
Lebanon;4000
Luxembourg;998
Singapore;283
Malta;122
Liechtenstein;62
San Marino;24
Monaco (under one square mile)|monaco;0.8
Vatican City (about 109 acres)|vatican city|vatican|the vatican;0.17
DR Congo|democratic republic of the congo|congo|drc|zaire;905000
Sudan;728000
Libya;679000
Chad;496000
Niger;489000
Angola;481000
Mali;479000
Bolivia;424000
Mauritania;398000
Tanzania;365000
Namibia;318000
Mozambique;309000
Zambia;291000
Myanmar|burma;261000
Somalia;246000
Central African Republic;241000
South Sudan;239000
Madagascar;227000
Botswana;225000
Yemen;204000
Turkmenistan;189000
Cameroon;184000
Papua New Guinea;179000
Uzbekistan;173000
Paraguay;157000
Zimbabwe;151000
Republic of the Congo|congo brazzaville;132000
Malaysia;127000
Ivory Coast|cote d'ivoire;124500
Oman;119500
Ecuador;109000
Burkina Faso;105900
Gabon;103000
Guinea;94900
Uganda;93000
Romania;92000
Ghana;92000
Laos;91400
Guyana;83000
Belarus;80000
Kyrgyzstan;77200
Senegal;76000
Syria;71500
Cambodia;70000
Uruguay;68000
Suriname;63300
Tunisia;63200
Nepal;57000
Bangladesh;57000
Tajikistan;55300
Nicaragua;50300
Malawi;45700
Eritrea;45400
Benin;44300
Honduras;43400
Bulgaria;43000
Liberia;43000
Guatemala;42000
Jordan;34500
Azerbaijan;33400
The United Arab Emirates|uae|united arab emirates|dubai;32300
Serbia;30000
Sierra Leone;27700
Georgia (the country)|georgia;26900
Sri Lanka;25300
Lithuania;25200
Latvia;24900
Croatia;21900
Togo;21900
Bosnia and Herzegovina|bosnia;19800
Slovakia;18900
The Dominican Republic|dominican republic;18800
Estonia;17500
Bhutan;14800
Moldova;13100
Armenia;11500
Albania;11100
Rwanda;10200
North Macedonia|macedonia;9900
Belize;8870
El Salvador;8120
Slovenia;7830
Fiji;7060
Kuwait;6880
The Bahamas|bahamas;5360
Montenegro;5330
Qatar;4470
Cyprus;3570
Brunei;2230
Trinidad and Tobago|trinidad;1980
Bahrain;300
Barbados;167
The Maldives|maldives;115
""", GEO, ['A general word (name one country)|country|a country'])
def _fmt_car(v): return f'about {v / 1e6:g} million square miles' if v >= 1e6 else (f'about {int(v):,} square miles' if v >= 1 else 'under 1 square mile')
for _t, _s in ((1000000, '1 million'), (100000, '100,000'), (10000, '10,000'), (3000000, '3 million'), (100, '100')):
    closest(f'Name a country that covers closest to {_s} square miles', GEO, 'k-countryarea', 'countryarea', _t, _s + ' square miles', CAR_, _fmt_car, 'ratio', 10)

WCH = _nl('wchost', """
Uruguay;1930
Italy;1934,1990
France;1938,1998
Brazil;1950,2014
Switzerland;1954
Sweden;1958
Chile;1962
England|uk|united kingdom|britain;1966
Mexico;1970,1986,2026
Germany (as West Germany in 1974)|germany|west germany;1974,2006
Argentina;1978
Spain;1982
The United States|usa|us|america|united states;1994,2026
Japan (with South Korea)|japan;2002
South Korea (with Japan)|south korea|korea;2002
South Africa;2010
Russia;2018
Qatar;2022
Canada (with the US and Mexico)|canada;2026
""", SP, ['A general word (name one country)|country|a country|fifa', 'Never hosted the World Cup for men (through 2026)|china|india|australia|netherlands|portugal|belgium|saudi arabia|morocco|colombia|ireland|scotland|egypt|nigeria|greece|turkey|poland|croatia|denmark|norway|peru'])
for _t in (1960, 1990, 2010, 1935, 1975):
    closest(f"Name a country that hosted the men's soccer World Cup closest to {_t}", SP, 'k-wchost', 'wchost', _t, str(_t), WCH, lambda v: str(int(v)), 'abs', 24)

RSH = _nl('rushing', """
Emmitt Smith|emmitt;18355
Walter Payton|payton|sweetness;16726
Frank Gore|gore;16000
Barry Sanders|sanders|barry;15269
Adrian Peterson|peterson|ap;14918
Curtis Martin;14101
LaDainian Tomlinson|tomlinson|lt;13684
Jerome Bettis|bettis|the bus;13662
Eric Dickerson|dickerson;13259
Tony Dorsett|dorsett;12739
Jim Brown;12312
Marshall Faulk|faulk;12279
Edgerrin James|edgerrin;12246
Marcus Allen;12243
Franco Harris;12120
Thurman Thomas;12074
Fred Taylor;11695
Steven Jackson;11438
John Riggins|riggins;11352
Corey Dillon|dillon;11241
O.J. Simpson|oj simpson|oj;11236
LeSean McCoy|mccoy|shady;11102
Warrick Dunn|dunn;10967
Jamal Lewis;10607
Tiki Barber|tiki;10449
Eddie George;10441
Marshawn Lynch|lynch|beast mode;10413
Ricky Williams;10009
Clinton Portis|portis;9923
Matt Forte|forte;9796
Chris Johnson|cj2k;9651
Shaun Alexander;9453
Earl Campbell|campbell;9407
Ahman Green;9205
Herschel Walker;8225
Priest Holmes;8172
Maurice Jones-Drew|maurice jones drew|mjd;8167
Larry Csonka|csonka;8081
Terrell Davis;7607
Le'Veon Bell|leveon bell;6554
Arian Foster;6527
Todd Gurley|gurley;6082
Reggie Bush;5490
Gale Sayers|sayers;4956
Bo Jackson;2782
Ricky Watters|watters;10643
Thomas Jones;10591
Ottis Anderson|o.j. anderson;10273
Terry Allen;8614
Jim Taylor;8597
Willis McGahee|mcgahee;8474
Earnest Byner|byner;8261
Roger Craig;8189
Gerald Riggs;8188
Mark Ingram;8111
DeAngelo Williams;8096
Freeman McNeil;8074
Stephen Davis;8052
Garrison Hearst|hearst;7966
James Brooks;7962
Chris Warren;7696
Jamaal Charles;7563
Jonathan Stewart;7335
DeMarco Murray;7174
Rodney Hampton;6897
Curt Warner;6844
Robert Smith;6818
Wilbert Montgomery;6789
Brian Westbrook|westbrook;6335
Floyd Little;6323
Ray Rice;6180
Neal Anderson;6166
Deuce McAllister;6096
William Andrews;5986
Larry Brown;5875
Darren McFadden|mcfadden;5421
Jamal Anderson;5336
Lenny Moore;5174
Billy Sims;5106
Mike Alstott|alstott;5088
Christian Okoye|okoye|nigerian nightmare;4897
Paul Hornung|hornung;3711
Darren Sproles|sproles;3552
""", SP, ['A general word (name one running back)|running back|rb|a running back', 'Still playing in 2025 (retired backs only)|derrick henry|henry|saquon barkley|saquon|barkley|christian mccaffrey|mccaffrey|cmc|jonathan taylor|josh jacobs|bijan robinson|jahmyr gibbs|alvin kamara|kamara|nick chubb|chubb|aaron jones|joe mixon|james conner|tony pollard|breece hall'])
for _t, _s in ((15000, '15,000'), (12000, '12,000'), (9000, '9,000'), (6000, '6,000'), (18000, '18,000')):
    closest(f'Name a retired NFL running back who ran for closest to {_s} yards in his career (regular season)', SP, 'k-rushing', 'rushing', _t, _s + ' yards', RSH, lambda v: f'{int(v):,} yards', 'ratio', 2.5)

SCO = _nl('scotusyears', """
William O. Douglas|douglas|william douglas;36
John Paul Stevens|stevens;35
Clarence Thomas (still serving)|clarence thomas|thomas;34
John Marshall;34
William Brennan|brennan;34
Hugo Black;34
William Rehnquist|rehnquist;33
Byron White;31
Antonin Scalia|scalia;30
Anthony Kennedy|kennedy;30
Oliver Wendell Holmes Jr.|oliver wendell holmes|holmes;30
Stephen Breyer|breyer;28
Ruth Bader Ginsburg|ginsburg|rbg;27
Sandra Day O'Connor|sandra day oconnor|oconnor;25
Thurgood Marshall;24
Harry Blackmun|blackmun;24
Louis Brandeis|brandeis;23
John Roberts (still serving)|john roberts|roberts;20
Samuel Alito (still serving)|samuel alito|alito;20
David Souter|souter;19
Warren Burger|burger;17
Earl Warren;16
Sonia Sotomayor (still serving)|sonia sotomayor|sotomayor;16
Elena Kagan (still serving)|elena kagan|kagan;15
William Howard Taft (as chief justice)|taft|william howard taft;9
Neil Gorsuch (still serving)|neil gorsuch|gorsuch;8
Brett Kavanaugh (still serving)|brett kavanaugh|kavanaugh;7
John Jay (the first chief justice)|john jay|jay;6
Amy Coney Barrett (still serving)|amy coney barrett|barrett|acb;5
Abe Fortas|fortas;4
Ketanji Brown Jackson (still serving)|ketanji brown jackson|kbj|jackson;3
""", 'History', ['A general word (name one justice)|judge|justice|chief justice', 'Which one? (type the first name too)|warren|marshall', 'Never on the Supreme Court|judge judy|merrick garland|robert bork|harriet miers'])
for _t in (15, 30, 5, 24, 36):
    closest(f'Name a Supreme Court justice who had served closest to {_t} years on the Court (through the end of 2025)', 'History', 'k-scotusyears', 'scotusyears', _t, f'{_t} years', SCO, lambda v: f'about {int(v)} years', 'abs', 12)

RAI = _nl('rainfall', """
Mawsynram, India (the wettest town on Earth)|mawsynram|cherrapunji;467
Ketchikan, Alaska|ketchikan;150
Hilo, Hawaii|hilo;127
Mobile, Alabama|mobile;66
New Orleans;63
Miami;62
Juneau, Alaska|juneau;62
Memphis;54
Orlando;52
Atlanta;50
Houston;50
Tampa;50
Nashville;49
New York City|new york|nyc;47
Boston;44
Richmond, Virginia|richmond;44
Charlotte;43
Washington, D.C.|washington dc|dc|washington;41
St. Louis|st louis|saint louis;41
Buffalo;40
Cleveland;39
Kansas City;39
Pittsburgh;38
Seattle;38
Chicago;37
Dallas;37
Portland, Oregon|portland;36
Oklahoma City;36
Detroit;34
Minneapolis;31
San Francisco;23
London;23
Sacramento;18
Honolulu;17
Anchorage;16
Salt Lake City|salt lake;16
Denver;15
Los Angeles|la|los angeles;14
Boise;12
Tucson;11
Fresno;11
San Diego;10
Albuquerque;9
El Paso;9
Phoenix;8
Reno;7
Las Vegas|vegas;4
Yuma, Arizona|yuma;3
Death Valley;2
Cairo, Egypt|cairo;1
""", GEO, ['A general word (name one city)|city|a city|rain|desert|rainforest'])
for _t in (40, 15, 60, 5, 120):
    closest(f'Name a city (US or world) where it rains closest to {_t} inches in a typical year', GEO, 'k-rainfall', 'rainfall', _t, f'{_t} inches of rain', RAI, lambda v: f'about {int(v)} inches a year', 'ratio', 3)

_MCU = ['Iron Man', 'The Incredible Hulk', 'Iron Man 2', 'Thor', 'Captain America: The First Avenger', 'The Avengers', 'Iron Man 3', 'Thor: The Dark World', 'Captain America: The Winter Soldier',
        'Guardians of the Galaxy', 'Avengers: Age of Ultron', 'Ant-Man', 'Captain America: Civil War', 'Doctor Strange', 'Guardians of the Galaxy Vol. 2', 'Spider-Man: Homecoming', 'Thor: Ragnarok',
        'Black Panther', 'Avengers: Infinity War', 'Ant-Man and the Wasp', 'Captain Marvel', 'Avengers: Endgame', 'Spider-Man: Far From Home', 'Black Widow', 'Shang-Chi and the Legend of the Ten Rings',
        'Eternals', 'Spider-Man: No Way Home', 'Doctor Strange in the Multiverse of Madness', 'Thor: Love and Thunder', 'Black Panther: Wakanda Forever', 'Ant-Man and the Wasp: Quantumania',
        'Guardians of the Galaxy Vol. 3', 'The Marvels', 'Deadpool & Wolverine', 'Captain America: Brave New World', 'Thunderbolts*', 'The Fantastic Four: First Steps']
_MAL = {'The Incredible Hulk': 'incredible hulk|hulk', 'Captain America: The First Avenger': 'captain america|first avenger|captain america the first avenger', 'The Avengers': 'avengers',
        'Thor: The Dark World': 'thor 2|dark world|thor the dark world', 'Captain America: The Winter Soldier': 'winter soldier|captain america 2|captain america winter soldier', 'Guardians of the Galaxy': 'guardians',
        'Avengers: Age of Ultron': 'age of ultron|avengers 2|ultron', 'Captain America: Civil War': 'civil war|captain america 3', 'Guardians of the Galaxy Vol. 2': 'guardians 2|guardians of the galaxy 2',
        'Spider-Man: Homecoming': 'homecoming|spiderman homecoming|spider-man|spiderman', 'Thor: Ragnarok': 'ragnarok|thor 3', 'Avengers: Infinity War': 'infinity war|avengers 3', 'Ant-Man and the Wasp': 'ant man 2|antman and the wasp',
        'Avengers: Endgame': 'endgame|avengers 4', 'Spider-Man: Far From Home': 'far from home|spiderman far from home', 'Shang-Chi and the Legend of the Ten Rings': 'shang-chi|shang chi', 'Spider-Man: No Way Home': 'no way home|spiderman no way home',
        'Doctor Strange in the Multiverse of Madness': 'multiverse of madness|doctor strange 2|dr strange 2', 'Thor: Love and Thunder': 'love and thunder|thor 4', 'Black Panther: Wakanda Forever': 'wakanda forever|black panther 2',
        'Ant-Man and the Wasp: Quantumania': 'quantumania|ant man 3', 'Guardians of the Galaxy Vol. 3': 'guardians 3|guardians of the galaxy 3', 'Deadpool & Wolverine': 'deadpool and wolverine|deadpool 3|deadpool',
        'Captain America: Brave New World': 'brave new world|captain america 4', 'Thunderbolts*': 'thunderbolts|new avengers', 'The Fantastic Four: First Steps': 'fantastic four|first steps|fantastic 4', 'Doctor Strange': 'dr strange',
        'Ant-Man': 'ant man|antman', 'Eternals': 'the eternals', 'The Marvels': 'marvels|captain marvel 2'}
MCU = _nl('mcuorder', '\n' + '\n'.join((n + ('|' + _MAL[n] if n in _MAL else '') + ';' + str(i + 1)) for i, n in enumerate(_MCU)) + '\n', POP,
          ['A general word (name one movie)|marvel|mcu|movie|avengers movie|superhero', 'Not part of the Marvel Cinematic Universe movie line|spider-man 2|spiderman 2|x-men|xmen|logan|venom|deadpool 2|the dark knight|batman|superman|blade|wandavision|loki|morbius|into the spider-verse'])
for _t in (10, 20, 30, 1, 37):
    closest(f'Name a Marvel Cinematic Universe movie that was closest to number {_t} in release order (Iron Man was 1)', POP, 'k-mcuorder', 'mcuorder', _t, f'number {_t}', MCU, lambda v: f'number {int(v)}', 'abs', 12)

_BP = {2025: 'Anora', 2024: 'Oppenheimer', 2023: 'Everything Everywhere All at Once|everything everywhere', 2022: 'CODA', 2021: 'Nomadland', 2020: 'Parasite', 2019: 'Green Book', 2018: 'The Shape of Water|shape of water',
       2017: 'Moonlight', 2016: 'Spotlight', 2015: 'Birdman', 2014: '12 Years a Slave|twelve years a slave', 2013: 'Argo', 2012: 'The Artist|artist', 2011: "The King's Speech|kings speech", 2010: 'The Hurt Locker|hurt locker',
       2009: 'Slumdog Millionaire|slumdog', 2008: 'No Country for Old Men|no country', 2007: 'The Departed|departed', 2006: 'Crash', 2005: 'Million Dollar Baby', 2004: 'The Lord of the Rings: The Return of the King|return of the king|lord of the rings|lotr',
       2003: 'Chicago', 2002: 'A Beautiful Mind|beautiful mind', 2001: 'Gladiator', 2000: 'American Beauty', 1999: 'Shakespeare in Love', 1998: 'Titanic', 1997: 'The English Patient|english patient', 1996: 'Braveheart',
       1995: 'Forrest Gump', 1994: "Schindler's List|schindlers list", 1993: 'Unforgiven', 1992: 'The Silence of the Lambs|silence of the lambs', 1991: 'Dances with Wolves', 1990: 'Driving Miss Daisy', 1989: 'Rain Man',
       1988: 'The Last Emperor|last emperor', 1987: 'Platoon', 1986: 'Out of Africa', 1985: 'Amadeus', 1984: 'Terms of Endearment', 1983: 'Gandhi', 1982: 'Chariots of Fire', 1981: 'Ordinary People', 1980: 'Kramer vs. Kramer|kramer vs kramer',
       1979: 'The Deer Hunter|deer hunter', 1978: 'Annie Hall', 1977: 'Rocky', 1976: "One Flew Over the Cuckoo's Nest|one flew over the cuckoos nest|cuckoos nest", 1975: 'The Godfather Part II|godfather part 2|godfather 2|godfather part ii',
       1974: 'The Sting|sting', 1973: 'The Godfather|godfather', 1972: 'The French Connection|french connection', 1971: 'Patton', 1966: 'The Sound of Music|sound of music', 1963: 'Lawrence of Arabia', 1962: 'West Side Story',
       1960: 'Ben-Hur|ben hur', 1955: 'On the Waterfront', 1944: 'Casablanca', 1940: 'Gone with the Wind'}
BPW = _nl('bestpicture', '\n' + '\n'.join(n + ';' + str(y) for y, n in _BP.items()) + '\n', POP,
          ['A general word (name one movie)|movie|film|oscar|best picture', 'Nominated or loved, but it did not win Best Picture|star wars|saving private ryan|pulp fiction|goodfellas|la la land|avatar|the dark knight|shawshank redemption|shawshank|jaws|et|citizen kane|barbie|brokeback mountain|the social network|fargo|raging bull|taxi driver|inception|black panther|top gun|killers of the flower moon'])
for _t in (2010, 1995, 1980, 2022, 1965):
    closest(f'Name a movie that won the Best Picture Oscar at the ceremony closest to {_t}', POP, 'k-bestpicture', 'bestpicture', _t, str(_t), BPW, lambda v: f'the {int(v)} ceremony', 'abs', 20)

MEM = _nl('members', """
FIFA (member associations)|fifa;211
The Gulf Cooperation Council|gcc|gulf cooperation council;6
The Soviet Union (republics)|soviet union|ussr;15
Yugoslavia (republics)|yugoslavia;6
Austria (states)|austria;9
South Africa (provinces)|south africa;9
The Netherlands (provinces)|netherlands|holland;12
Malaysia (states)|malaysia;13
Spain (autonomous communities)|spain;17
Italy (regions)|italy;20
Argentina (provinces)|argentina;23
Nigeria (states)|nigeria;36
Japan (prefectures)|japan;47
The G8|g8;8
The International Olympic Committee|ioc|olympics|olympic committee;206
Interpol;196
The United Nations|un|united nations;193
The World Trade Organization|wto|world trade organization;166
The Commonwealth of Nations|commonwealth|british commonwealth;56
The African Union|african union;55
The United States (states)|usa|united states|america|us|states;50
The OECD|oecd;38
The Organization of American States|oas;35
NATO;32
Mexico (31 states and Mexico City)|mexico;32
The Schengen Area|schengen;29
India (states)|india;28
The European Union|eu|european union;27
Brazil (26 states and the Federal District)|brazil;27
Switzerland (cantons)|switzerland|swiss cantons;26
The Arab League|arab league;22
The Eurozone|eurozone|euro;21
The G20|g20|g 20;20
Germany (states)|germany;16
The UN Security Council|security council|un security council;15
CARICOM|caricom;15
The original Thirteen Colonies|13 colonies|thirteen colonies|original colonies|colonies;13
OPEC;12
The Confederacy (states)|confederacy|confederate states;11
ASEAN;11
BRICS;10
Canada (provinces)|canada;10
The Warsaw Pact|warsaw pact;8
The G7|g7|g 7;7
The United Arab Emirates (emirates)|uae|united arab emirates|emirates;7
Australia (states)|australia;6
The Five Eyes|five eyes;5
The Nordic Council|nordic council|nordic countries|scandinavia;5
The United Kingdom (countries)|uk|united kingdom|britain|great britain;4
The Quad|quad;4
USMCA (the old NAFTA)|usmca|nafta;3
AUKUS;3
Benelux;3
""", 'History', ['A general word (name one group or country)|group|alliance|union|club|country'])
for _t in (10, 30, 50, 200, 5):
    closest(f'Name an alliance or union of countries, or a country made up of states or provinces, with closest to {_t} members', 'History', 'k-members', 'members', _t, f'{_t} members', MEM, lambda v: f'{int(v)} members', 'ratio', 3)
