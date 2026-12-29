# Batch 4: more kinds of Closest question, plus a few more one-off Rare topics.
KGROUP.update({'k-len-state': 'wordlen', 'k-len-country': 'wordlen', 'k-len-elem': 'wordlen', 'k-len-pres': 'wordlen'})
def letters_n(s): return len(re.sub(r'[^A-Za-z]', '', s))
fmt_let = lambda v: f'{int(v)} letters'
closest("Name a US state whose name has closest to 13 letters (spaces don't count)", ST, 'k-len-state', 'state', 13, '13 letters',
        {i: [letters_n(s_['name'])] for i, s_ in enumerate(states)}, fmt_let, 'abs', 8)
closest("Name a country whose name has closest to 15 letters (spaces don't count)", GEO, 'k-len-country', 'country', 15, '15 letters',
        {i: [letters_n(c['names'][0])] for i, c in enumerate(countries)}, fmt_let, 'abs', 9)
closest('Name a chemical element whose name has closest to 13 letters', SCI, 'k-len-elem', 'elem', 13, '13 letters',
        {i: [letters_n(e)] for i, e in enumerate(efame)}, fmt_let, 'abs', 8)
closest('Name a US president whose last name has closest to 10 letters', PR, 'k-len-pres', 'pres', 10, '10 letters',
        {i: [letters_n(last(p))] for i, p in enumerate(pres)}, fmt_let, 'abs', 6)

nbc = {}
for i, c in enumerate(countries):
    nb = [x for x in c['nb'] if x in ISO_IDX and {c['iso'], x} != {'US', 'CU'}]
    nbc[i] = [len(nb)]
    # Corrections checked by hand 29 Dec 2026. Two values = both accepted (sources differ).
    _fix = {'Zambia': (7, [7, 8]),      # Botswana: a 150 m border at Kazungula that some sources count
            'Botswana': (3, [3, 4]),
            'Brazil': (9, [9, 10]),     # French Guiana (France)
            'Suriname': (2, [2, 3]),    # French Guiana (France)
            'Spain': (4, [4, 5]),       # Gibraltar (UK)
            'Serbia': (9, [8]),         # the data counted Albania as well as Kosovo
            'Albania': (5, [4])}        # the data counted Serbia as well as Kosovo
    _f = _fix.get(c['names'][0])
    if _f and len(nb) == _f[0]: nbc[i] = _f[1]
closest('Name a country that shares a land border with closest to 7 other countries', GEO, 'k-borders', 'country', 7, '7 neighbors', nbc,
        lambda v: f'{int(v)} neighbors', 'abs', 7)

TVS = {'Friends': 10, 'The Office': 9, 'Seinfeld': 9, 'Game of Thrones': 8, 'Breaking Bad': 5, 'Lost': 6, 'How I Met Your Mother': 9,
       'The Big Bang Theory': 12, 'Modern Family': 11, 'Parks and Recreation': 7, 'The Sopranos': 6, 'Mad Men': 7, 'The Wire': 5, 'Cheers': 11,
       'Frasier': 11, 'M*A*S*H': 11, 'Full House': 8, 'The Fresh Prince of Bel-Air': 6, 'Scrubs': 9, '30 Rock': 7, 'Gilmore Girls': 7,
       'Gossip Girl': 6, 'One Tree Hill': 9, 'The O.C.': 4, 'Dexter': 8, 'Glee': 6, 'Suits': 9, 'House': 8, 'ER': 15, 'The West Wing': 7,
       'Sex and the City': 6, 'The Walking Dead': 11, 'Succession': 4, "Schitt's Creek": 6, 'Brooklyn Nine-Nine': 8, 'New Girl': 7,
       'Community': 6, 'Entourage': 8, 'Desperate Housewives': 8, 'Prison Break': 5, 'Buffy the Vampire Slayer': 7, "Dawson's Creek": 6,
       "That '70s Show": 8, 'Everybody Loves Raymond': 9, 'Will & Grace': 11, 'The X-Files': 11, 'The Golden Girls': 7, 'Home Improvement': 8,
       'Boy Meets World': 7, 'This Is Us': 6, 'Ozark': 4, 'The Crown': 6, 'Jersey Shore': 6, 'Arrested Development': 5, 'Stranger Things': 5}
TVS.update({'Battlestar Galactica': 4, 'Veronica Mars': 4, 'The Good Place': 4, 'Atlanta': 4, 'Barry': 4, 'Mr. Robot': 4, 'Killing Eve': 4, 'Hannah Montana': 4, 'Wizards of Waverly Place': 4, 'Drake & Josh': 4, "That's So Raven": 4, 'Knight Rider': 4, 'ALF': 4, 'Heroes': 4, 'Sherlock': 4, 'Never Have I Ever': 4, 'Sex Education': 4, 'The Umbrella Academy': 4, 'Felicity': 4, 'Twin Peaks': 3, 'Deadwood': 3, 'The Leftovers': 3, 'Avatar: The Last Airbender': 3, "Gilligan's Island": 3, 'Star Trek': 3, 'Derry Girls': 3, 'Narcos': 3, "Chappelle's Show": 3, 'Fleabag': 2, 'Lizzie McGuire': 2, 'Freaks and Geeks': 1, 'Firefly': 1, 'Insecure': 5, 'Friday Night Lights': 5, 'Six Feet Under': 5, 'Boardwalk Empire': 5, 'Fringe': 5, 'Chuck': 5, 'Alias': 5, 'The Brady Bunch': 5, 'The Twilight Zone': 5, 'Miami Vice': 5, 'Martin': 5, 'Living Single': 5, 'The Marvelous Mrs. Maisel': 5, 'Jane the Virgin': 5, 'Girls': 6, 'Better Call Saul': 6, 'Downton Abbey': 6, 'Peaky Blinders': 6, 'House of Cards': 6, 'The Americans': 6, 'Silicon Valley': 6, 'I Love Lucy': 6, 'The Nanny': 6, 'Justified': 6, 'Cobra Kai': 6, "The Handmaid's Tale": 6, 'Veep': 7, 'Orange Is the New Black': 7, 'Sons of Anarchy': 7, 'True Blood': 7, 'Pretty Little Liars': 7, 'Star Trek: The Next Generation': 7, 'Family Ties': 7, 'Scandal': 7, 'The Good Wife': 7, 'The Cosby Show': 8, 'Homeland': 8, 'The Vampire Diaries': 8, 'Charmed': 8, 'Monk': 8, 'Castle': 8, 'Family Matters': 9, 'Roseanne': 9, 'Beverly Hills, 90210': 10, 'Smallville': 10, 'Happy Days': 11, 'Married... with Children': 11, 'Shameless': 11, 'Bones': 12, 'Two and a Half Men': 12, 'Supernatural': 15, 'Gunsmoke': 20, 'Squid Game': 3, 'Yellowstone': 5, 'Keeping Up with the Kardashians': 20, '24': 9, 'Rugrats': 9, 'Saved by the Bell': 4})   # added 29 Dec 2026
TI = _idx('tvshow'); assert all(k in TI for k in TVS), [k for k in TVS if k not in TI]
for t in [4, 7, 10, 13]:
    closest(f'Name a finished hit TV show that ran for closest to {t} seasons', POP, 'k-tvseasons', 'tvshow', t, f'{t} seasons',
            {TI[k]: [v] for k, v in TVS.items()}, lambda v: f'{int(v)} seasons', 'abs', 8)

