# Batch 22 (26 Dec): Closest round 17. Each answer shows the figure used.
HRS = numlist('homeruns', """
Barry Bonds|bonds;762
Hank Aaron|aaron|hammerin hank;755
Babe Ruth|ruth|the babe;714
Albert Pujols|pujols;703
Alex Rodriguez|a rod|arod;696
Willie Mays|mays;660
Ken Griffey Jr.|griffey|ken griffey|junior;630
Jim Thome|thome;612
Sammy Sosa|sosa;609
Frank Robinson;586
Mark McGwire|mcgwire|big mac;583
Harmon Killebrew|killebrew;573
Rafael Palmeiro|palmeiro;569
Reggie Jackson|mr october;563
Manny Ramirez|manny;555
Mike Schmidt|schmidt;548
David Ortiz|big papi|ortiz;541
Mickey Mantle|mantle;536
Jimmie Foxx|foxx;534
Ted Williams;521
Frank Thomas|big hurt;521
Willie McCovey|mccovey;521
Ernie Banks|banks;512
Eddie Mathews|mathews;512
Miguel Cabrera|miggy|cabrera;511
Mel Ott|ott;511
Gary Sheffield|sheffield;509
Eddie Murray;504
Lou Gehrig|gehrig;493
Fred McGriff|mcgriff|crime dog;493
Stan Musial|musial;475
Willie Stargell|stargell;475
Carlos Delgado|delgado;473
Chipper Jones|chipper;468
Dave Winfield|winfield;465
Nelson Cruz;464
Jose Canseco|canseco;462
Adam Dunn|dunn;462
Carl Yastrzemski|yaz|yastrzemski;452
Jeff Bagwell|bagwell;449
Vladimir Guerrero|vlad guerrero|vladimir guerrero sr;449
Dave Kingman|kingman;442
Jason Giambi|giambi;440
Andre Dawson|dawson;438
Carlos Beltrán|carlos beltran|beltran;435
Andruw Jones;434
Juan González|juan gonzalez;434
Cal Ripken Jr.|cal ripken|ripken;431
Mike Piazza|piazza;427
Billy Williams;426
Duke Snider|snider;407
Al Kaline|kaline;399
Dale Murphy;398
Joe Carter;396
Johnny Bench|bench;389
Jim Rice;382
Albert Belle|belle;381
Carlton Fisk|fisk;376
Gil Hodges|hodges;370
Ralph Kiner|kiner;369
Lance Berkman|berkman;366
Joe DiMaggio|dimaggio;361
Yogi Berra|berra;358
Derek Jeter|jeter;260
Kirby Puckett|puckett;207
Pete Rose;160
Bo Jackson;141
Jackie Robinson;141
Tony Gwynn|gwynn;135
Wade Boggs|boggs;118
Ty Cobb|cobb;117
Ichiro Suzuki|ichiro;117
Deion Sanders|deion;39
Ozzie Smith;28
Adrian Beltre|beltre;477
Paul Konerko|konerko;439
Edwin Encarnacion|encarnacion;424
Darrell Evans;414
Alfonso Soriano|soriano;412
Mark Teixeira|teixeira;409
Graig Nettles|nettles;390
Aramis Ramirez;386
Dwight Evans;385
Harold Baines|baines;384
Larry Walker;383
Ryan Howard;382
Tony Perez;379
Orlando Cepeda|cepeda;379
Matt Williams;378
Norm Cash;377
Todd Helton|helton;369
Joey Votto|votto;356
Ryan Braun|braun;352
Darryl Strawberry|strawberry;335
Prince Fielder;319
Cecil Fielder;319
George Brett|brett;317
Don Mattingly|mattingly;222
David Wright;242
Chase Utley|utley;259
""", SP)
for _t in (500, 300, 700, 400, 600):
    closest(f'Name a retired baseball player who hit closest to {_t} career home runs', SP, 'k-homeruns', 'homeruns', _t, f'{_t} HR', HRS, lambda v: f'{int(v)} HR', 'abs', 300)
