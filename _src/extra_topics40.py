# Batch 40 (26 Dec, evening): Closest round 23. Each answer shows the figure used. Figures are from memory; rounded ones say "about".
def _fmt_sqmi2(v): return f'about {v:,.0f} square miles' if v >= 1 else f'about {v:g} square miles'
ISL = numlist('islandarea', """
Greenland;836000
New Guinea|papua new guinea;303000
Borneo;289000
Madagascar;227000
Baffin Island|baffin;196000
Sumatra;183000
Honshu|japan;87200
Victoria Island;83900
Great Britain|britain|england|united kingdom|uk;80800
Ellesmere Island|ellesmere;75800
Sulawesi|celebes;67300
South Island (New Zealand)|south island|new zealand;58100
Java;49500
North Island (New Zealand)|north island;43900
Luzon|philippines;42500
Newfoundland;42000
Cuba;40400
Iceland;39500
Mindanao;37700
Ireland;32600
Hokkaido;30100
Hispaniola|haiti|dominican republic;29400
Sakhalin;28000
Sri Lanka|ceylon;25300
Tasmania;24900
Tierra del Fuego;18500
Kyushu;14200
Taiwan|formosa;13800
Hainan;12800
Vancouver Island;12100
Sicily;9930
Sardinia;9300
Shikoku;7060
Jamaica;4240
Hawaii (the Big Island)|big island|hawaii|island of hawaii;4030
Cape Breton Island|cape breton;3980
Kodiak Island|kodiak;3600
Cyprus;3570
Puerto Rico;3515
Corsica;3350
Crete;3260
Zealand (Denmark)|zealand|sjaelland;2715
Bali;2230
Prince Edward Island|pei;2185
Guadalcanal;2050
Trinidad;1840
Isabela (Galapagos)|isabela|galapagos;1770
Mallorca|majorca;1405
Long Island;1401
Gotland;1230
Tenerife|canary islands;785
Maui;727
Jeju|jeju island;714
Zanzibar;640
Isle of Skye|skye;639
Oahu|honolulu;597
Kauai;552
Rhodes;541
Okinawa;466
Martinique;436
Tahiti;403
Dominica;290
Singapore;280
Molokai;260
Saint Lucia|st lucia;238
Isle of Man;221
Ibiza;221
Guam;210
Phuket;210
Montreal|island of montreal;193
Cozumel;184
Curacao;171
Barbados;167
Lanai;141
Grenada;133
Antigua;108
Martha's Vineyard|marthas vineyard;96
Malta;95
Elba;86
St. Croix|saint croix;84
New Providence (Nassau)|new providence|nassau;80
Grand Cayman|cayman islands;76
Catalina Island|catalina|santa catalina;75
Aruba;69
Easter Island|rapa nui;63
Staten Island;58
Lantau;57
Nantucket;48
Mykonos;33
St. Thomas|saint thomas;31
Hong Kong Island|hong kong;30
Santorini;29
Manhattan;23
Bermuda;21
St. John|saint john;20
Bora Bora;12
Mackinac Island|mackinac;4.35
Capri;4
Governors Island;0.27
Roosevelt Island;0.23
Ellis Island;0.043
Alcatraz|alcatraz island|the rock;0.035
Liberty Island|statue of liberty island;0.023
""", GEO)
for _t, _s in ((4000, '4,000'), (30, '30'), (300000, '300,000'), (40000, '40,000'), (600, '600')):
    closest(f'Name an island with an area closest to {_s} square miles (Manhattan is about 23)', GEO, 'k-islandarea', 'islandarea', _t, _s + ' square miles', ISL,
            _fmt_sqmi2, 'ratio', 10)

def _fmt_medals(v): return 'no Olympic medals' if v == 0 else ('1 Olympic medal' if v == 1 else f'{int(v)} Olympic medals')
OLM = numlist('olymedals', """
Michael Phelps|phelps;28
Larisa Latynina|latynina;18
Marit Bjorgen|bjorgen|marit bjørgen;15
Nikolai Andrianov|andrianov;15
Katie Ledecky|ledecky;14
Emma McKeon|mckeon;14
Isabell Werth;14
Ole Einar Bjorndalen|bjorndalen|bjørndalen;13
Boris Shakhlin;13
Edoardo Mangiarotti;13
Takashi Ono;13
Ireen Wust|ireen wüst|wust;13
Paavo Nurmi|nurmi;12
Birgit Fischer;12
Sawao Kato;12
Jenny Thompson;12
Dara Torres;12
Natalie Coughlin|coughlin;12
Ryan Lochte|lochte;12
Alexei Nemov|nemov;12
Simone Biles|biles;11
Mark Spitz|spitz;11
Matt Biondi|biondi;11
Allyson Felix|felix;11
Carl Lewis;10
Caeleb Dressel|dressel;10
Gary Hall Jr.|gary hall;10
Nadia Comaneci|comaneci|nadia;9
Ian Thorpe|thorpe|thorpedo;9
Jason Kenny;9
Usain Bolt|bolt;8
Apolo Ohno|apolo anton ohno|ohno;8
Shelly-Ann Fraser-Pryce|fraser-pryce|shelly ann fraser pryce;8
Bradley Wiggins|wiggins;8
Ariarne Titmus|titmus;8
Shannon Miller;7
Amanda Beard;7
Kohei Uchimura|uchimura;7
Teddy Riner|riner;7
Chris Hoy;7
Aly Raisman|raisman;6
Suni Lee|sunisa lee;6
Jackie Joyner-Kersee|joyner-kersee|jackie joyner kersee;6
Bonnie Blair;6
Bode Miller;6
Diana Taurasi|taurasi;6
Missy Franklin;6
Rebecca Soni;6
Elaine Thompson-Herah|thompson-herah;6
Steve Redgrave|redgrave;6
Adam Peaty|peaty;6
Greg Louganis|louganis;5
Mary Lou Retton|retton;5
Nastia Liukin|liukin;5
Florence Griffith Joyner|flo-jo|flo jo|flojo;5
Eric Heiden|heiden;5
Sue Bird;5
Venus Williams|venus;5
Tom Daley|daley;5
Janet Evans;5
Simone Manuel;5
Leon Marchand|léon marchand|marchand;5
Emil Zatopek|zatopek;5
Jesse Owens|owens;4
Michael Johnson;4
LeBron James|lebron;4
Kevin Durant|durant|kd;4
Carmelo Anthony|carmelo|melo;4
Serena Williams|serena;4
Kerri Walsh Jennings|kerri walsh|walsh jennings;4
Mo Farah|farah;4
Wilma Rudolph;4
Lisa Leslie;4
Shawn Johnson;4
Sydney McLaughlin-Levrone|sydney mclaughlin|mclaughlin-levrone;4
Eliud Kipchoge|kipchoge;4
Summer McIntosh|mcintosh;4
Gabby Douglas;3
Shaun White;3
Lindsey Vonn|vonn;3
Mikaela Shiffrin|shiffrin;3
Nathan Chen;3
Misty May-Treanor|misty may|may-treanor;3
Mia Hamm|hamm;3
Andy Murray;3
Steffi Graf|graf;3
Babe Didrikson Zaharias|babe didrikson|didrikson;3
Edwin Moses;3
Ryan Crouser|crouser;3
Noah Lyles|lyles;3
Pau Gasol|gasol;3
Michael Jordan|jordan|mj;2
Kobe Bryant|kobe;2
Chloe Kim;2
Michelle Kwan|kwan;2
Nancy Kerrigan|kerrigan;2
Kerri Strug|strug;2
Rafael Nadal|nadal|rafa;2
Novak Djokovic|djokovic;2
Roger Federer|federer;2
Megan Rapinoe|rapinoe;2
Alex Morgan;2
Abby Wambach|wambach;2
Hope Solo;2
Jim Thorpe;2
Rafer Johnson;2
Sha'Carri Richardson|shacarri richardson|sha'carri;2
Mondo Duplantis|armand duplantis|duplantis;2
Neymar;2
Charles Barkley|barkley;2
Chris Paul|cp3;2
Dwyane Wade|wade|d wade;2
Nikola Jokic|jokic|nikola jokić;2
Manu Ginobili|ginobili;2
Katie Taylor;2
Stephen Curry|steph curry|curry;1
Muhammad Ali|ali|cassius clay;1
George Foreman|foreman;1
Sugar Ray Leonard;1
Floyd Mayweather|mayweather;1
Oscar De La Hoya|de la hoya;1
Caitlyn Jenner|bruce jenner|jenner;1
Bob Beamon|beamon;1
Dick Fosbury|fosbury;1
Scott Hamilton;1
Tara Lipinski|lipinski;1
Kristi Yamaguchi|yamaguchi;1
Dorothy Hamill|hamill;1
Dan Jansen;1
Scottie Scheffler|scheffler;1
Lionel Messi|messi;1
Shaquille O'Neal|shaq|shaquille oneal;1
Magic Johnson|magic;1
Larry Bird|bird;1
Kevin Garnett|garnett|kg;1
Tim Duncan|duncan;1
Victor Wembanyama|wembanyama|wemby;1
Tonya Harding|harding;0
Tiger Woods|tiger;0
Cristiano Ronaldo|ronaldo;0
Tom Brady|brady;0
Dirk Nowitzki|dirk|nowitzki;0
Yao Ming|yao;0
Giannis Antetokounmpo|giannis;0
""", SP)
for _t in (4, 10, 1, 7, 14):
    closest(f'Name a famous athlete who had won closest to {_t} Olympic medal{"" if _t == 1 else "s"} by the end of 2025 (gold, silver and bronze all count)', SP,
            'k-olymedals', 'olymedals', _t, f'{_t} Olympic medal{"" if _t == 1 else "s"}', OLM, _fmt_medals, 'abs', 8)

