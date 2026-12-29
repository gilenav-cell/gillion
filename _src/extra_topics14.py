# Batch 14 (26 Dec): Closest round 16. Figures are the standard published ones; each answer shows the figure used.
RTE = numlist('routes', """
Indianapolis 500|indy 500;500
Daytona 500;500
Route 66;2448
Appalachian Trail|the at;2198
Tour de France|the tour;2200
Iditarod;1000
Mille Miglia;1000
Yukon Quest;1000
Kentucky Derby;1.25
Great Wall of China|great wall;13171
Blue Ridge Parkway;469
Skyline Drive;105
Interstate 95|i 95|i95;1908
Interstate 64|i 64|i64;953
Interstate 81|i 81|i81;855
Coca-Cola 600|coke 600|coca cola 600;600
Pacific Crest Trail|pct;2650
Oregon Trail;2170
Ironman triathlon|ironman;140.6
English Channel swim|english channel|channel swim;21
Grand Canyon, end to end|grand canyon;277
Camino de Santiago|the camino|camino;500
Pony Express route|pony express;1900
Belmont Stakes|belmont;1.5
24 Hours of Le Mans (winner's distance)|le mans|24 hours of le mans;3300
Baja 1000;1000
Dakar Rally|dakar;5000
Monaco Grand Prix|monaco;162
Pikes Peak Hill Climb|pikes peak;12.4
Race Across America|raam;3000
Overseas Highway to Key West|overseas highway|florida keys highway;113
Pacific Coast Highway|pch|highway 1;656
Alaska Highway|alcan;1387
Natchez Trace Parkway|natchez trace;444
Trans-Siberian Railway|trans siberian;5772
Transcontinental Railroad;1912
Lewis and Clark expedition (round trip)|lewis and clark;8000
Virginia Capital Trail|capital trail;52
Virginia Creeper Trail|creeper trail;34
Continental Divide Trail|cdt;3100
Inca Trail to Machu Picchu|inca trail;26
Tail of the Dragon;11
Las Vegas Strip|the strip;4.2
Going-to-the-Sun Road;50
Road to Hana|hana highway;64
Mount Washington Auto Road;7.6
Silk Road;4000
Santa Fe Trail;900
Nurburgring Nordschleife lap|nurburgring;12.9
One lap at Talladega|talladega;2.66
Ragnar relay|ragnar;200
Interstate 10|i 10|i10;2460
Interstate 90|i 90|i90;3020
Interstate 80|i 80|i80;2900
Interstate 40|i 40|i40;2556
Interstate 5|i 5|i5;1381
Interstate 75|i 75|i75;1786
Interstate 70|i 70|i70;2151
""", MIX)
for _t, _s in ((500, '500'), (2000, '2,000'), (100, '100'), (20, '20'), (1000, '1,000')):
    closest(f'Name a famous race, trail, road or route closest to {_s} miles long', MIX, 'k-routes', 'routes', _t, f'{_s} miles', RTE,
            lambda v: 'about ' + (f'{v:,.0f}' if v >= 100 else ('%.2f' % v).rstrip('0').rstrip('.')) + ' miles', 'ratio', 4)