JER = numlist('jersey', """
Michael Jordan|jordan|mj;23
LeBron James|lebron;23,6
Tom Brady|brady;12
Kobe Bryant|kobe;24,8
Wayne Gretzky|gretzky;99
Babe Ruth;3
Patrick Mahomes|mahomes;15
Stephen Curry|steph curry|curry|steph;30
Derek Jeter|jeter;2
Jackie Robinson;42
Peyton Manning;18
Shaquille O'Neal|shaq;34,32
Magic Johnson|magic;32
Larry Bird|bird;33
Lionel Messi|messi;10
Cristiano Ronaldo|ronaldo;7
Pele;10
Jerry Rice;80
Barry Sanders;20
Walter Payton;34
Emmitt Smith;22
Joe Montana|montana;16
Dan Marino|marino;13
Brett Favre|favre;4
Aaron Rodgers|rodgers;12,8
Drew Brees|brees;9
Mickey Mantle|mantle;7
Lou Gehrig;4
Hank Aaron;44
Willie Mays;24
Ken Griffey Jr.|griffey|ken griffey;24
Kevin Durant|durant|kd;35,7
Tim Duncan|duncan;21
Dirk Nowitzki|dirk;41
Allen Iverson|iverson;3
Kareem Abdul-Jabbar|kareem;33
Bill Russell;6
Wilt Chamberlain|wilt;13
Giannis Antetokounmpo|giannis;34
Nikola Jokic|jokic;15
Luka Doncic|luka;77
Sidney Crosby|crosby;87
Alex Ovechkin|ovechkin;8
Mario Lemieux|lemieux;66
Lawrence Taylor;56
Ray Lewis;52
Rob Gronkowski|gronk;87
Travis Kelce|kelce;87
Deion Sanders|deion;21
Mike Trout|trout;27
Shohei Ohtani|ohtani;17
Aaron Judge|judge;99
David Ortiz|big papi|ortiz;34
Cal Ripken Jr.|cal ripken|ripken;8
Randy Moss|moss;84
Terrell Owens;81
Eli Manning;10
Josh Allen;17
Lamar Jackson|lamar;8
Joe Burrow|burrow;9
Jalen Hurts|hurts;1
Caitlin Clark;22
Tony Romo|romo;9
Dak Prescott|dak;4
Russell Wilson;3
Cam Newton;1
Michael Vick|vick;7
John Elway|elway;7
Troy Aikman|aikman;8
Ben Roethlisberger|roethlisberger|big ben;7
Joe Namath|namath;12
Jim Brown;32
Adrian Peterson;28
Marshawn Lynch;24
Derrick Henry;22
Odell Beckham Jr.|odell beckham|obj|odell;13
Reggie White;92
Bruce Smith;78
J.J. Watt|jj watt|watt;99
Aaron Donald;99
Dwyane Wade|wade|dwayne wade;3
Chris Paul|cp3;3
Paul Pierce;34
Scottie Pippen|pippen;33
Dennis Rodman|rodman;91
Charles Barkley|barkley;34
Hakeem Olajuwon|hakeem;34
Patrick Ewing|ewing;33
David Robinson;50
Karl Malone;32
John Stockton|stockton;12
Steve Nash;13
Kawhi Leonard|kawhi;2
Jayson Tatum|tatum;0
Russell Westbrook|westbrook;0
Damian Lillard|lillard|dame;0
Ja Morant;12
Victor Wembanyama|wemby|wembanyama;1
Derrick Rose;1
Vince Carter;15
Ichiro Suzuki|ichiro;51
Barry Bonds|bonds;25
Mark McGwire|mcgwire;25
Sammy Sosa|sosa;21
Alex Rodriguez|a rod|arod;13
Albert Pujols|pujols;5
Mariano Rivera|rivera;42
Roberto Clemente|clemente;21
Ted Williams;9
Joe DiMaggio|dimaggio;5
Nolan Ryan;34
Pete Rose;14
Mookie Betts;50
Bobby Orr;4
Gordie Howe;9
Connor McDavid|mcdavid;97
Mia Hamm;9
Alex Morgan;13
Tony Gwynn;19
Carmelo Anthony|carmelo|melo;15,7
Kevin Garnett|garnett|kg;21,5
Gale Sayers|sayers;40
Pat Tillman|tillman;40
Shawn Kemp|kemp;40
Bill Laimbeer|laimbeer;40
Mike Alstott|alstott;40
Henrik Zetterberg|zetterberg;40
Larry Csonka|csonka;39
Roy Campanella|campanella;39
Dave Parker;39
Curt Schilling|schilling;38
Doc Halladay|roy halladay|halladay;32,34
Tom Seaver|seaver;41
Eddie Mathews;41
Troy Polamalu|polamalu;43
Richard Petty|petty|the king;43
Dennis Eckersley|eckersley;43
Brad Daugherty|daugherty;43
Reggie Jackson|mr october;44
Jerry West|west;44
Pete Maravich|pistol pete|maravich;44
John Riggins|riggins;44
Willie McCovey|mccovey;44
Pedro Martinez|pedro;45
Bob Gibson|gibson;45
Gerrit Cole;45
Rudy Ruettiger|rudy;45
Andy Pettitte|pettitte;46
Tom Glavine|glavine;47
Mel Blount;47
Torii Hunter;48
Daryl Johnston|moose johnston;48
Ron Guidry|guidry;49
Tim Wakefield|wakefield;49
Clayton Kershaw|kershaw;22
Mike Piazza|piazza;31
Greg Maddux|maddux;31
Reggie Miller;31
Sandy Koufax|koufax;32
Franco Harris;32
O.J. Simpson|oj simpson;32
Tony Dorsett|dorsett;33
Bo Jackson;34,16
Earl Campbell;34
Frank Thomas|big hurt;35
Jerome Bettis|the bus|bettis;36
Doug Flutie|flutie;22,7
Ron Artest|metta world peace;37,15
Shaun Alexander;37
""", SP)
for t in [20, 40, 50, 75, 90]:
    closest(f'Name a famous athlete whose jersey number is closest to {t}', SP, 'k-jersey', 'jersey', t, f'No. {t}', JER, lambda v: f'No. {int(v)}', 'abs', 25)

MT = numlist('mountain', """
Mount Everest|everest;29032
Mount Kilimanjaro|kilimanjaro;19341
Denali|mount mckinley|mckinley;20310
K2;28251
Mount Fuji|fuji;12388
Matterhorn|the matterhorn;14692
Mount Rainier|rainier;14411
Mount St. Helens|mt st helens|st helens;8363
Pikes Peak;14115
Mont Blanc;15777
Mount Olympus|olympus;9570
Mount Rushmore|rushmore;5725
Mount Vesuvius|vesuvius;4203
Mount Washington;6288
Mount Whitney|whitney;14505
Mount Hood;11249
Mauna Kea;13803
Mount Etna|etna;11000
Mount Mitchell;6684
Aconcagua;22837
Mount Elbrus|elbrus;18510
Mount Shasta|shasta;14179
Half Dome;8839
Mount Sinai|sinai;7497
Ben Nevis;4413
Mount Kenya;17057
Mount Ararat|ararat;16854
Mount Logan;19551
Mount Cook|aoraki;12218
Mount Katahdin|katahdin;5269
Mount Rogers;5729
Mount Elbert;14440
Annapurna;26545
Kangchenjunga;28169
Lhotse;27940
Table Mountain;3558
Stone Mountain;1686
Clingmans Dome (Kuwohi)|clingmans dome|kuwohi;6643
Mount Le Conte|le conte|mt leconte;6593
Grandfather Mountain;5946
Mount Marcy|marcy;5344
Spruce Knob;4863
Brasstown Bald;4784
Mount Mansfield;4395
Snowdon|yr wyddfa;3560
Scafell Pike;3209
Old Rag|old rag mountain;3284
Camelback Mountain|camelback;2704
Sugarloaf Mountain (Rio)|sugarloaf;1299
Diamond Head;762
Whistler Mountain|whistler;7156
Guadalupe Peak;8751
Zugspitze;9718
Lassen Peak|mount lassen;10457
Mount Baker;10781
Mammoth Mountain;11053
Mount Adams;12281
Mount Erebus|erebus;12448
Humphreys Peak;12633
Mount Robson;12972
The Eiger|eiger;13015
Mount Kinabalu|kinabalu;13435
Grand Teton;13775
Longs Peak;14259
Popocatepetl|popocatépetl;17802
Nanga Parbat;26660
Krakatoa;2667
Mount Pinatubo|pinatubo;4875
Mauna Loa;13679
Mount Kosciuszko|kosciuszko;7310
Vinson Massif|mount vinson|vinson;16050
""", MIX)
for t, s in [(6000, '6,000 feet'), (14000, '14,000 feet'), (20000, '20,000 feet')]:
    closest(f'Name a famous mountain about {s} high (closest wins)', MIX, 'k-mountain', 'mountain', t, s, MT, lambda v: f'about {v:,.0f} ft', 'ratio', 2.5)

