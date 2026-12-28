# Batch 37 (26 Dec): Closest round 22. Each answer shows the figure used.
_RIV = [
 ('Nile', 4130, ''), ('Amazon', 4000, ''), ('Yangtze', 3917, ''), ('Yellow River', 3395, 'yellow|huang he'), ('Paraná', 3030, 'parana'), ('Congo', 2920, ''),
 ('Mekong', 2700, ''), ('Lena', 2700, ''), ('Niger', 2600, ''), ('Missouri', 2341, ''), ('Mississippi', 2340, ''), ('Volga', 2193, ''), ('Madeira', 2020, ''),
 ('Yukon', 1980, ''), ('Indus', 1980, ''), ('Rio Grande', 1896, ''), ('Brahmaputra', 1800, ''), ('Danube', 1770, ''), ('Euphrates', 1740, ''), ('Zambezi', 1600, ''),
 ('Ganges', 1560, ''), ('Murray', 1558, ''), ('Arkansas', 1469, ''), ('Colorado', 1450, ''), ('Orinoco', 1400, ''), ('Orange', 1400, ''), ('Dnieper', 1368, ''),
 ('Red River', 1360, 'red'), ('Irrawaddy', 1350, ''), ('Columbia', 1243, ''), ('Don', 1160, ''), ('Tigris', 1150, ''), ('Limpopo', 1087, ''), ('Mackenzie', 1080, ''),
 ('Snake', 1078, ''), ('Ohio', 981, ''), ('Magdalena', 949, ''), ('Pecos', 926, ''), ('Canadian', 906, ''), ('Blue Nile', 900, ''),
 ('Fraser', 854, ''), ('Brazos', 840, ''), ('Rhine', 765, ''), ('St. Lawrence', 744, 'saint lawrence'), ('Green', 730, ''), ('Yellowstone', 692, ''), ('Cumberland', 688, ''),
 ('Elbe', 680, ''), ('Tennessee', 652, ''), ('Vistula', 651, ''), ('Gila', 649, ''), ('Tagus', 626, ''), ('Loire', 625, ''), ('Ebro', 565, ''), ('Douro', 557, ''),
 ('Oder', 522, ''), ('Rhône', 505, 'rhone'), ('Wabash', 503, ''), ('Seine', 483, ''), ('Susquehanna', 444, ''), ('Chattahoochee', 430, ''), ('Wisconsin', 430, ''),
 ('Salmon', 425, ''), ('Roanoke', 410, ''), ('Connecticut', 406, ''), ('Potomac', 405, ''), ('Po', 405, ''), ('Sacramento', 400, ''), ('James', 348, ''),
 ('Allegheny', 325, ''), ('Hudson', 315, ''), ('Platte', 310, ''), ('St. Johns', 310, 'saint johns'), ('Savannah', 301, ''), ('Illinois', 273, ''),
 ('Kentucky', 260, ''), ('Tiber', 252, ''), ('Suwannee', 246, 'swanee'), ('Shannon', 224, ''), ('Severn', 220, ''), ('Thames', 215, ''), ('Rappahannock', 195, ''),
 ('Willamette', 187, ''), ('Kennebec', 170, ''), ('Appomattox', 157, ''), ('Jordan', 156, ''), ('Chicago River', 156, 'chicago'), ('Arno', 150, ''), ('Mohawk', 149, ''),
 ('Schuylkill', 135, ''), ('Monongahela', 130, ''), ('Merrimack', 117, ''), ('Clyde', 106, ''), ('Kanawha', 97, ''), ('Cuyahoga', 85, ''), ('Charles', 80, ''),
 ('Los Angeles River', 51, 'la river|los angeles'), ('Niagara', 36, ''), ('York', 34, ''), ('Detroit River', 28, 'detroit'), ('East River', 16, ''), ('Anacostia', 9, ''),
 ('São Francisco', 1811, 'sao francisco'), ('Ural', 1509, ''), ('Darling', 915, ''), ('Godavari', 910, ''), ('Yamuna', 855, ''), ('Dniester', 846, ''),
 ('Ottawa', 790, ''), ('Trinity', 710, ''), ('Cimarron', 698, ''), ('Ouachita', 605, ''), ('Des Moines', 525, ''), ('Yalu', 491, ''), ('Guadalquivir', 408, ''),
 ('San Joaquin', 366, ''), ('New River', 360, ''), ('Moselle', 339, 'mosel'), ('Main', 326, ''), ('Alabama', 318, ''), ('Neuse', 275, ''), ('Vltava', 267, 'moldau'),
 ('Klamath', 257, ''), ('Deschutes', 252, ''), ('Spree', 250, ''), ('Kwai', 236, 'khwae yai'), ('Pee Dee', 232, 'great pee dee'), ('Chao Phraya', 231, ''),
 ('Rogue', 215, ''), ('Yazoo', 188, ''), ('Trent', 185, ''), ('Genesee', 157, ''), ('Yarra', 150, ''), ('Housatonic', 149, ''), ('Kansas', 148, 'kaw'),
 ('Truckee', 121, ''), ('Patuxent', 115, ''), ('Russian', 115, ''), ('Spokane', 111, ''), ('Mattaponi', 103, ''), ('Pamunkey', 93, ''), ('Chickahominy', 87, ''),
 ('Liffey', 82, ''), ('Mersey', 70, ''), ('Rubicon', 50, ''), ('Neva', 46, ''), ('Rivanna', 42, ''), ('Delaware', '282,330', ''), ('Patapsco', 39, ''), ('Shenandoah (the main stem, below the forks)', 56, 'shenandoah'),
]
RVL = numlist('riverlen', "\n".join(
    _d + ''.join('|' + _x for _x in ([_d.split(' (')[0].lower() + ' river'] if 'river' not in _d.lower() else []) + [_y for _y in _a.split('|') if _y]) + ';' + str(_v)
    for _d, _v, _a in _RIV), GEO)
for _t, _s in ((300, '300'), (1000, '1,000'), (2500, '2,500'), (100, '100'), (600, '600')):
    closest(f'Name a river that is closest to {_s} miles long', GEO, 'k-riverlen', 'riverlen', _t, _s + ' miles', RVL, lambda v: f'about {int(v):,} miles', 'ratio', 3)
