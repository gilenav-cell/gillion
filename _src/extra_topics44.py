# Batch 44 (27 Dec, morning): Closest round 27. Each answer shows the figure used. Figures are from memory; rounded ones say "about".

CNT = _nl('counties', """
Texas;254
Georgia;159
Virginia (95 counties, or 133 with its independent cities)|virginia;95,133
Kentucky;120
Missouri;114
Kansas;105
Illinois;102
North Carolina;100
Iowa;99
Tennessee;95
Nebraska;93
Indiana;92
Ohio;88
Minnesota;87
Michigan;83
Mississippi;82
Oklahoma;77
Arkansas;75
Wisconsin;72
Alabama;67
Florida;67
Pennsylvania;67
South Dakota;66
Colorado;64
Louisiana (they are called parishes)|louisiana;64
New York;62
California;58
Montana;56
West Virginia;55
North Dakota;53
South Carolina;46
Idaho;44
Washington|washington state;39
Oregon;36
New Mexico;33
Utah;29
Maryland;23
Wyoming;23
New Jersey;21
Alaska (19 boroughs, or 30 counting its census areas)|alaska;19,30
Nevada;16
Maine;16
Arizona;15
Massachusetts;14
Vermont;14
New Hampshire;10
Connecticut;8
Hawaii;5
Rhode Island;5
Delaware;3
""", GEO, ['A general word (name one specific state)|state|county|a state|counties',
           'Washington, D.C. (not a state, and it has no counties)|dc|washington dc|district of columbia|d.c.',
           'A county or city, not a state|henrico|chesterfield|richmond|hanover|los angeles county|cook county|fairfax|loudoun'])
for _t in (8, 30, 67, 100, 150):
    closest(f'Name a US state with closest to {_t} counties', GEO, 'k-counties', 'counties', _t, f'{_t} counties', CNT, lambda v: f'{int(v)} counties', 'ratio', 4)

TRK = _nl('tracklen', """
Isle of Man TT course|isle of man|isle of man tt;37.7
Nurburgring Nordschleife|nurburgring|nürburgring|nordschleife|the ring;12.9
Pikes Peak hill climb|pikes peak;12.4
Circuit de la Sarthe (Le Mans)|le mans|circuit de la sarthe|24 hours of le mans;8.47
Spa-Francorchamps|spa;4.35
Road America;4.05
Bathurst (Mount Panorama)|bathurst|mount panorama;3.86
Las Vegas Strip Circuit|las vegas grand prix|vegas f1|las vegas strip circuit;3.85
Jeddah Corniche Circuit|jeddah;3.84
Sebring;3.74
Baku City Circuit|baku;3.73
Silverstone;3.66
Suzuka;3.61
Monza;3.6
Watkins Glen;2.45,3.45
Circuit of the Americas|cota|circuit of the americas|austin f1;3.43
Miami International Autodrome|miami grand prix|miami f1|miami autodrome;3.36
Albert Park (Melbourne)|albert park|melbourne;3.28
Yas Marina (Abu Dhabi)|abu dhabi|yas marina;3.28
Virginia International Raceway|vir;3.27
Marina Bay (Singapore)|singapore|marina bay;3.07
Imola;3.05
Circuit Gilles Villeneuve (Montreal)|montreal|circuit gilles villeneuve;2.71
Interlagos;2.68
Talladega Superspeedway|talladega;2.66
Zandvoort;2.65
Road Atlanta;2.54
Daytona International Speedway|daytona;2.5
Indianapolis Motor Speedway|indy|indianapolis|ims|brickyard|the brickyard|indy 500;2.5
Pocono Raceway|pocono;2.5
Aintree (the Grand National course)|aintree|grand national;2.25
Laguna Seca;2.24
Circuit de Monaco|monaco;2.07
Michigan International Speedway|michigan speedway|michigan;2
Sonoma Raceway|sonoma;1.99,2.52
Ascot;1.75
Atlanta Motor Speedway|atlanta;1.54
Charlotte Motor Speedway|charlotte;1.5
Texas Motor Speedway|texas;1.5
Las Vegas Motor Speedway|las vegas;1.5
Kansas Speedway|kansas;1.5
Homestead-Miami Speedway|homestead;1.5
Belmont Park|belmont;1.5
Darlington Raceway|darlington;1.366
Nashville Superspeedway|nashville;1.33
Gateway (World Wide Technology Raceway)|gateway;1.25
Colonial Downs (New Kent, the dirt track)|colonial downs;1.25
Saratoga Race Course|saratoga;1.125
New Hampshire Motor Speedway|new hampshire|loudon;1.058
Dover Motor Speedway|dover;1
Phoenix Raceway|phoenix;1
Churchill Downs|kentucky derby;1
Pimlico|preakness;1
Santa Anita;1
Del Mar;1
Keeneland;1.0625
Kentucky Speedway|kentucky;1.5
Chicagoland Speedway|chicagoland|chicago;1.5
Auto Club Speedway (Fontana)|fontana|auto club speedway|california speedway;2
The Milwaukee Mile|milwaukee mile|milwaukee;1
Iowa Speedway|iowa;0.875
Richmond Raceway|richmond|rir|richmond international raceway;0.75
North Wilkesboro Speedway|north wilkesboro;0.625
Bristol Motor Speedway|bristol;0.533
Martinsville Speedway|martinsville;0.526
Eldora Speedway|eldora;0.5
South Boston Speedway|south boston|sobo;0.4
Langley Speedway|langley;0.395
Bowman Gray Stadium|bowman gray;0.25
A standard running track (400 meters)|running track|track|high school track|400 meter track|a track|olympic track;0.249
An Olympic speed-skating oval (400 meters)|speed skating oval|speed skating|speed skating track;0.249
An Olympic velodrome (250 meters)|velodrome;0.155
An indoor running track (200 meters)|indoor track;0.124
A short-track speed-skating oval (111 meters)|short track|short track speed skating;0.069
""", SP, ['A general word (name one specific track)|racetrack|speedway|a racetrack|nascar|f1|formula 1|circuit|race track|oval'])
def _fmt_trk(v): return f'about {v:g} miles' if v >= 0.3 else f'about {int(round(v * 5280, -1)):,} feet'
for _t, _s in ((0.5, 'half a mile'), (1, '1 mile'), (1.5, '1.5 miles'), (2.5, '2.5 miles'), (4, '4 miles')):
    closest(f'Name a racetrack (for cars, horses, bikes, skaters or runners) where one lap is closest to {_s}', SP, 'k-tracklen', 'tracklen', _t, _s, TRK, _fmt_trk, 'ratio', 4)