FMV = numlist('finalsmvp', """
LeBron James|lebron;2012,2013,2016,2020
Michael Jordan|jordan|mj;1991,1992,1993,1996,1997,1998
Stephen Curry|steph curry|curry;2022
Kobe Bryant|kobe;2009,2010
Shaquille O'Neal|shaq;2000,2001,2002
Kevin Durant|durant|kd;2017,2018
Giannis Antetokounmpo|giannis;2021
Nikola Jokic|jokic;2023
Kawhi Leonard|kawhi;2014,2019
Tim Duncan|duncan;1999,2003,2005
Magic Johnson|magic;1980,1982,1987
Larry Bird|bird;1984,1986
Dirk Nowitzki|dirk;2011
Dwyane Wade|wade|d wade;2006
Shai Gilgeous-Alexander|sga|shai;2025
Jaylen Brown;2024
Hakeem Olajuwon|hakeem;1994,1995
Kareem Abdul-Jabbar|kareem;1971,1985
Paul Pierce|pierce;2008
Tony Parker;2007
Chauncey Billups|billups;2004
Andre Iguodala|iguodala;2015
Isiah Thomas;1990
Joe Dumars|dumars;1989
James Worthy|worthy;1988
Moses Malone;1983
Wilt Chamberlain|wilt;1972
Jerry West;1969
Bill Walton|walton;1977
Willis Reed;1970,1973
John Havlicek|havlicek;1974
Rick Barry;1975
Wes Unseld|unseld;1978
Dennis Johnson;1979
Cedric Maxwell;1981
Jo Jo White;1976
""", SP)
for _t in (2010, 1990, 2020, 1980):
    closest(f'Name an NBA Finals MVP from closest to {_t}', SP, 'k-finalsmvp', 'finalsmvp', _t, str(_t), FMV, lambda v: f'{int(v)}', 'abs', 20)
INV = numlist('invention', """
Telephone|phone;1876
Light bulb|lightbulb|incandescent light bulb;1879
Airplane|plane|aeroplane;1903
Automobile|car|gasoline car;1886
Printing press|gutenberg press;1440
Television|tv;1927
Radio;1895
World Wide Web|the web|www|internet;1989
Cell phone|mobile phone|cellphone;1973
iPhone|smartphone;2007
Steam engine (James Watt)|steam engine;1769
Cotton gin;1793
Telegraph;1837
Photography|photograph|camera;1826
Penicillin;1928
Microwave oven|microwave;1945
Atomic bomb|nuclear bomb|atom bomb;1945
Transistor;1947
Laser;1960
Credit card;1950
ATM|cash machine;1967
Zipper;1913
Velcro;1955
Dynamite;1867
Sewing machine;1846
Typewriter;1868
Bicycle;1817
Elevator (Otis safety elevator)|elevator;1852
Air conditioning|air conditioner|ac;1902
X-ray|x rays|xray;1895
Smallpox vaccine|vaccine|vaccination;1796
Polio vaccine;1955
Pacemaker;1958
Helicopter;1939
Jet engine;1939
Telescope;1608
Microscope;1590
Mercury thermometer|thermometer;1714
Piano;1700
Email|e mail;1971
3D printing|3d printer;1984
Compact disc|cd;1982
DVD;1995
Walkman|sony walkman;1979
VHS|vcr|videotape;1976
Phonograph|record player;1877
Ferris wheel;1893
Hot air balloon;1783
Parachute;1783
Steamboat (Robert Fulton)|steamboat;1807
Steam locomotive|locomotive|train;1804
Morse code;1838
Revolver (Samuel Colt)|revolver|colt revolver;1836
Barbed wire;1874
Blue jeans|jeans|levis;1873
Aspirin;1897
Insulin;1921
Anesthesia;1846
Stethoscope;1816
Braille;1824
Three-point seat belt|seat belt|seatbelt;1959
Windshield wiper|windshield wipers;1903
Ballpoint pen|pen;1938
Safety pin;1849
Band-Aid|bandaid|band aid;1920
Sliced bread;1928
Post-it Note|post it|post its|sticky notes;1980
Computer mouse|mouse;1964
Wi-Fi|wifi;1997
USB;1996
Digital camera;1975
LED;1962
Solar cell|solar panel;1954
Radar;1935
Nylon;1935
Teflon;1938
Plastic (Bakelite)|plastic|bakelite;1907
Tupperware;1946
Home refrigerator|refrigerator|fridge;1913
Vacuum cleaner|vacuum;1901
Dishwasher;1886
Pop-up toaster|toaster;1919
Paper clip|paperclip;1899
Basketball (the game)|basketball;1891
Crossword puzzle|crossword;1913
Rubik's Cube|rubiks cube;1974
LEGO brick|lego|legos;1958
Barbie;1959
Frisbee;1957
Hula Hoop;1958
Segway;2001
Bitcoin;2009
ChatGPT|chat gpt;2022
Kevlar;1965
Polaroid instant camera|polaroid|instant camera;1948
Pong (the first hit video game)|pong|video game|video games;1972
Artificial heart;1982
MRI scanner|mri;1977
Birth control pill|the pill;1960
""", MIX)
for _t in (1900, 1950, 1850, 1980, 1800):
    closest(f'Name a famous invention that dates from closest to {_t}', MIX, 'k-invention', 'invention', _t, str(_t), INV, lambda v: f'{int(v)}', 'abs', 60)