STH = numlist('statehood', """
Delaware;1787
Pennsylvania;1787
New Jersey;1787
Georgia;1788
Connecticut;1788
Massachusetts;1788
Maryland;1788
South Carolina;1788
New Hampshire;1788
Virginia;1788
New York;1788
North Carolina;1789
Rhode Island;1790
Vermont;1791
Kentucky;1792
Tennessee;1796
Ohio;1803
Louisiana;1812
Indiana;1816
Mississippi;1817
Illinois;1818
Alabama;1819
Maine;1820
Missouri;1821
Arkansas;1836
Michigan;1837
Florida;1845
Texas;1845
Iowa;1846
Wisconsin;1848
California;1850
Minnesota;1858
Oregon;1859
Kansas;1861
West Virginia;1863
Nevada;1864
Nebraska;1867
Colorado;1876
North Dakota;1889
South Dakota;1889
Montana;1889
Washington|washington state;1889
Idaho;1890
Wyoming;1890
Utah;1896
Oklahoma;1907
New Mexico;1912
Arizona;1912
Alaska;1959
Hawaii;1959
""", 'History')
for _t in (1800, 1830, 1860, 1900, 1950):
    closest(f'Name a US state that became a state (or ratified the Constitution) closest to {_t}', 'History', 'k-statehood', 'statehood', _t, str(_t), STH,
            lambda v: str(int(v)), 'abs', 40)

def _fmt_ly(v):
    if v >= 1e9: return f'about {v / 1e9:g} billion light-years'
    if v >= 1e6: return f'about {v / 1e6:g} million light-years'
    if v >= 100: return f'about {v:,.0f} light-years'
    if v >= 1: return f'about {v:g} light-years'
    return 'about 8 light-minutes'
LYR = numlist('lightyears', """
The Sun|sun;0.000016
Proxima Centauri|proxima;4.24
Alpha Centauri|alpha centauri a|rigil kentaurus;4.37
Barnard's Star|barnards star;6
Wolf 359;7.9
Sirius|dog star|the dog star;8.6
Epsilon Eridani;10.5
Procyon;11.5
Tau Ceti;11.9
Altair;16.7
Vega;25
Fomalhaut;25
Pollux;34
Arcturus;37
TRAPPIST-1|trappist 1|trappist;40
Capella;43
51 Pegasi;50
Castor;51
Aldebaran;65
Regulus;79
The Big Dipper|big dipper|ursa major;80
Mizar;83
Algol;90
Achernar;139
The Hyades|hyades;153
Bellatrix;250
Spica;250
Canopus;310
Polaris (the North Star)|polaris|north star|the north star;433
The Pleiades|pleiades|seven sisters;444
Antares;550
Betelgeuse|beetlejuice;550
The Helix Nebula|helix nebula;650
Rigel;860
Orion's Belt|orions belt;1300
The Orion Nebula|orion nebula|orion;1344
The Horsehead Nebula|horsehead nebula;1375
Tabby's Star|tabbys star;1470
Kepler-452b|kepler 452b;1800
The Ring Nebula|ring nebula;2570
Deneb;1500,2600
VY Canis Majoris;3900
The Crab Nebula|crab nebula;6500
The Pillars of Creation (Eagle Nebula)|pillars of creation|eagle nebula;6500
Cygnus X-1|cygnus x1;7200
Eta Carinae;7500
The Carina Nebula|carina nebula;8500
Omega Centauri;17000
The center of the Milky Way|center of the milky way|sagittarius a*|sagittarius a|galactic center|milky way|the black hole at the center of the milky way;26000
The Large Magellanic Cloud|large magellanic cloud|magellanic clouds|magellanic cloud;160000
The Small Magellanic Cloud|small magellanic cloud;200000
The Andromeda Galaxy|andromeda galaxy|andromeda;2500000
The Triangulum Galaxy|triangulum galaxy|triangulum;2700000
The Sombrero Galaxy|sombrero galaxy;30000000
The Virgo Cluster|virgo cluster;54000000
M87 (the first black hole ever photographed)|m87|messier 87|first black hole photo;55000000
The Coma Cluster|coma cluster;320000000
The edge of the observable universe|edge of the observable universe|edge of the universe|the edge of the universe;46500000000
""", SCI)
for _t, _s in ((4, '4'), (30, '30'), (500, '500'), (26000, '26,000'), (2500000, '2.5 million')):
    closest(f'Name a star, nebula, galaxy or anything else beyond our solar system that is closest to {_s} light-years from Earth', SCI, 'k-lightyears', 'lightyears',
            _t, _s + ' light-years', LYR, _fmt_ly, 'ratio', 10)

