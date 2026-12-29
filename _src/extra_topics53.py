# Batch 53 (27 Dec): eight brand-new Closest subjects for the last old repeat slots (row r=5). The number players see is the SECOND target.

CNL = _nl('canals', """
The Intracoastal Waterway|intracoastal waterway|intracoastal;3000
The Grand Canal of China|grand canal of china|grand canal china|china grand canal;1104
The Erie Canal|erie canal|erie;363
The James River and Kanawha Canal (Virginia)|james river and kanawha canal|kanawha canal|james river canal;197
The C&O Canal|c&o canal|chesapeake and ohio canal|c and o canal;185
The Rideau Canal (Ottawa)|rideau canal|rideau;126
The Suez Canal|suez canal|suez;120
The Kiel Canal (Germany)|kiel canal|kiel;61
The Panama Canal|panama canal|panama;51
The Manchester Ship Canal|manchester ship canal;36
The Welland Canal|welland canal|welland;27
The Dismal Swamp Canal (Virginia and North Carolina)|dismal swamp canal|dismal swamp;22
The Chesapeake and Delaware Canal|chesapeake and delaware canal|c&d canal;14
The Cape Cod Canal|cape cod canal|cape cod;7
The Corinth Canal (Greece)|corinth canal|corinth;4
Venice's Grand Canal|venice|grand canal|venice grand canal;2.4
The Gowanus Canal (Brooklyn)|gowanus canal|gowanus;1.8
""", GEO, ['A general word (name one canal)|canal|a canal|river|lock', 'Never a working canal (it is a neighborhood)|love canal', 'No dependable length on hand for that one|amsterdam|amsterdam canals|root canal|alimentary canal|ear canal|birth canal'])
for _t in (300, 50, 120, 5, 1000):
    closest(f'Name a canal that is closest to {_t} miles long', GEO, 'k-canals', 'canals', _t, f'{_t} miles', CNL, lambda v: f'about {v:g} miles', 'ratio', 5)

PRO = _nl('proteams', """
New York (counting the Devils)|new york|nyc|new york city;9
Los Angeles|la|los angeles;8
Chicago;5
Boston;4
Philadelphia|philly;4
Dallas;4
Denver;4
Detroit;4
Minneapolis-St. Paul|minneapolis|twin cities|minnesota;4
Miami;4
Washington, D.C.|washington dc|dc|washington;4
The San Francisco Bay Area|san francisco|bay area|oakland|san jose;4
Phoenix;3
Atlanta;3
Houston;3
Cleveland;3
Pittsburgh;3
Tampa Bay|tampa;3
Seattle;3
Toronto;3
Nashville;2
Charlotte;2
Indianapolis;2
New Orleans;2
Kansas City;2
Milwaukee;2
Cincinnati;2
Baltimore;2
Buffalo;2
St. Louis|st louis|saint louis;2
Las Vegas|vegas;2
Salt Lake City|salt lake;2
San Diego;1
Orlando;1
San Antonio;1
Portland;1
Sacramento;1
Oklahoma City|okc;1
Memphis;1
Jacksonville;1
Green Bay;1
Columbus;1
Raleigh;1
Montreal;1
Richmond (none)|richmond;0.01
Austin (none)|austin;0.01
Virginia Beach and Norfolk (none)|virginia beach|norfolk|hampton roads;0.01
Louisville (none)|louisville;0.01
Honolulu (none)|honolulu|hawaii;0.01
Ottawa;1
Winnipeg;1
Calgary;1
Edmonton;1
Vancouver;1
""", SP, ['A general word (name one city)|city|a city|team'])
for _t in (2, 4, 1, 8, 3):
    closest(f'Name a city or metro area with closest to {_t} teams in the NFL, NBA, MLB and NHL combined (2025)', SP, 'k-proteams', 'proteams', _t, f'{_t} teams', PRO,
            lambda v: 'no teams' if v < 1 else ('1 team' if v == 1 else f'{int(v)} teams'), 'abs', 4)