COL = _nl('collegeyear', """
Al-Azhar University (Cairo)|al-azhar|al azhar;970
Hogwarts (founded around 990, in the books)|hogwarts;990
University of Bologna|bologna;1088
University of Oxford|oxford;1096
University of Cambridge|cambridge;1209
Heidelberg University|heidelberg;1386
University of St Andrews|st andrews|saint andrews;1413
University of Edinburgh|edinburgh;1583
Trinity College Dublin|trinity college|trinity;1592
Harvard;1636
William & Mary|william and mary|w&m|college of william and mary;1693
Yale;1701
University of Pennsylvania (Penn)|penn|upenn|university of pennsylvania;1740
Princeton;1746
Washington and Lee|w&l|washington & lee;1749
Columbia;1754
Brown;1764
Rutgers;1766
Dartmouth;1769
Hampden-Sydney|hampden sydney;1775
University of Georgia|georgia|uga;1785
University of Pittsburgh (Pitt)|pitt|pittsburgh|university of pittsburgh;1787
Georgetown;1789
University of North Carolina|north carolina|unc|chapel hill|carolina;1789
University of Vermont|vermont|uvm;1791
University of Tennessee|tennessee;1794
University of Louisville|louisville;1798
University of South Carolina|south carolina;1801
West Point (US Military Academy)|west point|army|us military academy;1802
Ohio University;1804
Miami University (Ohio)|miami of ohio|miami ohio|miami university;1809
University of Michigan|michigan|umich;1817
University of Virginia|virginia|uva;1819
University of Cincinnati|cincinnati;1819
Indiana University|indiana|iu;1820
George Washington University|george washington|gw|gwu;1821
McGill;1821
University of Toronto|toronto;1827
University of Richmond|richmond|ur|spiders;1830
Randolph-Macon|randolph macon|rmc;1830
University of Alabama|alabama|bama;1820,1831
NYU|new york university;1831
Xavier;1831
Wake Forest;1834
Tulane;1834
Emory;1836
Davidson;1837
VCU|virginia commonwealth university|virginia commonwealth;1838
Duke;1838
VMI|virginia military institute;1839
Longwood;1839
Boston University|bu;1839
University of Missouri|missouri|mizzou;1839
Notre Dame;1842
Villanova;1842
The Citadel|citadel;1842
Naval Academy (Navy)|navy|naval academy|annapolis|us naval academy;1845
Baylor;1845
University of Iowa|iowa;1847
Ole Miss|university of mississippi|mississippi;1848
University of Wisconsin|wisconsin;1848
University of Sydney|sydney;1850
Florida State|fsu;1851
Northwestern;1851
University of Florida|florida|uf|gators;1853
Penn State|pennsylvania state;1855
Michigan State|msu;1855
Butler;1855
Auburn;1856
University of Maryland|maryland|umd;1856
LSU|louisiana state;1860
MIT;1861
University of Washington|washington|uw;1861
Boston College|bc;1863
University of Kansas|kansas|ku;1865
Cornell;1865
University of Kentucky|kentucky;1865
Virginia Union|vuu|virginia union university;1865
Howard;1867
University of Illinois|illinois;1867
West Virginia University|west virginia|wvu;1867
Morehouse;1867
UC Berkeley (Cal)|berkeley|cal|uc berkeley|california;1868
Hampton University|hampton;1868
Purdue;1869
University of Nebraska|nebraska;1869
Ohio State|osu|the ohio state university;1870
Syracuse;1870
University of Arkansas|arkansas;1871
Virginia Tech|vt|vpi|hokies;1872
Vanderbilt;1873
BYU|brigham young;1875
University of Oregon|oregon;1876
Texas A&M|a&m|tamu;1876
Johns Hopkins|hopkins;1876
University of Colorado|colorado|cu|cu boulder;1876
University of Tokyo|tokyo;1877
Creighton;1878
USC|university of southern california|southern cal;1880
Spelman;1881
Tuskegee;1881
Marquette;1881
Virginia State|vsu|virginia state university;1882
University of Texas|texas|ut|ut austin;1883
Georgia Tech|gt;1885
Stanford;1885
University of Arizona|arizona;1885
Arizona State|asu;1885
NC State|north carolina state;1887
Gonzaga;1887
Clemson;1889
University of Oklahoma|oklahoma|ou;1890
University of Chicago|chicago|uchicago;1890
Caltech;1891
Juilliard;1905
James Madison|jmu;1908
Mary Washington|umw|university of mary washington;1908
Radford;1910
Rice;1912
UCLA;1919
University of Miami|miami|the u;1925
University of Houston|houston;1927
Old Dominion|odu;1930
Boise State;1932
Norfolk State|nsu;1935
George Mason|gmu;1949,1972
Air Force Academy|air force;1954
UNLV;1957
UC San Diego|ucsd;1960
Christopher Newport|cnu;1960
UCF|central florida;1963
Oral Roberts;1963
Liberty|liberty university;1971
University of Phoenix;1976
Northeastern;1898
Catholic University|catholic;1887
University of Utah|utah;1850
University of Minnesota|minnesota;1851
Iowa State;1858
Texas Tech;1923
TCU|texas christian;1873
SMU|southern methodist;1911
Marshall;1837
Coastal Carolina;1954
Appalachian State|app state;1899
East Carolina|ecu;1907
Elon;1889
High Point University|high point;1924
UConn|connecticut|university of connecticut;1881
UMass|massachusetts|university of massachusetts;1863
Temple;1884
Drexel;1891
University of Delaware|delaware;1743,1833
Towson;1866
American University|american;1893
Reynolds Community College (Richmond)|reynolds|j sargeant reynolds|jsr;1972
Brightpoint (John Tyler) Community College|john tyler|brightpoint;1967
""", 'History', ['A general word (name one specific school)|college|university|school|a college|community college|high school|hbcu|ivy league|trump university|state school'])
for _t in (1700, 1790, 1850, 1890, 1960):
    closest(f'Name a college or university founded closest to {_t}', 'History', 'k-collegeyear', 'collegeyear', _t, str(_t), COL, lambda v: f'about {int(v)}' if v < 1100 else str(int(v)), 'abs', 50)

