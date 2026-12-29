# Batch 59 (27 Dec): Closest round 33, eight brand-new subjects. The number players see is the SECOND target. No example sits near that number.

RCV = _nl('receiving', """
Jerry Rice|rice;22895
Larry Fitzgerald|fitzgerald|fitz;17492
Terrell Owens|owens|to;15934
Randy Moss|moss;15292
Isaac Bruce|bruce;15208
Tony Gonzalez|gonzalez;15127
Tim Brown;14934
Steve Smith Sr.|steve smith;14731
Marvin Harrison|harrison;14580
Reggie Wayne|wayne;14345
Andre Johnson;14185
James Lofton|lofton;14004
Cris Carter|carter;13899
Anquan Boldin|boldin;13779
Julio Jones|julio;13703
Torry Holt|holt;13382
Steve Largent|largent;13089
Jason Witten|witten;13046
Art Monk|monk;12721
Brandon Marshall;12351
Antonio Brown|ab;12291
Hines Ward|ward;12083
Michael Irvin|irvin;11904
Antonio Gates|gates;11841
Calvin Johnson|megatron;11619
DeSean Jackson;11263
Chad Johnson (Ochocinco)|chad johnson|ochocinco|chad ochocinco;11059
A.J. Green|aj green;10514
Shannon Sharpe|sharpe;10060
Wes Welker|welker;9924
Rob Gronkowski|gronk|gronkowski;9286
Dez Bryant|dez;7506
Julian Edelman|edelman;6822
Lynn Swann|swann;5462
Victor Cruz|cruz;4549
""", SP, ['A general word (name one receiver)|receiver|wide receiver|wr|tight end', 'Still playing in 2025 (retired players only)|travis kelce|kelce|tyreek hill|tyreek|davante adams|mike evans|justin jefferson|jefferson|jamarr chase|cooper kupp|kupp|stefon diggs|diggs|deandre hopkins|hopkins|ceedee lamb|aj brown|amon-ra st brown|keenan allen|george kittle|kittle|dk metcalf|odell beckham|obj|odell beckham jr'])
for _t, _s in ((15000, '15,000'), (12000, '12,000'), (9000, '9,000'), (5000, '5,000'), (22000, '22,000')):
    closest(f'Name a retired NFL receiver or tight end who gained closest to {_s} receiving yards in his career (regular season)', SP, 'k-receiving', 'receiving', _t, _s + ' yards', RCV, lambda v: f'{int(v):,} yards', 'ratio', 2.5)

PKY = _nl('parkyear', """
Yellowstone;1872
Sequoia;1890
Yosemite;1890
Mount Rainier|rainier;1899
Crater Lake;1902
Wind Cave;1903
Mesa Verde;1906
Glacier;1910
Rocky Mountain|rocky mountain national park|rockies;1915
Hawaii Volcanoes|hawaii volcanoes|volcanoes;1916
Lassen Volcanic|lassen;1916
Denali;1917
Grand Canyon;1919
Zion;1919
Acadia;1919
Hot Springs;1921
Bryce Canyon|bryce;1928
Grand Teton|tetons|grand tetons;1929
Carlsbad Caverns|carlsbad;1930
Great Smoky Mountains|smokies|smoky mountains|great smokies;1934
Shenandoah;1935
Olympic;1938
Kings Canyon;1940
Isle Royale;1940
Mammoth Cave;1941
Big Bend;1944
Everglades;1947
Petrified Forest;1962
Canyonlands;1964
Redwood|redwoods;1968
North Cascades;1968
Arches;1971
Capitol Reef;1971
Guadalupe Mountains|guadalupe;1972
Voyageurs;1975
Badlands;1978
Theodore Roosevelt;1978
Biscayne;1980
Channel Islands;1980
Glacier Bay;1980
Kenai Fjords;1980
Great Basin;1986
Dry Tortugas;1992
Joshua Tree;1994
Death Valley;1994
Saguaro;1994
Black Canyon of the Gunnison|black canyon;1999
Cuyahoga Valley|cuyahoga;2000
Congaree;2003
Great Sand Dunes;2004
Pinnacles;2013
Gateway Arch|the arch|st louis arch;2018
Indiana Dunes;2019
White Sands;2019
New River Gorge;2020
Lake Clark;1980
Gates of the Arctic;1980
Katmai;1980
Kobuk Valley;1980
Wrangell-St. Elias|wrangell st elias|wrangell;1980
Haleakala;1961
Virgin Islands;1956
American Samoa|national park of american samoa;1988
""", GEO, ['A general word (name one park)|park|national park|a park', 'Not a national park|niagara falls|central park|mount rushmore|disney world|blue ridge parkway|outer banks|statue of liberty|golden gate park|lake tahoe|pikes peak'])
for _t in (1900, 1930, 1970, 2010, 1875):
    closest(f'Name a US national park that became a national park closest to {_t}', GEO, 'k-parkyear', 'parkyear', _t, str(_t), PKY, lambda v: str(int(v)), 'abs', 40)