PWN = _nl('pitcherwins', """
Cy Young;511
Walter Johnson;417
Christy Mathewson|mathewson;373
Warren Spahn|spahn;363
Greg Maddux|maddux;355
Roger Clemens|clemens;354
Steve Carlton|carlton;329
Nolan Ryan|ryan;324
Don Sutton|sutton;324
Phil Niekro|niekro;318
Gaylord Perry;314
Tom Seaver|seaver;311
Tom Glavine|glavine;305
Randy Johnson|big unit;303
Tommy John;288
Bert Blyleven|blyleven;287
Mike Mussina|mussina;270
Jamie Moyer|moyer;269
Jim Palmer|palmer;268
Bob Feller|feller;266
Andy Pettitte|pettitte;256
Bob Gibson|gibson;251
CC Sabathia|sabathia;251
Bartolo Colon|colon|bartolo colón;247
Whitey Ford;236
Zack Greinke|greinke;225
Catfish Hunter;224
Clayton Kershaw|kershaw;223
Pedro Martinez|pedro;219
Curt Schilling|schilling;216
John Smoltz|smoltz;213
Orel Hershiser|hershiser;204
Roy Halladay|halladay;203
Adam Wainwright|wainwright;200
Tim Wakefield|wakefield;200
Jon Lester|lester;200
Dennis Eckersley|eckersley;197
Dwight Gooden|gooden|doc gooden;194
Fernando Valenzuela|valenzuela;173
Felix Hernandez|king felix|félix hernández;169
Sandy Koufax|koufax;165
Cole Hamels|hamels;163
David Price;157
Dizzy Dean;150
Madison Bumgarner|bumgarner;134
Stephen Strasburg|strasburg;113
Tim Lincecum|lincecum;110
Babe Ruth (as a pitcher)|babe ruth|ruth;94
Mariano Rivera (a closer: 82 wins, 652 saves)|mariano rivera|rivera;82
Satchel Paige (in the American and National Leagues)|satchel paige|paige;28
Early Wynn|wynn;300
Lefty Grove|grove;300
Eddie Plank|plank;326
Robin Roberts;286
Fergie Jenkins|ferguson jenkins|jenkins;284
Jim Kaat|kaat;283
Red Ruffing|ruffing;273
Burleigh Grimes;270
Jack Morris;254
Carl Hubbell|hubbell;253
Dennis Martinez|el presidente;245
Juan Marichal|marichal;243
Frank Tanana|tanana;240
David Wells|boomer wells;239
Luis Tiant|tiant;229
Jim Bunning|bunning;224
Tim Hudson;222
Kenny Rogers (the pitcher)|kenny rogers;219
Mark Buehrle|buehrle;214
Kevin Brown;211
Don Drysdale|drysdale;209
Bob Lemon;207
David Cone|cone;194
Johan Santana;139
""", SP, ['A general word (name one pitcher)|pitcher|a pitcher|baseball player', 'Still pitching in 2025 (retired pitchers only)|justin verlander|verlander|max scherzer|scherzer|gerrit cole|cole|shohei ohtani|ohtani|chris sale|paul skenes|skenes|jacob degrom|degrom|tarik skubal'])
for _t in (300, 200, 100, 400, 150):
    closest(f'Name a retired pitcher who won closest to {_t} games in the majors', SP, 'k-pitcherwins', 'pitcherwins', _t, f'{_t} wins', PWN, lambda v: f'{int(v)} wins', 'ratio', 2.5)