def _fmt_majors(v): return 'no majors' if v == 0 else ('1 major' if v == 1 else f'{int(v)} majors')
MAJ = numlist('majors', """
Novak Djokovic|djokovic;24
Margaret Court;24
Serena Williams|serena;23
Rafael Nadal|nadal|rafa;22
Steffi Graf|graf;22
Roger Federer|federer;20
Helen Wills Moody|helen wills;19
Jack Nicklaus|nicklaus;18
Chris Evert|evert;18
Martina Navratilova|navratilova;18
Tiger Woods|tiger;15
Patty Berg;15
Pete Sampras|sampras;14
Mickey Wright;13
Billie Jean King;12
Roy Emerson;12
Björn Borg|bjorn borg|borg;11
Rod Laver|laver;11
Walter Hagen;11
Louise Suggs;11
Annika Sörenstam|annika sorenstam|sorenstam|annika;10
Babe Didrikson Zaharias|babe zaharias|babe didrikson;10
Bill Tilden;10
Ben Hogan|hogan;9
Gary Player;9
Monica Seles|seles;9
Andre Agassi|agassi;8
Jimmy Connors|connors;8
Ivan Lendl|lendl;8
Tom Watson|watson;8
Betsy Rawls;8
Venus Williams|venus;7
John McEnroe|mcenroe;7
Arnold Palmer|arnie;7
Sam Snead|snead;7
Gene Sarazen;7
Bobby Jones (his US Open and British Open wins)|bobby jones;7
Harry Vardon;7
Justine Henin|henin;7
Evonne Goolagong|goolagong;7
Mats Wilander|wilander;7
Karrie Webb;7
Juli Inkster;7
Inbee Park;7
Phil Mickelson|mickelson|lefty;6
Nick Faldo|faldo;6
Lee Trevino|trevino;6
Stefan Edberg|edberg;6
Boris Becker|becker;6
Carlos Alcaraz|alcaraz;6
Iga Świątek|iga swiatek|swiatek;6
Pat Bradley;6
Rory McIlroy|mcilroy|rory;5
Brooks Koepka|koepka;5
Seve Ballesteros|seve;5
Byron Nelson;5
Peter Thomson;5
Maria Sharapova|sharapova;5
Martina Hingis|hingis;5
Althea Gibson;5
Se Ri Pak;5
Yani Tseng;5
Scottie Scheffler|scheffler|scottie;4
Jannik Sinner|sinner;4
Ernie Els|els;4
Raymond Floyd;4
Naomi Osaka|osaka;4
Kim Clijsters|clijsters;4
Aryna Sabalenka|sabalenka;4
Jim Courier|courier;4
Guillermo Vilas|vilas;4
Arantxa Sánchez Vicario|arantxa sanchez vicario|sanchez vicario;4
Hana Mandlíková|hana mandlikova;4
Jordan Spieth|spieth|jordan;3
Vijay Singh;3
Pádraig Harrington|padraig harrington|harrington;3
Payne Stewart;3
Hale Irwin;3
Nick Price;3
Billy Casper;3
Andy Murray|murray;3
Stan Wawrinka|wawrinka;3
Arthur Ashe|ashe;3
Gustavo Kuerten|kuerten|guga;3
Lindsay Davenport|davenport;3
Jennifer Capriati|capriati;3
Ashleigh Barty|ash barty|barty;3
Angelique Kerber|kerber;3
Lydia Ko|ko;3
Nancy Lopez;3
Jon Rahm|rahm;2
Dustin Johnson|dj;2
Collin Morikawa|morikawa;2
Xander Schauffele|schauffele|xander;2
Bryson DeChambeau|dechambeau|bryson;2
Justin Thomas;2
Greg Norman|norman;2
John Daly|daly;2
Bubba Watson|bubba;2
Zach Johnson;2
Martin Kaymer;2
Ben Crenshaw;2
Bernhard Langer|langer;2
José María Olazábal|jose maria olazabal|olazabal;2
Coco Gauff|gauff;2
Victoria Azarenka|azarenka;2
Simona Halep|halep;2
Li Na;2
Petra Kvitová|petra kvitova|kvitova;2
Garbiñe Muguruza|garbine muguruza|muguruza;2
Svetlana Kuznetsova|kuznetsova;2
Amélie Mauresmo|amelie mauresmo|mauresmo;2
Barbora Krejčíková|barbora krejcikova|krejcikova;2
Mary Pierce;2
Tracy Austin;2
Lleyton Hewitt|hewitt;2
Marat Safin|safin;2
Patrick Rafter|pat rafter|rafter;2
Nelly Korda;2
Lorena Ochoa;2
Andy Roddick|roddick;1
Michael Chang;1
Daniil Medvedev|medvedev;1
Juan Martín del Potro|juan martin del potro|del potro;1
Marin Čilić|marin cilic|cilic;1
Dominic Thiem|thiem;1
Goran Ivanišević|goran ivanisevic|ivanisevic;1
Pat Cash;1
Madison Keys;1
Sloane Stephens;1
Emma Raducanu|raducanu;1
Bianca Andreescu|andreescu;1
Caroline Wozniacki|wozniacki;1
Ana Ivanovic|ivanovic;1
Elena Rybakina|rybakina;1
Markéta Vondroušová|marketa vondrousova|vondrousova;1
Jeļena Ostapenko|jelena ostapenko|ostapenko;1
Flavia Pennetta;1
Samantha Stosur|sam stosur;1
Marion Bartoli;1
Gabriela Sabatini|sabatini;1
Jana Novotná|jana novotna;1
Fred Couples|couples;1
Sergio García|sergio garcia|sergio;1
Adam Scott;1
Justin Rose;1
Jason Day|day;1
Hideki Matsuyama|matsuyama;1
Davis Love III|davis love;1
Jim Furyk|furyk;1
Tom Kite;1
Shane Lowry|lowry;1
Wyndham Clark;1
Brian Harman;1
Matt Fitzpatrick;1
J.J. Spaun|jj spaun;1
Keegan Bradley;1
Michelle Wie West|michelle wie;1
Lexi Thompson;1
Paula Creamer;1
Rickie Fowler|fowler;0
Lee Westwood|westwood;0
Colin Montgomerie|monty|montgomerie;0
Tommy Fleetwood|fleetwood;0
Viktor Hovland|hovland;0
Ludvig Åberg|ludvig aberg|aberg;0
Tony Finau|finau;0
Patrick Cantlay|cantlay;0
Max Homa|homa;0
Anna Kournikova|kournikova;0
Alexander Zverev|zverev|sascha zverev;0
Jessica Pegula|pegula;0
Nick Kyrgios|kyrgios;0
Frances Tiafoe|tiafoe;0
Taylor Fritz|fritz;0
Ben Shelton|shelton;0
Gaël Monfils|gael monfils|monfils;0
""", SP)
for _t in (5, 15, 9, 20, 23):
    closest(f'Name a tennis player or golfer who had won closest to {_t} majors by the end of 2025 (singles titles in tennis)', SP, 'k-majors', 'majors', _t,
            f'{_t} majors', MAJ, _fmt_majors, 'abs', 8)
