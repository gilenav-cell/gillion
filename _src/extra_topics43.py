# Batch 43 (27 Dec, morning): Closest round 26. Each answer shows the figure used. Figures are from memory; rounded ones say "about".
# Uses _nl (numlist plus turned-down names) from extra_topics42.py.

WFL = _nl('waterfall', """
Angel Falls (Venezuela)|angel falls|salto angel;3212
Tugela Falls (South Africa)|tugela falls|tugela;3110
Olo'upena Falls (Hawaii)|oloupena falls|olo'upena falls|oloupena;2953
Gocta Falls (Peru)|gocta falls|gocta;2531
Yosemite Falls;2425
Sutherland Falls (New Zealand)|sutherland falls;1904
Ribbon Fall (Yosemite)|ribbon fall|ribbon falls;1612
Della Falls (Canada)|della falls;1444
Gavarnie Falls (France)|gavarnie falls|gavarnie;1385
Krimml Waterfalls (Austria)|krimml waterfalls|krimml falls|krimml;1250
Takakkaw Falls (Canada)|takakkaw falls|takakkaw;1224
Crabtree Falls (Virginia)|crabtree falls;1200
Nohkalikai Falls (India)|nohkalikai falls|nohkalikai;1115
Dudhsagar Falls (India)|dudhsagar falls|dudhsagar;1017
Staubbach Falls (Switzerland)|staubbach falls|staubbach;974
Wallaman Falls (Australia)|wallaman falls;879
Jog Falls (India)|jog falls;830
Reichenbach Falls (Switzerland)|reichenbach falls|reichenbach;820
Basaseachic Falls (Mexico)|basaseachic falls|basaseachic;807
Kaieteur Falls (Guyana)|kaieteur falls|kaieteur;741
Amicalola Falls (Georgia)|amicalola falls|amicalola;729
Kalambo Falls (Zambia and Tanzania)|kalambo falls|kalambo;725,772
Jim Jim Falls (Australia)|jim jim falls;656
Maletsunyane Falls (Lesotho)|maletsunyane falls|maletsunyane;630
Multnomah Falls (Oregon)|multnomah falls|multnomah;620
Bridalveil Fall (Yosemite)|bridalveil fall|bridalveil falls|bridal veil falls;620
Nevada Fall (Yosemite)|nevada fall|nevada falls;594
Marmore Falls (Italy)|marmore falls|marmore;541
Bowen Falls (New Zealand)|bowen falls;531
Helmcken Falls (Canada)|helmcken falls;463
Akaka Falls (Hawaii)|akaka falls;442
Nachi Falls (Japan)|nachi falls;436
Tequendama Falls (Colombia)|tequendama falls|tequendama;433
Whitewater Falls (North Carolina)|whitewater falls|upper whitewater falls;411
Feather Falls (California)|feather falls;410
Manawaiopuna Falls (the Jurassic Park falls, Kauai)|manawaiopuna falls|jurassic falls|jurassic park falls;400
Powerscourt Waterfall (Ireland)|powerscourt waterfall|powerscourt;397
Victoria Falls;355
Kegon Falls (Japan)|kegon falls;318
Vernal Fall (Yosemite)|vernal fall|vernal falls;317
Lower Falls of the Yellowstone|lower yellowstone falls|yellowstone falls|lower falls;308
Montmorency Falls (Quebec)|montmorency falls|montmorency;272
Iguazu Falls|iguazu|iguacu falls|iguassu falls|iguazu falls;269
Snoqualmie Falls|snoqualmie;268
Kaaterskill Falls (New York)|kaaterskill falls|kaaterskill;260
Fall Creek Falls (Tennessee)|fall creek falls;256
Huangguoshu Falls (China)|huangguoshu falls|huangguoshu;255
Plitvice's Great Waterfall (Croatia)|plitvice|plitvice falls|veliki slap|plitvice lakes;255
Taughannock Falls (New York)|taughannock falls|taughannock;215
Shoshone Falls (Idaho)|shoshone falls;212
Kuang Si Falls (Laos)|kuang si falls|kuang si;200
Palouse Falls (Washington)|palouse falls;198
Skogafoss (Iceland)|skogafoss|skógafoss;197
Seljalandsfoss (Iceland)|seljalandsfoss;197
Augrabies Falls (South Africa)|augrabies falls|augrabies;183
Dunn's River Falls (Jamaica)|dunns river falls|dunn's river falls;180
Niagara Falls (the Horseshoe Falls)|niagara falls|niagara|horseshoe falls;167
Ruby Falls (Tennessee)|ruby falls;145
Twin Falls (Idaho)|twin falls;125
American Falls (Niagara)|american falls;70,110
Letchworth's Middle Falls (New York)|letchworth|letchworth falls|middle falls;107
McWay Falls (Big Sur)|mcway falls|mcway;80
Dettifoss (Iceland)|dettifoss;144
Murchison Falls (Uganda)|murchison falls;141
Blue Nile Falls (Ethiopia)|blue nile falls;138
Burney Falls (California)|burney falls|mcarthur-burney falls;129
Upper Falls of the Yellowstone|upper yellowstone falls|upper falls;109
Gullfoss (Iceland)|gullfoss;105
Havasu Falls (Arizona)|havasu falls|havasupai falls|havasupai;100
Bushkill Falls (Pennsylvania)|bushkill falls;100
Ban Gioc Falls (Vietnam)|ban gioc falls|ban gioc|detian falls;98
Noccalula Falls (Alabama)|noccalula falls;90
Linville Falls (North Carolina)|linville falls;90
Rainbow Falls (Hilo, Hawaii)|rainbow falls;80
Falling Spring Falls (Virginia)|falling spring falls|falling spring;80
Paterson Great Falls (New Jersey)|paterson great falls|passaic falls|paterson falls;77
Great Falls of the Potomac|great falls|great falls of the potomac|great falls potomac|great falls virginia;76
Rhine Falls (Switzerland)|rhine falls;75
Dark Hollow Falls (Shenandoah)|dark hollow falls;70
High Force (England)|high force;70
Cumberland Falls (Kentucky)|cumberland falls;68
The Cascades (Giles County, Virginia)|cascades|the cascades|cascade falls;66
Looking Glass Falls (North Carolina)|looking glass falls;60
Blackwater Falls (West Virginia)|blackwater falls;57
Minnehaha Falls (Minnesota)|minnehaha falls|minnehaha;53
Tahquamenon Falls (Michigan)|tahquamenon falls|tahquamenon;50
Huka Falls (New Zealand)|huka falls;36
""", GEO, ['A general word (name one specific waterfall)|waterfall|falls|a waterfall|the falls|waterfalls'])
for _t, _s in ((100, '100'), (300, '300'), (700, '700'), (2500, '2,500'), (50, '50')):
    closest(f'Name a famous waterfall that drops closest to {_s} feet (its total height)', GEO, 'k-waterfall', 'waterfall', _t, _s + ' feet', WFL,
            lambda v: f'about {int(v):,} feet', 'ratio', 10)