BRT = _nl('breath', """
A sea turtle (resting)|sea turtle|turtle;300
A Cuvier's beaked whale (the record holder)|beaked whale|cuviers beaked whale;220
An elephant seal|elephant seal;120
A sperm whale|sperm whale;90
A crocodile|crocodile|alligator|croc;60
A humpback whale|humpback|humpback whale;45
A sloth|sloth;40
A marine iguana|marine iguana|iguana;40
A blue whale|blue whale|whale;30
A walrus|walrus;30
A harbor seal|seal|harbor seal;30
A champion freediver (the record is about 24)|freediver|free diver|world record|david blaine;24,17
An emperor penguin|penguin|emperor penguin;20
A manatee|manatee;20
A beaver|beaver;15
An orca|orca|killer whale;15
A dolphin|dolphin;10
Kate Winslet (filming "Avatar")|kate winslet;7
Tom Cruise (filming "Mission: Impossible")|tom cruise;6
A sea otter|otter|sea otter;5
A hippo|hippo|hippopotamus;5
A polar bear|polar bear;3
Harry Houdini|houdini;3
A Navy SEAL|navy seal;3
A platypus|platypus;2
An ordinary person|human|person|me|man|woman|kid;1
A dog|dog;0.5
A cat|cat;0.5
""", SCI, ['A general word (name one animal or person)|animal|diver|swimmer|mammal', 'It breathes underwater, so it never has to|fish|shark|goldfish|octopus|crab|lobster|squid|jellyfish|frog'])
for _t in (5, 20, 60, 2, 200):
    closest(f'Name an animal (or person) that can hold its breath closest to {_t} minutes', SCI, 'k-breath', 'breath', _t, f'{_t} minutes', BRT,
            lambda v: 'about 30 seconds' if v < 1 else ('about 1 minute' if v == 1 else f'about {int(v)} minutes'), 'ratio', 4)

BKS = _nl('seriesbooks', """
The Berenstain Bears|berenstain bears;300
Rainbow Magic|rainbow magic;250
Wings of Fire;15
Alex Rider;14
Sookie Stackhouse (the True Blood books)|sookie stackhouse|southern vampire mysteries|true blood;13
Left Behind;16
Pretty Little Liars;16
The Dresden Files|dresden files;17
The Expanse;9
Artemis Fowl;8
The Mortal Instruments|mortal instruments;6
Earthsea;6
Foundation (Isaac Asimov)|foundation;7
The Stormlight Archive|stormlight archive|stormlight;5
The Bad Guys|bad guys;20
Hercule Poirot (the novels)|poirot|hercule poirot;33
The Kingkiller Chronicle|kingkiller chronicle|name of the wind;2
Sweet Valley High;181
The Baby-Sitters Club|baby-sitters club|babysitters club|baby sitters club;131
Goosebumps (the original run)|goosebumps;62
The Hardy Boys (the original run)|hardy boys;58
Nancy Drew (the original run)|nancy drew;56
Animorphs;54
Discworld;41
Magic Tree House;38
Jack Reacher;30
Stephanie Plum;31
Encyclopedia Brown;29
Junie B. Jones;28
Tarzan;24
Redwall;22
Diary of a Wimpy Kid|wimpy kid;20
The Boxcar Children (by the original author)|boxcar children;19
The Wheel of Time|wheel of time;14
The Wizard of Oz books (by L. Frank Baum)|wizard of oz|oz;14
James Bond (by Ian Fleming)|james bond|bond;14
Dog Man;14
A Series of Unfortunate Events|series of unfortunate events|lemony snicket;13
Captain Underpants;12
Outlander;9
Little House on the Prairie|little house|little house on the prairie;9
Bridgerton;8
Anne of Green Gables;8
The Dark Tower|dark tower;8
Ramona (Beverly Cleary)|ramona;8
Throne of Glass;8
Harry Potter;7
The Chronicles of Narnia|narnia|chronicles of narnia;7
Dune (by Frank Herbert)|dune;6
Robert Langdon (The Da Vinci Code)|da vinci code|robert langdon|dan brown;6
A Song of Ice and Fire (Game of Thrones, so far)|game of thrones|song of ice and fire|a song of ice and fire;5
Percy Jackson (the first series)|percy jackson;5
The Hitchhiker's Guide to the Galaxy|hitchhikers guide|hitchhikers guide to the galaxy;5
The Hunger Games (with the two prequels)|hunger games;5
A Court of Thorns and Roses|acotar|court of thorns and roses;5
Twilight;4
Eragon (The Inheritance Cycle)|eragon|inheritance cycle;4
Sherlock Holmes (novels)|sherlock holmes|sherlock;4
The Lord of the Rings|lord of the rings|lotr;3
Fifty Shades|fifty shades of grey|50 shades;3
Divergent;3
His Dark Materials|golden compass;3
The Maze Runner|maze runner;3
Fourth Wing (the Empyrean series, so far)|fourth wing|empyrean;3
The Girl with the Dragon Tattoo (by Stieg Larsson)|girl with the dragon tattoo|millennium;3
""", POP, ['A general word (name one series)|book|books|series|novel|trilogy'])
for _t in (3, 7, 14, 30, 60):
    closest(f'Name a book series with closest to {_t} books in it (as of the end of 2025)', POP, 'k-seriesbooks', 'seriesbooks', _t, f'{_t} books', BKS, lambda v: f'about {int(v)} books' if v > 20 else f'{int(v)} books', 'ratio', 3)