def _fmt_built(v): return f'{int(-v):,} BC' if v < 0 else (f'AD {int(v)}' if v < 1000 else f'{int(v)}')
BLT = numlist('builtyear', """
The Great Pyramid of Giza|great pyramid|pyramids|the pyramids|pyramids of giza;-2560
Stonehenge;-2500
The Parthenon|parthenon;-432
The Colosseum|colosseum|coliseum;80
The Pantheon (Rome)|pantheon;126
Hagia Sophia;537
The Tower of London|tower of london;1100
Angkor Wat;1150
Notre-Dame de Paris|notre dame|notre-dame;1345,2024
The Leaning Tower of Pisa|leaning tower of pisa|tower of pisa|leaning tower;1372
The Forbidden City|forbidden city;1420
The dome of Florence's cathedral (the Duomo)|duomo|florence cathedral|florence duomo;1436
Machu Picchu;1450
The Sistine Chapel|sistine chapel;1481
St. Basil's Cathedral|st basils|st basils cathedral;1561
The Jamestown fort|jamestown;1607
St. Peter's Basilica|st peters|st peters basilica|vatican;1626
The Taj Mahal|taj mahal|taj;1653
The Palace of Versailles|versailles|palace of versailles;1682
Buckingham Palace;1703
Independence Hall;1753
Monticello;1772,1809
The Virginia State Capitol|virginia state capitol|virginia capitol|capitol in richmond;1788
The Brandenburg Gate|brandenburg gate;1791
The White House|white house;1800
The US Capitol|us capitol|capitol|capitol building;1800,1866
The Erie Canal|erie canal;1825
The Arc de Triomphe|arc de triomphe;1836
Big Ben;1859
The Suez Canal|suez canal;1869
Churchill Downs;1875
Cologne Cathedral;1880
The Brooklyn Bridge|brooklyn bridge;1883
The Washington Monument|washington monument;1884,1888
The Statue of Liberty|statue of liberty;1886
Neuschwanstein Castle|neuschwanstein;1886
The Eiffel Tower|eiffel tower;1889
Ellis Island;1892
Tower Bridge;1894
The Biltmore Estate|biltmore|biltmore house;1895
The Flatiron Building|flatiron building|flatiron;1902
Indianapolis Motor Speedway|indy motor speedway|the brickyard;1909
Old Trafford;1910
Fenway Park|fenway;1912
Grand Central Terminal|grand central|grand central station;1913
The Panama Canal|panama canal;1914
Wrigley Field|wrigley;1914
The Lincoln Memorial|lincoln memorial;1922
The Rose Bowl|rose bowl;1922
The Hollywood Sign|hollywood sign;1923
Yankee Stadium;1923,2009
The Los Angeles Coliseum|la coliseum|los angeles coliseum|la memorial coliseum;1923
Soldier Field;1924
The Chrysler Building|chrysler building;1930
The Empire State Building|empire state building;1931
Christ the Redeemer;1931
The George Washington Bridge|george washington bridge;1931
The Sydney Harbour Bridge|sydney harbour bridge|sydney harbor bridge;1932
Rockefeller Center (30 Rock)|rockefeller center|30 rock;1933
Augusta National;1933
Alcatraz (as a federal prison)|alcatraz;1934
Griffith Observatory;1935
The Hoover Dam|hoover dam;1936
The Golden Gate Bridge|golden gate bridge|golden gate;1937
Fallingwater;1937
Graceland;1939
Mount Rushmore|mt rushmore;1941
The Pentagon|pentagon;1943
The Jefferson Memorial|jefferson memorial;1943
Maracanã Stadium|maracana;1950
Disneyland;1955
Lambeau Field|lambeau;1957
The Mackinac Bridge|mackinac bridge;1957
Camp Nou;1957
Tokyo Tower;1958
The Guggenheim Museum (New York)|guggenheim|guggenheim museum;1959
The "Welcome to Fabulous Las Vegas" sign|las vegas sign|welcome to las vegas sign|vegas sign;1959
Daytona International Speedway|daytona;1959
The Space Needle|space needle;1962
Dodger Stadium;1962
The Chesapeake Bay Bridge-Tunnel|chesapeake bay bridge tunnel|bay bridge tunnel|cbbt;1964
The Chesapeake Bay Bridge (Maryland)|chesapeake bay bridge;1952,1973
The Gateway Arch|gateway arch|st louis arch;1965
The Astrodome|astrodome;1965
Caesars Palace;1966
Madison Square Garden (the current one)|madison square garden|msg;1968
Walt Disney World|disney world|magic kingdom;1971
The Transamerica Pyramid|transamerica pyramid|transamerica building;1972
Arrowhead Stadium|arrowhead;1972
The Sydney Opera House|sydney opera house|opera house;1973
The World Trade Center's Twin Towers|twin towers|world trade center|original world trade center;1973
The Sears Tower (Willis Tower)|sears tower|willis tower;1973
The Grand Ole Opry House|grand ole opry;1974
The Superdome|superdome;1975
Kings Dominion;1975
Busch Gardens Williamsburg|busch gardens;1975
The CN Tower|cn tower;1976
The Centre Pompidou|pompidou|centre pompidou;1977
Epcot;1982
The Vietnam Veterans Memorial|vietnam memorial|vietnam veterans memorial|vietnam wall;1982
Tokyo Disneyland;1983
The Louvre Pyramid|louvre pyramid;1989
The Louvre (opened as a museum)|louvre|the louvre;1793
Universal Studios Florida|universal studios|universal orlando;1990
Camden Yards|oriole park;1992
Mall of America;1992
Disneyland Paris|euro disney;1992
The Luxor (Las Vegas)|luxor;1993
The Channel Tunnel (the Chunnel)|chunnel|channel tunnel;1994
The Stratosphere (the Strat)|stratosphere|the strat|strat;1996
The Guggenheim Bilbao|guggenheim bilbao|bilbao;1997
The Petronas Towers|petronas towers;1998
The Bellagio|bellagio;1998
The Burj Al Arab|burj al arab;1999
The London Eye|london eye;2000
Taipei 101;2004
The World War II Memorial|world war ii memorial|ww2 memorial|wwii memorial;2004
Cloud Gate (the Bean, in Chicago)|the bean|cloud gate|bean;2006
Wembley Stadium (the new one)|wembley;2007
The Bird's Nest stadium (Beijing)|birds nest|birds nest stadium;2008
AT&T Stadium (the Cowboys' stadium)|at&t stadium|cowboys stadium|jerry world;2009
The Burj Khalifa|burj khalifa;2010
MetLife Stadium|metlife;2010
Marina Bay Sands;2010
The 9/11 Memorial|9/11 memorial|911 memorial|september 11 memorial;2011
The Shard|shard;2012
Tokyo Skytree|skytree;2012
One World Trade Center (the Freedom Tower)|one world trade center|freedom tower|one world trade;2014
Shanghai Tower;2015
The National Museum of African American History and Culture|african american history museum|nmaahc|african american museum;2016
Mercedes-Benz Stadium|mercedes benz stadium;2017
SoFi Stadium|sofi;2020
Allegiant Stadium|allegiant;2020
The Sphere (Las Vegas)|sphere|the sphere|vegas sphere;2023
The Great Wall of China|great wall|great wall of china;-220,1644
Chichen Itza's pyramid (El Castillo)|chichen itza|el castillo;1000
Westminster Abbey (the present church)|westminster abbey;1269
Windsor Castle|castle;1086
The Alhambra|alhambra;1390
The Alamo (the mission church)|alamo|the alamo;1756
St. John's Church (Richmond)|st johns church|church of st john;1741
Mount Vernon (as it looks today)|mount vernon;1778
The University of Virginia Rotunda|uva rotunda|rotunda;1826
The Smithsonian Castle|smithsonian castle|smithsonian;1855
Carnegie Hall;1891
The Ryman Auditorium|ryman auditorium|ryman;1892
The Library of Congress (Jefferson Building)|library of congress;1897
The Jefferson Hotel (Richmond)|jefferson hotel;1895
Main Street Station (Richmond)|main street station;1901
Union Station (Washington, DC)|union station;1907
Pebble Beach Golf Links|pebble beach;1919
The Tomb of the Unknown Soldier|tomb of the unknown soldier|tomb of the unknowns;1921
The Hollywood Bowl|hollywood bowl;1922
The Holland Tunnel|holland tunnel;1927
The Byrd Theatre (Richmond)|byrd theatre|byrd theater|the byrd;1928
The Carillon in Byrd Park (Richmond)|carillon|the carillon;1932
Radio City Music Hall|radio city;1932
The Supreme Court Building|supreme court building|supreme court;1935
The San Francisco-Oakland Bay Bridge|san francisco bay bridge|oakland bay bridge;1936
The Lincoln Tunnel|lincoln tunnel;1937
Martinsville Speedway|martinsville;1947
Richmond Raceway;1946
The Iwo Jima Memorial (Marine Corps War Memorial)|iwo jima memorial|marine corps war memorial;1954
Bristol Motor Speedway|bristol;1961
Dulles Airport's main terminal|dulles airport|dulles;1962
The Verrazzano-Narrows Bridge|verrazzano bridge|verrazano bridge|verrazzano narrows bridge|verrazano narrows bridge;1964
The Kennedy Center|kennedy center;1971
The Richmond Coliseum|richmond coliseum;1971
London Bridge (the current one)|london bridge;1973
The National Air and Space Museum|air and space museum|national air and space museum;1976
The Diamond (Richmond's ballpark)|the diamond|diamond;1985
The Sunshine Skyway Bridge|sunshine skyway|sunshine skyway bridge;1987
Hard Rock Stadium;1987
Washington National Cathedral|national cathedral;1990
The United Center|united center;1994
Arthur Ashe Stadium;1997
Crypto.com Arena (Staples Center)|staples center|crypto.com arena|crypto arena;1999
Oracle Park;2000
Gillette Stadium;2002
The Millau Viaduct|millau viaduct;2004
Lucas Oil Stadium;2008
The Martin Luther King Jr. Memorial|mlk memorial|martin luther king memorial|martin luther king jr memorial;2011
Barclays Center;2012
The High Roller (Las Vegas)|high roller;2014
The Vessel (Hudson Yards)|vessel|the vessel;2019
""", 'History')
for _t in (1900, 1940, 1975, 2010, 1790):
    closest(f'Name a famous landmark, building or bridge that was finished (or opened) closest to {_t}', 'History', 'k-builtyear', 'builtyear', _t, str(_t), BLT,
            _fmt_built, 'abs', 60)