GLF = _nl('golfclub', """
Driver|the driver|1 wood|big dog;230
3-wood|3 wood|three wood|fairway wood;210
5-wood|5 wood|five wood;195
Hybrid|rescue club;185
3-iron|3 iron|three iron;180
4-iron|4 iron|four iron;170
5-iron|5 iron|five iron;160
6-iron|6 iron|six iron;150
7-iron|7 iron|seven iron;140
8-iron|8 iron|eight iron;130
9-iron|9 iron|nine iron;120
Pitching wedge|pw|pitching wedge;110
Gap wedge|approach wedge;95
Sand wedge|sw;80
Lob wedge|60 degree|lob wedge;65
Putter;10
""", SP, ['A general word (name one club)|club|iron|wood|wedge|golf club'])
for _t in (200, 150, 100, 60, 240):
    closest(f'Name the golf club a typical weekend golfer uses for a shot closest to {_t} yards', SP, 'k-golfclub', 'golfclub', _t, f'{_t} yards', GLF, lambda v: f'about {int(v)} yards', 'abs', 60)

TRK = _nl('tracks', """
Hamilton (the cast album)|hamilton;46
Speakerboxxx/The Love Below (Outkast)|speakerboxxx|the love below|speakerboxxx the love below;39
The Beatles (the White Album)|white album|the white album;30
All Eyez on Me (2Pac)|all eyez on me;27
Cowboy Carter (Beyonce)|cowboy carter;27
The Wall (Pink Floyd)|the wall|wall;26
Scorpion (Drake)|scorpion;25
Life After Death (The Notorious B.I.G.)|life after death;24
Grease (the soundtrack)|grease;24
SOS (SZA)|sos;23
Songs in the Key of Life (Stevie Wonder)|songs in the key of life;21
The College Dropout (Kanye West)|college dropout;21
Views (Drake)|views;20
London Calling (The Clash)|london calling;19
Exile on Main St. (The Rolling Stones)|exile on main street|exile on main st;18
The Marshall Mathers LP (Eminem)|marshall mathers lp;18
Abbey Road (The Beatles)|abbey road;17
Saturday Night Fever (the soundtrack)|saturday night fever;17
Blonde (Frank Ocean)|blonde;17
Folklore (Taylor Swift)|folklore;16
Red (Taylor Swift)|red;16
The Chronic (Dr. Dre)|the chronic|chronic;16
To Pimp a Butterfly (Kendrick Lamar)|to pimp a butterfly;16
Renaissance (Beyonce)|renaissance;16
Dookie (Green Day)|dookie;14
DAMN. (Kendrick Lamar)|damn;14
Blonde on Blonde (Bob Dylan)|blonde on blonde;14
Sgt. Pepper's Lonely Hearts Club Band (The Beatles)|sgt pepper|sgt peppers|sergeant pepper;13
1989 (Taylor Swift)|1989;13
Midnights (Taylor Swift)|midnights;13
Fearless (Taylor Swift)|fearless;13
Pet Sounds (The Beach Boys)|pet sounds;13
Jagged Little Pill (Alanis Morissette)|jagged little pill;13
Graduation (Kanye West)|graduation;13
Random Access Memories (Daft Punk)|random access memories;13
Nevermind (Nirvana)|nevermind;12
Lemonade (Beyonce)|lemonade;12
Appetite for Destruction (Guns N' Roses)|appetite for destruction|appetite;12
OK Computer (Radiohead)|ok computer;12
Born in the U.S.A. (Bruce Springsteen)|born in the usa;12
Tapestry (Carole King)|tapestry;12
Rumours (Fleetwood Mac)|rumours|rumors;11
21 (Adele)|21;11
25 (Adele)|25;11
The Joshua Tree (U2)|joshua tree;11
Ten (Pearl Jam)|ten;11
The Dark Side of the Moon (Pink Floyd)|dark side of the moon|dark side;10
Back in Black (AC/DC)|back in black;10
Illmatic (Nas)|illmatic;10
Off the Wall (Michael Jackson)|off the wall;10
Thriller (Michael Jackson)|thriller;9
Purple Rain (Prince)|purple rain;9
Hotel California (The Eagles)|hotel california;9
What's Going On (Marvin Gaye)|whats going on;9
Born to Run (Bruce Springsteen)|born to run;8
Led Zeppelin IV|led zeppelin iv|led zeppelin 4|zeppelin iv;8
Master of Puppets (Metallica)|master of puppets;8
Boston (Boston's first album)|boston;8
Bat Out of Hell (Meat Loaf)|bat out of hell;7
Kind of Blue (Miles Davis)|kind of blue;5
""", POP, ['A general word (name one album)|album|record|cd|an album'])
for _t in (10, 16, 25, 8, 40):
    closest(f'Name a famous album with closest to {_t} tracks on it (the standard edition)', POP, 'k-tracks', 'tracks', _t, f'{_t} tracks', TRK, lambda v: f'{int(v)} tracks', 'ratio', 2.5)