FLR = _nl('floors', """
The Burj Khalifa|burj khalifa;163
Shanghai Tower;128
Lotte World Tower (Seoul)|lotte world tower|lotte tower;123
The Makkah Clock Royal Tower|abraj al bait|makkah clock tower|mecca clock tower;120
Merdeka 118 (Kuala Lumpur)|merdeka 118|merdeka;118
The original Twin Towers|twin towers|original world trade center;110
The Willis (Sears) Tower|willis tower|sears tower;108
The Empire State Building|empire state building|empire state;102
Taipei 101;101
The John Hancock Center (Chicago)|john hancock center|hancock tower|hancock;100
Central Park Tower;98
One World Trade Center|one world trade center|freedom tower|world trade center;94
Stark Tower (Avengers Tower)|stark tower|avengers tower;93
The Petronas Towers|petronas towers|petronas;88
432 Park Avenue|432 park;85
The Chrysler Building|chrysler building|chrysler;77
The U.S. Bank Tower (Los Angeles)|us bank tower;73
Salesforce Tower (San Francisco)|salesforce tower;61
Trump Tower (New York)|trump tower;58
The Transamerica Pyramid|transamerica pyramid|transamerica;48
Nakatomi Plaza (Fox Plaza, from "Die Hard")|nakatomi plaza|fox plaza|die hard;35
The James Monroe Building (Richmond)|james monroe building|monroe building;29
The Flatiron Building|flatiron building|flatiron;22
An Icon-class cruise ship (decks)|cruise ship|icon of the seas;20
The Tower of Terror|tower of terror;13
The Capitol Records Building|capitol records building|capitol records;13
The Titanic (decks)|titanic;9
The Leaning Tower of Pisa|leaning tower of pisa|pisa;8
The White House (counting two basements)|white house;6
The Pentagon (above ground)|pentagon;5
The Colosseum|colosseum;4
A brownstone|brownstone|townhouse;4
The Eiffel Tower (visitor levels)|eiffel tower;3
A ranch house|ranch house|ranch|house|bungalow;1
""", GEO, ['A general word (name one building)|building|skyscraper|tower|a building|hotel|office'])
for _t in (50, 100, 20, 5, 150):
    closest(f'Name a building (real or fictional) with closest to {_t} floors', GEO, 'k-floors', 'floors', _t, f'{_t} floors', FLR, lambda v: '1 floor' if v == 1 else f'{int(v)} floors', 'ratio', 3)