DBL = numlist('decibel', """
Whisper|whispering;30
Normal conversation|conversation|talking|people talking;60
Rock concert|concert;115
Jet engine at takeoff|jet engine|jet|airplane taking off|plane taking off;140
Gunshot|gun|gun shot;150
Fireworks|firework;150
Vacuum cleaner|vacuum;75
Lawn mower|lawnmower;90
Chainsaw;110
Thunder|thunderclap;120
Ambulance siren|siren|police siren|fire truck siren;120
Motorcycle;95
Hair dryer|blow dryer;85
Baby crying|crying baby|screaming baby;110
Car horn;110
Dog barking|dog bark|barking dog;90
Jackhammer;100
Subway train|subway|train;100
Leaf blower;100
Alarm clock;80
City traffic|traffic|heavy traffic;85
Blender;88
Dishwasher;55
Washing machine;70
Refrigerator hum|refrigerator|fridge;40
Library|quiet library;40
Rainfall|rain;50
Rustling leaves|leaves;20
Breathing|normal breathing;10
Pin drop|pin dropping;10
Ticking watch|watch ticking|clock ticking;20
Snoring|snore;50
Toilet flushing|toilet flush|toilet;75
Smoke alarm|smoke detector|fire alarm;85
Garbage disposal;80
Power drill|drill;95
Table saw|circular saw|saw;105
Nightclub|club;100
Headphones at full volume|headphones|earbuds|airpods;105
Referee's whistle|whistle|referee whistle;115
Vuvuzela;120
Loudest NFL crowd on record (Arrowhead)|arrowhead|stadium crowd|nfl crowd|crowd;142
Balloon popping|balloon pop|balloon;155
Space shuttle launch|rocket launch|shuttle launch|rocket;180
""", SCI)
for _t in (100, 60, 130, 80, 30):
    closest(f'Name a sound that is typically closest to {_t} decibels', SCI, 'k-decibel', 'decibel', _t, f'{_t} dB', DBL, lambda v: f'about {int(v)} dB', 'abs', 60)
HTS = numlist('halftime', """
Beyoncé|beyonce;2013,2016
Rihanna;2023
Kendrick Lamar|kendrick;2022,2025
Usher;2011,2024
Bad Bunny;2020,2026
Bruno Mars;2014,2016
Lady Gaga|gaga;2017
Katy Perry;2015
Justin Timberlake;2001,2004,2018
Janet Jackson;2004
Michael Jackson;1993
Prince;2007
Shakira;2020
Jennifer Lopez|j lo|jlo;2020
The Weeknd|weeknd;2021
Dr. Dre|dre;2022
Snoop Dogg|snoop;2022
Eminem;2022
Madonna;2012
Coldplay;2016
Maroon 5;2019
Bruce Springsteen|springsteen;2009
The Rolling Stones|rolling stones|stones;2006
Paul McCartney|mccartney;2005
U2;2002
The Who;2010
Tom Petty|tom petty and the heartbreakers;2008
The Black Eyed Peas|black eyed peas;2011
Mary J. Blige;2001,2022
50 Cent|fifty cent;2022
Aerosmith;2001
NSYNC|n sync;2001
Britney Spears|britney;2001
Nelly;2001,2004
Shania Twain;2003
No Doubt|gwen stefani;2003
Sting;2003
Christina Aguilera;2000
Phil Collins;2000
Enrique Iglesias;2000
Stevie Wonder;1999
Gloria Estefan;1992,1999
Boyz II Men;1998
Diana Ross;1996
New Kids on the Block|nkotb;1991
Red Hot Chili Peppers|chili peppers|rhcp;2014
Destiny's Child|destinys child;2013
SZA;2025
Missy Elliott;2015
Lenny Kravitz;2015
Travis Scott;2019
Nicki Minaj;2012
LMFAO;2012
Alicia Keys;2024
Ludacris;2024
Lil Jon;2024
Kid Rock;2004
P. Diddy|diddy|puff daddy;2004
Tony Bennett;1995
Patti LaBelle;1995
The Judds|judds;1994
Clint Black;1994
""", POP)
for _t in (2010, 2000, 2020, 1995, 2005):
    closest(f'Name a Super Bowl halftime show performer from closest to {_t}', POP, 'k-halftime', 'halftime', _t, str(_t), HTS, lambda v: f'{int(v)}', 'abs', 20)