WAT = _nl('watts', """
The Sun|sun;3.8e26
The whole world's electricity use (on average)|world|the world|earth;3400000000000
A bolt of lightning (at its peak)|lightning|lightning bolt|bolt of lightning;10000000000,1000000000000
The whole United States (on average)|united states|usa|america|the us;480000000000
Three Gorges Dam|three gorges dam|three gorges;22500000000
New York City (all of it, on average)|new york city|nyc|new york;6000000000
Iron Man's arc reactor (3 gigajoules a second, in the movie)|arc reactor|iron man;3000000000
Hoover Dam (at full output)|hoover dam;2080000000
The DeLorean time machine (1.21 gigawatts)|delorean|back to the future|flux capacitor|1.21 gigawatts|time machine;1210000000
A nuclear reactor|nuclear reactor|nuclear power plant|nuclear plant|power plant;1000000000
An aircraft carrier's reactors|aircraft carrier;194000000
A large data center|data center|ai data center;100000000
A Boeing 747 in flight|747|jumbo jet|airplane|plane;90000000
The outside of the Sphere in Las Vegas|sphere|las vegas sphere|the sphere;28000000
A diesel locomotive|locomotive|train|diesel locomotive;3300000
A big wind turbine|wind turbine|windmill;3000000
A Tesla Model S Plaid's motors (1,020 horsepower)|tesla|tesla plaid|model s plaid|electric car|tesla motor;760000
The Luxor light beam (Las Vegas)|luxor|luxor beam|luxor light;315000
A Tesla Supercharger|supercharger|tesla supercharger;250000
A typical car engine (200 horsepower)|car engine|car|engine;150000
The International Space Station's solar arrays|iss|space station|international space station;100000
A home EV charger (Level 2)|ev charger|car charger|home ev charger;7200
A hot tub|hot tub|jacuzzi;6000
A clothes dryer|dryer|clothes dryer;5000
A water heater|water heater|hot water heater;4500
A gas lawn mower (about 5 horsepower)|lawn mower|lawnmower|mower;3700
A central air conditioner|central air|central ac|air conditioner|ac|air conditioning;3500
An oven|oven|electric oven|stove;3000
Usain Bolt at full sprint (his peak)|usain bolt|sprinter|sprinting;2600
A chainsaw|chainsaw;2500
A hair dryer|hair dryer|blow dryer|hairdryer;1800
A dishwasher|dishwasher;1800
A space heater|space heater|heater;1500
An electric kettle|kettle|electric kettle;1500
An air fryer|air fryer;1500
A vacuum cleaner|vacuum|vacuum cleaner;1400
A toaster|toaster;1200
A clothes iron|iron|clothes iron;1200
A coffee maker|coffee maker|coffee machine|keurig;1000
A microwave|microwave|microwave oven;1000
A window air conditioner|window ac|window air conditioner|window unit;1000
An Instant Pot|instant pot|pressure cooker;1000
An e-bike motor (the US legal limit)|e-bike|ebike|electric bike;750
One horsepower (a horse, more or less)|horsepower|horse|one horsepower;746
A blender|blender;700
A treadmill|treadmill;700
A washing machine|washing machine|washer;500
A home solar panel (in full sun)|solar panel;400
A desktop gaming PC|desktop computer|gaming pc|computer|desktop|pc;300
A Tour de France rider (cruising)|cyclist|tour de france rider|bike rider|cycling;300
A PlayStation 5|ps5|playstation 5|playstation|xbox|game console;200
Voyager 1 today|voyager|voyager 1;200
A refrigerator (while running)|refrigerator|fridge;150
The Mars rover Perseverance|mars rover|perseverance|curiosity|rover;110
A resting human body (as heat)|human body|human|person|a person|body;100
A big TV|tv|television|flat screen;100
An electric blanket|electric blanket;100
A 100-watt guitar amp (a Marshall stack)|guitar amp|amp|marshall stack|amplifier;100
A candle (mostly heat)|candle;80
A ceiling fan|ceiling fan|fan;75
A laptop|laptop|macbook;60
An old 60-watt light bulb|incandescent bulb|60 watt bulb|old light bulb|incandescent light bulb|incandescent;60
A car headlight|headlight|headlights;55
A string of old-style Christmas lights|christmas lights;40
The human brain|brain|human brain;20
A phone on its charger|phone charger|phone|iphone charger|charging a phone|cell phone|iphone;5,20
A Wi-Fi router|router|wifi router|modem|wifi;10
An LED light bulb|led bulb|led light bulb|light bulb|led|lightbulb;9
A night light|night light|nightlight;4
A smart speaker (idle)|smart speaker|alexa|echo;3
A big FM radio station's transmitter|radio station|fm radio station|radio tower;100000
A portable generator|generator|portable generator;5000
A pool pump|pool pump;1500
A corded power drill|drill|power drill;800
An electric scooter|scooter|electric scooter;350
A Starlink dish|starlink;75
An LED flashlight|flashlight;3
A hamster on its wheel|hamster|hamster wheel;0.5
A laser pointer|laser pointer;0.005
A hearing aid|hearing aid;0.001
""", SCI, ['A general word (name one specific thing)|watt|watts|electricity|power|appliance|light|battery|energy',
           'Something known for its volts or its jolt, not a steady wattage|electric chair|taser|stun gun|defibrillator|electric fence|static shock|electric eel'])