GMY = numlist('gameyear', """
Pong;1972
Oregon Trail|the oregon trail;1971,1985
Space Invaders;1978
Asteroids;1979
Pac-Man|pacman|pac man;1980
Centipede;1981
Donkey Kong;1981
Frogger;1981
Galaga;1981
Ms. Pac-Man|ms pacman|ms pac man;1982
Q*bert|qbert;1982
Dig Dug;1982
Pitfall!|pitfall;1982
E.T. the Extra-Terrestrial (Atari)|et atari|e.t.;1982
Mario Bros.|mario bros;1983
Tetris;1984
Duck Hunt;1984
Excitebike;1984
Super Mario Bros.|super mario bros|super mario|mario;1985
Where in the World Is Carmen Sandiego?|carmen sandiego;1985
Gauntlet;1985
The Legend of Zelda|legend of zelda|zelda;1986
Metroid;1986
Castlevania;1986
Dragon Quest|dragon warrior;1986
Rampage;1986
Mega Man|megaman;1987
Final Fantasy;1987
Punch-Out!!|punch out|mike tyson's punch-out|mike tysons punch out;1987
Contra;1987
Double Dragon;1987
Street Fighter;1987
Madden NFL|madden|john madden football;1988
Super Mario Bros. 3|super mario bros 3|mario 3;1988
SimCity|sim city;1989
Prince of Persia;1989
Super Mario World;1990
Solitaire (Windows)|solitaire|windows solitaire;1990
Minesweeper;1990
Sonic the Hedgehog|sonic;1991
Street Fighter II|street fighter 2;1991
Civilization|sid meier's civilization|civ;1991
Lemmings;1991
The Legend of Zelda: A Link to the Past|a link to the past|link to the past;1991
Mortal Kombat;1992
Super Mario Kart|mario kart;1992
Wolfenstein 3D|wolfenstein;1992
Doom;1993
Myst;1993
NBA Jam;1993
FIFA|fifa soccer|ea fc;1993
Star Fox|starfox;1993
Donkey Kong Country;1994
Warcraft;1994
Super Metroid;1994
Chrono Trigger;1995
Command & Conquer|command and conquer;1995
Pokemon|pokemon red and blue|pokemon red|pokemon blue|pokémon;1996
Super Mario 64|mario 64;1996
Tomb Raider;1996
Resident Evil;1996
Crash Bandicoot|crash;1996
Quake;1996
Diablo;1996
Mario Kart 64;1996
GoldenEye 007|goldeneye;1997
Final Fantasy VII|final fantasy 7|ff7;1997
Grand Theft Auto|gta|grand theft auto 1;1997
Gran Turismo;1997
Age of Empires;1997
Fallout;1997
The Legend of Zelda: Ocarina of Time|ocarina of time|ocarina;1998
StarCraft;1998
Half-Life|half life;1998
Metal Gear Solid;1998
Spyro the Dragon|spyro;1998
Dance Dance Revolution|ddr;1998
Mario Party;1998
Banjo-Kazooie|banjo kazooie;1998
Super Smash Bros.|super smash bros|smash bros|smash;1999
Tony Hawk's Pro Skater|tony hawk|tony hawk pro skater|thps;1999
NBA 2K|2k|nba 2k1;1999
RollerCoaster Tycoon|roller coaster tycoon;1999
EverQuest;1999
The Sims|sims;2000
Diablo II|diablo 2;2000
Counter-Strike|counter strike|cs;2000
Halo|halo combat evolved|halo: combat evolved;2001
Grand Theft Auto III|gta 3|gta iii|grand theft auto 3;2001
RuneScape;2001
Animal Crossing;2001
Super Smash Bros. Melee|melee;2001
Grand Theft Auto: Vice City|vice city|gta vice city;2002
Kingdom Hearts;2002
Call of Duty|cod|call of duty 1;2003
Halo 2;2004
World of Warcraft|wow;2004
Half-Life 2|half life 2;2004
Grand Theft Auto: San Andreas|san andreas|gta san andreas;2004
Guitar Hero;2005
God of War;2005
Nintendogs;2005
Wii Sports;2006
Gears of War;2006
Roblox;2006
Call of Duty 4: Modern Warfare|modern warfare|call of duty 4|cod 4;2007
Portal;2007
BioShock;2007
Assassin's Creed|assassins creed;2007
Rock Band;2007
Mass Effect;2007
Halo 3;2007
Super Mario Galaxy|mario galaxy;2007
Grand Theft Auto IV|gta 4|gta iv;2008
Fallout 3;2008
Mario Kart Wii;2008
Wii Fit;2008
Angry Birds;2009
League of Legends|lol|league;2009
FarmVille;2009
Just Dance;2009
Words with Friends;2009
Uncharted 2|uncharted 2: among thieves;2009
Minecraft;2009,2011
Red Dead Redemption;2010
Call of Duty: Black Ops|black ops;2010
The Elder Scrolls V: Skyrim|skyrim;2011
Dark Souls;2011
Temple Run;2011
Candy Crush Saga|candy crush;2012
Clash of Clans;2012
Journey;2012
Grand Theft Auto V|gta 5|gta v|grand theft auto 5;2013
The Last of Us|last of us;2013
Flappy Bird;2013
Destiny;2014
Mario Kart 8;2014
The Witcher 3|witcher 3|the witcher 3: wild hunt;2015
Rocket League;2015
Fallout 4;2015
Overwatch;2016
Pokemon Go|pokémon go;2016
Stardew Valley;2016
Fortnite;2017
The Legend of Zelda: Breath of the Wild|breath of the wild|botw;2017
PUBG|playerunknown's battlegrounds|pubg battlegrounds;2017
Super Mario Odyssey|mario odyssey;2017
Cuphead;2017
Red Dead Redemption 2|red dead 2|rdr2;2018
Among Us;2018
God of War (2018)|god of war 2018;2018
Marvel's Spider-Man|spider-man ps4|spiderman ps4|spider-man 2018;2018
Super Smash Bros. Ultimate|smash ultimate;2018
Apex Legends|apex;2019
Animal Crossing: New Horizons|new horizons|animal crossing new horizons;2020
Hades;2020
Cyberpunk 2077|cyberpunk;2020
Fall Guys;2020
Valorant;2020
Call of Duty: Warzone|warzone;2020
Wordle;2021
It Takes Two;2021
Elden Ring;2022
Pokemon Scarlet and Violet|pokemon scarlet|pokemon violet|scarlet and violet;2022
Baldur's Gate 3|baldurs gate 3|bg3;2023
The Legend of Zelda: Tears of the Kingdom|tears of the kingdom|totk;2023
Hogwarts Legacy;2023
Super Mario Bros. Wonder|mario wonder;2023
Palworld;2024
Astro Bot|astrobot;2024
Mario Kart World;2025
""", POP)
for _t in (1985, 1996, 2007, 2017, 1978):
    closest(f'Name a famous video game that first came out closest to {_t} (a series counts from its first game)', POP, 'k-gameyear', 'gameyear', _t, str(_t), GMY,
            lambda v: str(int(v)), 'abs', 12)