PHN = numlist('phonenum', """
911 (emergency)|911|nine one one;911
411 (directory information)|411|information;411
311 (city services)|311;311
211 (community help line)|211;211
511 (traffic and road conditions)|511;511
611 (your phone company)|611;611
711 (relay service for the deaf)|711;711
811 (call before you dig)|811|call before you dig|miss utility;811
999 (emergency in the UK)|999;999
112 (emergency across Europe)|112;112
555 (the fake number prefix in movies)|555|555 numbers;555
800 (toll-free numbers)|1 800|800 numbers|toll free|800;800
888 (toll-free numbers)|888;888
900 (pay-per-call numbers)|900 numbers|1 900|900;900
*69 (call the last caller back)|star 69|69;69
*67 (hide your caller ID)|star 67|67;67
0 (the operator)|operator|0|zero;0
101 (non-emergency police in the UK)|101;101
111 (health advice line in the UK)|111;111
119 (emergency in Japan and South Korea)|119;119
110 (police in Germany and China)|110;110
""", MIX)
for _t in (500, 250, 750, 100):
    closest(f'Name a special short phone number (like 911) closest to {_t}', MIX, 'k-phonenum', 'phonenum', _t, str(_t), PHN, lambda v: f'{int(v)}', 'abs', 400)
WGT = numlist('weight', """
Bowling ball (heaviest allowed)|bowling ball;16
Gallon of milk|milk;8.6
Gallon of water|water;8.3
Newborn baby|baby|newborn;7.5
Bag of concrete|bag of cement|quikrete|concrete;80
Olympic barbell|barbell;45
A ton|ton;2000
Average American man|average man|man;200
Average American woman|average woman|woman;171
Average new car|car;4300
Elephant|african elephant;13000
Blue whale|whale;300000
Horse;1100
Thanksgiving turkey|turkey;16
Watermelon;20
Bag of ice;10
Bag of flour|flour;5
Bag of sugar|sugar;4
Sack of potatoes|bag of potatoes|potatoes;10
Stick of butter|butter;0.25
Dozen eggs|dozen large eggs|carton of eggs|eggs;1.5
Costco rotisserie chicken|rotisserie chicken|chicken;3
Case of beer (24 cans)|case of beer|24 pack;20
Full keg of beer|keg|keg of beer;160
5-gallon water jug|water jug|water cooler jug|5 gallon jug;42
Gallon of paint|paint can|can of paint|paint;11
Standard brick|brick;4.5
Cinder block|concrete block;35
Sheet of drywall (4x8, half inch)|drywall|sheet of drywall|sheetrock;57
Human brain|brain;3
Human head|head;11
Human heart|heart;0.7
A stone (British unit)|stone;14
Gold bar (Fort Knox size)|gold bar|bar of gold;27.5
Men's shot put|shot put;16
Curling stone;42
Kettlebell (one pood)|kettlebell;36
Bowling pin;3.5
Stanley Cup;34.5
Lombardi Trophy|super bowl trophy|vince lombardi trophy;7
Oscar statuette|oscar|academy award;8.5
Heisman Trophy|heisman;45
World Cup trophy|fifa world cup trophy;13.6
Emmy statuette|emmy;6.75
Liberty Bell;2080
Thor's hammer (Mjolnir)|thors hammer|mjolnir;42.3
Captain America's shield|captain americas shield|cap shield;12
Kentucky Derby jockey with saddle|jockey;126
Sumo wrestler (average)|sumo wrestler|sumo;330
NFL offensive lineman (average)|nfl lineman|offensive lineman|lineman;315
Bale of hay|hay bale;50
Concert grand piano|grand piano|piano;990
MacBook Air|macbook|laptop;2.7
Statue of Liberty;450000
Space Shuttle at liftoff|space shuttle;4500000
""", MIX)
for _t, _s in ((50, '50'), (10, '10'), (200, '200'), (2000, '2,000'), (5, '5')):
    closest(f'Name something that weighs closest to {_s} pounds', MIX, 'k-weight', 'weight', _t, f'{_s} lb', WGT,
            lambda v: 'about ' + (f'{v:,.0f}' if v >= 100 else ('%.2f' % v).rstrip('0').rstrip('.')) + ' lb', 'ratio', 4)