def _fmt_wat(v):
    if v >= 1e15: return 'far beyond a trillion watts'
    if v >= 1e12: return f'about {v / 1e12:g} trillion watts'
    if v >= 1e9: return f'about {v / 1e9:g} billion watts'
    if v >= 1e6: return f'about {v / 1e6:g} million watts'
    return f'about {v:,g} watts'
for _t, _s in ((10, '10 watts'), (100, '100 watts'), (1000, '1,000 watts'), (5000, '5,000 watts'), (1e9, '1 billion watts (a gigawatt)')):
    closest(f'Name something that uses (or puts out) closest to {_s} of power', SCI, 'k-watts', 'watts', _t, _s, WAT, _fmt_wat, 'ratio', 10)

TVY = _nl('tvyear', """
I Love Lucy;1951
The Honeymooners|honeymooners;1955
Gunsmoke;1955
Leave It to Beaver;1957
The Twilight Zone|twilight zone;1959
Bonanza;1959
The Andy Griffith Show|andy griffith show|andy griffith;1960
The Flintstones|flintstones;1960
The Dick Van Dyke Show|dick van dyke show;1961
The Jetsons|jetsons;1962
The Beverly Hillbillies|beverly hillbillies;1962
Doctor Who|dr who;1963
General Hospital;1963
Gilligan's Island|gilligans island;1964
Bewitched;1964
The Addams Family|addams family;1964
Jeopardy!|jeopardy;1964
Days of Our Lives;1965
Star Trek;1966
Batman (the Adam West series)|batman;1966
The Monkees|monkees;1966
Mister Rogers' Neighborhood|mister rogers|mr rogers|mister rogers neighborhood;1968
60 Minutes|sixty minutes;1968
Sesame Street;1969
The Brady Bunch|brady bunch;1969
Scooby-Doo|scooby doo|scooby-doo where are you;1969
Monday Night Football;1970
The Mary Tyler Moore Show|mary tyler moore show|mary tyler moore;1970
All in the Family;1971
M*A*S*H|mash;1972
The Price Is Right|price is right;1972
Sanford and Son;1972
The Waltons|waltons;1972
Happy Days;1974
Little House on the Prairie|little house;1974
Good Times;1974
Saturday Night Live|snl;1975
The Jeffersons|jeffersons;1975
Wheel of Fortune;1975
Good Morning America|gma;1975
Charlie's Angels|charlies angels;1976
Laverne & Shirley|laverne and shirley;1976
The Muppet Show|muppet show|muppets;1976
Three's Company|threes company;1977
The Love Boat|love boat;1977
Dallas;1978
Taxi;1978
Mork & Mindy|mork and mindy;1978
Diff'rent Strokes|diffrent strokes|different strokes;1978
The Facts of Life|facts of life;1979
Magnum, P.I.|magnum pi|magnum;1980
Dynasty;1981
Hill Street Blues;1981
Cheers;1982
Family Ties;1982
Knight Rider;1982
The A-Team|a-team|a team;1983
The Cosby Show|cosby show;1984
Miami Vice;1984
Who's the Boss?|whos the boss;1984
Murder, She Wrote|murder she wrote;1984
The Golden Girls|golden girls;1985
MacGyver;1985
Growing Pains;1985
The Oprah Winfrey Show|oprah|oprah winfrey show;1986
ALF;1986
Pee-wee's Playhouse|pee wees playhouse;1986
Married... with Children|married with children;1987
Full House;1987
Star Trek: The Next Generation|next generation|tng|star trek tng;1987
The Wonder Years|wonder years;1988
Roseanne;1988
Murphy Brown;1988
Seinfeld;1989
The Simpsons|simpsons;1989
Saved by the Bell;1989
Baywatch;1989
Family Matters;1989
Cops;1989
Law & Order|law and order;1990
The Fresh Prince of Bel-Air|fresh prince|fresh prince of bel air;1990
Beverly Hills, 90210|90210|beverly hills 90210;1990
Twin Peaks;1990
In Living Color;1990
Home Improvement;1991
Rugrats;1991
The Real World|real world;1992
Melrose Place;1992
Barney & Friends|barney;1992
Martin;1992
The X-Files|x-files|x files;1993
Frasier;1993
Boy Meets World;1993
NYPD Blue;1993
Walker, Texas Ranger|walker texas ranger;1993
Mighty Morphin Power Rangers|power rangers;1993
Friends;1994
ER;1994
My So-Called Life|my so called life;1994
Party of Five;1994
Xena: Warrior Princess|xena;1995
The Drew Carey Show|drew carey show;1995
Everybody Loves Raymond|raymond;1996
3rd Rock from the Sun|third rock from the sun|3rd rock;1996
Sabrina the Teenage Witch|sabrina;1996
The Daily Show|daily show;1996
Blue's Clues|blues clues;1996
Buffy the Vampire Slayer|buffy;1997
South Park;1997
King of the Hill;1997
Ally McBeal;1997
The View|view;1997
Dawson's Creek|dawsons creek;1998
Will & Grace|will and grace;1998
Sex and the City|satc;1998
That '70s Show|that 70s show;1998
The King of Queens|king of queens;1998
Charmed;1998
The Sopranos|sopranos;1999
SpongeBob SquarePants|spongebob;1999
Family Guy;1999
The West Wing|west wing;1999
Freaks and Geeks;1999
Law & Order: SVU|svu|law and order svu|special victims unit;1999
Who Wants to Be a Millionaire|millionaire;1999
Futurama;1999
Survivor;2000
CSI|csi crime scene investigation;2000
Gilmore Girls;2000
Malcolm in the Middle;2000
Curb Your Enthusiasm|curb;2000
Big Brother;2000
Scrubs;2001
24;2001
Alias;2001
Smallville;2001
The Amazing Race|amazing race;2001
Lizzie McGuire;2001
Fear Factor;2001
American Idol;2002
The Wire|wire;2002
The Bachelor|bachelor;2002
Monk;2002
Kim Possible;2002
Arrested Development;2003
The O.C.|the oc|oc;2003
One Tree Hill;2003
Two and a Half Men;2003
NCIS;2003
Chappelle's Show|chappelles show|chappelle show;2003
America's Next Top Model|americas next top model|antm;2003
Lost;2004
Desperate Housewives;2004
House|house md;2004
Entourage;2004
Veronica Mars;2004
Drake & Josh|drake and josh;2004
The Apprentice|apprentice;2004
Deadwood;2004
The Office|office;2005
Grey's Anatomy|greys anatomy|greys;2005
How I Met Your Mother|himym;2005
It's Always Sunny in Philadelphia|always sunny|its always sunny;2005
Supernatural;2005
Criminal Minds;2005
Prison Break;2005
Bones;2005
Dancing with the Stars|dwts;2005
Avatar: The Last Airbender|avatar the last airbender|last airbender|avatar;2005
Weeds;2005
My Name Is Earl;2005
Everybody Hates Chris;2005
30 Rock;2006
Friday Night Lights|fnl;2006
Dexter;2006
Heroes;2006
Hannah Montana;2006
Psych;2006
Ugly Betty;2006
The Real Housewives (of Orange County, the first one)|real housewives|housewives;2006
Top Chef;2006
Mad Men;2007
The Big Bang Theory|big bang theory|tbbt|big bang;2007
Gossip Girl;2007
Keeping Up with the Kardashians|kardashians|kuwtk;2007
iCarly;2007
Chuck;2007
Californication;2007
Phineas and Ferb;2007
Wizards of Waverly Place;2007
Breaking Bad;2008
Sons of Anarchy;2008
True Blood;2008
The Mentalist|mentalist;2008
Fringe;2008
Parks and Recreation|parks and rec;2009
Modern Family;2009
Glee;2009
Community;2009
The Vampire Diaries|vampire diaries|tvd;2009
The Good Wife|good wife;2009
Jersey Shore;2009
RuPaul's Drag Race|drag race|rupauls drag race;2009
Shark Tank;2009
Pawn Stars;2009
Castle;2009
Archer;2009
The Walking Dead|walking dead|twd;2010
Downton Abbey;2010
Sherlock;2010
Adventure Time;2010
Pretty Little Liars|pll;2010
Justified;2010
Boardwalk Empire;2010
Blue Bloods;2010
Game of Thrones|got;2011
New Girl;2011
Suits;2011
Homeland;2011
American Horror Story|ahs;2011
Shameless;2011
Bob's Burgers|bobs burgers;2011
The Voice|voice;2011
Black Mirror;2011
Once Upon a Time;2011
Teen Wolf;2011
Veep;2012
Scandal;2012
Girls;2012
Arrow;2012
Duck Dynasty;2012
Gravity Falls;2012
Chicago Fire;2012
House of Cards;2013
Orange Is the New Black|oitnb;2013
Brooklyn Nine-Nine|brooklyn nine nine|brooklyn 99|b99;2013
Peaky Blinders;2013
The Blacklist|blacklist;2013
Rick and Morty;2013
Vikings;2013
The Americans|americans;2013
True Detective;2014
Fargo;2014
Black-ish|blackish;2014
Outlander;2014
The Flash|flash;2014
How to Get Away with Murder|htgawm;2014
Silicon Valley;2014
BoJack Horseman|bojack;2014
Jane the Virgin;2014
Last Week Tonight;2014
Better Call Saul|bcs;2015
Schitt's Creek|schitts creek;2015
Narcos;2015
Empire;2015
Mr. Robot|mr robot;2015
Daredevil;2015
Stranger Things;2016
The Crown|crown;2016
This Is Us;2016
Westworld;2016
Atlanta;2016
The Good Place|good place;2016
Fleabag;2016
Riverdale;2017
The Handmaid's Tale|handmaids tale;2017
Ozark;2017
Big Little Lies;2017
Young Sheldon;2017
The Marvelous Mrs. Maisel|mrs maisel|marvelous mrs maisel;2017
Money Heist;2017
13 Reasons Why|thirteen reasons why;2017
Mindhunter;2017
Succession;2018
Yellowstone;2018
Barry;2018
Killing Eve;2018
Cobra Kai;2018
You;2018
Bluey;2018
The Mandalorian|mandalorian|mando;2019
Euphoria;2019
The Boys|boys;2019
The Witcher|witcher;2019
Chernobyl;2019
Watchmen;2019
The Morning Show|morning show;2019
The Umbrella Academy|umbrella academy;2019
What We Do in the Shadows;2019
Ted Lasso;2020
Bridgerton;2020
The Queen's Gambit|queens gambit;2020
Tiger King;2020
Emily in Paris;2020
The Last Dance|last dance;2020
Love Is Blind;2020
Outer Banks|obx;2020
Squid Game;2021
The White Lotus|white lotus;2021
Yellowjackets;2021
Only Murders in the Building|only murders;2021
Hacks;2021
WandaVision;2021
Loki;2021
Mare of Easttown;2021
Abbott Elementary;2021
Invincible;2021
Arcane;2021
Severance;2022
The Bear|bear;2022
Wednesday;2022
House of the Dragon;2022
Andor;2022
The Rings of Power|rings of power;2022
Heartstopper;2022
Tulsa King;2022
The Last of Us|last of us;2023
Beef;2023
The Diplomat|diplomat;2023
Poker Face;2023
Shrinking;2023
Jury Duty;2023
Daisy Jones & the Six|daisy jones and the six|daisy jones;2023
Shogun|shōgun;2024
Fallout;2024
Baby Reindeer;2024
The Penguin|penguin;2024
Nobody Wants This;2024
3 Body Problem|three body problem;2024
Landman;2024
The Pitt|pitt;2025
Adolescence;2025
The Studio|studio;2025
Paradise;2025
Pluribus;2025
Alien: Earth|alien earth;2025
The Tonight Show|tonight show;1954
I Dream of Jeannie;1965
The Electric Company|electric company;1971
Family Feud;1976
CHiPs|chips;1977
Fantasy Island;1977
SportsCenter;1979
Letterman (Late Night 1982, Late Show 1993)|letterman|late night with david letterman|late show with david letterman|david letterman;1982,1993
Reading Rainbow;1983
Night Court;1984
Designing Women;1986
A Different World|different world;1987
Teenage Mutant Ninja Turtles|tmnt|ninja turtles;1987
Dragon Ball Z|dbz;1989,1996
Doug;1991
Mad About You;1992
Animaniacs;1993
Late Night with Conan O'Brien|conan|conan obrien;1993
Living Single;1993
The Nanny|nanny;1993
Bill Nye the Science Guy|bill nye;1993
Sister, Sister|sister sister;1994
The Magic School Bus|magic school bus;1994
Wishbone;1995
Arthur;1996
Hey Arnold!|hey arnold;1996
Moesha;1996
Pokémon|pokemon;1997,1998
Teletubbies;1997
The Challenge|challenge;1998
Dora the Explorer|dora;2000
Even Stevens;2000
The Fairly OddParents|fairly oddparents|fairly odd parents;2001
The Bernie Mac Show|bernie mac show;2001
Reba;2001
Jimmy Neutron;2002
George Lopez;2002
That's So Raven|thats so raven;2003
The Bachelorette|bachelorette;2003
American Dad!|american dad;2005
Zoey 101;2005
The Suite Life of Zack & Cody|suite life|suite life of zack and cody;2005
The Colbert Report|colbert report;2005
Hell's Kitchen|hells kitchen;2005
Yo Gabba Gabba!|yo gabba gabba;2007
Victorious;2010
MasterChef|masterchef;2010
The Great British Bake Off|great british bake off|great british baking show|bake off;2010
Key & Peele|key and peele;2012
PAW Patrol|paw patrol;2013
Love Island (UK 2015, US 2019)|love island;2015,2019
""", POP, ['A general word (name one specific show)|show|tv show|a show|series|sitcom|tv|cartoon|the news|reality tv'])
for _t in (1960, 1980, 1995, 2008, 2020):
    closest(f'Name a TV show that first aired closest to {_t}', POP, 'k-tvyear', 'tvyear', _t, str(_t), TVY, lambda v: str(int(v)), 'abs', 25)