LIV = numlist('livedto', """
Kurt Cobain|cobain;27
Jimi Hendrix|hendrix;27
Janis Joplin|joplin;27
Jim Morrison;27
Amy Winehouse|winehouse;27
Pat Tillman|tillman;27
Ritchie Valens;17
Anne Frank;15
King Tut|tutankhamun|tut;18
Joan of Arc;19
Juice WRLD|juice world;21
Sid Vicious;21
Billy the Kid;21
Pocahontas;21
Aaliyah;22
Buddy Holly;22
Len Bias;22
Selena|selena quintanilla;23
River Phoenix;23
Bonnie Parker|bonnie;23
James Dean;24
The Notorious B.I.G.|notorious big|biggie|biggie smalls;24
Sean Taylor;24
Lee Harvey Oswald|oswald;24
Steve Prefontaine|prefontaine;24
Tupac Shakur|tupac|2pac;25
Clyde Barrow|clyde;25
Otis Redding;26
Mac Miller;26
John Wilkes Booth|booth;26
Heath Ledger|ledger;28
Avicii;28
Brandon Lee;28
Hank Williams;29
Patsy Cline;30
Jim Croce;30
Sylvia Plath|plath;30
John Dillinger|dillinger;31
Bruce Lee;32
Alexander the Great|alexander;32
Karen Carpenter;32
Keith Moon;32
John Bonham|bonham;32
Brittany Murphy;32
Thurman Munson;32
Jesus|jesus christ|jesus of nazareth;33
Chris Farley|farley;33
John Belushi|belushi;33
Sam Cooke;33
Eva Peron|evita|eva perón;33
Ayrton Senna|senna;34
Jesse James;34
Yuri Gagarin|gagarin;34
Owen Hart;34
Mozart|wolfgang amadeus mozart;35
Andy Kaufman;35
Stevie Ray Vaughan;35
Marilyn Monroe|marilyn;36
Princess Diana|diana|lady di;36
Bob Marley|marley;36
Ada Lovelace;36
Lou Gehrig|gehrig;37
Vincent van Gogh|van gogh;37
Christa McAuliffe;37
Roberto Clemente|clemente;38
John F. Kennedy Jr.|jfk jr|john kennedy jr;38
Florence Griffith Joyner|flo-jo|flo jo;38
Eddie Guerrero;38
Martin Luther King Jr.|mlk|martin luther king|dr king;39
Malcolm X;39
Cleopatra;39
Che Guevara|che;39
Anna Nicole Smith;39
John Lennon|lennon;40
Paul Walker;40
Edgar Allan Poe|poe;40
Pete Maravich|pistol pete;40
Roy Halladay;40
Alexander McQueen;40
Kobe Bryant|kobe;41
Chester Bennington;41
Jane Austen|austen;41
Alan Turing|turing;41
Virgil Abloh;41
Elvis Presley|elvis;42
Robert F. Kennedy|rfk|bobby kennedy|robert kennedy;42
Gilda Radner;42
Gary Coleman;42
Payne Stewart;42
Chadwick Boseman|boseman;43
John Candy;43
Junior Seau|seau;43
Reggie White;43
Jenni Rivera;43
Steve Irwin|crocodile hunter;44
Marvin Gaye;44
F. Scott Fitzgerald|fitzgerald;44
Freddie Mercury|mercury;45
Nat King Cole;45
Wilbur Wright;45
Rocky Marciano|marciano;45
Kirby Puckett;45
John F. Kennedy|jfk|john kennedy|kennedy;46
Walter Payton|payton;46
Philip Seymour Hoffman;46
Andre the Giant|andre;46
Oscar Wilde;46
Judy Garland;47
Frida Kahlo|kahlo;47
Simon Bolivar|bolivar|simón bolívar;47
Jim Valvano|jimmy v|valvano;47
Whitney Houston|whitney;48
Al Capone|capone;48
Dale Earnhardt|earnhardt|dale earnhardt sr;49
Phil Hartman;49
Arthur Ashe;49
Davy Crockett|crockett;49
Stuart Scott;49
Michael Jackson|mj|king of pop;50
DMX;50
Billy Mays;50
Bernie Mac;50
Gianni Versace|versace;50
Napoleon|napoleon bonaparte;51
James Gandolfini|gandolfini;51
William Shakespeare|shakespeare;52
Grace Kelly|princess grace;52
Bob Ross;52
Luke Perry;52
Chris Cornell;52
Roy Orbison;52
Christopher Reeve;52
Harry Houdini|houdini;52
Babe Ruth|ruth;53
Jim Henson|henson;53
Jerry Garcia;53
John Denver;53
Jackie Robinson;53
George Michael;53
Shannen Doherty;53
Lenin|vladimir lenin;53
Dian Fossey;53
Matthew Perry;54
John Ritter;54
Lisa Marie Presley;54
Osama bin Laden|bin laden;54
Benazir Bhutto;54
Tony Gwynn;54
Julius Caesar|caesar;55
Henry VIII|henry the eighth|henry 8;55
Emily Dickinson;55
Kate Spade;55
Abraham Lincoln|lincoln|abe lincoln;56
Steve Jobs|jobs;56
Beethoven|ludwig van beethoven;56
Adolf Hitler|hitler;56
Sinead O'Connor|sinead oconnor|sinéad o'connor;56
Prince;57
Patrick Swayze|swayze;57
Humphrey Bogart|bogart;57
Vince Lombardi|lombardi;57
George Harrison;58
Andy Warhol|warhol;58
Charles Dickens|dickens;58
Randy Savage|macho man|macho man randy savage;58
Dikembe Mutombo|mutombo;58
Clark Gable;59
Coolio;59
Theodore Roosevelt|teddy roosevelt;60
Diego Maradona|maradona;60
Carrie Fisher;60
Anthony Bourdain|bourdain;61
Norm Macdonald;61
Ernest Hemingway|hemingway;61
Sally Ride;61
Benito Mussolini|mussolini;61
Roddy Piper|rowdy roddy piper;61
Farrah Fawcett;62
Toby Keith;62
Sonny Bono;62
Carl Sagan;62
Martin Luther;62
Anwar Sadat|sadat;62
Robin Williams;63
Franklin D. Roosevelt|fdr|franklin roosevelt;63
Audrey Hepburn;63
Wilt Chamberlain|wilt;63
Mickey Mantle|mantle;63
Donna Summer;63
Ulysses S. Grant|grant|ulysses grant;63
Jacqueline Kennedy Onassis|jackie kennedy|jackie o|jackie onassis;64
Sammy Davis Jr.;64
Lyndon B. Johnson|lbj|lyndon johnson;64
C.S. Lewis|cs lewis;64
Karl Marx|marx;64
Pat Summitt;64
Walt Disney|disney;65
Richard Pryor|pryor;65
Bob Saget|saget;65
Eddie Van Halen|van halen;65
Val Kilmer|kilmer;65
Jim Thorpe;65
Tom Petty|petty;66
Jesse Owens;66
Marie Curie|curie;66
Joe Louis;66
Indira Gandhi;66
George Washington|washington;67
Leonardo da Vinci|da vinci|leonardo;67
Ray Liotta|liotta;67
Joe Frazier|frazier;67
David Bowie|bowie;69
Alan Rickman|rickman;69
Harold Ramis;69
Elizabeth I|queen elizabeth i|elizabeth the first;69
Saddam Hussein|saddam;69
Evel Knievel|knievel;69
Bear Bryant;69
Dusty Rhodes;69
Stanley Kubrick|kubrick;70
Orson Welles;70
Roger Ebert|ebert;70
Howard Hughes;70
Buffalo Bill|buffalo bill cody;70
George Carlin|carlin;71
Johnny Cash|cash;71
Kirstie Alley;71
Hulk Hogan|hogan;71
Princess Margaret;71
Bill Walton|walton;71
John Wayne;72
Louis Pasteur|pasteur;72
James Brown;73
Ray Charles;73
Charles Darwin|darwin;73
Olivia Newton-John|olivia newton john;73
Yitzhak Rabin|rabin;73
Muhammad Ali|ali;74
Mr. Rogers|fred rogers|mister rogers;74
Mark Twain|twain|samuel clemens;74
Joseph Stalin|stalin;74
Bing Crosby;74
Roald Dahl|dahl;74
Sam Walton;74
Ty Cobb;74
Alexander Graham Bell;75
Tom Seaver;75
Aretha Franklin|aretha;76
Albert Einstein|einstein;76
Stephen Hawking|hawking;76
O.J. Simpson|oj simpson|oj;76
Ozzy Osbourne|ozzy;76
George Foreman|foreman;76
Jimmy Buffett|buffett;76
Orville Wright;76
Lucille Ball|lucy;77
Ted Kennedy;77
Charles Schulz|schulz;77
Galileo|galileo galilei;77
Howard Cosell;77
Mahatma Gandhi|gandhi;78
Dean Martin;78
Dwight D. Eisenhower|eisenhower|ike;78
Andrew Jackson;78
Menachem Begin|begin;78
Elizabeth Taylor|liz taylor;79
Johnny Carson|carson;79
Diane Keaton|keaton;79
Alex Trebek|trebek;80
Marlon Brando|brando;80
Alfred Hitchcock|hitchcock;80
Mary Tyler Moore;80
John Lewis;80
Wyatt Earp;80
P.T. Barnum|pt barnum|barnum;80
Golda Meir;80
Richard Nixon|nixon;81
Joan Rivers;81
Kenny Rogers;81
John McCain|mccain;81
Queen Victoria|victoria;81
J.R.R. Tolkien|tolkien;81
Ray Kroc;81
Frank Sinatra|sinatra;82
Burt Reynolds;82
Leonard Cohen;82
Dick Clark;82
Neil Armstrong;82
Rodney Dangerfield|dangerfield;82
Cary Grant;82
Mao Zedong|mao|chairman mao;82
Pele|pelé;82
Brian Wilson;82
Thomas Jefferson|jefferson;83
Tina Turner;83
Gene Wilder|wilder;83
Leonard Nimoy|nimoy;83
Paul Newman|newman;83
Gene Kelly;83
Sigmund Freud|freud;83
Henry Ford;83
Andrew Carnegie|carnegie;83
Pete Rose;83
Ted Williams;83
Bobby Knight|bob knight;83
Dean Smith;83
Benjamin Franklin|ben franklin|franklin;84
Isaac Newton|newton;84
Thomas Edison|edison;84
Debbie Reynolds;84
Leslie Nielsen;84
Joe DiMaggio|dimaggio;84
Salvador Dali|dali|salvador dalí;84
Pope John Paul II|john paul ii|john paul the second;84
Bob Gibson;84
John Madden|madden;85
Shirley Temple;85
James Madison|madison;85
Agatha Christie;85
Daniel Boone;85
Karl Lagerfeld;85
Joe Paterno|paterno;85
Ariel Sharon;85
Nikola Tesla|tesla;86
Hank Aaron|aaron;86
Jerry West;86
Maya Angelou|angelou;86
Andy Griffith;86
Dr. Seuss|seuss|theodor geisel;87
Ruth Bader Ginsburg|rbg|ginsburg;87
Larry King;87
Little Richard;87
Arnold Palmer|palmer;87
Gregory Peck;87
Mother Teresa;87
Margaret Thatcher|thatcher;87
Helen Keller;87
Coco Chanel|chanel;87
Jacques Cousteau|cousteau;87
David Ben-Gurion|ben gurion|ben-gurion;87
Jack Dempsey;87
Bill Russell;88
Regis Philbin|regis;88
Adam West;88
Harry Truman|truman;88
Michelangelo;88
Charlie Chaplin|chaplin;88
Fred Astaire;88
Toni Morrison;88
Milton Hershey|hershey;88
Pope Francis;88
Cy Young;88
Jimmy Stewart|james stewart;89
B.B. King|bb king;89
Harper Lee;89
Robert Redford|redford;89
Winston Churchill|churchill;90
Fidel Castro|castro;90
Sean Connery|connery;90
Chuck Berry;90
Yogi Berra|yogi;90
John Adams;90
Herbert Hoover|hoover;90
Colonel Sanders|harland sanders;90
Florence Nightingale;90
Desmond Tutu|tutu;90
Hugh Hefner|hefner|hef;91
Jerry Lewis;91
Pablo Picasso|picasso;91
Jane Goodall|goodall;91
Walter Cronkite|cronkite;92
Rosa Parks;92
Barbara Bush;92
Ronald Reagan|reagan;93
Gerald Ford;93
Willie Mays|mays;93
James Earl Jones;93
Barbara Walters;93
Shimon Peres|peres;93
Tommy Lasorda|lasorda;93
George H.W. Bush|george hw bush|bush sr|george bush sr;94
Nancy Reagan;94
Sidney Poitier|poitier;94
Bob Newhart|newhart;94
Lady Bird Johnson;94
Vin Scully;94
Nelson Mandela|mandela;95
Stan Lee;95
Gene Hackman|hackman;95
John Glenn;95
Pope Benedict XVI|benedict xvi|pope benedict;95
Queen Elizabeth II|queen elizabeth|elizabeth ii|the queen;96
Tony Bennett;96
Katharine Hepburn;96
Rosalynn Carter;96
John D. Rockefeller|rockefeller;97
Betty White;99
Prince Philip;99
Billy Graham;99
John Wooden|wooden;99
Jimmy Carter|carter;100
Bob Hope;100
George Burns;100
Henry Kissinger|kissinger;100
Norman Lear;101
The Queen Mother|queen mother;101
Kirk Douglas;103
Olivia de Havilland;104
Rose Kennedy;104
""", 'History')
for _t in (27, 45, 65, 85, 100):
    closest(f'Name a famous person from history or pop culture (no longer living) who lived to closest to age {_t}', 'History', 'k-livedto', 'livedto', _t, f'age {_t}', LIV,
            lambda v: f'age {int(v)}', 'abs', 25)