SPL = _nl('speedlimit', """
Texas State Highway 130 (the highest limit in the US)|texas highway 130|sh 130|texas;85
A French autoroute (130 km/h)|french autoroute|autoroute|france;81
The German Autobahn's advised speed (130 km/h, many stretches have no limit)|autobahn|german autobahn|germany;81
Interstates in Montana, Utah, Wyoming and Nevada|montana|utah|wyoming|montana interstate|nevada;80
A Virginia interstate (the state maximum)|virginia interstate|virginia|i-95|i 95|i-64|interstate|highway|freeway|the interstate;70
A UK motorway|uk motorway|motorway|uk|england;70
Hawaii's highest limit|hawaii;60
The old national 55 limit (1974 to 1987)|national speed limit|double nickel|the 55 limit|1970s speed limit|old national speed limit;55
The Chesapeake Bay Bridge-Tunnel|chesapeake bay bridge tunnel|bay bridge tunnel|cbbt;55
NASCAR pit road (at the big tracks)|nascar pit road|pit road|nascar pit lane;55
The Formula 1 pit lane (80 km/h)|f1 pit lane|pit lane|formula 1 pit lane;50
The Blue Ridge Parkway|blue ridge parkway;45
The Golden Gate Bridge|golden gate bridge;45
Yellowstone's park roads|yellowstone;45
Skyline Drive (Shenandoah)|skyline drive;35
The Las Vegas Strip|las vegas strip|vegas strip|the strip;35
German city streets (50 km/h)|german city|german city streets;31
A Class 3 e-bike (top assisted speed)|e-bike|ebike|electric bike;28
A residential street|residential street|neighborhood|residential|neighborhood street|side street;25
New York City streets (the citywide default)|new york city|nyc|new york|manhattan;25
A school zone|school zone|school;20
A rental e-scooter|e-scooter|scooter|electric scooter;15
An alley|alley;15
Driving on Daytona Beach|daytona beach;10
A parking garage|parking garage|parking lot|parking deck;5
A no-wake zone (boats)|no wake zone|no-wake zone|marina;5
Lombard Street (San Francisco)|lombard street;5
""", 'Everyday Numbers', ['A general word (name one road or place)|road|street|speed limit|a road'])
for _t in (70, 55, 25, 10, 85):
    closest(f'Name a road or place with a posted speed limit closest to {_t} miles per hour', 'Everyday Numbers', 'k-speedlimit', 'speedlimit', _t, f'{_t} mph', SPL, lambda v: f'{int(v)} mph', 'abs', 30)