SPC = _nl('species', """
Insects (all of them)|insects|bugs|insect;1000000
Beetles|beetle;400000
Flowering plants|flowering plants|flowers|plants;300000
Moths|moth;160000
Fungi (named so far)|fungi|mushrooms|fungus|mushroom;150000
Flies|fly;125000,160000
Trees|tree;73000
Snails and slugs|snails|snail|slugs;65000
Spiders|spider;51000
Fish|fishes;35000
Orchids|orchid;28000
Bees|bee;20000
Butterflies|butterfly;17500
Ants|ant;14000
Grasses|grass;12000
Mosses|moss;12000
Reptiles|reptile;12000
Birds|bird;11000
Ferns|fern;10500
Frogs and toads|frogs|frog|toads|toad;7600
Lizards|lizard;7000
Crabs|crab;7000
Mammals|mammal;6500
Ladybugs|ladybug|ladybirds;6000
Dragonflies and damselflies|dragonflies|dragonfly;3000,6300
Cockroaches|cockroach|roaches;4600
Snakes|snake;4000
Mosquitoes|mosquito;3600
Catfish;3000
Palms|palm|palm trees|palm tree;2600
Scorpions|scorpion;2500
Fleas|flea;2500
Rodents|rodent|mice and rats|mice|rats;2300
Fireflies|firefly|lightning bugs;2200
Starfish|sea stars|sea star;2000
Cacti|cactus|cactuses;1750
Bamboo|bamboos;1500
Bats|bat;1400
Tarantulas|tarantula;1000
Ticks|tick;900
Salamanders and newts|salamanders|salamander|newts;760
Carnivorous plants|carnivorous plant;700
Rays and skates|rays|stingrays|stingray|ray;630
Sharks|shark;540
Primates|primate|monkeys and apes|monkeys|monkey;520
Oaks|oak|oak trees;500
Parrots|parrot;400
Hummingbirds|hummingbird;366
Turtles and tortoises|turtle|turtles|tortoise|tortoises;360
Pigeons and doves|pigeon|dove|pigeons|doves;350
Marsupials|marsupial;335
Octopuses|octopus|octopi;300
Squirrels|squirrel;285
Owls|owl;250
Woodpeckers|woodpecker;240
Ducks, geese and swans|ducks|duck|geese|waterfowl;170
Roses|rose;150
Maples|maple;132
Pines|pine|pine trees;120
Lemurs|lemur;100
Whales, dolphins and porpoises|whales|whale|dolphins|dolphin|cetaceans|porpoises;94
Antelopes|antelope;91
Tulips|tulip;75
Sunflowers|sunflower;70
Rabbits and hares|rabbits|rabbit|hares|bunnies;60,70
Eagles|eagle;60
Seahorses|seahorse;46
Crows and ravens|crows|crow|ravens|raven;45
Deer;43,55
The cat family (wild cats, big and small)|cats|cat|wild cats|big cats|cat family;41
Falcons|falcon;40
The dog family (wolves, foxes, jackals, dogs)|dogs|dog|canines|canids|dog family;36
Seals, sea lions and walruses|seals|seal|sea lions|pinnipeds;33
Porcupines|porcupine;29
Crocodiles, alligators and their kin|crocodiles|crocodile|alligators|crocodilians|alligator;27
Vultures|vulture;23
Albatrosses|albatross;22
Armadillos|armadillo;21
Storks|stork;19
Penguins|penguin;18
Hedgehogs|hedgehog;17
Cranes|crane;15
Tuna;15
Otters|otter;13
Foxes (true foxes)|foxes|fox;12
Skunks|skunk;12
Bears|bear;8
Great apes (counting us)|apes|great apes|ape;8
Pelicans|pelican;8
Sea turtles|sea turtle;7
Horses, donkeys and zebras (the horse family)|horses|horse|equines|horse family;7
Salmon;7
Sloths|sloth;6
Flamingos|flamingo;6
Swans|swan;6
Rhinos|rhino|rhinoceros|rhinoceroses;5
Kiwis|kiwi;5
Monotremes (the platypus and the echidnas)|monotremes|echidna|echidnas;5
Kangaroos|kangaroo;4
Anteaters|anteater;4
Giraffes (one species, or four by the newer count)|giraffes|giraffe;1,4
Elephants|elephant;3
Zebras|zebra;3
Camels|camel;3
Raccoons|raccoon;3
Puffins|puffin;3
Hippos|hippo|hippopotamus;2
Bison|buffalo;2
Ostriches|ostrich;2
Amphibians|amphibian;8700
Eels|eel;800
Squid|squids;300
Llamas and their kin (llama, alpaca, guanaco, vicuna)|llamas|llama|alpacas|alpaca;4
Peafowl (peacocks)|peacocks|peacock|peafowl;3
Gorillas|gorilla;2
Turkeys|turkey;2
Chickens (one species)|chickens|chicken;1
Emu|emus;1
Humans|human|people|homo sapiens;1
Giant panda|panda|pandas;1
Koala|koalas;1
Platypus;1
Tiger|tigers;1
Lion|lions;1
""", SCI, ['A general word (name one specific kind)|animal|animals|plant|species|a species|creature',
           'Breeds are not species (every dog is one species, and so is every cow, pig, sheep or goat)|dog breeds|cat breeds|breeds|cows|cow|pigs|pig|sheep|goats|goat',
           'Dinosaurs (none living, unless you count birds)|dinosaurs|dinosaur'])