HPW = _nl('horsepower', """
Rimac Nevera|rimac|nevera;1914
Koenigsegg Jesko|koenigsegg|jesko;1600
An M1 Abrams tank|tank|abrams;1500
Bugatti Chiron|chiron|bugatti;1479
Lucid Air Sapphire|lucid|lucid air;1234
Dodge Demon 170|demon|dodge demon;1025
Tesla Model S Plaid|tesla|model s plaid|plaid|model s;1020
Bugatti Veyron|veyron;1001
A Formula 1 car|f1 car|formula 1|f1;1000
Hummer EV|hummer ev;1000
Lamborghini Aventador|lamborghini|aventador|lambo;769
Dodge Challenger Hellcat|hellcat|challenger|charger;717
A NASCAR Cup car|nascar;670
Dodge Viper|viper;645
McLaren F1|mclaren f1|mclaren;618
Tesla Cybertruck|cybertruck;600
Nissan GT-R|gtr|gt-r|nissan gtr;565
Chevy Corvette|corvette|vette;490
Ford Mustang GT|mustang|ford mustang;480
Ferrari F40|ferrari|f40;471
A semi truck|semi|semi truck|18 wheeler|big rig;450
Ford F-150|f150|f-150|pickup truck|truck;400
Porsche 911|porsche|911;388
Toyota Supra|supra;382
Chevy Tahoe|tahoe|suburban;355
Kia Carnival|carnival|kia carnival;287
Jeep Wrangler|jeep|wrangler;285
Honda Odyssey|odyssey|minivan;280
Subaru WRX|wrx|subaru;271
A school bus|school bus|bus;250
Volkswagen Golf GTI|gti|golf gti;241
Toyota Camry|camry;225
Toyota Prius|prius;194
Honda Accord|accord;192
Mazda Miata|miata;181
Toyota Corolla|corolla;169
Honda Civic|civic;150
Mini Cooper|mini|mini cooper;134
DeLorean|delorean;130
Fiat 500|fiat;101
A Harley-Davidson|harley|motorcycle|harley davidson;90
Smart car|smart car|smart;89
Yugo;55
Geo Metro|metro;55
A classic VW Beetle|beetle|vw beetle|vw bug|bug;40
A riding lawn mower|riding mower|lawn mower|lawnmower|tractor mower;20
Ford Model T|model t;20
A Vespa|vespa|scooter;12
A go-kart|go kart|go-kart|gokart;6.5
A golf cart|golf cart;4
A moped|moped;3
A horse (one, by definition)|horse;1
Ford Explorer;300
Ford Bronco;300
Toyota GR Corolla|gr corolla;300
Dodge Charger (the V6)|dodge charger|charger;300
Jeep Grand Cherokee|grand cherokee;293
Chrysler Pacifica|pacifica;287
Honda Pilot;285
Nissan Pathfinder;284
Honda Ridgeline;280
Toyota Tacoma|tacoma;278
Ford Ranger;270
Toyota Highlander;265
BMW 3 Series|bmw 330i;255
Toyota Sienna;245
Subaru BRZ|brz;228
Honda Civic Type R|civic type r;315
Volkswagen Golf R|golf r;315
Ford Mustang EcoBoost|mustang ecoboost;315
Chevy Camaro (the V6)|camaro|chevy camaro;335
Chevy Silverado|silverado;355
Toyota Tundra|tundra;389
Nissan Z;400
""", 'Cars', ['A general word (name one vehicle)|car|vehicle|truck engine|engine|suv|sports car'])
for _t in (300, 150, 700, 1000, 50):
    closest(f'Name a car or other vehicle with closest to {_t} horsepower', 'Cars', 'k-horsepower', 'horsepower', _t, f'{_t} horsepower', HPW, lambda v: f'about {v:,g} horsepower', 'ratio', 3)

NBR = _nl('stateneighbors', """
Tennessee;8
Missouri;8
Kentucky;7
Colorado;7
Arkansas;6
Idaho;6
Iowa;6
Nebraska;6
Oklahoma;6
Pennsylvania;6
South Dakota;6
Utah;6
Wyoming;6
Arizona;5
Georgia;5
Illinois;5
Massachusetts;5
Nevada;5
New Mexico;5
New York;5
Ohio;5
Virginia;5
West Virginia;5
Alabama;4
Indiana;4
Kansas;4
Maryland;4
Minnesota;4
Mississippi;4
Montana;4
North Carolina;4
Oregon;4
Texas;4
Wisconsin;4
California;3
Connecticut;3
Delaware;3
Louisiana;3
Michigan;3
New Hampshire;3
New Jersey;3
North Dakota;3
Vermont;3
Florida;2
Rhode Island;2
South Carolina;2
Washington;2
Maine;1
Alaska (none)|alaska;0.01
Hawaii (none)|hawaii;0.01
""", GEO, ['A general word (name one state)|state|a state'])
for _t in (3, 7, 5, 1, 8):
    closest(f'Name a US state that borders closest to {_t} other states', GEO, 'k-stateneighbors', 'stateneighbors', _t, f'{_t} states', NBR,
            lambda v: 'no other states' if v < 1 else ('1 other state' if v == 1 else f'{int(v)} other states'), 'abs', 4)