SPC = numlist('spaceyear', """
Apollo 11 (first Moon landing)|apollo 11|moon landing|first moon landing;1969
Sputnik|sputnik 1;1957
Apollo 13;1970
Space Shuttle Challenger disaster|challenger|challenger disaster;1986
Hubble Space Telescope|hubble;1990
International Space Station (first piece)|international space station|iss|space station;1998
Voyager 1|voyager|voyager 2;1977
James Webb Space Telescope|james webb|webb telescope|jwst;2021
Yuri Gagarin's flight (first human in space)|yuri gagarin|gagarin|vostok 1|first man in space;1961
John Glenn orbits Earth|john glenn|friendship 7|glenn;1962
Alan Shepard's flight (first American in space)|alan shepard|shepard|freedom 7;1961
Apollo 8 (first crew around the Moon)|apollo 8;1968
Apollo 17 (last Moon landing)|apollo 17|last moon landing;1972
Apollo 1 fire|apollo 1;1967
Skylab;1973
Apollo-Soyuz|apollo soyuz;1975
Viking 1 lands on Mars|viking|viking 1;1976
First Space Shuttle launch (Columbia)|first space shuttle|space shuttle|columbia|sts 1|first shuttle launch;1981
Sally Ride's flight (first American woman in space)|sally ride;1983
Mir space station|mir;1986
Space Shuttle Columbia disaster|columbia disaster;2003
Mars Pathfinder (Sojourner rover)|mars pathfinder|pathfinder|sojourner;1997
Spirit and Opportunity rovers|spirit|opportunity|spirit and opportunity|mars rovers;2004
Curiosity rover lands on Mars|curiosity|curiosity rover;2012
Perseverance rover lands on Mars|perseverance|perseverance rover|ingenuity;2021
New Horizons flies past Pluto|new horizons|pluto flyby;2015
Cassini reaches Saturn|cassini;2004
Last Space Shuttle flight (Atlantis)|last space shuttle|last shuttle flight|atlantis|end of the shuttle program;2011
SpaceShipOne (first private spaceflight)|spaceshipone|spaceship one;2004
First Falcon 9 launch|falcon 9;2010
First SpaceX rocket landing|spacex landing|falcon 9 landing|first rocket landing;2015
Falcon Heavy (Tesla Roadster in space)|falcon heavy|tesla in space|starman;2018
SpaceX Crew Dragon's first astronauts|crew dragon|spacex crew dragon|demo 2|first spacex astronauts|spacex;2020
Bezos and Branson fly to space|blue origin|new shepard|jeff bezos|virgin galactic|richard branson|william shatner;2021
Inspiration4 (first all-civilian orbit)|inspiration4|inspiration 4;2021
Artemis I|artemis 1|artemis;2022
First Starship launch|starship;2023
Chandrayaan-3 lands on the Moon|chandrayaan 3|chandrayaan|india moon landing;2023
Laika the dog in orbit|laika|sputnik 2;1957
Explorer 1 (first US satellite)|explorer 1;1958
Telstar (first TV satellite)|telstar;1962
Valentina Tereshkova (first woman in space)|valentina tereshkova|tereshkova|first woman in space;1963
First spacewalk (Alexei Leonov)|first spacewalk|leonov|alexei leonov;1965
Mariner 4 (first Mars flyby)|mariner 4|mariner;1965
Pioneer 10;1972
Galileo launches to Jupiter|galileo;1989
Kepler space telescope|kepler;2009
Juno reaches Jupiter|juno;2016
Parker Solar Probe|parker solar probe|parker;2018
DART hits an asteroid|dart;2022
Chang'e 4 (far side of the Moon)|change 4|china far side of the moon;2019
Tiangong space station|tiangong|chinese space station;2021
First GPS satellite|gps|gps satellite;1978
Dennis Tito (first space tourist)|dennis tito|first space tourist;2001
Polaris Dawn (first private spacewalk)|polaris dawn;2024
Europa Clipper launch|europa clipper;2024
Luna 2 (first probe to hit the Moon)|luna 2;1959
Salyut 1 (first space station)|salyut|salyut 1;1971
""", SCI)
for _t in (1980, 2000, 1965, 2015, 1990):
    closest(f'Name a space mission or milestone from closest to {_t}', SCI, 'k-spaceyear', 'spaceyear', _t, str(_t), SPC, lambda v: f'{int(v)}', 'abs', 40)