BKY = numlist('bookyear', """
Don Quixote;1605
Robinson Crusoe;1719
Gulliver's Travels|gullivers travels;1726
Pride and Prejudice;1813
Frankenstein;1818
Jane Eyre;1847
Wuthering Heights;1847
The Scarlet Letter|scarlet letter;1850
Moby-Dick|moby dick;1851
Uncle Tom's Cabin|uncle toms cabin;1852
A Tale of Two Cities|tale of two cities;1859
Great Expectations;1861
Les Miserables|les mis|les misérables;1862
Alice's Adventures in Wonderland|alice in wonderland;1865
Crime and Punishment;1866
Little Women;1868
War and Peace;1869
Twenty Thousand Leagues Under the Sea|20000 leagues under the sea|20,000 leagues under the sea;1870
Around the World in Eighty Days|around the world in 80 days;1872,1873
The Adventures of Tom Sawyer|tom sawyer;1876
Anna Karenina;1878
Treasure Island;1883
Adventures of Huckleberry Finn|huckleberry finn|huck finn;1884
Strange Case of Dr Jekyll and Mr Hyde|jekyll and hyde|dr jekyll and mr hyde;1886
A Study in Scarlet (the first Sherlock Holmes)|a study in scarlet|sherlock holmes;1887
The Picture of Dorian Gray|picture of dorian gray|dorian gray;1890,1891
The Jungle Book|jungle book;1894
The Time Machine|time machine;1895
Dracula;1897
The War of the Worlds|war of the worlds;1898
Heart of Darkness;1899
The Wonderful Wizard of Oz|wizard of oz|the wizard of oz;1900
The Hound of the Baskervilles|hound of the baskervilles;1902
The Call of the Wild|call of the wild;1903
The Jungle|jungle;1906
Anne of Green Gables;1908
The Wind in the Willows|wind in the willows;1908
The Secret Garden|secret garden;1911
The Metamorphosis|metamorphosis;1915
Ulysses;1922
The Great Gatsby|great gatsby|gatsby;1925
The Sun Also Rises|sun also rises;1926
Winnie-the-Pooh|winnie the pooh;1926
All Quiet on the Western Front;1929
A Farewell to Arms|farewell to arms;1929
The Sound and the Fury|sound and the fury;1929
The Maltese Falcon|maltese falcon;1930
Brave New World;1932
Murder on the Orient Express;1934
Gone with the Wind;1936
The Hobbit|hobbit;1937
Of Mice and Men;1937
Their Eyes Were Watching God;1937
Rebecca;1938
The Grapes of Wrath|grapes of wrath;1939
And Then There Were None;1939
For Whom the Bell Tolls;1940
The Little Prince|little prince;1943
Animal Farm;1945
The Diary of a Young Girl (Anne Frank)|diary of anne frank|the diary of anne frank|diary of a young girl;1947
Nineteen Eighty-Four (1984)|1984|nineteen eighty-four|nineteen eighty four;1949
The Lion, the Witch and the Wardrobe|lion the witch and the wardrobe|narnia|chronicles of narnia;1950
The Catcher in the Rye|catcher in the rye;1951
Charlotte's Web|charlottes web;1952
The Old Man and the Sea|old man and the sea;1952
East of Eden;1952
Fahrenheit 451;1953
Casino Royale (the first James Bond)|casino royale;1953
Lord of the Flies;1954
The Lord of the Rings|lord of the rings|fellowship of the ring|the fellowship of the ring|lotr;1954
Lolita;1955
The Cat in the Hat|cat in the hat;1957
On the Road;1957
Atlas Shrugged;1957
Doctor Zhivago|dr zhivago;1957
Things Fall Apart;1958
Breakfast at Tiffany's|breakfast at tiffanys;1958
To Kill a Mockingbird;1960
Green Eggs and Ham;1960
Catch-22|catch 22;1961
James and the Giant Peach;1961
One Flew Over the Cuckoo's Nest|one flew over the cuckoos nest;1962
A Wrinkle in Time|wrinkle in time;1962
A Clockwork Orange|clockwork orange;1962
Where the Wild Things Are;1963
The Bell Jar|bell jar;1963
Charlie and the Chocolate Factory;1964
The Giving Tree|giving tree;1964
Dune;1965
In Cold Blood;1966
The Outsiders|outsiders;1967
One Hundred Years of Solitude|100 years of solitude;1967
The Godfather|godfather;1969
Slaughterhouse-Five|slaughterhouse five|slaughterhouse 5;1969
The Very Hungry Caterpillar|very hungry caterpillar|hungry caterpillar;1969
Are You There God? It's Me, Margaret|are you there god its me margaret;1970
The Exorcist|exorcist;1971
Fear and Loathing in Las Vegas;1971
Watership Down;1972
The Princess Bride|princess bride;1973
Jaws;1974
Carrie;1974
Roots;1976
Interview with the Vampire;1976
The Shining|shining;1977
Bridge to Terabithia;1977
The Hitchhiker's Guide to the Galaxy|hitchhikers guide to the galaxy|hitchhikers guide;1979
The Color Purple|color purple;1982
The BFG|bfg;1982
Pet Sematary|pet cemetery;1983
The Hunt for Red October|hunt for red october;1984
The Handmaid's Tale|handmaids tale;1985
Ender's Game|enders game;1985
Lonesome Dove;1985
It|stephen king's it|it by stephen king;1986
Beloved;1987
Misery;1987
Hatchet;1986,1987
The Alchemist|alchemist;1988
The Silence of the Lambs|silence of the lambs;1988
Matilda;1988
The Pillars of the Earth|pillars of the earth;1989
The Joy Luck Club|joy luck club;1989
Jurassic Park;1990
Oh, the Places You'll Go!|oh the places youll go;1990
The Firm|firm;1991
Outlander;1991
The Bridges of Madison County|bridges of madison county;1992
Goosebumps;1992
The Giver|giver;1993
The Notebook|notebook;1996
A Game of Thrones|game of thrones|a song of ice and fire;1996
Fight Club;1996
Bridget Jones's Diary|bridget jones diary|bridget jones;1996
Into the Wild;1996
Harry Potter and the Sorcerer's Stone|harry potter|sorcerers stone|philosophers stone|harry potter and the philosopher's stone;1997
Memoirs of a Geisha;1997
Tuesdays with Morrie;1997
Holes;1998
The Perks of Being a Wallflower|perks of being a wallflower;1999
Life of Pi;2001
The Lovely Bones|lovely bones;2002
Coraline;2002
The Da Vinci Code|da vinci code;2003
The Kite Runner|kite runner;2003
The Time Traveler's Wife|time travelers wife;2003
Eragon;2002,2003
Twilight;2005
The Book Thief|book thief;2005
Percy Jackson: The Lightning Thief|percy jackson|the lightning thief|lightning thief;2005
The Girl with the Dragon Tattoo|girl with the dragon tattoo;2005
The Road|road;2006
Diary of a Wimpy Kid;2007
The Hunger Games|hunger games;2008
The Help|help;2009
Fifty Shades of Grey|50 shades of grey|fifty shades;2011
The Martian|martian;2011
Ready Player One;2011
Divergent;2011
Gone Girl;2012
The Fault in Our Stars|fault in our stars;2012
Wonder;2012
The Goldfinch|goldfinch;2013
All the Light We Cannot See;2014
The Girl on the Train|girl on the train;2015
It Ends with Us;2016
The Underground Railroad|underground railroad;2016
Little Fires Everywhere;2017
Where the Crawdads Sing|crawdads;2018
Normal People;2018
The Silent Patient|silent patient;2019
The Midnight Library|midnight library;2020
Project Hail Mary;2021
Lessons in Chemistry;2022
Fourth Wing;2023
Iron Flame;2023
The Women;2024
Onyx Storm;2025
""", 'History')
for _t in (1850, 1925, 1960, 1997, 2012):
    closest(f'Name a famous novel (or any famous storybook) first published closest to {_t}', 'History', 'k-bookyear', 'bookyear', _t, str(_t), BKY,
            lambda v: str(int(v)), 'abs', 40)