for _t, _s in ((3, '3'), (30, '30'), (300, '300'), (5000, '5,000'), (100000, '100,000')):
    closest(f'Name a kind of animal or plant (a group like bears, sharks or oaks) with closest to {_s} living species', SCI, 'k-species', 'species', _t, _s + ' species', SPC,
            lambda v: '1 species' if v == 1 else f'about {int(v):,} species', 'ratio', 10)

VIS = _nl('visitors', """
France (visitors from abroad)|france;100
Spain (visitors from abroad)|spain;94
Orlando (the whole city)|orlando;75
The United States (visitors from abroad)|usa|united states|america;72
New York City|new york|nyc|new york city;64
Italy (visitors from abroad)|italy;60
Chicago;55
Central Park;42
The National Mall (Washington)|national mall|the mall;25
Times Square;50
Los Angeles|la;50
Mexico (visitors from abroad)|mexico;45
Las Vegas|vegas;41
The United Kingdom (visitors from abroad)|uk|united kingdom|england|britain;41
Mall of America;40
Japan (visitors from abroad)|japan;37,42
Greece (visitors from abroad)|greece;36
Thailand (visitors from abroad)|thailand;35.5
Miami;27
Washington, D.C.|dc|washington dc|washington;26
Venice;25
San Francisco;23
London (visitors from abroad)|london;20
Canada (visitors from abroad)|canada;20
Dubai (visitors from abroad)|dubai;18
Myrtle Beach;18
New Orleans;18
Disney World's Magic Kingdom|magic kingdom|disney world|walt disney world|disney;17.7
Disneyland (California)|disneyland;17.3
Golden Gate National Recreation Area|golden gate national recreation area|golden gate park;17
Nashville;17
Blue Ridge Parkway;16.7
Universal Studios Japan;16
Egypt (visitors from abroad)|egypt;15.7
Tokyo Disneyland;15.1
Great Smoky Mountains National Park|great smoky mountains|smoky mountains|smokies|great smokies;12.2
EPCOT;12
Niagara Falls;12
The Colosseum|colosseum;12
Notre-Dame Cathedral|notre dame|notre-dame|notre dame cathedral;12
Disneyland Paris;10.4
Disney's Hollywood Studios|hollywood studios;10.3
The Great Wall of China|great wall|great wall of china;10
Pike Place Market;10
Golden Gate Bridge|golden gate;10
Islands of Adventure (Universal Orlando)|islands of adventure|universal orlando|universal;10
Branson;10
Hollywood Walk of Fame|hollywood|walk of fame|hollywood boulevard;10
Broadway (tickets sold in a season)|broadway;14
The Bahamas (with cruise passengers)|bahamas;11
Navy Pier (Chicago)|navy pier;9
The High Line (New York)|high line;8
Ocean City, Maryland|ocean city;8
Lake Mead National Recreation Area|lake mead;6
The Outer Banks|outer banks|obx;5
The Vietnam Veterans Memorial|vietnam memorial|vietnam veterans memorial|the wall;5
The San Diego Zoo|san diego zoo;4
Six Flags Magic Mountain|six flags|magic mountain;3.4
Hersheypark|hershey park;3.4
Georgia Aquarium;2.4
The National Zoo (Washington)|national zoo;1.8
Pearl Harbor (the USS Arizona Memorial)|pearl harbor|uss arizona;1.7
The Space Needle|space needle;1.3
Universal Studios Hollywood|universal studios hollywood|universal studios;9.7
Hawaii (the whole state)|hawaii;9.6
Disney's Animal Kingdom|animal kingdom;8.8
The Louvre|louvre;8.7
Lincoln Memorial;8
Australia (visitors from abroad)|australia;8
The Vatican Museums|vatican|vatican museums|sistine chapel;6.8
Ireland (visitors from abroad)|ireland;6.6
Oktoberfest (Munich)|oktoberfest;6.5
The Taj Mahal|taj mahal;6.5
The Eiffel Tower|eiffel tower;6.3
The British Museum|british museum;6
The Metropolitan Museum of Art|the met|met museum|metropolitan museum|metropolitan museum of art;5.7
The American Museum of Natural History (New York)|american museum of natural history|amnh;5
Grand Canyon National Park|grand canyon;4.9
Zion National Park|zion;4.9
The Sagrada Familia|sagrada familia|sagrada família;4.8
Yellowstone National Park|yellowstone;4.7
The Smithsonian Natural History Museum|smithsonian natural history|natural history museum|smithsonian;4.4
SeaWorld Orlando|seaworld|sea world;4.4
Jamaica (with cruise passengers)|jamaica;4.3
Rocky Mountain National Park|rocky mountain national park|rocky mountain;4.2
Yosemite National Park|yosemite;4.1
Cedar Point;4
Acadia National Park|acadia;3.9
The National Gallery of Art (Washington)|national gallery of art|national gallery;3.9
The Statue of Liberty|statue of liberty;3.7
Grand Teton National Park|grand teton|tetons;3.5
Olympic National Park|olympic national park;3.5
Macy's Thanksgiving Day Parade (along the route)|macys parade|macy's thanksgiving day parade|thanksgiving parade|macys thanksgiving parade;3.5
New Zealand (visitors from abroad)|new zealand;3.3
Glacier National Park|glacier;3.1
Arlington National Cemetery|arlington cemetery|arlington national cemetery|arlington;3
Dollywood;3
Joshua Tree National Park|joshua tree;3
The Smithsonian Air and Space Museum|air and space museum|air and space;1.9,3.2
Costa Rica (visitors from abroad)|costa rica;2.7
MoMA|museum of modern art;2.7
Alaska (the whole state)|alaska;2.7
Hot Springs National Park|hot springs;2.5
Busch Gardens Williamsburg|busch gardens;2.5
The Empire State Building's observatory|empire state building;2.5
Mount Rushmore;2.4
The Gateway Arch|gateway arch|st louis arch;2.4
The State Fair of Texas|state fair of texas|texas state fair;2.4
Iceland (visitors from abroad)|iceland;2.3
Kings Dominion;2
The Maldives|maldives;2
The Minnesota State Fair|minnesota state fair;1.9
The Hajj (Mecca)|hajj|mecca;1.8
Shenandoah National Park|shenandoah;1.7
The Alamo|alamo;1.6,2.5
Alcatraz;1.5
Machu Picchu;1.5
Arches National Park|arches;1.5
Biltmore Estate|biltmore;1.4
Death Valley National Park|death valley;1.4
Stonehenge;1.3
The Anne Frank House|anne frank house;1.2
Mardi Gras in New Orleans|mardi gras;1.2
Mount Vernon;1
Gettysburg (the battlefield park)|gettysburg;1
Times Square on New Year's Eve|new years eve times square|ball drop|new years eve;1
Maymont (Richmond)|maymont;0.8
Everglades National Park|everglades;0.8
The Virginia Museum of Fine Arts (Richmond)|vmfa|virginia museum of fine arts;0.7
The Rose Parade (along the route)|rose parade;0.7
Mammoth Cave National Park|mammoth cave;0.65
Graceland;0.6
Colonial Williamsburg (ticketed visitors)|colonial williamsburg|williamsburg;0.55
Wimbledon (the whole two weeks)|wimbledon;0.53
Denali National Park|denali;0.5
Sturgis Motorcycle Rally|sturgis;0.5
Monticello;0.4
The Indy 500 (on race day)|indy 500|indianapolis 500;0.33
Coachella (both weekends)|coachella;0.25
The State Fair of Virginia|state fair of virginia|virginia state fair|state fair;0.25
The Kentucky Derby (on Derby day)|kentucky derby;0.15
Antarctica (tourists in a season)|antarctica;0.12
Burning Man;0.075
The Super Bowl (in the stadium)|super bowl;0.07
Isle Royale National Park|isle royale;0.03
Gates of the Arctic National Park|gates of the arctic;0.011
Mount Everest (people who reach the top in a year)|everest|mount everest|mt everest;0.0008
""", GEO, ['A general word (name one specific place or event)|park|museum|city|beach|a museum|national park|theme park|zoo|the beach|amusement park'])
def _fmt_vis(v):
    if v >= 1: return f'about {v:g} million a year'
    n = v * 1e6
    return f'about {int(round(n, -3 if n >= 10000 else -2)):,} a year'