WAR = numlist('war', """
World War II|ww2|wwii|world war 2|second world war;1945
Civil War|american civil war|the civil war;1865
World War I|ww1|wwi|world war 1|first world war;1918
Vietnam War|vietnam;1975
Revolutionary War|american revolution|the revolution|war of independence|revolution;1783
Iraq War|iraq;2011
War in Afghanistan|afghanistan|afghanistan war;2021
Korean War|korea;1953
War of 1812;1815
Gulf War|desert storm|persian gulf war|operation desert storm;1991
Cold War;1991
Spanish-American War|spanish american war;1898
Mexican-American War|mexican american war|mexican war;1848
""", MIX)
for t in [1830, 1900, 1930, 1985]:
    closest(f'Name a war the United States was part of that ended closest to {t}', MIX, 'k-war', 'war', t, str(t), WAR, lambda v: f'ended {int(v)}', 'abs', 60)

add_ds('continent', [('Asia', []), ('Africa', []), ('Europe', []), ('North America', []), ('South America', []), ('Australia', ['oceania', 'australia and oceania']), ('Antarctica', [])])
C_AREA = [44.6, 30.4, 10.2, 24.7, 17.8, 8.5, 14.2]
C_POP = [4800, 1500, 745, 610, 440, 46, None]
for t, s in [(20, '20 million km²'), (40, '40 million km²')]:
    closest(f'Name the continent with a land area closest to {s}', GEO, 'k-cont-area', 'continent', t, s, {i: [v] for i, v in enumerate(C_AREA)},
            lambda v: f'about {v:g}M km²', 'ratio', 4)
for t, s in [(1000, '1 billion'), (50, '50 million')]:
    closest(f'Name the continent with a population closest to {s} people', GEO, 'k-cont-pop', 'continent', t, s, {i: [v] for i, v in enumerate(C_POP) if v},
            lambda v: (f'about {v/1000:g} billion' if v >= 1000 else f'about {v:g} million'), 'ratio', 5)

add_ds('hpbook', [("Sorcerer's Stone", ['philosophers stone', 'harry potter and the sorcerers stone', 'sorcerers stone', 'the sorcerers stone', 'book 1']),
                  ('Chamber of Secrets', ['the chamber of secrets', 'harry potter and the chamber of secrets', 'book 2']),
                  ('Prisoner of Azkaban', ['the prisoner of azkaban', 'azkaban', 'harry potter and the prisoner of azkaban', 'book 3']),
                  ('Goblet of Fire', ['the goblet of fire', 'harry potter and the goblet of fire', 'book 4']),
                  ('Order of the Phoenix', ['the order of the phoenix', 'harry potter and the order of the phoenix', 'book 5']),
                  ('Half-Blood Prince', ['the half blood prince', 'half blood prince', 'harry potter and the half blood prince', 'book 6']),
                  ('Deathly Hallows', ['the deathly hallows', 'harry potter and the deathly hallows', 'book 7'])])
closest('Name the Harry Potter book first published closest to 2002', POP, 'k-hpbook', 'hpbook', 2002, '2002',
        dict(enumerate([[1997], [1998], [1999], [2000], [2003], [2005], [2007]])), fmt_yr, 'abs', 8)
closest('Name the Harry Potter movie released closest to 2006', POP, 'k-hpmovie', 'hpbook', 2006, '2006',
        dict(enumerate([[2001], [2002], [2004], [2005], [2007], [2009], [2010, 2011]])), fmt_yr, 'abs', 8)

RVA = numlist('rvacity', """
New York|nyc|new york city;286
Los Angeles|la;2280
Chicago;617
Houston;1159
Phoenix;1956
Philadelphia|philly;207
San Antonio;1332
San Diego;2251
Dallas;1139
Jacksonville;554
Austin;1264
Columbus;342
Charlotte;247
Indianapolis|indy;493
San Francisco|sf;2435
Seattle;2350
Denver;1487
Washington, D.C.|washington|dc|washington dc;95
Nashville;524
Oklahoma City|okc;1121
El Paso;1690
Boston;474
Portland;2369
Detroit;443
Las Vegas|vegas;2071
Memphis;719
Louisville;455
Baltimore;128
Albuquerque;1627
Milwaukee;668
Tucson;1922
Sacramento;2373
Atlanta;469
Miami;829
Omaha;1017
Raleigh;139
Kansas City;933
Virginia Beach;95
Tampa;724
Minneapolis;965
Cleveland;354
New Orleans;894
Honolulu;4825
Orlando;663
Cincinnati;397
Pittsburgh;241
Fort Worth;1168
San Jose;2414
Tulsa;1027
""", GEO)
for t, s in [(250, '250'), (500, '500'), (1000, '1,000'), (2000, '2,000')]:
    closest(f'Name a major US city about {s} miles from Richmond, Virginia, in a straight line (closest wins)', GEO, 'k-rva', 'rvacity', t, f'{s} miles', RVA,
            lambda v: f'{v:,.0f} miles', 'ratio', 2.5)