GAL = numlist('gallons', """
Bathtub|bath tub|tub|bath;40
Car gas tank|gas tank|car tank|car;14
Milk jug|gallon of milk|milk;1
Hot tub|jacuzzi|spa;400
Backyard swimming pool|swimming pool|pool|in ground pool|inground pool;18000
Olympic swimming pool|olympic pool|olympic size pool;660000
Water heater|hot water heater|hot water tank;50
Beer keg|keg|half barrel;15.5
Oil barrel|barrel of oil|barrel;42
55-gallon drum|55 gallon drum|drum|rain barrel|oil drum;55
Wine barrel|whiskey barrel|bourbon barrel;53
Office water cooler jug|water cooler jug|water cooler|water jug|5 gallon jug;5
Gas can|jerry can|gas canister;5
Bucket|5 gallon bucket|pail|home depot bucket;5
Kiddie pool|baby pool|plastic kiddie pool;50
Pickup truck gas tank|truck gas tank|f 150 gas tank|pickup truck|truck tank;26
Semi truck fuel tanks|semi truck|18 wheeler|semi|big rig;250
Motorcycle gas tank|motorcycle|motorcycle tank;4
Toilet flush|toilet|toilet tank|flush;1.6
Washing machine load|washing machine|load of laundry|washer;20
Dishwasher cycle|dishwasher;4
10-gallon fish tank|fish tank|aquarium|10 gallon tank;10
Fire engine water tank|fire truck|fire engine;500
Gasoline tanker truck|tanker truck|gas tanker|fuel truck|tanker;9000
Town water tower|water tower;1000000
Boeing 747 fuel tanks|747|boeing 747|jumbo jet|airplane|plane;57000
Boeing 737 fuel tanks|737|boeing 737;6875
Septic tank;1000
Home heating oil tank|oil tank|heating oil tank;275
Propane grill tank|propane tank|grill tank;4.7
Above-ground pool|above ground pool;7500
Human stomach|stomach;1
Blood in the human body|blood|human blood;1.3
Cooler (48-quart)|cooler|ice chest;12
Large trash can (kitchen)|trash can|kitchen trash can|garbage can;13
Curbside trash cart|trash cart|outdoor trash can|wheelie bin|dumpster cart;96
Gatorade sideline cooler|gatorade cooler|gatorade jug|water jug cooler;10
Stock pot|soup pot|large pot|pot;3
Punch bowl;2
Slow cooker|crock pot|crockpot;1.5
Instant Pot|pressure cooker;1.5
Backpack sprayer|garden sprayer;4
Watering can;2
Wheelbarrow;45
Cement mixer truck|cement truck|concrete truck;2000
Georgia Aquarium's big tank|georgia aquarium|aquarium tank|whale shark tank;6300000
Great Molasses Flood tank|molasses flood|boston molasses flood;2300000
Space Shuttle external tank|space shuttle|external tank|shuttle fuel tank;535000
Water truck|water tanker;4000
RV fresh water tank|rv water tank|rv|camper;60
Car windshield washer tank|washer fluid|windshield washer fluid;1
Car radiator|radiator|coolant;3
Car engine oil|engine oil|oil change|motor oil;1.25
Riding mower gas tank|lawn mower|riding mower|mower gas tank;3
Chainsaw or weed eater tank|chainsaw|weed eater|leaf blower;0.15
Zamboni water tank|zamboni;200
Baptismal pool|baptistry|baptismal;700
Dunk tank;500
Horse trough|stock tank|water trough|cattle trough;150
Camel's big drink|camel;30
Cow's daily milk|cow|dairy cow;8
""", MIX)
for _t, _s in ((50, '50'), (5, '5'), (500, '500'), (15, '15'), (5000, '5,000')):
    closest(f'Name something that holds closest to {_s} gallons', MIX, 'k-gallons', 'gallons', _t, f'{_s} gal', GAL,
            lambda v: 'about ' + (f'{v:,.0f}' if v >= 20 else ('%g' % v)) + ' gal', 'ratio', 6)
def _reign(v):
    if v >= 1: return ('%g' % v) + (' year' if v == 1 else ' years')
    d = round(v * 365); return str(d) + ' days'