TNY = numlist('toonyear', """
Alice (Alice in Wonderland)|alice;1865
Pinocchio;1881,1883
Mowgli;1893,1894
Dorothy (The Wizard of Oz)|dorothy|dorothy gale;1900
Peter Rabbit;1902
Peter Pan;1902,1904
Tinker Bell|tinkerbell;1904,1953
Tarzan;1912
Raggedy Ann;1915,1918
Felix the Cat|felix;1919
Olive Oyl;1919
Zorro;1919
Little Orphan Annie|annie|orphan annie;1924
Winnie the Pooh|pooh|winnie-the-pooh;1926
Oswald the Lucky Rabbit|oswald;1927
The Hardy Boys|hardy boys;1927
Mickey Mouse|mickey;1928
Minnie Mouse|minnie;1928
Tigger;1928
Buck Rogers;1928,1929
The Jolly Green Giant|jolly green giant|green giant;1928
Popeye;1929
Tintin;1929
Betty Boop;1930
Pluto;1930
Blondie;1930
Nancy Drew;1930
Babar;1931
Dick Tracy;1931
Goofy;1932
Snap, Crackle and Pop|snap crackle pop|snap crackle and pop;1933
Donald Duck|donald;1934
Flash Gordon;1934
Porky Pig|porky;1935
Ferdinand the Bull|ferdinand;1936
Mr. Monopoly|rich uncle pennybags|monopoly man;1936
Daffy Duck|daffy;1937
Huey, Dewey and Louie|huey dewey and louie|huey dewey louie;1937
Superman|clark kent;1938
Batman|bruce wayne;1939
Rudolph the Red-Nosed Reindeer|rudolph;1939
Madeline;1939
Captain Marvel (Shazam)|shazam;1939,1940
Bugs Bunny|bugs;1940
Tom and Jerry|tom & jerry;1940
Elmer Fudd;1940
Woody Woodpecker;1940
Daisy Duck|daisy;1940
Jiminy Cricket;1940
The Flash|flash;1940
Green Lantern;1940
Robin;1940
The Joker|joker;1940
Catwoman;1940
Lex Luthor;1940
Horton|horton the elephant;1940
Wonder Woman;1941
Captain America|steve rogers;1941
Aquaman;1941
Archie|archie andrews;1941
Curious George;1941
Dumbo;1941
Bambi;1923,1942
Tweety|tweety bird;1942
Mighty Mouse;1942
Chip 'n' Dale|chip and dale|chip n dale;1943
Smokey Bear|smokey the bear;1944
Sylvester|sylvester the cat;1945
Pepe Le Pew|pepé le pew;1945
Yosemite Sam;1945
Pippi Longstocking|pippi;1945
Stuart Little;1945
The Moomins|moomins|moomin;1945
Casper the Friendly Ghost|casper;1939,1945
Foghorn Leghorn;1946
Thomas the Tank Engine|thomas;1946
Scrooge McDuck|uncle scrooge;1947
Marvin the Martian;1948
Road Runner and Wile E. Coyote|road runner|wile e coyote|wile e. coyote;1949
Mr. Magoo;1949
Charlie Brown;1950
Snoopy;1950
Beetle Bailey;1950
Frosty the Snowman|frosty;1950
Dennis the Menace;1951
Tony the Tiger;1952
Astro Boy;1952
Charlotte and Wilbur (Charlotte's Web)|charlotte|wilbur;1952
Speedy Gonzales;1953
Gumby;1953,1955
The Tasmanian Devil (Taz)|taz|tasmanian devil;1954
Marmaduke;1954
The Kool-Aid Man|kool-aid man|kool aid man;1954,1975
Kermit the Frog|kermit;1955
Eloise;1955
Miffy;1955
Ramona Quimby|ramona;1950,1955
The Cat in the Hat|cat in the hat;1957
The Grinch|grinch;1957
Yogi Bear|yogi;1958
Huckleberry Hound;1958
The Smurfs|smurfs|papa smurf;1958
Paddington Bear|paddington;1958
Alvin and the Chipmunks|alvin|the chipmunks;1958
Mr. Clean;1958
Asterix|astérix;1959
Rocky and Bullwinkle|bullwinkle|rocky the flying squirrel;1959
The Trix Rabbit|trix rabbit;1959
Supergirl;1959
Maleficent;1959
Quick Draw McGraw;1959
Fred Flintstone|the flintstones|flintstones|fred;1960
Groot;1960
The Fantastic Four|fantastic four;1961
Top Cat;1961
Charlie the Tuna;1961
Cruella de Vil|cruella;1956,1961
Spider-Man|spiderman|peter parker;1962
The Hulk|hulk|incredible hulk|bruce banner;1962
Thor (Marvel)|thor;1962
Ant-Man|ant man;1962
George Jetson|the jetsons|jetsons;1962
The Berenstain Bears|berenstain bears;1962
Iron Man|tony stark;1963
The X-Men|x-men|xmen;1963
Doctor Strange|dr strange;1963
The Pink Panther|pink panther;1963
Clifford the Big Red Dog|clifford;1963
Max (Where the Wild Things Are)|max|wild things;1963
Ronald McDonald;1963
Cap'n Crunch|captain crunch|capn crunch;1963
Toucan Sam;1963
Amelia Bedelia;1963
Encyclopedia Brown;1963
Lucky the Leprechaun (Lucky Charms)|lucky the leprechaun|lucky charms leprechaun;1963,1964
Daredevil;1964
Black Widow;1964
Hawkeye;1964
Underdog;1964
Jonny Quest;1964
The Pillsbury Doughboy|pillsbury doughboy|doughboy;1965
Black Panther;1966
Silver Surfer;1966
Space Ghost;1966
Speed Racer;1966,1967
Corduroy;1968
Scooby-Doo|scooby doo|scooby;1969
Big Bird;1969
The Very Hungry Caterpillar|very hungry caterpillar|hungry caterpillar;1969
Doraemon;1969
Frog and Toad;1970
The Lorax|lorax;1971
Count Chocula;1971
Ziggy;1971
Woodsy Owl;1971
Fat Albert;1972
Thanos;1973
Heathcliff;1973
Hagar the Horrible|hagar;1973
Wolverine|logan;1974
The Punisher|punisher;1974
Hello Kitty;1974
Storm;1975
Little Critter;1975
Arthur|arthur the aardvark|arthur read;1976
Rocket Raccoon|rocket;1976
Cathy;1976
Garfield;1978
Strawberry Shortcake;1979
Scrappy-Doo|scrappy doo|scrappy;1979
She-Hulk|she hulk;1980
McGruff the Crime Dog|mcgruff;1979,1980
The Care Bears|care bears;1981
My Little Pony;1981,1983
He-Man|he man;1982
Inspector Gadget;1983
The Teenage Mutant Ninja Turtles|teenage mutant ninja turtles|ninja turtles|tmnt;1984
Optimus Prime|transformers;1984
Goku;1984
The Snorks|snorks;1984
Calvin and Hobbes|calvin|hobbes;1985
The Gummi Bears|gummi bears;1985
Chester Cheetah;1986
Franklin the Turtle|franklin;1986
The Simpsons (Homer, Bart and the family)|homer simpson|homer|the simpsons|simpsons|bart simpson|bart|lisa simpson|marge simpson|marge|maggie simpson;1987
Waldo (Where's Waldo?)|waldo|wheres waldo;1987
Venom;1988
Totoro;1988
The Energizer Bunny|energizer bunny;1988,1989
Ariel (The Little Mermaid)|ariel;1989
Ursula;1989
Dilbert;1989
Wallace and Gromit|wallace & gromit|gromit;1989
Shrek;1990,2001
Deadpool;1991
Tommy Pickles (Rugrats)|tommy pickles|rugrats;1991
Doug|doug funnie;1991
Ren and Stimpy|ren & stimpy;1991
Sailor Moon;1991
Harley Quinn;1992
Beavis and Butt-Head|beavis and butthead|beavis;1992
The Genie (Aladdin)|genie|jafar;1992
Spawn;1992
Junie B. Jones;1992
The Rainbow Fish|rainbow fish;1992
Animaniacs|yakko wakko and dot;1993
Pinky and the Brain;1993
Hellboy;1993
Simba|scar|timon and pumbaa;1994
Woody (Toy Story)|woody|buzz lightyear|buzz;1995
Shaun the Sheep;1995
Dexter (Dexter's Laboratory)|dexter|dexters laboratory;1995,1996
Hey Arnold!|hey arnold|arnold;1996
Daria;1993,1997
Eric Cartman (South Park)|cartman|south park;1992,1997
Johnny Bravo;1995,1997
Hank Hill|king of the hill;1997
Harry Potter;1997
Captain Underpants;1997
Luffy (One Piece)|luffy|one piece;1997
The Powerpuff Girls|powerpuff girls;1998
CatDog;1998
SpongeBob SquarePants|spongebob;1999
Peter Griffin (Family Guy)|peter griffin|family guy|stewie;1999
Bender (Futurama)|bender|futurama|fry;1999
Naruto;1999
Ed, Edd n Eddy|ed edd n eddy|ed edd and eddy;1999
Courage the Cowardly Dog|courage;1996,1999
The GEICO Gecko|geico gecko|gecko;1999
The Aflac Duck|aflac duck;1999,2000
Dora the Explorer|dora;2000
Olivia;2000
Timmy Turner (The Fairly OddParents)|timmy turner|fairly oddparents|cosmo and wanda;1998,2001
Jimmy Neutron;2001
Mike and Sulley (Monsters, Inc.)|mike wazowski|sulley|monsters inc;2001
Stitch|lilo and stitch;2002
Kim Possible;2002
Sid and Scrat (Ice Age)|sid the sloth|scrat|ice age;2002
Nemo|dory|finding nemo;2003
The Pigeon (Mo Willems)|the pigeon|pigeon;2003
Peppa Pig|peppa;2004
Mr. Incredible (The Incredibles)|mr incredible|the incredibles|incredibles;2004
Danny Phantom;2004
Aang (Avatar: The Last Airbender)|aang|avatar the last airbender;2005
Ben 10;2005
Alex the Lion (Madagascar)|alex the lion;2005
Fancy Nancy;2005
Lightning McQueen|mater|cars;2006
Phineas and Ferb|perry the platypus;2007
Greg Heffley (Diary of a Wimpy Kid)|greg heffley|wimpy kid;2004,2007
Remy (Ratatouille)|remy;2007
Elephant and Piggie|elephant & piggie;2007
WALL-E|wall e|walle;2008
Po (Kung Fu Panda)|po|kung fu panda;2008
Carl Fredricksen (Up)|carl fredricksen|russell|dug;2009
Archer|sterling archer;2009
The Minions|minions|gru;2010
Finn and Jake (Adventure Time)|finn and jake|adventure time;2007,2010
Toothless|how to train your dragon;2003,2010
Miles Morales;2011
Bob Belcher (Bob's Burgers)|bob belcher|bobs burgers|tina belcher;2011
Gumball;2011
Merida;2012
Wreck-It Ralph|ralph;2012
Elsa (Frozen)|elsa|anna|olaf;2013
Rick and Morty|rick sanchez;2013
Steven Universe;2013
BoJack Horseman|bojack;2014
Baymax;1998,2014
Joy (Inside Out)|joy|inside out;2015
Moana|maui;2016
Judy Hopps (Zootopia)|judy hopps|nick wilde|zootopia;2016
Dog Man;2016
Miguel (Coco)|miguel;2017
Bluey|bingo;2018
Mirabel (Encanto)|mirabel|bruno;2021
A video-game character (video games have their own question)|mario|luigi|sonic|sonic the hedgehog|pikachu|link|zelda|pac-man|pacman|pac man|donkey kong|kirby|yoshi|bowser|princess peach|peach|master chief|lara croft|crash bandicoot|steve|creeper|kratos|samus|ms pac-man;1
""", POP)
TNY.pop(max(TNY))   # listed only so they are turned down by name instead of being mistaken for a near spelling
for _t in (1940, 1962, 1985, 1999, 1928):
    closest(f'Name a famous cartoon, comic or storybook character who first appeared closest to {_t}', POP, 'k-toonyear', 'toonyear', _t, str(_t), TNY,
            lambda v: str(int(v)), 'abs', 25)