STD = _nl('stadiumcap', """
Indianapolis Motor Speedway|indy|indianapolis speedway|ims|the brickyard|brickyard|indy 500;257325
Churchill Downs;165000
Circus Maximus (ancient Rome)|circus maximus;150000
Bristol Motor Speedway|bristol;146000
Narendra Modi Stadium (India)|narendra modi stadium|modi stadium;132000
Rungrado May Day Stadium (North Korea)|rungrado|may day stadium;114000
Michigan Stadium (the Big House)|michigan stadium|big house|the big house;107601
Beaver Stadium (Penn State)|beaver stadium;106572
Ohio Stadium (the Horseshoe)|ohio stadium|horseshoe|the horseshoe|the shoe;102780
Kyle Field (Texas A&M)|kyle field;102733
Tiger Stadium (LSU)|tiger stadium|lsu tiger stadium;102321
Neyland Stadium (Tennessee)|neyland stadium|neyland;101915
Daytona International Speedway|daytona;101500
Darrell K Royal-Texas Memorial Stadium|dkr|texas memorial stadium|darrell k royal stadium;100119
Bryant-Denny Stadium (Alabama)|bryant-denny|bryant denny stadium|bryant denny;100077
Melbourne Cricket Ground|mcg;100024
Camp Nou|nou camp|spotify camp nou;99354
Charlotte Motor Speedway;95000
Sanford Stadium (Georgia)|sanford stadium;93033
Cotton Bowl;92100
Wembley Stadium|wembley;90000
Rose Bowl;89702
Ben Hill Griffin Stadium (the Swamp)|the swamp|ben hill griffin stadium|swamp;88548
Jordan-Hare Stadium (Auburn)|jordan-hare|jordan hare stadium;88043
Estadio Azteca|azteca|aztec stadium;87000
Memorial Stadium (Nebraska)|nebraska memorial stadium;85458
Santiago Bernabeu|bernabeu|bernabéu;83000
MetLife Stadium|metlife;82500
Croke Park;82300
Twickenham;82000
Memorial Stadium (Clemson's Death Valley)|clemson memorial stadium|death valley clemson|death valley;81500
Lambeau Field|lambeau;81441
Signal Iduna Park (Dortmund)|westfalenstadion|signal iduna park;81365
Stade de France;81338
AT&T Stadium (Cowboys)|at&t stadium|att stadium|jerryworld|cowboys stadium;80000
Talladega Superspeedway|talladega;80000
Maracana|maracanã;78838
Notre Dame Stadium;77622
Williams-Brice Stadium (South Carolina)|williams-brice|williams brice stadium;77559
Los Angeles Memorial Coliseum|la coliseum|los angeles coliseum|la memorial coliseum;77500
Arrowhead Stadium|arrowhead;76416
Empower Field at Mile High|mile high stadium|mile high|empower field;76125
Camp Randall Stadium (Wisconsin)|camp randall;75822
San Siro;75817
Allianz Arena;75024
Bank of America Stadium (Panthers)|bank of america stadium;74867
Old Trafford;74310
Caesars Superdome|superdome;73208
NRG Stadium (Texans)|nrg stadium|nrg;72220
Highmark Stadium (the Bills' old home)|highmark stadium|bills stadium;71608
Mercedes-Benz Stadium (Atlanta)|mercedes-benz stadium|mercedes benz stadium;71000
M&T Bank Stadium (Ravens)|m&t bank stadium|ravens stadium;70745
SoFi Stadium|sofi;70240
Husky Stadium (Washington)|husky stadium;70138
Nissan Stadium (Titans)|nissan stadium;69143
Lumen Field (Seahawks)|lumen field|centurylink field;68740
Levi's Stadium|levis stadium;68500
Acrisure Stadium (Heinz Field)|heinz field|acrisure stadium;68400
Lincoln Financial Field|the linc|lincoln financial;67594
Huntington Bank Field (Browns)|cleveland browns stadium|firstenergy stadium|huntington bank field;67431
Lucas Oil Stadium|lucas oil;67000
U.S. Bank Stadium|us bank stadium;66860
Lane Stadium (Virginia Tech)|lane stadium;65632
Raymond James Stadium|raymond james;65618
Paycor Stadium (Bengals)|paycor stadium|paul brown stadium;65515
Allegiant Stadium|allegiant;65000
Ford Field;65000
Hard Rock Stadium;64767
Gillette Stadium|gillette;64628
State Farm Stadium (Cardinals)|state farm stadium;63400
Tottenham Hotspur Stadium|tottenham stadium;62850
Northwest Stadium (FedExField)|fedex field|fedexfield|northwest stadium|commanders stadium;62000
Soldier Field;61500
Scott Stadium (UVA)|scott stadium;61500
Anfield;61276
Emirates Stadium|emirates;60704
Dodger Stadium;56000
Tokyo Dome;55000
Carter-Finley Stadium (NC State)|carter-finley|carter finley;56919
Shea Stadium (demolished)|shea stadium|shea;57333
RFK Stadium|rfk;45596,56692
Giants Stadium (demolished)|giants stadium;80242
Pontiac Silverdome (demolished)|silverdome|pontiac silverdome;80311
Georgia Dome (demolished)|georgia dome;71228
Candlestick Park (demolished)|candlestick|candlestick park;69732
The Kingdome (demolished)|kingdome;66000
Veterans Stadium (demolished)|veterans stadium|the vet;65386
The Astrodome|astrodome;54816,62439
Tropicana Field|tropicana|the trop;25025,42735
Greensboro Coliseum;22000
City Stadium (Richmond)|city stadium;22000
Richmond Coliseum (closed)|richmond coliseum;13500
Norfolk Scope|scope;10253
Hampton Coliseum;9777,13800
Chartway Arena (ODU)|chartway arena|chartway|ted constant center;8472
Autzen Stadium (Oregon)|autzen stadium|autzen;54000
Richmond Raceway|richmond international raceway|rir;51000
Kenan Stadium (UNC)|kenan stadium;50500
Coors Field;50144
The Colosseum (ancient Rome)|colosseum|roman colosseum|the colosseum;50000
Chase Field;48405
T-Mobile Park;47929
Yankee Stadium;46537
Oriole Park at Camden Yards|camden yards|oriole park;44970
Busch Stadium;44383
Martinsville Speedway|martinsville;44000
Citizens Bank Park;42901
Citi Field;41922
Wrigley Field|wrigley;41649
Nationals Park|nats park;41339
Oracle Park (Giants)|oracle park|at&t park;41265
Truist Park (Braves)|truist park;41084
Petco Park;40209
Stamford Bridge;40173
PNC Park;38747
Kauffman Stadium|kauffman;37903
Fenway Park|fenway;37755
Progressive Field;34830
Navy-Marine Corps Memorial Stadium|navy stadium|navy marine corps stadium;34000
Jiffy Lube Live (Bristow, Virginia)|jiffy lube live|nissan pavilion;25262
Arthur Ashe Stadium|arthur ashe|ashe stadium;23771
Dean Smith Center (the Dean Dome)|dean dome|dean smith center|smith center;21750
United Center;20917
Rupp Arena|rupp;20545
Capital One Arena;20356
Madison Square Garden|msg|the garden;19812
Merriweather Post Pavilion|merriweather;19319
TD Garden;19156
Crypto.com Arena (Staples Center)|staples center|crypto.com arena|crypto arena;19079
Chase Center;18064
Barclays Center|barclays;17732
Sphere (Las Vegas)|sphere|the sphere|msg sphere|las vegas sphere;17600
Hollywood Bowl;17500
Allen Fieldhouse (Kansas)|allen fieldhouse|phog allen fieldhouse;15300
Centre Court at Wimbledon|centre court|center court|wimbledon;14979
John Paul Jones Arena (UVA)|jpj|john paul jones arena;14623
Sutter Health Park (the A's in Sacramento)|sutter health park;14014
CarMax Park (Richmond)|carmax park;10000
The Diamond (Richmond)|the diamond|diamond;9560
Red Rocks Amphitheatre|red rocks;9525
Cameron Indoor Stadium|cameron indoor|cameron;9314
Cassell Coliseum (Virginia Tech)|cassell coliseum|cassell;8925
The Palestra|palestra;8725
Robins Stadium (University of Richmond)|robins stadium;8217
Siegel Center (VCU)|siegel center|stuart c siegel center|the stu;7637
Robins Center (Richmond Spiders)|robins center;7201
Wolf Trap (Filene Center)|wolf trap;7028
Radio City Music Hall|radio city;5960
Royal Albert Hall|albert hall;5272
Grand Ole Opry House|grand ole opry|opry;4400
Altria Theater (Richmond)|altria theater|the mosque|landmark theater;3565
Carnegie Hall;2804
Sydney Opera House (Concert Hall)|sydney opera house;2679
Ryman Auditorium|ryman;2362
Gershwin Theatre (Broadway's biggest)|gershwin theatre|gershwin theater|gershwin;1933
Shakespeare's Globe (today's)|globe theatre|the globe|shakespeares globe|globe theater;1570
Apollo Theater|the apollo|apollo theatre;1506
The National (Richmond)|the national;1500
""", SP, ['A general word (name one specific place)|stadium|arena|a stadium|ballpark|field|theater|theatre|racetrack|football stadium|speedway'])
for _t, _s in ((100000, '100,000'), (65000, '65,000'), (40000, '40,000'), (18000, '18,000'), (5000, '5,000')):
    closest(f'Name a stadium, arena, racetrack or theater that holds closest to {_s} people', SP, 'k-stadiumcap', 'stadiumcap', _t, _s + ' people', STD,
            lambda v: f'about {int(v):,}', 'ratio', 4)