def _fmt_lb(v):
    if v >= 10: return f'about {v:,.0f} lb'
    if v >= 1: return f'about {v:g} lb'
    return f'about {round(v * 16, 1):g} oz' if v * 16 >= 0.05 else 'a tiny fraction of an ounce'
AWT = numlist('animalwt', """
Blue whale;300000
Sperm whale;90000
Humpback whale|humpback|whale;66000
Whale shark;40000
Tyrannosaurus rex|t rex|t-rex|trex|tyrannosaurus;18000
African elephant|elephant;13000
Orca (killer whale)|orca|killer whale;10000
Asian elephant|indian elephant;9000
White rhinoceros|rhino|rhinoceros|white rhino;5000
Elephant seal;5000
Hippopotamus|hippo;3300
Beluga whale|beluga;3000
Manta ray (giant)|manta ray;3000
Giraffe;2600
Walrus;2500
Narwhal;2500
Black rhinoceros|black rhino;2500
Bull (beef breed)|bull;2000
Great white shark|great white|shark;2000
Clydesdale horse|clydesdale;1900
American bison|bison|buffalo;1800
Dairy cow|cow;1500
Camel;1300
Horse;1100
Moose;1000
Polar bear;1000
Saltwater crocodile|crocodile|croc;1000
Manatee;1000
Leatherback sea turtle|leatherback;1000
Tiger shark;1000
Elk;700
Zebra;700
Grizzly bear|grizzly|brown bear;600
California sea lion (a big male)|sea lion;600
Bluefin tuna|tuna;550
Okapi;550
Farm pig (full grown)|pig|hog;500
American alligator|alligator|gator;500
Bottlenose dolphin|dolphin;500
Galapagos tortoise|galapagos tortoise|giant tortoise|tortoise;500
Donkey;500
Tapir;500
Wildebeest;500
Great hammerhead shark|hammerhead|hammerhead shark;500
Siberian tiger|tiger;450
Lion;420
Shetland pony|pony;400
Gorilla (a silverback)|gorilla|silverback;350
Llama;350
Green sea turtle|sea turtle;300
Black bear|bear;300
Reindeer (caribou)|reindeer|caribou;300
Bull shark;290
Ostrich;250
Bighorn sheep;250
Nurse shark;230
Giant panda|panda;220
Harbor seal|seal;200
Wild boar|boar;200
Human (the average American adult)|human|person;185
Orangutan;180
Jaguar;180
Mountain goat;180
Komodo dragon;170
Mastiff|english mastiff;190
Saint Bernard|st bernard;160
Great Dane;150
White-tailed deer|deer|whitetail deer|white tailed deer;150
Sheep;150
Alpaca;150
Red kangaroo|kangaroo;150
Mountain lion (cougar)|mountain lion|cougar|puma;140
Leopard;130
Spotted hyena|hyena;130
Impala;120
Goat;120
Chimpanzee|chimp;110
Cheetah;110
Capybara;110
Pronghorn;110
Gray wolf|wolf;90
Emu;90
Giant anteater|anteater;80
German shepherd;75
Emperor penguin|penguin;70
Labrador retriever (a typical dog)|dog|labrador|lab;70
Golden retriever;65
Sea otter;65
Wombat;60
Baboon;55
Standard poodle|poodle;55
Pit bull|pitbull;50
Bulldog (English)|bulldog|english bulldog;50
Boa constrictor|boa|snake;30
Siberian husky|husky;50
Thomson's gazelle|gazelle|thomsons gazelle;50
Beaver;45
King penguin;30
Wolverine;30
Coyote;30
Corgi;27
Mute swan|swan;25
Beagle;25
Ocelot;25
French bulldog|frenchie;24
Dachshund|wiener dog;22
Koala;20
River otter|otter;20
Bobcat;20
Badger;20
Snapping turtle;20
California condor|condor;20
Wandering albatross|albatross;19
Wild turkey|turkey;18
Porcupine;18
Tasmanian devil;18
Pug;16
Maine Coon cat|maine coon;15
Raccoon;14
King cobra|cobra;13
Red fox|fox;12
Sloth;12
Armadillo;12
Red panda;12
House cat|cat;10
Bald eagle|eagle;10
Peacock;10
Atlantic salmon|salmon;10
Canada goose|goose;9
Green iguana|iguana;9
Groundhog|woodchuck;9
Opossum|possum;8
Brown pelican|pelican;8
Skunk;7
Capuchin monkey (a typical small monkey)|monkey|capuchin|capuchin monkey;7
Chicken|rooster|hen;6
Yorkshire terrier|yorkie;6
Flamingo;6
Great blue heron|heron|blue heron;5.5
Chihuahua;5
Pet rabbit|rabbit|bunny;5
Kiwi (from New Zealand)|kiwi;5
Ring-tailed lemur|lemur;5
Eastern diamondback rattlesnake|rattlesnake;5
Turkey vulture|vulture;4
Great horned owl|owl;3
Ferret;3
Platypus;3
Mallard duck|duck|mallard;2.5
Red-tailed hawk|hawk;2.5
Raven;2.5
Macaw (parrot)|parrot|macaw;2.5
Prairie dog;2.5
Herring gull (seagull)|seagull|gull;2.3
Guinea pig;2
Fruit bat (flying fox)|fruit bat|flying fox;2
Meerkat;1.6
Lobster (dinner size)|lobster;1.5
Hedgehog;1.5
Toucan;1.5
Gray squirrel|squirrel;1.2
Chinchilla;1.2
Crow;1
American bullfrog|bullfrog|frog;1
Bearded dragon (a pet lizard)|bearded dragon|lizard;1
Box turtle;1
Pigeon;0.75
Rat;0.7
Blue crab|crab;0.33
Hamster;0.25
Chipmunk;0.2
Blue jay;0.2
Cockatiel;0.2
Robin;0.17
Leopard gecko|gecko;0.15
Cardinal;0.1
Parakeet (budgie)|parakeet|budgie;0.08
House sparrow|sparrow;0.06
Mouse;0.04
Little brown bat|bat;0.02
Hummingbird;0.007
Tarantula|spider;0.1
Monarch butterfly|butterfly;0.0011
Honeybee|bee|honey bee;0.00022
Ant|ants;0.0000066
""", SCI)
for _t, _s in ((500, '500 pounds'), (20, '20 pounds'), (3000, '3,000 pounds'), (150, '150 pounds'), (2, '2 pounds')):
    closest(f'Name an animal whose typical adult weight is closest to {_s}', SCI, 'k-animalwt', 'animalwt', _t, _s, AWT, _fmt_lb, 'ratio', 5)