RGN = numlist('reign', """
Queen Elizabeth II|queen elizabeth|elizabeth ii|the queen;70
Queen Victoria|victoria;63
Henry VIII|henry the eighth|king henry viii|henry 8;38
Louis XIV|louis 14|sun king|king louis xiv;72
King George III|george iii|king george|george 3;59
Elizabeth I|queen elizabeth i;44
Napoleon (as emperor)|napoleon|napoleon bonaparte;10
Cleopatra;21
King Tut|tutankhamun|tut;9
Edward VIII (abdicated)|edward viii|edward 8|king edward viii;0.893
Lady Jane Grey (the Nine Days' Queen)|lady jane grey|jane grey;0.025
George VI|king george vi|george 6;15
George V|king george v;25
Edward VII|king edward vii;9
William the Conqueror;21
Richard the Lionheart|richard i|richard the lionhearted;10
King John|john;17
Richard III|richard 3;2
Charles I|king charles i;24
Charles II|king charles ii;25
Bloody Mary (Mary I)|mary i|bloody mary|queen mary;5
Queen Anne|anne;12
Louis XVI|louis 16|king louis xvi;18
Louis XV|louis 15;59
Catherine the Great|catherine ii;34
Peter the Great|peter i;43
Tsar Nicholas II|nicholas ii|czar nicholas;23
Ivan the Terrible|ivan iv;37
Ramses II|ramses|ramesses ii|ramses the great;66
Augustus|augustus caesar|octavian;41
Nero;14
Caligula;4
Julius Caesar (as dictator)|julius caesar|caesar;5
Charlemagne;46
Suleiman the Magnificent|suleiman;46
Emperor Hirohito|hirohito;62
Emperor Akihito|akihito;30
Franz Joseph of Austria|franz joseph|franz josef;68
Kaiser Wilhelm II|kaiser wilhelm|wilhelm ii;30
Queen Margrethe II of Denmark|queen margrethe|margrethe;52
King Bhumibol of Thailand|bhumibol|king of thailand|rama ix;70
Pope John Paul II|john paul ii;26
Pope Francis|francis;12
Pope Benedict XVI|benedict xvi|pope benedict;8
Fidel Castro|castro;49
Joseph Stalin|stalin;29
Adolf Hitler|hitler;12
Mao Zedong|mao|chairman mao;27
Saddam Hussein|saddam;24
Kim Jong Il;17
Kim Il Sung;46
Muammar Gaddafi|gaddafi;42
Franklin D. Roosevelt (as president)|fdr|franklin roosevelt|roosevelt;12
George Washington (as president)|george washington|washington;8
Genghis Khan;21
Alexander the Great|alexander;13
Montezuma II|montezuma|moctezuma;18
Henry V|king henry v;9
Edward III;50
Henry III;56
James I (King James)|james i|king james;22
George II;33
George IV;10
William IV;7
Queen Liliuokalani of Hawaii|liliuokalani;2
Kublai Khan;34
Emperor Kangxi|kangxi;61
Sobhuza II of Swaziland|sobhuza ii|sobhuza;82
Henry VII;24
Ho Chi Minh;24
Tito (as president of Yugoslavia)|tito|josip broz tito;27
Tiberius;23
Hadrian;21
Ferdinand Marcos|marcos;21
Edward IV;21
Marcus Aurelius;19
Trajan;19
Leonid Brezhnev|brezhnev;18
Napoleon III;18
Augusto Pinochet|pinochet;17
Constantine the Great|constantine;31
Louis XIII;33
Edward I (Longshanks)|edward i|longshanks;35
Henry II;35
Akbar the Great|akbar;49
Queen Wilhelmina of the Netherlands|wilhelmina;58
Haile Selassie|selassie;44
Shah of Iran (Mohammad Reza Pahlavi)|shah of iran|the shah;37
King Hussein of Jordan|king hussein;46
Juan Carlos of Spain|juan carlos;38
Francisco Franco|franco;36
Benito Mussolini|mussolini;21
Margaret Thatcher (as prime minister)|margaret thatcher|thatcher;11
Winston Churchill (as prime minister, both terms)|winston churchill|churchill;9
Angela Merkel (as chancellor)|angela merkel|merkel;16
Robert Mugabe|mugabe;37
Hosni Mubarak|mubarak;30
William Henry Harrison (as president)|william henry harrison;0.085
""", MIX)
for _t in (25, 50, 10, 65, 40):
    closest(f'Name a monarch or ruler who reigned closest to {_t} years', 'History', 'k-reign', 'reign', _t, f'{_t} years', RGN, _reign, 'abs', 30)