MED = _nl('mediayear', """
Poor Richard's Almanack|poor richards almanack|poor richards almanac;1732
The Virginia Gazette (Williamsburg)|virginia gazette;1736
The Times (London)|the times|times of london|london times;1785
The Old Farmer's Almanac|old farmers almanac|farmers almanac;1792
New York Post|ny post;1801
The Guardian|guardian;1821
The Saturday Evening Post|saturday evening post;1821
The Economist|economist;1843
Scientific American;1845
The Associated Press|associated press|ap;1846
Chicago Tribune;1847
Richmond Times-Dispatch|times-dispatch|times dispatch|rtd;1850
Harper's Magazine|harpers|harper's;1850
The New York Times|new york times|nyt|ny times;1851
Reuters;1851
The Atlantic|atlantic|atlantic monthly;1857
Harper's Bazaar|harpers bazaar;1867
Popular Science;1872
The Boston Globe|boston globe;1872
The Washington Post|washington post|wapo;1877
Los Angeles Times|la times;1881
Ladies' Home Journal|ladies home journal;1883
Good Housekeeping;1885
Cosmopolitan|cosmo;1886
The Sporting News|sporting news;1886
National Geographic|nat geo;1888
The Wall Street Journal|wall street journal|wsj;1889
Vogue;1892
Billboard|billboard magazine;1894
Daily Mail;1896
Popular Mechanics;1902
Variety;1905
Forbes;1917
Daily News (New York)|new york daily news|daily news;1919
KDKA (the first commercial radio station)|kdka;1920
Architectural Digest;1920
Reader's Digest|readers digest;1922
BBC;1922
Better Homes & Gardens|better homes and gardens;1922
The Ring|ring magazine;1922
Time|time magazine;1923
The New Yorker|new yorker;1925
NBC;1926
CBS;1927
Fortune;1929,1930
The Hollywood Reporter|hollywood reporter;1930
GQ;1931
Esquire;1933
Newsweek;1933
Life|life magazine;1936
Consumer Reports;1936
Glamour;1939
ABC;1943
Le Monde;1944
Seventeen;1944
Ebony;1945
Elle;1945
Highlights (for Children)|highlights|highlights magazine;1946
WTVR (Richmond, the South's first TV station)|wtvr|channel 6|cbs 6;1948
Motor Trend;1949
Golf Digest;1950
Jet;1951
Mad|mad magazine;1952
TV Guide;1953
Playboy;1953
Sports Illustrated|si;1954
Car and Driver;1955
Bon Appetit|bon appétit;1956
Univision;1962
Tiger Beat;1965
Southern Living;1966
Runner's World|runners world;1966
Rolling Stone;1967
Ranger Rick;1967
PBS;1969,1970
NPR;1970,1971
HBO;1972
People|people magazine;1974
TBS (the Superstation)|tbs;1976
Showtime;1976
USA Network|usa network|usa;1977,1980
ESPN2;1993
ESPNU;2005
UPN;1995
The WB|wb|the wb;1995
Essence;1970
Newsmax;1998
The Sun (UK)|the sun;1964
National Enquirer|enquirer;1926
Men's Health|mens health;1987
Women's Health|womens health;2005
Us Weekly|us magazine;1977
Nickelodeon|nick;1977,1979
Food & Wine|food and wine;1978
ESPN;1979
C-SPAN|cspan;1979
CNN;1980
BET;1980
TLC (The Learning Channel)|tlc|learning channel;1980
Bravo;1980
Cinemax;1980
MTV;1981
Bloomberg;1981
USA Today;1982
The Weather Channel|weather channel;1982
Style Weekly (Richmond)|style weekly;1982
Disney Channel;1983
Vanity Fair (first run 1913, today's from 1983)|vanity fair;1913,1983
Telemundo;1984
AMC;1984
Lifetime;1984
Discovery Channel|discovery;1985
VH1;1985
Fox (the broadcast network)|fox|fox network|fox broadcasting;1986
QVC;1986
E!|e! entertainment|e network|e entertainment;1987,1990
The Onion|onion;1988
TNT;1988
CNBC;1989
Sky News;1989
Sports Illustrated Kids|si kids;1989
Entertainment Weekly|ew;1990
Martha Stewart Living;1990
Comedy Central;1991
Cartoon Network;1992
Syfy (the Sci-Fi Channel)|syfy|sci-fi channel|sci fi channel|scifi channel;1992
Wired;1993
Food Network;1993
HGTV;1994
FX;1994
TCM (Turner Classic Movies)|tcm|turner classic movies;1994
InStyle;1994
Vice;1994
History Channel|history|the history channel;1995
Golf Channel;1995
Fox News;1996
MSNBC;1996
Animal Planet;1996
Al Jazeera;1996
ESPN The Magazine|espn magazine;1998
NBA TV;1999
O, The Oprah Magazine|o magazine|oprah magazine;2000
Hallmark Channel;2001
NFL Network;2003
Barstool Sports|barstool;2003
Teen Vogue;2003
TMZ;2005
HuffPost (The Huffington Post)|huffington post|huffpost;2005
BuzzFeed;2006
The CW|cw;2006
Politico;2007
Big Ten Network|btn;2007
MLB Network;2009
OWN (the Oprah Winfrey Network)|own|oprah winfrey network;2011
Vox;2014
SEC Network;2014
The Athletic|athletic;2016
The Ringer|ringer;2016
Axios;2016,2017
ACC Network;2019
""", 'History', ['A general word (name one specific paper, magazine or network)|newspaper|magazine|tv|network|channel|news|the news|a magazine|paper|radio|television|the paper|cable',
                'A streaming service, site or app (tech has its own question)|netflix|hulu|youtube|disney+|disney plus|facebook|twitter|tiktok|instagram|spotify|podcast|reddit|max|hbo max|peacock|paramount+|amazon prime|prime video|apple tv|google|yahoo'])