TOY = numlist('toyyear', """
Ouija board|ouija;1890
Lionel trains|lionel;1900
Teddy bear;1902
Crayola crayons|crayola|crayons;1903
Kewpie doll|kewpie;1912
Erector Set;1913
Tinkertoy|tinkertoys|tinker toys;1914
Raggedy Ann;1915
Lincoln Logs;1916,1918
Radio Flyer wagon|radio flyer|red wagon;1917
Pogo stick;1919
Flagpole sitting;1924
Duncan yo-yo|yo-yo|yoyo|yo yo;1929
Sorry!|sorry;1934
Monopoly;1935
Goldfish swallowing;1939
View-Master|viewmaster|view master;1939
Chutes and Ladders|chutes & ladders;1943
Slinky;1945
Tonka trucks|tonka;1947
Scrabble;1948
Candy Land|candyland;1949
Clue;1949
Silly Putty;1950
Magic 8 Ball|magic eight ball|8 ball;1950
Colorforms;1951
Mr. Potato Head|mr potato head|potato head;1952
Matchbox cars|matchbox;1953
Wiffle ball;1953
Davy Crockett coonskin caps|coonskin cap|coonskin caps|davy crockett hat;1955
Play-Doh|play doh|playdoh|playdough;1956
Yahtzee;1956
Ant farm;1956
Frisbee;1957
Fisher-Price Corn Popper|corn popper;1957
Risk;1957,1959
Hula Hoop|hula hoops;1958
LEGO bricks|lego|legos;1958
Barbie;1959
Troll dolls|trolls|troll doll;1959
Phone booth stuffing;1959
Etch A Sketch|etch-a-sketch;1960
The Game of Life|game of life|life;1960
Chatty Cathy;1960
Slip 'N Slide|slip n slide|slip and slide;1961
Ken doll|ken;1961
Sea-Monkeys|sea monkeys;1957,1962
Easy-Bake Oven|easy bake oven|easy bake;1963
Mouse Trap|mousetrap;1963
Lava lamp;1963
G.I. Joe|gi joe;1964
Rock 'Em Sock 'Em Robots|rock em sock em robots|rockem sockem robots;1964
Operation;1965
Spirograph;1965,1966
Barrel of Monkeys;1965
Super Ball|superball;1965
Trouble;1965
See 'n Say|see n say|see and say;1965
Twister;1966
Lite-Brite|lite brite|light bright|lightbrite;1967
Battleship (the plastic board game)|battleship;1967
KerPlunk|ker plunk;1967
Hot Wheels;1968
Nerf ball|nerf;1969
Big Wheel;1969
Weebles;1971
Uno;1971
Mastermind;1971
Hacky Sack|hackysack;1972
Boggle;1972
Baby Alive;1973
Shrinky Dinks;1973
Dungeons & Dragons|dungeons and dragons|d&d|dnd;1974
Connect Four|connect 4;1974
Rubik's Cube|rubiks cube|rubix cube;1974,1980
Magna Doodle;1974
Playmobil;1974
Streaking;1974
Pet Rock|rock|pet rocks;1975
Mood ring|mood rings;1975
Stretch Armstrong;1976
Star Wars action figures|star wars figures|star wars toys;1978
Simon;1978
Hungry Hungry Hippos|hungry hippos;1978
Speak & Spell|speak and spell;1978
Guess Who?|guess who;1979,1982
Cozy Coupe;1979
Strawberry Shortcake dolls|strawberry shortcake;1980
Trivial Pursuit;1981
He-Man (Masters of the Universe)|he-man|he man|masters of the universe;1982
Glo Worm|glow worm;1982
Chia Pet;1977,1982
My Little Pony;1983
Cabbage Patch Kids|cabbage patch dolls|cabbage patch;1982,1983
Care Bears;1983
Jenga;1983
Transformers;1984
Pound Puppies;1984
Power Wheels;1984
Teddy Ruxpin;1985
Pictionary;1985
Garbage Pail Kids;1985
Lazer Tag|laser tag;1986
American Girl dolls|american girl|american girl doll;1986
Koosh ball|koosh;1987,1988
Teenage Mutant Ninja Turtles action figures|ninja turtles|teenage mutant ninja turtles|tmnt|ninja turtles toys;1988
Scattergories;1988
Mall Madness;1988
Polly Pocket;1989
Taboo;1989
Super Soaker;1990
Slap bracelets|slap bracelet;1990
Dream Phone;1991
Nickelodeon Gak|gak;1992
K'NEX|knex;1992,1993
Beanie Babies|beanie baby;1993
Magic: The Gathering|magic the gathering|magic cards;1993
Mighty Morphin Power Rangers toys|power rangers;1993
Talkboy;1993
The Settlers of Catan|catan|settlers of catan;1995
Tickle Me Elmo;1996
Bop It;1996
Tamagotchi;1996,1997
Giga Pets|giga pet;1997
Build-A-Bear|build a bear;1997
Furby|furbie|furbys|furbies;1998
Cranium;1998
Pokemon cards|pokemon|pokemon trading cards;1996,1999
Apples to Apples;1999
Razor scooter|razor scooters|razor;2000
Heelys;2000
Bratz dolls|bratz;2001
Beyblade|beyblades;1999,2002
Crocs;2002
Pillow Pets|pillow pet;2003
Livestrong bracelets|livestrong|livestrong bracelet;2004
Ticket to Ride;2004
Webkinz;2005
Elf on the Shelf;2005
Silly Bandz|silly bands;2008
Snuggie;2008
Zhu Zhu Pets;2009
Monster High dolls|monster high;2010
Rainbow Loom;2011
Cards Against Humanity;2011
Harlem Shake videos|harlem shake;2013
Ice Bucket Challenge;2014
Shopkins;2014
Hoverboards|hoverboard;2015
Codenames;2015
Exploding Kittens;2015
Mannequin Challenge;2016
Hatchimals;2016
L.O.L. Surprise dolls|lol surprise|lol dolls|lol surprise dolls;2016
Fidget spinners|fidget spinner;2017
Squishmallows|squishmallow;2017
Barbenheimer;2023
Labubu (toy 2019, craze 2025)|labubu|labubus;2019,2025
Pickleball (the game itself)|pickleball;1965
Pogs (the 1990s craze)|pogs|pog;1993
Nerf blasters (the first ones)|nerf gun|nerf guns|nerf blaster|nerf blasters;1989,1992
Slime (the Mattel original, then the craze)|slime;1976,2017
Planking;2011
The dab|dab|dabbing;2015
The floss (dance)|floss|flossing|floss dance;2017,2018
Water bottle flipping|bottle flip|bottle flipping|water bottle flip;2016
Tech Deck fingerboards|tech deck|fingerboard|fingerboards;1998
Yu-Gi-Oh! cards|yugioh|yu gi oh|yu-gi-oh;1999,2002
Sky Dancers;1994
L.A. Lights light-up sneakers|light up shoes|light up sneakers|la lights|la gear;1992
Reebok Pump|reebok pumps|pumps;1989
Pokemon Go|pokemon go app;2000
Tetris;2000
Pac-Man|pacman|pac man;2000
Game Boy|gameboy;2000
Nintendo|nintendo 64|n64|nes|super nintendo|nintendo switch|switch|wii;2000
Super Mario Bros.|mario|super mario|mario kart;2000
Xbox;2000
PlayStation|ps2|ps5|playstation 2;2000
Angry Birds;2000
Candy Crush;2000
Fortnite;2000
Minecraft;2000
Wordle;2000
Atari|pong;2000
Skip-It|skip it|skipit;2000
Guitar Hero;2000
The Sims|sims;2000
Among Us;2000
Flappy Bird;2000
Roblox;2000
Donkey Kong;2000
Space Invaders;2000
Sega Genesis|sega;2000
Call of Duty;2000
Farmville;2000
""", POP)
for _ in range(25): TOY.pop(max(TOY))
for _t in (1985, 1960, 2005, 1975, 1995):
    closest(f'Name a famous toy, board game or fad (not a video game) that came out closest to {_t}', POP, 'k-toyyear', 'toyyear', _t, str(_t), TOY,
            lambda v: str(int(v)), 'abs', 25)