for _t, _s in ((1, '1 million'), (4, '4 million'), (12, '12 million'), (40, '40 million'), (0.3, '300,000')):
    closest(f'Name a place, attraction or event that draws closest to {_s} visitors in a typical recent year', GEO, 'k-visitors', 'visitors', _t, _s + ' visitors', VIS, _fmt_vis, 'ratio', 10)

SOL = _nl('solardiam', """
The Sun|sun;865000
Saturn's rings (edge to edge)|saturns rings|rings of saturn|saturn's rings|saturn rings;175000
Jupiter;86881
Saturn;72367
Uranus;31518
Neptune;30599
Jupiter's Great Red Spot|great red spot|red spot;10000
Earth;7918
Venus;7521
Mars;4212
Ganymede;3273
Titan;3200
Mercury;3032
Callisto;2995
Io;2264
The Moon|moon|our moon|luna;2159
Europa;1940
Triton;1682
Pluto;1477
Eris;1445
Haumea;1000
Titania;980
Rhea;949
Oberon;946
Iapetus;913
Makemake;888
Charon;753
Umbriel;727
Ariel;719
Dione;698
Tethys;660
Ceres;588
Olympus Mons (the volcano on Mars, at its base)|olympus mons;374
Vesta;326
Enceladus;313
Miranda;293
Mimas (the "Death Star" moon)|mimas;246
Psyche (the metal asteroid)|psyche;140
Arrokoth (Ultima Thule)|arrokoth|ultima thule;22
Phobos;14
Deimos;7.7
Halley's Comet|halley|halleys comet|halley's comet;7
The asteroid that killed the dinosaurs|dinosaur asteroid|chicxulub|chicxulub asteroid;6,9
Bennu;0.3
Apophis;0.21
""", SCI, ['A general word (name one specific thing)|planet|a planet|moon of jupiter|star|asteroid|comet|a moon|dwarf planet',
           'Something outside our solar system|milky way|andromeda|betelgeuse|polaris|sirius|black hole|north star|alpha centauri|galaxy'])
for _t, _s in ((2000, '2,000'), (7500, '7,500'), (30000, '30,000'), (500, '500'), (80000, '80,000')):
    closest(f'Name a planet, moon or anything else in our solar system that is closest to {_s} miles across', SCI, 'k-solardiam', 'solardiam', _t, _s + ' miles', SOL,
            lambda v: f'about {v:,g} miles', 'ratio', 10)