for _t in (1850, 1925, 1955, 1980, 2000):
    closest(f'Name a newspaper, magazine, or TV or radio network that started closest to {_t}', 'History', 'k-mediayear', 'mediayear', _t, str(_t), MED,
            lambda v: str(int(v)), 'abs', 40)

DNL = _nl('dinolen', """
Patagotitan;122
Argentinosaurus;115
Supersaurus;110
Seismosaurus;105,110
Sauroposeidon;95
Alamosaurus;85,100
Diplodocus;85,90
Mamenchisaurus;85
Dreadnoughtus;85
Barosaurus;82,89
Giraffatitan;74,85
Apatosaurus;75
Brachiosaurus;72,85
Brontosaurus|bronto;72
Camarasaurus;55
Spinosaurus;46,50
Giganotosaurus;41
Tyrannosaurus rex|t rex|t-rex|tyrannosaurus|trex|t. rex|rex;40
Carcharodontosaurus;40
Edmontosaurus;39
Acrocanthosaurus;38
Deinocheirus;36
Suchomimus;31,36
Therizinosaurus;33
Iguanodon;33
Tarbosaurus;33
Amargasaurus;33
Parasaurolophus;31
Corythosaurus;30
Maiasaura;30
Yutyrannus;30
Triceratops;26,30
Baryonyx;25,33
Allosaurus;28,32
Daspletosaurus;29
Albertosaurus;28
Gorgosaurus;28
Stegosaurus;23,30
Carnotaurus;26
Gigantoraptor;26
Plateosaurus;26
Megalosaurus;20,30
Hadrosaurus;25
Ankylosaurus;20,26
Dilophosaurus;23
Utahraptor;18,23
Ceratosaurus;20
Gallimimus;20
Pachyrhinosaurus;20
Styracosaurus;18
Euoplocephalus;18
Pachycephalosaurus;15
Kentrosaurus;15
Struthiomimus;14
Ornithomimus;12
Deinonychus;11
Coelophysis;10
Troodon;8
Protoceratops;6,8
Velociraptor|raptor;6,7
Psittacosaurus;6.5
Dromaeosaurus;6.5
Hypsilophodon;6
Oviraptor;5,6.5
Compsognathus|compy;3.3,4
Eoraptor;3.3
Sinosauropteryx;3.3
Microraptor;2.5,3.3
Archaeopteryx;1.6
""", SCI, ['A general word (name one specific dinosaur)|dinosaur|dino|a dinosaur|dinosaurs|long neck|longneck|sauropod|raptors|titanosaur|titanosaurus|sauropods|theropod',
           'A flying or swimming reptile or an Ice Age animal, not a dinosaur|pterodactyl|pteranodon|pterosaur|mosasaurus|mosasaur|plesiosaur|plesiosaurus|ichthyosaur|quetzalcoatlus|megalodon|woolly mammoth|mammoth|sabertooth|saber-toothed tiger|sabertooth tiger|dimetrodon|loch ness monster',
           'Made up for the screen|indominus rex|indominus|indoraptor|godzilla|barney|yoshi|littlefoot|rexy'])