KID = numlist('famkids', """
The Brady Bunch|brady bunch|bradys|the bradys;6
The Simpsons|simpsons|homer and marge;3
The Kardashian-Jenners (Kris Jenner's kids)|kardashians|kris jenner|the kardashians|kardashian jenner;6
The Duggars|duggars|19 kids and counting|duggar;19
The Weasleys (Harry Potter)|weasleys|weasley|the weasleys;7
The von Trapps (The Sound of Music)|von trapp|von trapps|sound of music;7
The Tanners (Full House)|full house|tanners|danny tanner;3
The Griffins (Family Guy)|family guy|griffins|peter griffin;3
The McCallisters (Home Alone)|home alone|mccallisters|mccallister;5
Cheaper by the Dozen|cheaper by the dozen|the bakers|bakers;12
The Huxtables (The Cosby Show)|huxtables|cosby show|the cosby show;5
The Dunphys (Modern Family)|dunphys|modern family|phil and claire;3
The Waltons|waltons;7
The Partridge Family|partridge family|partridges;5
Jon & Kate Plus 8|jon and kate plus 8|kate plus 8|gosselins;8
Eight Is Enough|eight is enough;8
Octomom (Nadya Suleman)|octomom|nadya suleman;14
The Loud House|loud house|louds;11
The Bridgertons|bridgerton|bridgertons;8
The March sisters (Little Women)|little women|march sisters|the marches;4
The Bennets (Pride and Prejudice)|bennets|pride and prejudice|bennet sisters;5
The Starks (Game of Thrones)|starks|ned stark|game of thrones|house stark;5
The Corleones (The Godfather)|corleones|godfather|the godfather|corleone;4
The Incredibles|incredibles|the parrs;3
The Belchers (Bob's Burgers)|belchers|bobs burgers;3
The Banks family (Fresh Prince)|fresh prince|banks family|the banks;4
The Conners (Roseanne)|roseanne|conners|the conners;4
The Winslows (Family Matters)|family matters|winslows;3
The Taylors (Home Improvement)|home improvement|taylors|tim taylor;3
Malcolm in the Middle|malcolm in the middle|wilkersons;5
The Camdens (7th Heaven)|7th heaven|seventh heaven|camdens;7
The Gallaghers (Shameless)|shameless|gallaghers|gallagher;6
The Pevensies (Narnia)|narnia|pevensies|pevensie;4
The Baudelaires (A Series of Unfortunate Events)|baudelaires|series of unfortunate events|unfortunate events;3
The Darlings (Peter Pan)|peter pan|darlings|darling family;3
The Addams Family|addams family|addams;2
The Jetsons|jetsons;2
The Flintstones|flintstones;1
The Griswolds (Vacation)|griswolds|vacation|christmas vacation|national lampoons vacation;2
The Bundys (Married... with Children)|married with children|bundys|al bundy;2
The Pritchetts (Jay's kids)|pritchetts|jay pritchett;3
The Seavers (Growing Pains)|growing pains|seavers;4
The Keatons (Family Ties)|family ties|keatons;4
The Cleavers (Leave It to Beaver)|leave it to beaver|cleavers;2
The Cunninghams (Happy Days)|happy days|cunninghams;3
The Ingalls (Little House on the Prairie)|little house on the prairie|ingalls|little house;5
The Heffleys (Diary of a Wimpy Kid)|diary of a wimpy kid|heffleys|wimpy kid;3
The Pickles (Rugrats)|rugrats|pickles;2
The Hecks (The Middle)|the middle|hecks;3
The Johnsons (Black-ish)|black ish|blackish|johnsons;5
The Bravermans (Parenthood)|parenthood|bravermans;4
The Roys (Succession)|succession|roys|logan roy;4
The Sopranos|sopranos|tony soprano;2
The Whites (Breaking Bad)|breaking bad|walter white|whites;2
The Hills (King of the Hill)|king of the hill|hank hill;1
The Osmonds|osmonds|osmond family;9
Queen Victoria and Prince Albert|queen victoria|victoria and albert;9
Queen Elizabeth II and Prince Philip|queen elizabeth|royal family|the queen|elizabeth and philip;4
Prince William and Kate|william and kate|prince william|kate middleton;3
Prince Harry and Meghan|harry and meghan|prince harry|meghan markle;2
Joseph and Rose Kennedy|the kennedys|kennedys|kennedy family|joe and rose kennedy;9
Brad Pitt and Angelina Jolie|brangelina|brad and angelina|angelina jolie|jolie pitt;6
Kim Kardashian and Kanye West|kim and kanye|kim kardashian|kanye|kim k;4
Beyoncé and Jay-Z|beyonce and jay z|beyonce|jay z|the carters;3
Chip and Joanna Gaines|chip and joanna|gaines|fixer upper;5
The Mannings (Archie's sons)|mannings|archie manning|manning family;3
The Kelces|kelces|kelce brothers|kelce;2
Mrs. Doubtfire's family (the Hillards)|mrs doubtfire|hillards;3
The Tenenbaums|royal tenenbaums|tenenbaums;3
The Parkers (A Christmas Story)|a christmas story|christmas story|ralphie;2
Yours, Mine and Ours|yours mine and ours;18
""", POP)
for _t in (5, 3, 8, 12, 2):
    closest(f'Name a famous family (TV, movie, book or real) with closest to {_t} kids', POP, 'k-famkids', 'famkids', _t, f'{_t} kids', KID,
            lambda v: f'{int(v)} kid' + ('' if int(v) == 1 else 's'), 'abs', 5)