def _fmt_tz(v):
    if v == 0: return 'same time as New York'
    _h = abs(v); _w = int(_h); _f = _h - _w
    _n = (str(_w) if _w else '') + {0: '', 0.5: '½', 0.75: '¾', 0.25: '¼'}[_f]
    return f"{_n} hour{'' if _h == 1 else 's'} {'ahead' if v > 0 else 'behind'}"
TZD = numlist('tzdiff', """
London|england|uk|united kingdom|britain;5
Paris|france;6
Berlin|germany;6
Rome|italy;6
Madrid|spain;6
Barcelona;6
Amsterdam|netherlands;6
Brussels|belgium;6
Zurich|switzerland|geneva;6
Vienna|austria;6
Prague;6
Stockholm|sweden;6
Oslo|norway;6
Copenhagen|denmark;6
Warsaw|poland;6
Budapest;6
Munich;6
Milan;6
Venice;6
Florence;6
Frankfurt;6
Dublin|ireland;5
Edinburgh|scotland;5
Lisbon|portugal;5
Reykjavik|iceland;5
Athens|greece;7
Cairo|egypt;7
Jerusalem|israel;7
Tel Aviv;7
Johannesburg|south africa;7
Cape Town;7
Helsinki|finland;7
Kyiv|kiev|ukraine;7
Bucharest;7
Beirut;7
Moscow|russia;8
Istanbul|turkey;8
Riyadh|saudi arabia;8
Doha|qatar;8
Baghdad|iraq;8
Kuwait City|kuwait;8
Nairobi|kenya;8
Addis Ababa|ethiopia;8
St. Petersburg (Russia)|st petersburg|saint petersburg;8
Tehran|iran;8.5
Dubai|uae|united arab emirates;9
Abu Dhabi;9
Kabul|afghanistan;9.5
Karachi|pakistan;10
Islamabad;10
Lahore;10
Tashkent;10
Maldives (Male)|maldives|male;10
New Delhi|delhi|india;10.5
Mumbai|bombay;10.5
Bangalore|bengaluru;10.5
Kolkata|calcutta;10.5
Colombo|sri lanka;10.5
Kathmandu|nepal;10.75
Dhaka|bangladesh;11
Yangon|rangoon|myanmar;11.5
Bangkok|thailand;12
Hanoi|vietnam;12
Ho Chi Minh City|saigon|ho chi minh;12
Jakarta|indonesia;12
Phnom Penh|cambodia;12
Phuket;12
Beijing|china|peking;13
Shanghai;13
Hong Kong;13
Singapore;13
Manila|philippines;13
Taipei|taiwan;13
Kuala Lumpur|malaysia;13
Perth;13
Bali;13
Macau;13
Tokyo|japan;14
Osaka;14
Kyoto;14
Seoul|south korea|korea;14
Pyongyang|north korea;14
Brisbane;15
Guam;15
Sydney|australia;16
Melbourne;16
Canberra;16
Fiji;17
Auckland|new zealand;18
Wellington;18
Lagos|nigeria;6
Casablanca|morocco;6
Marrakech|marrakesh;6
Accra|ghana;5
Dakar|senegal;5
Honolulu|hawaii;-5
Anchorage|alaska;-4
Juneau;-4
Los Angeles|la|california;-3
San Francisco;-3
San Diego;-3
Seattle;-3
Portland (Oregon)|portland|oregon;-3
Las Vegas|vegas|nevada;-3
Vancouver;-3
Sacramento;-3
San Jose (California)|san jose;-3
Tijuana;-3
Denver|colorado;-2
Phoenix|arizona;-2
Salt Lake City|utah|slc;-2
Albuquerque;-2
Boise;-2
El Paso;-2
Calgary;-2
Edmonton;-2
Chicago|illinois;-1
Dallas|texas;-1
Houston;-1
Austin;-1
San Antonio;-1
New Orleans|louisiana;-1
Nashville|tennessee;-1
Memphis;-1
Minneapolis|minnesota;-1
St. Louis|st louis|saint louis|missouri;-1
Kansas City;-1
Milwaukee;-1
Oklahoma City;-1
Omaha;-1
Mexico City|mexico;-1
Winnipeg;-1
Guadalajara;-1
Miami|florida;0
Atlanta|georgia;0
Boston|massachusetts;0
Philadelphia|philly|pennsylvania;0
Washington, DC|washington dc|dc|washington;0
Richmond|virginia|richmond va;0
New York|nyc|new york city;0
Charlotte|north carolina;0
Detroit|michigan;0
Orlando;0
Toronto|canada;0
Montreal;0
Indianapolis|indiana;0
Cleveland|ohio;0
Pittsburgh;0
Cancun;0
Havana|cuba;0
Bogota|colombia;0
Lima|peru;0
Panama City|panama;0
Kingston|jamaica;0
Nassau|bahamas;0
Quito|ecuador;0
San Juan|puerto rico;1
Caracas|venezuela;1
Halifax;1
Santo Domingo|dominican republic;1
Bermuda;1
Barbados;1
La Paz|bolivia;1
Buenos Aires|argentina;2
Rio de Janeiro|rio;2
Sao Paulo;2
Santiago|chile;2
Montevideo|uruguay;2
Brasilia|brazil;2
San José (Costa Rica)|costa rica;-1
Nuuk (Greenland)|nuuk|greenland;3
Muscat|oman;9
""", GEO)
for _t, _s in ((8, '8 hours ahead of'), (-3, '3 hours behind'), (13, '13 hours ahead of'), (2, '2 hours ahead of'), (10, '10 hours ahead of')):
    closest(f"Name a city where the clocks on New Year's Day are closest to {_s} New York", GEO, 'k-tzdiff', 'tzdiff', _t,
            _s.replace(' of', ''), TZD, _fmt_tz, 'abs', 7)

def _fmt_usd(v):
    if v < 1: return '1 cent' if round(v * 100) == 1 else f'{int(round(v * 100))} cents'
    if v < 1000: return f'${int(v)}' if v == int(v) else f'${v:,.2f}'
    if v < 1e6: return f'${v:,.0f}'
    if v < 1e9: return f'about ${v / 1e6:g} million'
    if v < 1e12: return f'about ${v / 1e9:g} billion'
    return f'about ${v / 1e12:g} trillion'