for _t in (6, 20, 40, 85, 120):
    closest(f'Name a dinosaur that grew closest to {_t} feet long, nose to tail', SCI, 'k-dinolen', 'dinolen', _t, f'{_t} feet', DNL, lambda v: f'about {v:g} feet', 'ratio', 6)

_PK = """Bulbasaur Ivysaur Venusaur Charmander Charmeleon Charizard Squirtle Wartortle Blastoise Caterpie Metapod Butterfree Weedle Kakuna Beedrill Pidgey Pidgeotto Pidgeot Rattata Raticate
Spearow Fearow Ekans Arbok Pikachu Raichu Sandshrew Sandslash Nidoran-F Nidorina Nidoqueen Nidoran-M Nidorino Nidoking Clefairy Clefable Vulpix Ninetales Jigglypuff Wigglytuff
Zubat Golbat Oddish Gloom Vileplume Paras Parasect Venonat Venomoth Diglett Dugtrio Meowth Persian Psyduck Golduck Mankey Primeape Growlithe Arcanine Poliwag
Poliwhirl Poliwrath Abra Kadabra Alakazam Machop Machoke Machamp Bellsprout Weepinbell Victreebel Tentacool Tentacruel Geodude Graveler Golem Ponyta Rapidash Slowpoke Slowbro
Magnemite Magneton Farfetch'd Doduo Dodrio Seel Dewgong Grimer Muk Shellder Cloyster Gastly Haunter Gengar Onix Drowzee Hypno Krabby Kingler Voltorb
Electrode Exeggcute Exeggutor Cubone Marowak Hitmonlee Hitmonchan Lickitung Koffing Weezing Rhyhorn Rhydon Chansey Tangela Kangaskhan Horsea Seadra Goldeen Seaking Staryu
Starmie Mr.Mime Scyther Jynx Electabuzz Magmar Pinsir Tauros Magikarp Gyarados Lapras Ditto Eevee Vaporeon Jolteon Flareon Porygon Omanyte Omastar Kabuto
Kabutops Aerodactyl Snorlax Articuno Zapdos Moltres Dratini Dragonair Dragonite Mewtwo Mew""".split()
assert len(_PK) == 151, len(_PK)
_PKALIAS = {'Nidoran-F': 'Nidoran (female)|nidoran female|nidoran f|female nidoran', 'Nidoran-M': 'Nidoran (male)|nidoran male|nidoran m|male nidoran', "Farfetch'd": "Farfetch'd|farfetchd|farfetched",
            'Mr.Mime': 'Mr. Mime|mr mime|mister mime', 'Ninetales': 'Ninetales|ninetails', 'Pikachu': 'Pikachu|pika', 'Victreebel': 'Victreebel|victreebell', 'Exeggutor': 'Exeggutor|exeggcutor'}