FDY = numlist('foodyear', """
Big Mac;1967
Coca-Cola|coke|coca cola;1886
Oreo|oreos;1912
Chicken McNuggets|mcnuggets|chicken nuggets|nuggets;1983
Happy Meal;1979
Pumpkin Spice Latte|psl;2003
Twinkie|twinkies;1930
Doritos;1966
Pepsi;1898
M&M's|m and ms|m&ms;1941
Snickers;1930
Whopper;1957
Egg McMuffin;1972
Pop-Tarts|pop tarts|pop tart;1964
Gatorade;1965
Red Bull;1987
Hershey bar|hersheys|hershey's bar|hershey;1900
Reese's Peanut Butter Cups|reeses|reese's|reeses cups;1928
Kit Kat|kitkat;1935
Skittles;1974
Cheerios;1941
Corn Flakes|kelloggs corn flakes;1894
Dr Pepper;1885
Mountain Dew;1940
Sprite;1961
Diet Coke;1982
Kool-Aid|kool aid;1927
Jell-O|jello;1897
Spam;1937
Kraft Macaroni & Cheese|kraft mac and cheese|mac and cheese|kraft dinner;1937
Heinz ketchup|ketchup|heinz;1876
Tabasco;1868
Sriracha (the rooster bottle)|sriracha;1980
Nutella;1964
Pringles;1968
Cheetos;1948
Lay's potato chips|lays|lay's;1932
Goldfish crackers|goldfish;1962
Ritz crackers|ritz;1934
Ben & Jerry's|ben and jerrys;1978
Häagen-Dazs|haagen dazs;1960
Dippin' Dots|dippin dots;1988
Hot Pockets|hot pocket;1983
Lunchables;1988
Frappuccino;1995
Filet-O-Fish|filet o fish;1962
McRib;1981
Chick-fil-A chicken sandwich|chick fil a sandwich|chick fil a;1964
Wendy's Frosty|frosty;1969
Baconator;2007
Crunchwrap Supreme|crunchwrap;2005
Doritos Locos Tacos|doritos locos taco;2012
Popeyes chicken sandwich;2019
Slurpee;1966
Tang;1957
Capri Sun;1969
Cronut;2013
Impossible Burger|impossible whopper|beyond burger;2016
White Claw;2016
Bud Light;1982
Guinness;1759
Hershey's Kisses|hershey kisses|kisses;1907
Tootsie Roll;1896
Life Savers|lifesavers;1912
PEZ;1927
Fruit Roll-Ups|fruit roll ups|fruit roll up;1983
Gushers;1991
Dunkaroos;1990
Uncrustables;1995
Go-Gurt|gogurt;1999
Girl Scout Cookies|girl scout cookies|thin mints;1917
Wonder Bread;1921
Velveeta;1918
Cracker Jack;1896
Animal Crackers (Barnum's)|animal crackers;1902
Fig Newtons|fig newton;1891
Graham crackers;1829
Milky Way;1923
3 Musketeers|three musketeers;1932
Butterfinger;1923
Baby Ruth;1921
Starburst;1960
Jelly Belly jelly beans|jelly belly;1976
Sour Patch Kids;1985
Nerds;1983
Airheads;1985
Ring Pop;1979
Fanta;1940
7UP|7 up|seven up;1929
Sunkist soda|sunkist;1979
Monster Energy|monster;2002
Vitaminwater|vitamin water;2000
LaCroix|la croix;1981
Lean Cuisine;1981
Eggo waffles|eggo|eggos;1953
Cool Whip;1966
Miracle Whip;1933
Bisquick;1931
Rice Krispies;1928
Froot Loops|fruit loops;1963
Lucky Charms;1964
Cap'n Crunch|capn crunch|captain crunch;1963
Cinnamon Toast Crunch;1984
Honey Nut Cheerios;1979
Stove Top stuffing|stove top;1972
Hamburger Helper;1971
Cup Noodles|cup o noodles|cup of noodles;1971
SpaghettiOs|spaghetti os;1965
Totino's Pizza Rolls|pizza rolls;1968
Bagel Bites;1985
DiGiorno;1995
""", FOOD)
for _t in (1950, 1980, 1900, 2000, 1965):
    closest(f'Name a famous food, drink or menu item first sold closest to {_t}', FOOD, 'k-foodyear', 'foodyear', _t, str(_t), FDY, lambda v: f'{int(v)}', 'abs', 60)