# ── A few more one-off Rare topics ──
simple('sandwich', """
BLT
Grilled cheese
Peanut butter and jelly|pb&j|pbj|pb and j
Club|club sandwich
Reuben
Philly cheesesteak|cheesesteak
Turkey|turkey sandwich
Ham and cheese|ham
Tuna|tuna salad|tuna melt|tuna sandwich|tuna salad sandwich|tuna fish
Chicken|chicken sandwich|fried chicken sandwich
Bacon, egg and cheese|breakfast sandwich|egg sandwich|bacon egg and cheese|egg mcmuffin|sausage egg and cheese
Italian sub|italian|sub|hoagie
Meatball sub|meatball
Chicken parm|chicken parmesan|chicken parm sub
Fish sandwich|filet o fish|fried fish sandwich
Steak sandwich|steak and cheese
Wrap|chicken wrap|chicken caesar wrap|turkey wrap
Egg salad
French dip
Cuban|cubano
Hamburger|burger|cheeseburger
Pulled pork|barbecue|bbq
Po' boy|po boy|poboy
Banh mi
Chicken salad
Roast beef
Hot dog (if you count it)|hot dog
Sliders|slider
Buffalo chicken|buffalo chicken sandwich
Brisket sandwich|brisket
Corned beef
Salami
Veggie sandwich|veggie|vegetable sandwich
Italian beef
Sausage and peppers|sausage and pepper sub
Sloppy joe
Monte Cristo
Gyro
Panini
Lobster roll
Pastrami|pastrami on rye
Chicken bacon ranch
Pimento cheese|pimento cheese sandwich
Tomato sandwich
Peanut butter and banana|elvis sandwich|elvis
Crab cake sandwich|soft shell crab sandwich
Cucumber sandwich|tea sandwich
Patty melt
Grilled chicken sandwich
Muffuletta
Fluffernutter
Croque monsieur
Bologna|baloney
Caprese|caprese sandwich
Falafel
Pita|pita sandwich
Torta
Shawarma|doner kebab|chicken shawarma
Rachel
Dagwood
Hot Brown|kentucky hot brown
Chopped cheese
Beef on weck
Medianoche
Katsu sando|katsu sandwich
Liverwurst
Spam sandwich|spam
Bacon butty|bacon sandwich
Arepa
Cemita
Turkey Burger
Turkey Reuben
Chicken Club
Turkey Melt
Turkey Avocado
Pan bagnat
Chivito
Biscuit sandwich|chicken biscuit|sausage biscuit|ham biscuit
Bagel sandwich|bagel with lox|lox and bagel
Croissant sandwich|croissanwich
Ice cream sandwich
Open-faced sandwich|open faced
Thanksgiving leftover sandwich|gobbler|pilgrim|thanksgiving sandwich|the bobbie
Roast Beef Po' Boy|roast beef po boy
Meatloaf sandwich
Chicken cheesesteak
Roast pork sandwich|roast pork
Porchetta|porchetta sandwich
Pork tenderloin sandwich|tenderloin
McRib|rib sandwich
Grilled ham and cheese
Nutella sandwich|nutella
Peanut butter and honey
Jam sandwich|jelly sandwich
Mayo sandwich|mayonnaise sandwich
Chip butty
Sabich
Vada pav
Bocadillo
Smørrebrød|smorrebrod
Francesinha
Tramezzino
Choripán|choripan
Jibarito
Tripleta
Primanti's sandwich|primanti
Horseshoe
St. Paul sandwich
Runza
Spiedie
Pit beef
Half-smoke|half smoke
Sailor sandwich|sailor
Chicken cutlet|chicken cutlet sandwich
Eggplant parm
Peanut butter|peanut butter sandwich
Croque madame
Jambon-beurre|jambon beurre
Mortadella sandwich|mortadella
Pambazo
Pan con lechón|pan con lechon
Frita|frita cubana
Veal parm
Pork roll, egg and cheese|taylor ham egg and cheese|pork roll egg and cheese
Scrapple sandwich
Bombay sandwich
Kati roll|kathi roll
Tamago sando|egg sando
Fruit sando|fruit sandwich
Yakisoba pan
Roujiamo|rou jia mo
Bao|gua bao
Bifana
Fish finger sandwich
Ploughman's|ploughmans
Coronation chicken
Toastie|cheese toastie
Loose meat sandwich|loose meat|maid-rite|tavern sandwich
Gerber
Fried egg sandwich
Denver sandwich|western sandwich
Mother-in-law
Polish boy
Shrimp Po' Boy|shrimp po boy
Fried clam roll|clam roll
Fried catfish sandwich|catfish sandwich
Grouper sandwich
Banana Sandwich|banana and mayo
Pineapple sandwich
Fried green tomato BLT|fried green tomato sandwich
Hot chicken sandwich|nashville hot chicken sandwich
BBQ sandwich|barbecue sandwich|chopped bbq
Pulled chicken
Hot turkey sandwich|open-faced turkey
Hot roast beef sandwich|beef manhattan
Steak bomb
Prime rib sandwich
Tri-tip sandwich|tri tip sandwich
Tongue Sandwich
Chopped liver
Veggie burger
Portobello sandwich|portobello burger
Hummus wrap|hummus sandwich
Cheese sandwich|cheese and pickle
Ham sandwich
Ham salad
Deviled ham
Sardine sandwich
Onion sandwich
Sugar sandwich|butter and sugar
Butter sandwich|bread and butter
Cream Cheese and Jelly
Cream cheese and olive|olive sandwich
Vegemite sandwich|vegemite
Marmite sandwich|marmite
Crisp Sandwich
Manwich
Triple Decker
Melt
Hot ham and cheese
Hot pastrami
Zep
Wedge
Spuckie
Fat Sandwich|fat darrell
Luther burger
Juicy Lucy|jucy lucy
Slugburger
Butter Burger|butterburger
Limburger Sandwich
Leberkäse Sandwich|leberkase
Fischbrötchen|fischbrotchen
Broodje Kroket|kroket sandwich
Mitraillette
Prawn Sandwich|prawn mayo
Egg and cress|egg mayo
Blta
Salmon Sandwich|salmon burger
Shrimp roll
Crab roll
Oyster Loaf|peacemaker
""", ['Name a kind of sandwich'], FOOD)
simple('soup', """
Chicken noodle|noodle|noodles
Tomato
Clam chowder|chowder
Minestrone
French onion
Broccoli cheddar|broccoli cheese
Potato|loaded potato|baked potato
Vegetable|veggie
Chili
Chicken and dumplings|chicken dumpling|chicken n dumplings
Cream of chicken
Beef barley|beef and barley|barley
Ramen
Pho
Miso
Tortilla|chicken tortilla
Lentil
Split pea|pea
Bean soup|navy bean|ham and bean|15 bean|white bean
Taco soup
Zuppa Toscana
Pasta e fagioli|pasta fagioli|pasta fazool|pasta
Potato leek|leek and potato|leek
Cabbage soup|cabbage
Beef stew|stew|beef
Gumbo
Wonton
Egg drop
Butternut squash|squash
Italian wedding|wedding
Tortellini soup|tortellini|tortellini en brodo|brodo
Chicken gnocchi
Beer cheese soup|cheddar ale|beer cheese
Seafood chowder|fish chowder
She-crab soup|crab bisque|crab soup|she crab
Brunswick stew
Alphabet soup
Bone broth|broth|chicken broth|bouillon
Cream of mushroom|mushroom
Chicken soup
Chicken tortilla soup
Chicken and wild rice|wild rice soup|chicken wild rice
Turkey soup|turkey noodle
Vegetable beef|beef vegetable
Beef noodle|beef noodle soup
Hamburger soup
Cheeseburger soup
White chicken chili
Cheese soup|cheddar soup
Cream of broccoli
Cream of potato
Mushroom soup
Mushroom barley
Sweet potato soup
Corn soup
Shrimp bisque
Manhattan clam chowder|manhattan chowder
Chicken pot pie soup
Chicken enchilada soup|enchilada soup
Lemon chicken orzo
Dumpling soup
Cup Noodles|cup of noodles|instant noodles|maruchan|cup o noodles
Consomme
Tom kha|tom kha gai|coconut soup
Kimchi stew|kimchi jjigae
Caldo de res
Caldo de pollo
Sopa de fideo|fideo
Stone soup
Kreplach
Harira
Sinigang
Seaweed soup|miyeok guk
Khao soi
Gazpacho
Matzo ball
Lobster bisque|bisque
Black bean
Hot and sour
Tomato rice
Tomato basil
Borscht
Corn chowder|corn
Carrot ginger|carrot
Chili verde|green chili|pork green chili
Pumpkin soup|pumpkin
Cauliflower soup|cauliflower
Cream of asparagus|asparagus|asparagus soup
Cream of celery|celery
Tomato Bisque
Stuffed pepper soup
Lasagna soup
Peanut soup|virginia peanut soup
Oyster stew
Udon
Chicken and rice
Carrot soup
Pozole
Tom yum
Menudo
Vichyssoise
Mulligatawny
Albondigas|meatball soup
Avgolemono|lemon chicken soup|greek lemon soup
Bouillabaisse
Cioppino
Goulash
Oxtail soup|oxtail
Laksa
Sancocho
Caldo verde
Ribollita
Turtle soup|mock turtle soup
Scotch broth
Cock-a-leekie|cock a leekie
Sopa de lima
Tonkotsu
Ajiaco
Callaloo
Pepper pot|pepperpot
Mondongo
Egusi
Pepper soup
Okra soup
Stracciatella
Pappa al pomodoro
Pot-au-feu|pot au feu
Pistou
Shchi
Solyanka
Zurek
Snert
Waterzooi
Cullen skink
Booyah
Senate bean soup
Knoephla
Soft tofu stew|sundubu
Bun bo Hue
Rasam
Bird's nest soup|birds nest soup
Shark fin soup
Kubbeh soup|kubbeh
Yemenite soup|marak temani
Seolleongtang
Samgyetang
Doenjang jjigae
Tteokguk|rice cake soup
Yukgaejang
Galbitang
Tinola
Bulalo
Nilaga
Arroz caldo
Soto ayam|soto
Bakso
Sayur Asem
Bún riêu|bun rieu
Canh chua
Hủ tiếu|hu tieu
Boat noodles
Congee
Winter melon soup
West Lake beef soup
Sizzling rice soup
Crab and corn soup|crab corn soup|chicken corn soup
Herbal Soup
Dal|daal|dal soup
Sambar
Shorba
Fasolada
Sopa de ajo|garlic soup
Salmorejo
Ajo blanco|ajoblanco
Fabada
Potage
Garbure
Pea and Ham|ham and pea
15 bean soup|bean and bacon
Turkey chili
Cream of Spinach
Zucchini soup
Parsnip soup
Beet Soup
Cucumber soup|cold cucumber soup
Watermelon Gazpacho
Fruit soup|cherry soup
Light Soup
Mannish water
Chupe|chupe de camarones
Locro
Caldo gallego
Sopa azteca
Sopa De Frijol
Birria|birria consomé|consomé
Conch Chowder
Fish soup|fish stew
Ukha
Rassolnik
Okroshka
Kharcho
Lagman
Shurpa|chorba|ciorba
Tarator
Bob chorba
Halászlé|fisherman's soup
Barszcz
Rosół|rosol
Flaki
Kapuśniak|kapusniak|sauerkraut soup
Pickle soup|dill pickle soup
Krupnik
Liver Dumpling Soup
Kartoffelsuppe|german potato soup
Gulaschsuppe
Frittatensuppe|pancake soup
Yellow pea soup|ärtsoppa|artsoppa
Fiskesuppe|norwegian fish soup
Lohikeitto|salmon soup
Lamb Soup|lamb stew|irish stew
Burgoo
Oyster Chowder
Chicken corn chowder
Ham and potato
Kielbasa soup|sausage soup
Sausage and kale|kale soup|portuguese kale soup
Ravioli Soup
Chicken vegetable
Chicken and Stars|chicken & stars
Roasted red pepper|red pepper soup
Barley soup
Quinoa Soup
Dashi
Oden
Nabe|chanko nabe
Bak kut teh
Sup Buntut
Noodle Soup
Duck soup
Venison Stew
""", ['Name a kind of soup'], FOOD)
simple('color', """
Red
Blue
Green
Yellow
Purple
Orange
Pink
Black
White
Brown
Gray|grey
Teal
Turquoise
Maroon
Navy|navy blue
Gold
Silver
Violet
Indigo
Magenta
Lavender
Beige
Tan
Burgundy
Cyan
Lime|lime green
Olive
Coral
Salmon
Peach
Mint|mint green
Crimson
Scarlet
Aqua
Fuchsia
Periwinkle
Mauve
Chartreuse
Khaki
Ivory
Cream
Plum
Rose
Amber
Emerald
Sky blue|baby blue
Royal blue
Forest green
Hot pink
Light blue
Dark blue
Light green
Dark green
Neon green|neon
Rose gold
Bronze
Copper
Sage|sage green
Rust
Off-white|eggshell
Seafoam|seafoam green
Burnt orange
Mustard
Charcoal
Taupe
Sienna|burnt sienna
Cerulean
Vermilion
Ochre
Mahogany
Chestnut
Auburn
Chocolate
Mocha
Caramel
Sand
Champagne
Blush
Bubblegum|bubblegum pink
Raspberry
Cherry|cherry red
Ruby
Brick red|brick
Fire engine red|candy apple red
Tangerine
Apricot
Pumpkin
Goldenrod
Lemon|lemon yellow
Canary|canary yellow
Jade
Kelly green
Hunter green
Pine|pine green
Moss|moss green
Pistachio
Avocado
Cobalt
Sapphire
Azure
Denim
Midnight blue|midnight
Powder blue
Cornflower|cornflower blue
Robin's egg blue|robins egg
Tiffany blue
Carolina blue
Slate
Gunmetal|steel|steel blue
Pewter
Platinum
Onyx|jet black|ebony
Pearl
Lilac
Orchid
Amethyst
Eggplant|aubergine
Grape
Wine
Merlot
Oxblood
Puce
Terracotta|terra cotta
Umber|raw umber|burnt umber
Sepia
Ecru
Wheat
Saffron
Marigold
Honey
Butterscotch
Cinnamon
Carmine
Cerise
Cardinal
Thistle
Wisteria
Mulberry
Ultramarine
Prussian blue
Viridian
Celadon
Aquamarine
Macaroni and cheese
Tickle Me Pink
Purple Mountains' Majesty|purple mountains majesty
Atomic tangerine
Mango tango
Jazzberry jam
Razzmatazz
Timberwolf
Tumbleweed
Outer space
Inchworm
Dandelion
Laser lemon
Neon carrot
Shocking pink
Unmellow yellow
Screamin' green|screamin green
Bittersweet
Mauvelous
Gamboge
Xanadu
""", ['Name a color'], MIX)
simple('tree', """
Apple
Banana tree|banana
Oak
Lemon tree|lemon
Cherry|cherry blossom
Willow|weeping willow
Peach tree|peach
Pine
Maple
Birch
Olive
Avocado tree|avocado
Magnolia
Pear tree|pear
Persimmon
Baobab
Eucalyptus
Elm
Fig tree|fig
Walnut
Pecan
Juniper
Tree of heaven|ailanthus
Chestnut
Sassafras
Beech
Poplar|tulip poplar
Spruce
Mulberry
Plum
Redwood
Mangrove
Cedar
Cashew
Locust|black locust
Banyan
Aspen
Cypress
Bonsai
Teak
Coconut|coconut palm
Crabapple
Almond
Mahogany
Sumac
Dogwood
Brazil nut
Hickory
Bradford pear|callery pear
Macadamia
Acacia
Alder
Holly
Osage orange|hedge apple
Christmas tree|fir|douglas fir|fraser fir
Larch
Joshua tree
Catalpa
Dragon blood tree|dragon tree
Rowan|mountain ash
Crape myrtle|crepe myrtle
Mango tree|mango
Monkey puzzle
Neem
Ginkgo
Orange tree|orange
Ebony
Royal poinciana|flamboyant
Truffula tree|truffula
Jacaranda
Coffee
Paulownia|empress tree
Yew
Ash
Serviceberry
Sandalwood
Witch hazel
Tamarind
Quince
Nutmeg
Sycamore
Boxelder|box elder
Pomegranate
Clove
Cinnamon
Pistachio
Arborvitae|thuja
Durian
Nectarine
Guava
Sweetgum|sweet gum|gumball tree
Mimosa|silk tree
Date palm
Jackfruit
Cedar of Lebanon|lebanon cedar
Mesquite
Lychee
Hazel|hazelnut
Frangipani|plumeria
Rubber tree
Rosewood
Bristlecone pine|bristlecone
Hornbeam|ironwood
Black cherry
Cork oak|cork
Loquat
Kumquat
Breadfruit
Bay laurel|laurel|bay
Honey locust
Apricot
Scots pine|scotch pine
Norway spruce
Papaya
Grapefruit
American chestnut
Bald cypress
Ponderosa pine|ponderosa
Black gum|tupelo
Palm
Hackberry
Bodhi Tree|peepal|sacred fig
Black walnut
Balsa
Quaking aspen
Red cedar|eastern red cedar|western red cedar
Sitka spruce
Italian cypress
Coast redwood
English oak
Leyland cypress
Sugar maple
Stone pine|umbrella pine
Redbud
Ashoka
Tangerine|mandarin
Japanese maple
Longleaf pine
Balsam fir|balsam
Myrtle
Red maple
Lodgepole pine|lodgepole
Sequoia
Loblolly pine|loblolly
Blue spruce|colorado blue spruce
Bur oak
Live oak
Hemlock
Carob
Norway maple
Tulip tree|yellow poplar
Silver maple
Cottonwood
Pawpaw
Kentucky coffeetree|coffeetree
Wollemi pine|wollemi
Norfolk Island pine|norfolk pine
Whomping Willow
Sourwood
Hawthorn
Blackthorn
Pussy willow
Monterey cypress
Monterey pine
Pin oak
Buckeye|horse chestnut
White pine|eastern white pine
Linden
Strawberry Tree|arbutus
Sabal palm|cabbage palm|palmetto
Willow oak
Pinyon|piñon|pinyon pine
Pitch pine
Red pine|norway pine
Red oak
Cacao|cocoa tree
Dawn redwood|metasequoia
Manzanita
White oak
Jack pine
Sugar pine
Paper birch|white birch
Madrone|madrona
Lombardy poplar
Plane tree|london plane
Chestnut Oak
Slash pine
Kapok|ceiba
Deodar|deodar cedar
Palo verde
Pōhutukawa|pohutukawa
Sugi|japanese cedar|cryptomeria
Shagbark hickory|shagbark
Post oak
Paperbark|melaleuca
Blue gum
River birch
Noble fir
Lime
Tea tree
Bigleaf maple
Copper beech
Water oak
Bottlebrush
Yellow birch
Hinoki|hinoki cypress
Silver birch
Ylang-ylang|ylang ylang
Monkeypod|rain tree
Yoshino Cherry
Black willow
Eastern hemlock
Sweet Chestnut
White spruce
Royal palm
Kauri
Atlas cedar
Queen palm
Kukui|candlenut
Black pine|japanese black pine|austrian pine
Western hemlock
Black oak
Koa
Oil Palm
Marula
Black spruce
Aleppo pine
Butternut
Wych elm
Chinar
Argan
Alaska Cedar|yellow cedar
Sausage tree
Fever tree
Silver fir
Golden rain tree|goldenrain tree
Jarrah
American elm
Rimu
Sago palm
White fir
White Willow
Pagoda tree|japanese pagoda tree
Mugo pine|mugo
Chinese elm|lacebark elm
Field maple
Franklinia
Karri
Umbrella thorn|umbrella acacia
Red spruce
Slippery elm
She-oak|casuarina|australian pine
Engelmann spruce
Goat Willow
Whitebark pine
Grand fir
Fan palm|mexican fan palm
Ghost gum
Ohia|ʻōhiʻa lehua|ohia lehua
Mopane
Limber pine
Whitebeam
Incense cedar
Shortleaf pine
Siberian elm
Tōtara|totara
Red Fir
Katsura
Virginia pine
Korean Pine
Quiver tree
Zelkova
Sand Pine
Milo
Bottle tree|boab
Shea|shea tree
Elder|elderberry
Yellowwood
Hala|pandanus|screw pine
Smoke tree|smokebush
Sal
Fringe Tree
""", ['Name a kind of tree'], MIX)
simple('insect', """
Mosquito
Bee|honeybee|bumblebee
Cockroach|roach
Ant
Cricket
Butterfly
Ladybug
Praying mantis|mantis
Wasp
Dragonfly
Beetle
Cicada
Fly|housefly
Moth
Hornet
Firefly|lightning bug
Bed bug|bedbug
Murder hornet|asian giant hornet
Grasshopper
Termite
Silverfish
Locust
Flea
Yellow jacket|yellowjacket
Carpenter bee
Earwig
Caterpillar
Silkworm
Love bug|lovebugs|lovebug
Fire ant|carpenter ant|fire ants
Crane fly|mosquito hawk
Aphid
Horsefly
Mayfly
Killer bee|africanized bee
Gnat
Luna moth
No-see-um|midge|midges|no see um
Weevil
Botfly|bot fly
Tsetse fly
Stick bug|walking stick
Paper wasp
Antlion|doodlebug
Mealworm
Dung beetle
Katydid
Inchworm
Lice|louse
Japanese beetle
Tarantula hawk
Monarch|monarch butterfly
Damselfly
Bombardier beetle
Bullet ant
Thrips
Hawk moth|hummingbird moth|sphinx moth
Springtail
Maggot
Swallowtail
Rhinoceros beetle|hercules beetle|stag beetle
Painted lady
Kissing bug|assassin bug
Click beetle
Hoverfly|hover fly
Blowfly|bottle fly
Mole cricket
Caddisfly
Mealybug
Mud dauber
Emerald ash borer
Hornworm|tomato hornworm|cabbage worm
Black fly|blackfly
Sawfly
Camel cricket|cave cricket
Water strider
Blister beetle
Sand fly
Velvet ant|cow killer
Tent caterpillar|bagworm
Dobsonfly|hellgrammite
European hornet
Potato beetle|colorado potato beetle
Stink bug
Spongy moth|gypsy moth
Subterranean Termite
Death's-head hawkmoth|death's head moth
Cecropia moth|cecropia
Army ant
Deer fly
Robber fly
Leafhopper
Leafcutter ant|leaf cutter ant
Water bug|waterbug
Pantry moth|clothes moth
German cockroach
Scale insect|scale
Viceroy
Bald-faced hornet|bald faced hornet
Mason bee
Whitefly
Longhorn beetle|asian longhorned beetle
Jerusalem cricket
June bug
Fruit fly
American cockroach|palmetto bug
Spittlebug
Grub
Lanternfly|spotted lanternfly
Glowworm
Parasitic wasp|ichneumon wasp|ichneumon
Fig wasp
Boxelder bug
Rove beetle
Stonefly
Atlas moth
Leaf insect
Ground beetle
Asian Lady Beetle
Bark beetle|pine beetle
Diving beetle|water beetle
Darkling beetle
Tiger mosquito|asian tiger mosquito
Tiger beetle
Cochineal
Goliath beetle
Mourning cloak
Lacewing
Yellow fever mosquito|aedes|aedes aegypti
Scarab
Drain fly|moth fly
Woolly bear|woolly worm
Hornet Moth
Honeypot ant|honey ant
Argentine ant
Booklouse|book louse
Pharaoh ant
Mormon cricket
Orchid Mantis
Shield bug
Webworm
Flesh Fly
Weaver ant
Gall wasp
Carpet beetle
Scorpionfly
Fungus gnat
Madagascar hissing cockroach|hissing cockroach
Codling moth
Sweat bee
Whirligig beetle|whirligig
Glasswing
Cicada killer
Giant Weta|weta
Periodical cicada|17-year cicada|brood x
Stingless bee
Anopheles
Armyworm|cutworm
Tussock moth
Cucumber beetle
Bee Fly
Snakefly
Squash bug
Spider wasp
Emperor Moth
Horntail|wood wasp
Zebra longwing
Fig beetle|figeater beetle
Water scorpion
Jewel beetle|buprestid
Skipper
Lubber grasshopper|lubber
Cluster fly
Harvester ant
Birdwing
Buckeye butterfly|buckeye
Atlas beetle
Blue morpho|morpho
Titan beetle
Rose Chafer
Backswimmer
Leaf Beetle
Corn earworm|earworm
Cuckoo wasp
Peacock Butterfly
Sand flea|chigoe|jigger
Red admiral
Flea beetle
Sulphur butterfly|sulphur
Elephant beetle
Soldier beetle
Fritillary
Potter wasp
Leafcutter bee
Screwworm|screwworm fly
Treehopper
Thorn bug
Pavement ant
Tiger swallowtail
Sugar ant
Stable fly
Woolly Aphid
Crazy Ant
Tortoise beetle
Water boatman
Milkweed bug
Orchid Bee
Horn Fly
Greenfly
Harlequin bug
""", ['Name an insect'], MIX)
simple('dino', """
T. rex|tyrannosaurus rex|tyrannosaurus|t rex|trex|sharptooth|sharp tooth
Velociraptor|raptor
Pterodactyl
Triceratops|three horn|threehorn
Spinosaurus
Stegosaurus
Allosaurus
Ankylosaurus
Brachiosaurus
Brontosaurus|long neck|longneck
Dilophosaurus
Quetzalcoatlus
Mosasaurus
Giganotosaurus
Archaeopteryx
Parasaurolophus
Dimetrodon
Diplodocus
Apatosaurus
Iguanodon
Carnotaurus
Therizinosaurus
Pachycephalosaurus
Deinonychus
Utahraptor
Argentinosaurus
Indominus rex|indominus
Pteranodon
Megalosaurus
Baryonyx
Troodon
Compsognathus|compy
Microraptor
Albertosaurus
Ceratosaurus
Indoraptor
Styracosaurus
Tarbosaurus
Liopleurodon
Plesiosaurus|plesiosaur
Acrocanthosaurus
Carcharodontosaurus
Gallimimus
Elasmosaurus
Protoceratops
Patagotitan
Nanotyrannus
Kronosaurus
Coelophysis
Oviraptor
Dracorex
Gorgosaurus
Herrerasaurus
Ichthyosaurus|ichthyosaur
Deinocheirus
Suchomimus
Titanosaurus|titanosaur
Edmontosaurus
Rhamphorhynchus
Deinosuchus
Alamosaurus
Dreadnoughtus
Yutyrannus
Sinosauropteryx
Daspletosaurus
Nigersaurus
Dimorphodon
Sarcosuchus
Plateosaurus
Sauroposeidon
Psittacosaurus
Eoraptor
Amargasaurus
Maiasaura
Mamenchisaurus
Camarasaurus
Dromaeosaurus
Tylosaurus
Giraffatitan
Majungasaurus
Ornithomimus
Supersaurus
Barosaurus
Gigantoraptor
Hadrosaurus
Struthiomimus
Cryolophosaurus
Kentrosaurus
Pachyrhinosaurus
Torvosaurus
Tanystropheus
Mapusaurus
Torosaurus
Postosuchus
Saurolophus
Irritator
Corythosaurus
Zuul
Lambeosaurus
Saltasaurus
Borealopelta
Anzu
Tyrannotitan
Euoplocephalus
Chasmosaurus
Centrosaurus
Hypsilophodon
Rajasaurus
Ouranosaurus
Pyroraptor
Shantungosaurus
Concavenator
Megaraptor
Stygimoloch
Saurophaganax
Austroraptor
Anchiornis
Australovenator
Pentaceratops
Dakotaraptor
Yangchuanosaurus
Dryosaurus
Barney
Hatzegopteryx
Camptosaurus
Monolophosaurus
Neovenator
Nodosaurus
Atrociraptor
Alioramus
Guanlong
Sinraptor
Abelisaurus
Deltadromeus
Ichthyovenator
Einiosaurus
Lythronax
Rugops
Scelidosaurus
Sinornithosaurus
Polacanthus
Qianzhousaurus
Cetiosaurus
Pliosaurus
Saurornitholestes
Teratophoneus
Edmontonia
Archelon
Muttaburrasaurus
Citipati
Thescelosaurus
Beipiaosaurus
Mononykus
Tenontosaurus
Diabloceratops
Caudipteryx
Stegoceras
Sinoceratops
Nothronychus
Leaellynasaura
Buitreraptor
Kosmoceratops
Tupandactylus
Nasutoceratops
Wuerhosaurus
Pinacosaurus
Shonisaurus
Nothosaurus
Scutellosaurus
Tuojiangosaurus
Shunosaurus
Brachylophosaurus
Massospondylus
Huayangosaurus
Ornithocheirus
Hypacrosaurus
Sauropelta
Shuvuuia
Zuniceratops
Segnosaurus
Olorotitan
Saichania
Pelecanimimus
Ophthalmosaurus
Vulcanodon
Leptoceratops
Nyctosaurus
Charonosaurus
Dilong
Gryposaurus
Minmi
Alvarezsaurus
Erlikosaurus
Anchisaurus
Puertasaurus
Tsintaosaurus
Rapetosaurus
Europasaurus
Anhanguera
Prognathodon
Temnodontosaurus
Paralititan
Anchiceratops
Globidens
Thalassodromeus
Arrhinoceratops
Gastonia
Desmatosuchus
Medusaceratops
Miragaia
Isisaurus
Futalognkosaurus
Bajadasaurus
Kritosaurus
Pterodaustro
Omeisaurus
Brachytrachelopan
Opisthocoelicaudia
Rebbachisaurus
Jobaria
Prosaurolophus
Nemegtosaurus
Melanorosaurus
Riojasaurus
Dicraeosaurus
Dsungaripterus
Jeholopterus
Brontomerus
Styxosaurus
Henodus
Limaysaurus
Haplocanthosaurus
Tapejara
Platecarpus
Placodus
Rutiodon
Thalassomedon
Clidastes
""", ['Name a dinosaur (famous prehistoric reptiles count)'], SCI)
simple('organ', """
Heart
Brain
Lungs|lung
Liver
Kidneys|kidney
Stomach
Skin
Intestines|small intestine|large intestine|intestine|colon
Eyes|eye
Pancreas
Bladder
Spleen
Gallbladder
Appendix
Esophagus
Thyroid
Nose
Bones|skeleton|bone
Muscles|muscle
Teeth|tooth
Tonsils
Throat (pharynx)|throat|pharynx
Spinal cord
Mouth
Tongue
Ears|ear
Uterus
Ovaries|ovary
Prostate
Trachea|windpipe
Diaphragm
Adrenal glands|adrenal gland|adrenals
Pituitary gland|pituitary
Thymus
Blood vessels|veins|arteries|vein|artery|aorta|capillaries
Cornea or retina|cornea|retina|iris|lens of the eye
Vocal cords|voice box cords|vocal folds
Sinuses|sinus
Eardrum|inner ear|cochlea
Cerebellum|brain stem|brainstem|cerebrum|hippocampus|amygdala|frontal lobe
Hair and nails|hair|nails|fingernails|hair follicle|hair follicles
Gums|lips|uvula|epiglottis|taste buds
Tendons and ligaments|tendons|ligaments|tendon|ligament|cartilage|joints
Scrotum|clitoris|vulva|sex organs|genitals|reproductive organs
Bile duct|bile ducts
Blood|plasma
Larynx|voice box
Testes|testicles
Lymph nodes
Bone marrow
Salivary glands
Parathyroid
Pineal gland
Hypothalamus
Nerves
Ureters
Urethra
Fallopian tubes
Cervix
Vagina
Penis
Placenta
Breasts|mammary glands
Rectum
Anus
Bronchi
Mesentery
Seminal vesicles
Sweat glands
""", ['Name an organ in the human body'], SCI)
simple('subject', """
Math|mathematics
English
Science
History
Art
Music
Gym|pe|physical education|p e
Biology
Chemistry
Physics
Spanish
Algebra
Geometry
Social studies
Reading
Geography
Computer science|computers|coding
French
Calculus
Health
Language arts|ela
Speech|public speaking|debate
Orchestra
Recess|lunch
Business|marketing|entrepreneurship
Cooking|culinary arts|foods
Photography
Creative writing
Engineering
Robotics
Drama|theater|theatre
Economics|econ
Government|civics
Psychology
Band
Choir|chorus
Home economics|home ec
Shop|woodshop|wood shop
Latin
Literature
Writing
Statistics|stats
Trigonometry|trig
Anatomy
Earth science
Typing|keyboarding
Driver's ed|drivers ed|drivers education
Philosophy
German
Astronomy
Journalism
Spelling
Grammar
Handwriting|cursive|penmanship
Phonics
Vocabulary
Dance
Ceramics|pottery
Graphic design
Yearbook
Auto shop|auto mechanics
Welding
Cosmetology
Sewing
Environmental science
Geology
Marine biology
Physical science
Life science
Forensics
Pre-calculus|precalculus|precalc
Pre-algebra|prealgebra
Accounting
Personal finance|financial literacy
Sociology
Anthropology
Political science
Religion|world religions|theology|bible
Ethics
Logic
Humanities
Mythology
Art history
Music theory
Nutrition
ROTC|jrotc
Agriculture|ag|ffa
Chinese|mandarin
Japanese
Italian
Russian
Arabic
Hebrew
Greek
American Sign Language|asl|sign language
ESL|esl
Library
Technology|tech ed
Film|film class
Zoology
Botany
Ecology
Genetics
Organic chemistry|orgo
Linear algebra
Rhetoric
Kinesiology
""", ['Name a school subject'], MIX)
simple('cardgame', """
Poker|texas hold em|texas holdem
Blackjack|21
Solitaire
Uno
Go Fish
War
Spades
Hearts
Rummy|gin rummy|gin
Crazy Eights
Bridge
Old Maid
Euchre
Speed
Slapjack
Cribbage
Pokémon|pokemon cards|pokemon tcg|pokemon
Apples to Apples
Monopoly Deal
Yu-Gi-Oh!|yugioh|yu gi oh
Kings|kings cup|ring of fire
Memory|concentration|matching
FreeCell|free cell
Spider Solitaire|spider
Spoons
Pinochle
Canasta
BS|bullshit|cheat|i doubt it
Egyptian Rat Screw|ers|egyptian ratscrew
Phase 10
Skip-Bo|skip bo
Baccarat
Kings in the Corner
Garbage|trash
Nertz|nerts
Snap
Golf
Skyjo
Five Crowns
Dutch Blitz
Set
Taco Cat Goat Cheese Pizza
Sushi Go
Sequence
Mille Bornes
Pit
Rack-O|racko|rack o
Quiddler
Wizard
Oh Hell|oh heck
Spite and Malice
Tripoley
Michigan rummy
500|five hundred
Whist
Tonk
Bid whist
Casino
Thirty-One|31|scat
Kemps
Palace|shed
Ride the Bus
Screw Your Neighbor|chase the ace
Omaha
Three Card Poker|pai gow|caribbean stud|let it ride
Red Dog|acey deucey|in between
Spot It!|spot it
Sleeping Queens
Slamwich
What Do You Meme?|what do you meme
Unstable Unicorns
Joking Hazard
Lorcana|disney lorcana
Hearthstone
Pitch
Rook
President|scum
Exploding Kittens
Cards Against Humanity
Magic: The Gathering|magic the gathering|magic
Hand and Foot
Mao
Sheepshead
Skat
Piquet
Bezique
Faro
Hanafuda|koi koi
Big Two|deuces
Durak
Scopa
Briscola
Conquian
Bourré|booray
James Bond
Indian poker|blind mans bluff
The Mind
Love Letter
Coup
Dominion
Fluxx
Munchkin
Bang!|bang
Top Trumps
Happy Families
""", ['Name a card game'], MIX)
simple('dance', """
Ballet
Salsa
Hip hop|hip-hop
Tap
Waltz
Tango
Ballroom
Swing
Jazz
Line dancing|line dance
Breakdancing|breaking|break dancing
Macarena
Square dancing|square dance
Cha-cha|cha cha|cha cha slide
Electric Slide
Twerking|twerk
Foxtrot
Polka
Disco
Belly dancing|belly dance
Moonwalk
The Twist|twist
Contemporary
Modern
Country two-step|two step|two-step
Samba
Rumba
Merengue
Bachata
Flamenco
Irish step dance|irish dancing|river dance|riverdance
Hula
Charleston
Jitterbug
Quickstep
Conga|conga line
Cupid Shuffle
The Worm|worm
The Robot|robot
Floss|the floss
Limbo
Chicken Dance
Hokey Pokey
Dougie|the dougie
Running Man
Lindy Hop
Mambo
Zumba
The Wobble|wobble
Whip and Nae Nae|whip|nae nae
The Dab|dab
Griddy
The Carlton|carlton
The Sprinkler|sprinkler
YMCA|y.m.c.a.
The Hustle|hustle
Gangnam Style
Harlem Shake
Slow dance|slow dancing
Thriller
Shuffle|shuffling|melbourne shuffle
The Hora|hora
Pole dancing|pole dance
Voguing|vogue
Krumping|krump
Popping and locking|popping|locking|pop and lock
The Cabbage Patch|cabbage patch
The Roger Rabbit|roger rabbit
The Humpty Dance|humpty dance
The Mashed Potato|mashed potato
The Hand Jive|hand jive
The Time Warp|time warp
Crank That (Soulja Boy)|soulja boy|crank that
The Stanky Leg|stanky leg
The Renegade|renegade
West Coast Swing
Shag|carolina shag
Clogging
Contra dance|contra
Highland dance|highland fling
Dabke
Bhangra
Bollywood
Capoeira
Lambada
Paso doble
Jive
Viennese waltz
Bolero
Cumbia
Reggaeton|perreo
Kizomba
Tarantella
Can-can|cancan
Minuet
Mazurka
Cossack dance|hopak
Haka
Lion dance
Lyrical
Pointe
Interpretive dance|interpretive
Stepping|step|step dance
Majorette
Moshing|mosh|mosh pit
Headbanging
Grinding
Bunny Hop
Mexican hat dance|jarabe tapatio
Folklórico|folklorico|ballet folklorico
The Stroll|stroll
The Watusi|watusi
The Loco-Motion|locomotion|loco motion
The Bump|bump
The Shimmy|shimmy
Cakewalk
Soft shoe
Waacking
Tutting
Jookin|memphis jookin
Kathak
Bharatanatyam
Butoh
""", ['Name a dance or dance style'], MIX)