PKD = _nl('pokedex', '\n'.join(f'{_PKALIAS.get(n, n)};{i + 1}' for i, n in enumerate(_PK)) + '\nNidoran (the female is No. 29, the male is No. 32)|nidoran;29,32',
          POP, ['A general word (name one specific Pokémon)|pokemon|a pokemon|pokémon|pocket monster',
                'A later Pokémon (only the original 151 count here)|togepi|lugia|ho-oh|ho oh|celebi|chikorita|cyndaquil|totodile|mudkip|treecko|torchic|rayquaza|lucario|garchomp|greninja|mimikyu|umbreon|espeon|sylveon|leafeon|glaceon|piplup|chimchar|turtwig|oshawott|snivy|tepig|froakie|fennekin|chespin|rowlet|litten|popplio|grookey|scorbunny|sobble|sprigatito|fuecoco|quaxly|blaziken|gardevoir|scizor|tyranitar|wobbuffet|marill|pichu|eternatus|zacian|arceus|dialga|palkia|giratina|kyogre|groudon|deoxys|darkrai|zoroark|absol|metagross|salamence|bidoof|wooper|quagsire|ampharos|heracross|houndoom|kingdra|steelix|blissey|suicune|entei|raikou|typhlosion|feraligatr|meganium|crobat|bellossom|politoed|slowking|sudowoodo|snorunt|swampert|sceptile|infernape|empoleon|torterra|luxray|decidueye|incineroar|cinderace|dragapult'])
for _t in (10, 40, 75, 110, 145):
    closest(f'Name one of the original 151 Pokémon whose Pokédex number is closest to {_t}', POP, 'k-pokedex', 'pokedex', _t, f'No. {_t}', PKD, lambda v: f'No. {int(v)}', 'abs', 40)

FLM = _nl('filmcount', """
Carry On (the British comedies)|carry on;31
Godzilla (Japanese and American films together)|godzilla;35,38
Marvel Cinematic Universe|mcu|marvel|marvel movies|marvel cinematic universe;37
James Bond|bond|007;25
Pokémon (the animated films)|pokemon|pokemon movies;23
Dragon Ball (the animated films)|dragon ball|dragon ball z;21
DC Extended Universe|dceu|dc movies|dc universe|dc;15,16
The Land Before Time|land before time;14
Air Bud (with the Buddies films)|air bud|air buddies;14
Star Trek;13
Halloween;13
X-Men (with the Wolverine and Deadpool films)|x-men|xmen|x men;13,14
Friday the 13th|friday the thirteenth|jason;12
Star Wars (films released in theaters)|star wars;11,12
Fast & Furious|fast and furious|fast & furious|fast furious|the fast and the furious|fast;10,11
Hellraiser;11
The Pink Panther|pink panther;11
Harry Potter (8, or 11 with Fantastic Beasts)|harry potter|wizarding world;8,11
Planet of the Apes;10
Saw;10
Batman (live-action films)|batman;9,10
Spider-Man (8 live-action, 10 with the Spider-Verse films)|spider-man|spiderman|spider man;8,10
Rocky and Creed|rocky|creed;9
A Nightmare on Elm Street|nightmare on elm street|freddy|freddy krueger;9
The Texas Chainsaw Massacre|texas chainsaw massacre|texas chainsaw;9
The Conjuring universe|conjuring|the conjuring;9,10
Mission: Impossible|mission impossible;8
Child's Play (Chucky)|chucky|childs play;8
Superman (live-action films)|superman;7,8
Jurassic Park and Jurassic World|jurassic park|jurassic world|jurassic;7
Transformers (live-action films)|transformers;7
Alien (7, or 9 with Alien vs. Predator)|alien|aliens;7,9
Police Academy;7
Resident Evil;7
Paranormal Activity;7
The Lord of the Rings and The Hobbit|lord of the rings|lotr|the hobbit|hobbit|middle earth;6,7
Final Destination;6
Scream;6
Terminator|the terminator;6
The Karate Kid|karate kid;6
Despicable Me and Minions|despicable me|minions;6
Sharknado;6
Home Alone (3 in theaters, 6 in all)|home alone;3,6
Shrek (4, or 6 with Puss in Boots)|shrek;4,6
Ice Age;5,6
Indiana Jones;5
Pirates of the Caribbean|pirates;5
The Hunger Games|hunger games;5
Twilight;5
Die Hard;5
Rambo;5
Jason Bourne|bourne;5
Ghostbusters;5
Mad Max;5
Scary Movie;5
The Purge|purge;5
Insidious;5
Underworld;5
Step Up;5
John Wick (4, or 5 with Ballerina)|john wick;4,5
Toy Story;4
The Matrix|matrix;4
Jaws;4
Lethal Weapon;4
Beverly Hills Cop;4
Bad Boys;4
Men in Black|mib;4
Ocean's (Eleven, Twelve, Thirteen and 8)|oceans|ocean's eleven|oceans eleven|ocean's;4
Kung Fu Panda;4
Hotel Transylvania;4
The Avengers|avengers;4
Thor;4
Captain America;4
The Naked Gun|naked gun;4
American Pie;4
Bridget Jones;4
The Expendables|expendables;4
Jackass;4
The Lego Movie (with its spin-offs)|lego movie|the lego movie|lego;4
How to Train Your Dragon;3,4
Madagascar;3,4
Night at the Museum;3,4
The Godfather|godfather;3
Back to the Future;3
The Dark Knight trilogy|dark knight|dark knight trilogy;3
Iron Man;3
Guardians of the Galaxy|guardians;3
Deadpool;3
Avatar;3
The Hangover|hangover;3
Austin Powers;3
Cars;3
Pitch Perfect;3
High School Musical;3
Magic Mike;3
Rush Hour;3
Bill & Ted|bill and ted;3
Sonic the Hedgehog|sonic;3
Paddington;3
Taken;3
The Chronicles of Narnia|narnia;3
Divergent;3
The Maze Runner|maze runner;3
Fifty Shades|fifty shades of grey|50 shades;3
Tyler Perry's Madea|madea;12,13
Predator;6,7
Spy Kids;5
RoboCop|robocop;4
The Mummy|mummy;3,4
Tron;3
Blade;3
The Santa Clause|santa clause;3
Kingsman;3
Now You See Me;3
The Equalizer|equalizer;3
Trolls;3
Blade Runner;2
National Treasure;2
Ted;2
Zoolander;2
Anchorman;2
Wayne's World|waynes world;2
Sing;2
The Secret Life of Pets|secret life of pets;2
Cloudy with a Chance of Meatballs|cloudy with a chance of meatballs;2
Puss in Boots;2
Mean Girls;2
Legally Blonde;2
Frozen;2
The Incredibles|incredibles;2
Finding Nemo and Finding Dory|finding nemo|finding dory;2
Top Gun;2
Dune (the recent films)|dune;2
Wicked;2
Inside Out;2
Zootopia;2
Moana;2
Gladiator;2
Beetlejuice;2
Kill Bill;2
Mamma Mia|mamma mia!;2
Sex and the City;2
Percy Jackson;2
""", POP, ['A general word (name one specific series)|movie|movies|series|franchise|sequel|a movie|trilogy|film'])
for _t in (3, 5, 8, 13, 25):
    closest(f'Name a movie series with closest to {_t} films in it as of the end of 2025 (the count used is shown with each answer)', POP, 'k-filmcount', 'filmcount', _t, f'{_t} films', FLM,
            lambda v: f'{int(v)} films', 'ratio', 3)