USD = numlist('pricetag', """
Elon Musk buys Twitter|twitter|elon buys twitter|musk buys twitter|twitter sale;44e9
The Louisiana Purchase|louisiana purchase;15e6
The Alaska Purchase (Seward's Folly)|alaska purchase|alaska|sewards folly;7.2e6
The purchase of Manhattan|manhattan|manhattan island|purchase of manhattan;24
Facebook buys Instagram|instagram;1e9
Facebook buys WhatsApp|whatsapp;19e9
Google buys YouTube|youtube;1.65e9
Disney buys Lucasfilm (Star Wars)|lucasfilm|star wars|disney buys star wars|disney buys lucasfilm;4e9
Disney buys Marvel|marvel;4e9
Disney buys Pixar|pixar;7.4e9
Disney buys 21st Century Fox|21st century fox|fox;71e9
Microsoft buys Activision Blizzard|activision|activision blizzard;69e9
Microsoft buys LinkedIn|linkedin;26.2e9
Microsoft buys Minecraft (Mojang)|minecraft|mojang;2.5e9
Microsoft buys Skype|skype;8.5e9
Microsoft buys GitHub|github;7.5e9
Amazon buys Whole Foods|whole foods;13.7e9
Amazon buys MGM|mgm;8.5e9
Amazon buys Twitch|twitch;970e6
Amazon buys Zappos|zappos;1.2e9
Facebook buys Oculus|oculus;2e9
Apple buys Beats|beats|beats by dre;3e9
Yahoo buys Tumblr|tumblr;1.1e9
Google buys Waze|waze;1.1e9
Google buys Nest|nest;3.2e9
Google buys Fitbit|fitbit;2.1e9
Google buys Motorola|motorola;12.5e9
Google buys Android|android;50e6
eBay buys PayPal|paypal;1.5e9
Salesforce buys Slack|slack;27.7e9
IBM buys Red Hat|red hat;34e9
AT&T buys Time Warner|time warner;85e9
The AOL-Time Warner merger|aol time warner|aol;165e9
Unilever buys Dollar Shave Club|dollar shave club;1e9
Shohei Ohtani's Dodgers contract|ohtani|shohei ohtani|ohtani contract;700e6
Juan Soto's Mets contract|juan soto|soto|soto contract;765e6
Patrick Mahomes's contract|mahomes|patrick mahomes|mahomes contract;450e6
Dak Prescott's contract|dak prescott|dak;240e6
Mike Trout's contract|mike trout|trout;426.5e6
Aaron Judge's contract|aaron judge|judge;360e6
Bryce Harper's contract|bryce harper|harper;330e6
Vladimir Guerrero Jr.'s contract|vladimir guerrero jr|vlad guerrero|guerrero;500e6
Alex Rodriguez's Rangers contract|a-rod|arod|alex rodriguez;252e6
Bobby Bonilla Day (his check every July 1)|bobby bonilla|bobby bonilla day|bonilla;1.19e6
The Red Sox sell Babe Ruth to the Yankees|babe ruth|babe ruth sale|sale of babe ruth;100000
Neymar's transfer to PSG|neymar;263e6
The Washington Commanders sale|commanders|washington commanders|commanders sale;6.05e9
The Denver Broncos sale|broncos|denver broncos;4.65e9
The Boston Celtics sale|celtics|boston celtics;6.1e9
The Los Angeles Lakers sale (the 2025 valuation)|lakers|los angeles lakers|la lakers;10e9
The Dallas Mavericks sale|mavericks|mavs|dallas mavericks;3.5e9
The Phoenix Suns sale|suns|phoenix suns;4e9
Steve Ballmer buys the Clippers|clippers|la clippers|ballmer buys clippers;2e9
The Carolina Panthers sale|panthers|carolina panthers;2.275e9
Steve Cohen buys the Mets|mets|new york mets;2.4e9
Michael Jordan sells the Hornets|hornets|charlotte hornets|jordan sells hornets;3e9
The Baltimore Orioles sale|orioles|baltimore orioles;1.725e9
Salvator Mundi (the da Vinci painting)|salvator mundi|da vinci painting;450.3e6
Warhol's Shot Sage Blue Marilyn|warhol marilyn|shot sage blue marilyn|warhol;195e6
Beeple's NFT|beeple|beeple nft|nft;69.3e6
The banana duct-taped to a wall (Comedian)|banana|duct tape banana|banana taped to wall|comedian;6.2e6
Banksy's shredded painting|banksy|banksy shredded;1.4e6,25.4e6
The Honus Wagner baseball card|honus wagner|honus wagner card;7.25e6
The 1952 Mickey Mantle card|mickey mantle card|mickey mantle|mantle card;12.6e6
Babe Ruth's "called shot" jersey|babe ruth jersey|called shot jersey;24.1e6
Michael Jordan's "Last Dance" Finals jersey|michael jordan jersey|jordan jersey|last dance jersey;10.1e6
A first printing of the US Constitution|constitution|us constitution|copy of the constitution;43.2e6
Stan the T. rex|stan|stan the t rex|t rex skeleton;31.8e6
Sue the T. rex|sue|sue the t rex;8.36e6
Marilyn Monroe's "Happy Birthday, Mr. President" dress|marilyn monroe dress|happy birthday dress;4.8e6
Kurt Cobain's Unplugged guitar|kurt cobain guitar|cobain guitar;6e6
Paul Newman's Rolex Daytona|paul newman rolex|paul newman daytona;17.8e6
The Ferrari 250 GTO (at auction)|ferrari 250 gto|ferrari;48.4e6
The Mercedes 300 SLR Uhlenhaut Coupe|mercedes 300 slr|uhlenhaut coupe|mercedes;143e6
Dorothy's ruby slippers|ruby slippers;32.5e6
The Wu-Tang Clan's one-copy album|wu-tang album|wu tang album|once upon a time in shaolin|wu tang;2e6
Mark McGwire's 70th home run ball|mcgwire ball|mark mcgwire ball|mcgwire home run ball;3e6
Shohei Ohtani's 50/50 ball|ohtani ball|ohtani 50/50 ball|50/50 ball;4.39e6
Michael Jackson buys the Beatles catalog|beatles catalog|michael jackson beatles;47.5e6
Taylor Swift's masters|taylor swift masters|taylor swift|swift masters;300e6,360e6
Bruce Springsteen sells his catalog|springsteen|bruce springsteen|springsteen catalog;500e6
Queen sells its catalog|queen catalog|queen;1.27e9
The record Powerball jackpot|powerball|powerball record|powerball jackpot|lottery;2.04e9
The record Mega Millions jackpot|mega millions|mega millions record|mega millions jackpot;1.6e9
The Costco hot dog and soda|costco hot dog|costco hot dog combo|hot dog combo|costco;1.5
Subway's $5 footlong|five dollar footlong|5 dollar footlong|$5 footlong|footlong;5
A can of AriZona iced tea|arizona iced tea|arizona tea;0.99
Dollar Tree's base price|dollar tree;1.25
The Costco rotisserie chicken|costco chicken|costco rotisserie chicken|rotisserie chicken;4.99
The original Little Caesars Hot-N-Ready|hot n ready|hot-n-ready|little caesars|little caesars pizza;5
The McDonald's Dollar Menu|dollar menu|mcdonalds dollar menu;1
A nickel Coke|nickel coke|5 cent coke|five cent coke;0.05
Penny candy;0.01
The federal minimum wage|minimum wage|federal minimum wage;7.25
A New York City subway ride|subway fare|nyc subway|subway ride|nyc subway fare;3
A Costco membership|costco membership;65
Twitter Blue (the monthly checkmark)|twitter blue|blue check|blue checkmark|twitter checkmark;8
ChatGPT Plus (a month)|chatgpt plus|chatgpt;20
Passing Go in Monopoly|passing go|pass go|monopoly go;200
The Six Million Dollar Man|six million dollar man;6e6
The top prize on Who Wants to Be a Millionaire|who wants to be a millionaire|millionaire;1e6
The Survivor prize|survivor|survivor prize;1e6
The top case on Deal or No Deal|deal or no deal;1e6
The $64,000 Question|64000 question|64,000 question|$64000 question|64000 dollar question;64000
Dr. Evil's ransom demand|dr evil|dr evil ransom|doctor evil;1e6,100e9
The offer in Indecent Proposal|indecent proposal;1e6
The Ocean's Eleven heist|oceans eleven|oceans 11|oceans eleven heist;160e6
The Squid Game prize|squid game|squid game prize;38e6
D.B. Cooper's ransom|db cooper|d b cooper|db cooper ransom;200000
The bounty on Osama bin Laden|bin laden bounty|osama bin laden|bin laden;25e6
The Kentucky Derby purse|kentucky derby|kentucky derby purse;5e6
A 30-second Super Bowl ad|super bowl ad|super bowl commercial;7e6,8e6
The US bonus for an Olympic gold medal|olympic gold medal|gold medal bonus|olympic gold;37500
A Ford Model T|model t|ford model t;850,260
The first iPhone|iphone|first iphone|original iphone;499,599
Apple Vision Pro|vision pro;3499
The Apple I computer|apple i|apple 1;666.66
The original Macintosh|macintosh|original macintosh|first mac|mac;2495
A day at Disney World in 1971|disney world 1971|disney world ticket|disney world;3.5
Admission to Disneyland on opening day|disneyland|disneyland 1955|disneyland ticket;1
A three-day Woodstock ticket|woodstock|woodstock ticket;18
The top ticket to the first Super Bowl|first super bowl ticket|super bowl i ticket|super bowl 1 ticket|super bowl ticket;12
The first COVID stimulus check|stimulus check|covid stimulus check|stimulus;1200
Bernie Madoff's Ponzi scheme (on paper)|bernie madoff|madoff|madoff ponzi scheme;65e9
The Jeff Bezos divorce settlement|bezos divorce|jeff bezos divorce;38e9
Elon Musk's 2018 Tesla pay package|elon musk pay package|musk pay package|elon musk pay;56e9
The Marshall Plan|marshall plan;13e9
The Apollo program|apollo program|apollo|moon landing;25e9
The Manhattan Project|manhattan project;2e9
Building the Panama Canal|panama canal;375e6
Building the Hoover Dam|hoover dam;49e6
Building the Golden Gate Bridge|golden gate bridge|golden gate;35e6
Building the Empire State Building|empire state building;41e6
Building the Brooklyn Bridge|brooklyn bridge;15e6
Building the Burj Khalifa|burj khalifa;1.5e9
Building SoFi Stadium|sofi stadium|sofi;5.5e9
Building the Sphere in Las Vegas|sphere|the sphere|las vegas sphere;2.3e9
Building One World Trade Center|one world trade center|freedom tower;3.9e9
The International Space Station|international space station|iss|space station;150e9
The James Webb Space Telescope|james webb|james webb telescope|webb telescope;10e9
Boston's Big Dig|big dig;14.8e9
The Interstate Highway System (the original bill)|interstate highway system|interstates|interstate highways;114e9
Building the Titanic|titanic|titanic ship|the titanic;7.5e6
The budget of the movie Titanic|titanic movie|titanic budget|titanic movie budget;200e6
Avengers: Endgame at the box office|avengers endgame|endgame|endgame box office;2.8e9
Avatar at the box office|avatar|avatar box office;2.92e9
Taylor Swift's Eras Tour ticket sales|eras tour;2.08e9
The budget of the first Star Wars|star wars budget|first star wars budget;11e6
The budget of The Blair Witch Project|blair witch project|blair witch|blair witch budget;60000
The budget of Paranormal Activity|paranormal activity;15000
The budget of El Mariachi|el mariachi;7000
The US offer to buy Greenland in 1946|greenland;100e6
The two Bitcoin pizzas (what the coins were worth that day)|bitcoin pizza|bitcoin pizzas;41
Bitcoin's first six-figure price|bitcoin|bitcoin 100k;100000
The Gadsden Purchase|gadsden purchase;10e6
The purchase of Florida from Spain|florida purchase|florida|purchase of florida;5e6
The purchase of the US Virgin Islands|virgin islands|us virgin islands;25e6
A Tesla Model 3 (the promised base price)|tesla|tesla model 3|model 3;35000
Jerry Jones buys the Cowboys|cowboys|dallas cowboys|jerry jones;140e6
The Dodgers sale in 2012|dodgers|los angeles dodgers|la dodgers;2.15e9
The UFC is sold in 2016|ufc;4e9
Netflix offers itself to Blockbuster|netflix|blockbuster;50e6
The TikTok US deal (its 2025 valuation)|tiktok|tik tok;14e9
Starbucks;5
A wedding|wedding;5
""", 'Big Money')
for _ in range(2): USD.pop(max(USD))
for _t, _s in ((1e9, '$1 billion'), (5, '$5'), (10e6, '$10 million'), (50e9, '$50 billion'), (100000, '$100,000')):
    closest(f'Name a famous purchase, sale, contract, prize or price tag closest to {_s} (the price at the time)', 'Big Money', 'k-pricetag', 'pricetag', _t,
            _s, USD, _fmt_usd, 'ratio', 100)