JLY = _nl('julyhigh', """
Death Valley;117
Palm Springs;108
Phoenix;106
Las Vegas|vegas;105
Tucson;100
Fresno;99
Austin;97
El Paso;97
Dallas;96
San Antonio;95
Houston;94
Oklahoma City;94
Salt Lake City|salt lake;94
Sacramento;93
Albuquerque;93
Reno;93
Orlando;92
New Orleans;92
Savannah;92
Boise;92
Miami;91
Charleston;91
Atlanta;90
Richmond;90
Nashville;90
St. Louis|st louis|saint louis;90
Denver;90
Key West;90
Washington, D.C.|washington dc|dc|washington;89
Kansas City;89
Honolulu;87
New York City|new york|nyc;85
Chicago;84
Los Angeles|la|los angeles;84
Minneapolis;83
Boston;82
Portland, Oregon|portland;82
Flagstaff;81
Buffalo;80
Seattle;77
San Diego;76
Fairbanks;73
San Francisco;67
Anchorage;66
Juneau;64
Utqiagvik (Barrow), Alaska|barrow|utqiagvik;47
""", GEO, ['A general word (name one city)|city|a city|desert|beach'])
for _t in (90, 75, 105, 65, 85):
    closest(f'Name a US city or place where the average July afternoon high is closest to {_t} degrees', GEO, 'k-julyhigh', 'julyhigh', _t, f'{_t} degrees', JLY, lambda v: f'about {int(v)} degrees', 'abs', 25)

SIV = _nl('sportinvented', """
Golf (in Scotland)|golf;1457
Curling;1541
Cricket;1598
Rugby;1823
Squash;1830
Baseball (the Knickerbocker rules)|baseball;1845
Soccer (the Football Association's rules)|soccer;1863
American football|football;1869
Badminton;1873
Lawn tennis|tennis;1873
Ice hockey|hockey;1875
Table tennis|ping pong|ping-pong;1880
Judo;1882
Softball;1887
Basketball;1891
Volleyball;1895
Kickball;1917
Brazilian Jiu-Jitsu|bjj|jiu jitsu|jiu-jitsu|brazilian jiu jitsu;1925
Roller derby;1935
NASCAR racing|nascar|stock car racing;1948
Formula 1|f1|formula one;1950
Racquetball;1950
Wiffle ball|whiffle ball;1953
Taekwondo;1955
Skateboarding;1958
Pickleball;1965
Snowboarding;1965
Ultimate Frisbee|ultimate|ultimate frisbee;1968
Padel;1969
BMX;1970
Triathlon;1974
Disc golf|frisbee golf;1975
Paintball;1981
Wakeboarding;1985
Mixed martial arts (the first UFC)|mma|ufc|mixed martial arts;1993
CrossFit;2000
""", SP, ['A general word (name one sport)|sport|a sport|game', 'Too old to pin to a year|wrestling|boxing|running|swimming|archery|sumo|polo|bowling|horse racing|lacrosse|fencing|track|gymnastics|karate|chess'])
for _t in (1950, 1890, 1980, 1600, 1860):
    closest(f'Name a sport that was invented (or first got its rules) closest to {_t}', SP, 'k-sportinvented', 'sportinvented', _t, str(_t), SIV, lambda v: str(int(v)), 'abs', 60)

PGL = _nl('proglangyear', """
Fortran;1957
Lisp;1958
COBOL;1959
BASIC;1964
Pascal;1970
C (the original, C++ and C# came later)|c;1972
Smalltalk;1972
SQL;1974
MATLAB;1984
Objective-C|objective c;1984
Perl;1987
Bash;1989
Haskell;1990
Python;1991
Visual Basic|vb;1991
HTML;1993
R;1993
Lua;1993
Java;1995
JavaScript|js;1995
PHP;1995
Ruby;1995
Scratch;2007
Go|golang;2009
Rust;2010
Kotlin;2011
TypeScript;2012
Swift;2014
""", 'Tech', ['A general word (name one language)|code|coding|programming|language|programming language', 'Not a programming language|english|spanish|excel|microsoft word|windows|linux|chatgpt|google|github'])
for _t in (1970, 1995, 2010, 1958, 1985):
    closest(f'Name a programming language (HTML counts) that first appeared closest to {_t}', 'Tech', 'k-proglangyear', 'proglangyear', _t, str(_t), PGL, lambda v: str(int(v)), 'abs', 25)