SET = _nl('setyear', """
Nineteen Eighty-Four (1984)|1984|nineteen eighty-four|nineteen eighty four;1984
Escape from New York;1997
Terminator 2's Judgment Day|judgment day|terminator 2|t2;1997
Lost in Space (the original series)|lost in space;1997
Predator 2;1997
Space: 1999|space 1999;1999
Strange Days;1999
Death Race 2000;2000
2001: A Space Odyssey|2001 a space odyssey|2001|space odyssey;2001
Astro Boy;2003
Timecop;2004
2010: The Year We Make Contact|2010;2010
2012;2012
I Am Legend;2012
The Postman|postman;2013
Escape from L.A.|escape from la;2013
Back to the Future Part II|back to the future 2|back to the future part ii|back to the future ii|back to the future;2015
Neon Genesis Evangelion|evangelion;2015
The Running Man (the 1987 film)|running man|the running man;2017
Rollerball;2018
Blade Runner;2019
Akira;2019
The Island;2019
Real Steel;2020
Reign of Fire;2020
Johnny Mnemonic;2021
Soylent Green;2022
The Last of Us|last of us;2023,2033
Pacific Rim;2025
Metropolis (1927)|metropolis;2026
Children of Men;2027
The Terminator's future war|terminator|the terminator;2029
Ghost in the Shell;2029
Snowpiercer;2031
Demolition Man;2032
I, Robot|i robot;2035
The Martian|martian;2035
12 Monkeys|twelve monkeys;2035
Meet the Robinsons;2037
Detroit: Become Human|detroit become human;2038
Batman Beyond;2039
Looper;2044
Ready Player One;2045
Event Horizon;2047
Blade Runner 2049;2049
Zenon: Girl of the 21st Century|zenon;2049
Westworld (the series)|westworld;2052
Deus Ex;2052
Minority Report;2054
The Jetsons|jetsons;2062
Interstellar;2067
Cowboy Bebop;2071
Cyberpunk 2077;2077
Oblivion;2077
Fallout (the bombs fall in 2077, the TV show is 2296)|fallout;2077,2296
Total Recall;2084
Phil of the Future;2121
Alien;2122
Judge Dredd (1995)|judge dredd|dredd;2139
The 100|the hundred;2149
Star Trek: Enterprise|enterprise;2151
Star Trek: Discovery|discovery;2256
Star Trek: Strange New Worlds|strange new worlds;2259
Star Trek: Picard|picard;2399
Avatar;2154
Elysium;2154
Sleeper;2173
Aliens;2179
Mass Effect;2183
The Matrix (the "real world")|matrix|the matrix;2199
The Fifth Element|fifth element;2263
Star Trek (the original series)|star trek|star trek tos|original star trek;2266
Logan's Run|logans run;2274
Zardoz;2293
Starfield;2330
The Expanse|expanse;2350
Star Trek: The Next Generation|next generation|tng|star trek tng|star trek the next generation;2364
Star Trek: Deep Space Nine|deep space nine|ds9;2369
Star Trek: Voyager|voyager;2371
Altered Carbon;2384
Buck Rogers in the 25th Century|buck rogers;2491
Idiocracy;2505
Firefly|serenity;2517
Brave New World;2540
Halo;2552
Alita: Battle Angel|alita;2563
Bill & Ted's future (San Dimas, 2688)|bill and ted|bill & ted|bill and teds excellent adventure;2688
WALL-E|wall-e|walle|wall e;2805
Futurama;3000
Battlefield Earth;3000
Horizon Zero Dawn|horizon;3040
Planet of the Apes (1968)|planet of the apes;3978
Dune;10191
Warhammer 40,000|warhammer 40k|warhammer|40k;40000
The Time Machine (the Eloi and Morlocks)|time machine|the time machine;802701
""", POP, ['A general word (name one specific story)|movie|show|book|game|sci-fi|the future|future|science fiction|sci fi',
           'Star Wars (set "a long time ago", not in the future)|star wars|the mandalorian|mandalorian|empire strikes back|a new hope',
           'A story with no stated year, or set in the past or present|hunger games|the hunger games|mad max|divergent|maze runner|the handmaids tale|handmaids tale|clockwork orange|a clockwork orange|gattaca|robocop|flintstones|the flintstones|jurassic park|stranger things|game of thrones|lord of the rings|harry potter|black mirror|doctor who|inception|tron|e.t.|et'])