def _fmt_in(v): return ('about 1 inch' if v == 1 else f'about {v:g} inches') if v < 100 else f'about {v / 12:g} feet'
BLL = numlist('ballsize', """
Basketball;9.4
Soccer ball|soccer;8.7
Baseball|tee ball|t ball|t-ball|tball;2.9
Golf ball|golf;1.68
Tennis ball|tennis;2.6
Football (end to end)|football|american football|nfl football;11
Bowling ball|bowling;8.5
Volleyball;8.2
Softball;3.8
Ping-pong ball|ping pong ball|ping pong|table tennis ball|table tennis;1.57
Pool ball|billiard ball|cue ball|8 ball|eight ball|billiards|pool;2.25
Dodgeball;8.25
Kickball;10
Beach ball (a typical one)|beach ball;16
Rugby ball (end to end)|rugby ball|rugby;11.4
Pickleball;2.9
Wiffle ball;2.9
Lacrosse ball|lacrosse;2.5
Racquetball;2.25
Cricket ball|cricket;2.8
Water polo ball|water polo;8.7
Marble;0.63
Gumball;1
Exercise ball (yoga ball)|exercise ball|yoga ball|stability ball;26
Bocce ball|bocce;4.2
Croquet ball|croquet;3.6
Shot put;4.7
Squash ball|squash;1.57
Handball (the team sport's ball)|handball;7.4
Playground ball (four square)|playground ball|four square ball|four square;8.5
Skee-Ball|skee ball|skeeball;3
Field hockey ball|field hockey;2.9
Polo ball|polo;3.25
Foosball;1.38
Pinball;1.06
Paintball;0.68
BB|bb pellet;0.177
Hacky Sack|hackysack|footbag;2
Duckpin bowling ball|duckpin ball|duckpin;4.9
Candlepin bowling ball|candlepin ball|candlepin;4.5
Snooker ball|snooker;2.07
Roulette ball|roulette;0.75
Magic 8 Ball|magic eight ball;4
Hamster ball;7
Ball pit ball|ball pit;2.75
Christmas ornament ball (standard size)|christmas ornament|ornament;2.6
Human eyeball|eyeball;0.95
The Times Square New Year's Eve ball|times square ball|new years eve ball|new years ball|ball drop;144,150
Epcot's Spaceship Earth (the giant golf ball)|epcot ball|spaceship earth|epcot;1980
Bouncy ball (vending machine size)|bouncy ball;1.06
Cannonball (a 12-pounder)|cannonball|cannon ball;4.5
Disco ball (the common 12-inch size)|disco ball|mirror ball;12
Classroom globe|globe;12
Tetherball;8.3
Super Ball (the Wham-O original)|super ball|superball;1.9
Hockey puck (not a ball)|hockey puck|puck|hockey|ice hockey;3
Meatball;2
Poke Ball|pokeball|poke ball;3
""", 'Mixed Bag')
for _ in range(3): BLL.pop(max(BLL))
for _t, _s in ((3, '3 inches'), (8, '8 inches'), (1.5, '1.5 inches'), (10, '10 inches'), (5, '5 inches')):
    closest(f'Name a ball (from any sport or game, or any famous ball) that is closest to {_s} across', 'Mixed Bag', 'k-ballsize', 'ballsize', _t,
            _s, BLL, _fmt_in, 'ratio', 3)