QKE = numlist('quake', """
San Francisco, 1906|san francisco 1906|san francisco|1906 san francisco earthquake|san francisco earthquake;7.9
Virginia, 2011 (cracked the Washington Monument)|virginia 2011|virginia|virginia earthquake|mineral virginia|dc earthquake|washington dc;5.8
Japan, 2011 (Tohoku and the tsunami)|japan 2011|japan|tohoku|fukushima|japan tsunami;9.1
Haiti, 2010|haiti|haiti earthquake;7.0
Indian Ocean, 2004 (the Boxing Day tsunami)|indian ocean|2004 tsunami|boxing day tsunami|sumatra|indonesia|thailand tsunami|tsunami;9.1
Chile, 1960 (the strongest ever recorded)|chile|chile 1960|valdivia|strongest earthquake;9.5
Alaska, 1964 (Good Friday)|alaska|alaska 1964|good friday earthquake|anchorage 1964;9.2
Loma Prieta, 1989 (the World Series quake)|loma prieta|world series earthquake|1989 san francisco|bay area 1989|san francisco 1989;6.9
Northridge, 1994|northridge|los angeles 1994|los angeles|la earthquake;6.7
Turkey and Syria, 2023|turkey|turkey 2023|turkey syria|syria;7.8
Nepal, 2015|nepal|kathmandu;7.8
Mexico City, 1985|mexico city|mexico 1985|mexico;8.0
Christchurch, New Zealand, 2011|christchurch|new zealand;6.2
Kobe, Japan, 1995|kobe;6.9
Lisbon, 1755|lisbon|portugal;8.5
New Madrid, Missouri, 1811|new madrid|missouri;7.5
Charleston, South Carolina, 1886|charleston|south carolina;7.0
Sichuan, China, 2008|sichuan|china 2008|china;7.9
Anchorage, 2018|anchorage|anchorage 2018;7.1
Ridgecrest, California, 2019|ridgecrest;7.1
Napa, California, 2014|napa|napa valley;6.0
Morocco, 2023|morocco|marrakesh;6.8
Kamchatka, Russia, 2025|kamchatka|russia 2025|russia;8.8
Myanmar, 2025|myanmar|burma;7.7
Ecuador, 2016|ecuador;7.8
L'Aquila, Italy, 2009|laquila|italy;6.3
Great Kanto, Japan, 1923|great kanto|kanto|tokyo 1923|tokyo;7.9
Peru, 1970|peru;7.9
Izmit, Turkey, 1999|izmit;7.6
Gujarat, India, 2001|gujarat|india;7.7
New Jersey, 2024 (felt in New York City)|new jersey|new jersey 2024|new york 2024|new york|nyc;4.8
Sparta, North Carolina, 2020|sparta|north carolina;5.1
Taiwan, 2024|taiwan|hualien;7.4
Noto, Japan, 2024|noto;7.5
Puebla, Mexico, 2017|puebla|mexico 2017;7.1
Kaikoura, New Zealand, 2016|kaikoura;7.8
Sumatra, 2005|sumatra 2005|nias;8.6
Kashmir, 2005|kashmir|pakistan;7.6
Tangshan, China, 1976|tangshan;7.6
Armenia, 1988|armenia;6.8
Guatemala, 1976|guatemala;7.5
Chile, 2010|chile 2010;8.8
Oklahoma, 2016 (Pawnee)|oklahoma|pawnee;5.8
Nisqually (Seattle), 2001|seattle|nisqually;6.8
Hawaii, 2018|hawaii;6.9
Puerto Rico, 2020|puerto rico;6.4
San Fernando (Sylmar), 1971|san fernando|sylmar;6.6
Long Beach, California, 1933|long beach;6.4
Fort Tejon, California, 1857|fort tejon;7.9
Cascadia, 1700|cascadia;9.0
""", SCI)
for _t in (7.0, 9.0, 6.0, 8.0, 5.0):
    closest(f'Name a famous earthquake (place and year) closest to magnitude {_t:.1f}', 'Geography', 'k-quake', 'quake', _t, f'magnitude {_t:.1f}', QKE,
            lambda v: f'magnitude {v:.1f}', 'abs', 2.5)