for _t, _sc in ((2015, 25), (2035, 30), (2062, 50), (2150, 120), (2500, 500)):
    closest(f'Name a movie, show, game or book set in the future (or what was the future when it came out), closest to the year {_t}', POP, 'k-setyear', 'setyear', _t, f'the year {_t}', SET,
            lambda v: f'the year {int(v):,}' if v >= 10000 else f'the year {int(v)}', 'abs', _sc)

PSI = _nl('psi', """
A waterjet cutter|waterjet|water jet cutter|water jet;60000
The bottom of the Mariana Trench|mariana trench|challenger deep|bottom of the ocean|deep sea|marianas trench;16000
The Titanic wreck's depth|titanic|titanic wreck;6000
Heavy-equipment hydraulics (an excavator)|hydraulics|excavator|hydraulic|hydraulic press;5000
A firefighter's air tank|scba|firefighter air tank|firefighter tank;4500
A great white shark's bite|shark bite|great white bite|shark;4000
A crocodile's bite|crocodile bite|alligator bite|croc bite|crocodile|alligator;3700
The center of the Earth|earth core|center of the earth|earths core|earth's core|core of the earth;53000000
A lion's bite|lion bite|lion;650
A scuba tank|scuba tank|scuba|dive tank;3000
A pressure washer|pressure washer|power washer;2000,3000
An oxygen cylinder (welding or hospital)|oxygen tank|oxygen cylinder|welding tank|oxygen;2200
A hippo's bite|hippo bite|hippo;1800
Venus's surface|venus;1350
A paintball CO2 tank|co2 tank|paintball tank|co2 cartridge|co2|paintball gun;850
A Space Shuttle tire|space shuttle tire|shuttle tire;340
A steam locomotive's boiler|steam locomotive|steam engine|locomotive|steam train;250
A German shepherd's bite|dog bite|german shepherd bite|dog;240
An airliner tire|airplane tire|plane tire|jet tire;200
A fire extinguisher|fire extinguisher;195
A human bite|bite|human bite;160
A shop air compressor|air compressor|compressor;150
A fire hose|fire hose;150
A grill's propane tank|propane tank|propane;130
An espresso machine (9 bars)|espresso machine|espresso;130
A big-rig tire|semi truck tire|truck tire|semi tire|18 wheeler tire|big rig tire|semi truck;105
A road-bike tire|road bike tire|bike tire|bicycle tire|road bike|bike|bicycle;100
A nail gun|nail gun;100
A champagne bottle|champagne|champagne bottle;90
A spray-paint or aerosol can|aerosol can|spray paint|spray can|hairspray|aerosol;80
A fire hydrant (or a city water main)|fire hydrant|hydrant|water main;60
A spare "donut" tire|donut tire|spare tire|donut|spare;60
A garden hose (home water pressure)|garden hose|hose|water pressure|faucet|house water pressure|shower|sink|toilet|kitchen sink;50
A can of soda|soda can|can of soda|coke can|can of coke|soda|coke|soda bottle|2 liter bottle;35,50
A car tire|car tire|tire|tires|car tires|car;32,35
A mountain-bike tire|mountain bike tire|mountain bike;30
A Formula 1 tire|f1 tire|formula 1 tire|formula one tire;22
A golf-cart tire|golf cart tire|golf cart;20
A pressure cooker|pressure cooker|instant pot;15
An inflatable paddleboard|paddleboard|sup|inflatable paddleboard|paddle board;15
The air around us at sea level (one atmosphere)|atmosphere|air|sea level|air pressure|one atmosphere|atmospheric pressure|the atmosphere;14.7
A tennis ball (inside)|tennis ball;14
An NFL football (the Deflategate rule)|football|nfl football|a football|deflategate;13
A beer keg|keg|beer keg;12
A riding-mower tire|lawn mower tire|riding mower tire|lawn tractor tire|lawn mower;12
An airliner cabin at cruising height|airplane cabin|plane cabin|cabin pressure|airplane|plane;11
A soccer ball;10
A monster-truck tire|monster truck tire|monster truck;10
A basketball;8
An ATV tire|atv tire|four wheeler tire|atv;5
The top of Mount Everest (the thin air)|everest|mount everest|top of everest|mt everest;4.9
A volleyball;4.5
The bottom of a 10-foot pool|bottom of a pool|swimming pool|deep end|pool;4.3
A whitewater raft|raft|inflatable raft|inflatable boat;2.5
Blood pressure (120, in psi)|blood pressure|blood pressure cuff;2.3
Blowing as hard as you can|breath|blowing|lungs|blowing up a balloon;2
A party balloon|balloon|party balloon;1
An air mattress|air mattress|pool float;0.7
A home natural-gas line|gas line|natural gas|gas stove;0.25
Mars's surface|mars;0.09
The Goodyear Blimp|blimp|goodyear blimp;0.07
Outer space (a vacuum)|space|outer space|the moon|vacuum|moon;0.000001
""", SCI, ['A general word (name one specific thing)|ball|a ball|tank|a tire|pressure|psi|a tank|bottle',
           'Something solid, with no air or fluid pressure to measure|baseball|golf ball|bowling ball|pool ball|softball|diamond|rock|hockey puck'])
def _fmt_psi(v): return 'almost 0 psi' if v < 0.001 else f'about {v:,g} psi'
for _t, _s in ((13, '13'), (35, '35'), (100, '100'), (3000, '3,000'), (1, '1')):
    closest(f'Name something with a pressure closest to {_s} psi (pounds per square inch): a ball, a tire, a tank, a bite, a place', SCI, 'k-psi', 'psi', _t, _s + ' psi', PSI, _fmt_psi, 'ratio', 10)