SPE = numlist('topspeed', """
Cheetah;70
Passenger jet|commercial jet|airplane|plane|jet|airliner;575
Usain Bolt at top speed|usain bolt|bolt|fastest human|sprinter;27.8
Speed of sound|sound|mach 1;767
Speed of light|light;670616629
Formula 1 car|f1|formula 1|f1 car|formula one;230
NASCAR at Daytona or Talladega|nascar|stock car;200
Bullet train|shinkansen|high speed train;200
Highway speed limit|interstate speed limit|speed limit|highway;70
School zone speed limit|school zone;25
Walking|walk|person walking;3
Jogging|jog|jogger;6
Thoroughbred racehorse|racehorse|horse|race horse;44
Golf cart;15
Electric scooter|e scooter|scooter;15
Fastest baseball pitch (Aroldis Chapman)|fastball|fastest pitch|baseball pitch|pitch;105.8
Fastest tennis serve|tennis serve|serve;163
Hockey slap shot (record)|slap shot|slapshot|hockey puck|puck;109
Pro golf ball off the tee|golf ball|golf drive;170
Skydiver in free fall|skydiver|terminal velocity|skydiving|free fall;120
Kingda Ka roller coaster|kingda ka|roller coaster;128
Peregrine falcon in a dive|peregrine falcon|falcon;240
International Space Station|iss|space station|space shuttle;17500
Concorde;1350
SR-71 Blackbird|sr 71|blackbird;2200
Rifle bullet|bullet;1800
IndyCar at Indianapolis|indycar|indy car|indy 500 car;235
Top Fuel dragster|dragster|drag racer|top fuel;335
Amtrak Acela|acela|amtrak;150
Titanic at full speed|titanic;26
Cruise ship;25
Land speed record|thrust ssc|fastest car;763
Bobsled|bobsleigh;90
Downhill skier|downhill skiing|skier;95
Tour de France sprint finish|cyclist sprinting|bike sprint|cyclist|bicycle|bike;45
Marathon world-record pace|marathon runner|marathon pace;13
Earth spinning at the equator|earth rotation|earths rotation;1037
Earth orbiting the Sun|earth orbit|earths orbit;67000
Tsunami in open ocean|tsunami;500
Avalanche;80
Raindrop|rain;20
Apollo spacecraft coming back from the Moon|apollo;24500
Voyager 1|voyager;38000
Snail;0.03
Sloth;0.15
Tortoise|turtle;0.2
Segway;12.5
Riding lawn mower|lawn mower;5
Zamboni;9
Escalator;1.1
Elevator in the Burj Khalifa|burj khalifa elevator|fast elevator|elevator;22
""", SCI)
for _t, _s in ((100, '100'), (30, '30'), (500, '500'), (200, '200'), (1000, '1,000')):
    closest(f'Name something whose top speed is closest to {_s} miles per hour', SCI, 'k-topspeed', 'topspeed', _t, f'{_s} mph', SPE,
            lambda v: 'about ' + (f'{v:,.0f}' if v >= 100 else ('%.2f' % v).rstrip('0').rstrip('.')) + ' mph', 'ratio', 5)