PCT = numlist('percent', """
2% milk|2 percent milk|two percent milk|reduced fat milk;2
Tip at a restaurant|tip|tipping|standard tip|restaurant tip;20
Water covering the Earth|earth water|earth covered in water|water on earth|oceans|earths surface water;71
Water in the human body|human body water|body water|water in body|human body;60
Oxygen in the air|oxygen|oxygen in air;21
Nitrogen in the air|nitrogen;78
Alcohol in vodka|vodka|whiskey|liquor|80 proof;40
Alcohol in beer|beer;5
Alcohol in wine|wine;12
Whole milk fat|whole milk;3.25
1% milk|one percent milk|1 percent milk|low fat milk;1
Skim milk|fat free milk|nonfat milk;0
Heavy cream fat|heavy cream|heavy whipping cream;36
Half-and-half fat|half and half;12
Dark chocolate cacao|dark chocolate;70
Rubbing alcohol|isopropyl alcohol;70
Hand sanitizer kills germs (the claim)|hand sanitizer|purell|lysol|99.9|kills germs;99.9
Ivory soap purity (the slogan)|ivory soap|ivory;99.44
Passing grade (a D-)|passing grade|d minus|pass;60
An A grade|a grade|an a|grade a;90
Coin flip landing heads|coin flip|coin toss|heads|heads or tails|flip a coin;50
Left-handed people|left handed|lefties|left handed people;10
DNA humans share with chimps|chimp dna|chimpanzee dna|dna with chimps|chimps;98.8
DNA humans share with bananas|banana dna|bananas|banana;60
Salt in seawater|seawater|sea water|ocean salt|salt water;3.5
Saline solution|saline;0.9
14-karat gold|14k gold|14 karat gold|14k;58.3
18-karat gold|18k gold|18 karat gold|18k;75
24-karat gold|24k gold|24 karat|pure gold|24k;99.9
Sterling silver|silver;92.5
Home down payment (the standard)|down payment|mortgage down payment|house down payment;20
Real estate agent commission|realtor commission|real estate commission|agent commission|realtor fee;6
Top federal income tax bracket|top tax bracket|highest tax bracket|income tax;37
Social Security payroll tax|social security tax|social security|fica;6.2
Virginia sales tax (state and local)|virginia sales tax|sales tax;5.3
Senate votes to end a filibuster|filibuster|cloture|senate filibuster;60
Votes to override a veto|veto override|override a veto|two thirds majority|supermajority|two thirds;67
A simple majority|majority|simple majority;51
The 80/20 rule (Pareto)|80 20 rule|pareto|pareto principle;80
Four out of five dentists|4 out of 5 dentists|dentists|four out of five dentists;80
Statistical confidence (the usual level)|confidence level|statistical significance|95 confidence|confidence interval;95
Phone low-battery warning|low battery|low battery warning|battery warning;20
Full battery|fully charged|100 percent battery|full charge;100
Giving 110 percent|110 percent|giving 110|110;110
The one percent (the richest)|the 1 percent|one percent|top 1 percent|the one percent;1
NBA free-throw average|free throw percentage|free throws|nba free throw;78
A .300 batting average|batting average|300 hitter|batting 300;30
Humidity in a rainforest|rainforest humidity|rainforest;88
Body fat on a bodybuilder at a contest|bodybuilder body fat|body fat;5
Brain's share of the body's energy|brain energy|brain;20
Blackjack house edge (basic strategy)|blackjack house edge|house edge|blackjack;0.5
Chance of rolling a six|rolling a six|roll a six|dice|rolling a 6;16.7
Half moon (first quarter) lit|half moon;50
Cocoa in milk chocolate|milk chocolate;30
Lean ground beef (the common pack)|ground beef|lean ground beef|80 20 ground beef|hamburger meat;80
Bleach (household strength)|bleach|clorox;6
Hydrogen peroxide (drugstore bottle)|hydrogen peroxide|peroxide;3
Vinegar acidity|vinegar|white vinegar;5
Everclear|grain alcohol|190 proof;95
Bacardi 151|151 rum|151;75.5
Light beer|bud light|light beer alcohol;4.2
Kombucha alcohol (store-bought)|kombucha;0.5
Nonalcoholic beer (the legal limit)|non alcoholic beer|na beer|nonalcoholic beer;0.5
Legal blood alcohol limit for driving|blood alcohol limit|bac|legal limit|dui limit|blood alcohol;0.08
""", MIX)
for _t in (30, 70, 5, 95, 50):
    closest(f'Name something known for a percentage (like 2% milk) closest to {_t} percent', MIX, 'k-percent', 'percent', _t, f'{_t}%', PCT,
            lambda v: ('about ' if v not in (0, 1, 2, 50, 100) else '') + ('%g' % v) + '%', 'abs', 40)
