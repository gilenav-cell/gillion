# Batch 25 (26 Dec): Closest round 18. Each answer shows the figure used.
def _num(v): return f'{v:,.0f}' if v == int(v) else f'{v:g}'
SRC = numlist('sportrecord', """
Joe DiMaggio's hitting streak (games)|dimaggio|joe dimaggio|hitting streak;56
Wilt Chamberlain's 100-point game|wilt|chamberlain|wilt chamberlain|100 point game;100
Kobe Bryant's 81-point game|kobe|kobe bryant;81
Michael Jordan's playoff-record 63 points|jordan|michael jordan;63
Cal Ripken Jr.'s consecutive games|ripken|cal ripken|iron man streak;2632
Lou Gehrig's consecutive games|gehrig|lou gehrig;2130
Pete Rose's career hits|pete rose|rose;4256
Nolan Ryan's career strikeouts|nolan ryan;5714
Cy Young's career wins|cy young;511
Rickey Henderson's career stolen bases|rickey henderson|henderson;1406
Ichiro's hits in one season|ichiro|ichiro suzuki;262
Hack Wilson's RBIs in one season|hack wilson;191
Orel Hershiser's scoreless innings streak|hershiser|orel hershiser;59
Johnny Vander Meer's back-to-back no-hitters|vander meer|johnny vander meer;2
Bob Gibson's 1968 ERA|bob gibson|gibson;1.12
Wayne Gretzky's career points|gretzky|wayne gretzky;2857
Martin Brodeur's career wins in goal|brodeur|martin brodeur;691
Eric Dickerson's rushing yards in one season|dickerson|eric dickerson;2105
Peyton Manning's touchdown passes in one season|peyton manning|manning;55
Tom Brady's career touchdown passes|brady|tom brady;649
Jerry Rice's career receiving yards|jerry rice|rice;22895
Emmitt Smith's career rushing yards|emmitt smith|emmitt;18355
Brett Favre's consecutive starts|favre|brett favre;297
Tony Dorsett's longest run (yards)|dorsett|tony dorsett;99
Miami Dolphins' perfect season (wins)|dolphins|miami dolphins|perfect season|1972 dolphins;17
New England Patriots' perfect regular season (wins)|patriots|new england patriots;16
Lions' and Browns' winless seasons (losses)|lions|browns|detroit lions|cleveland browns;16
Buffalo Bills' straight Super Bowl losses|bills|buffalo bills;4
Golden State Warriors' wins in one season|warriors|golden state warriors|golden state;73
Chicago Bulls' wins in one season|bulls|chicago bulls;72
Los Angeles Lakers' winning streak (games)|lakers|la lakers;33
Miami Heat's winning streak (games)|heat|miami heat;27
Oakland A's "Moneyball" winning streak (games)|moneyball|oakland as|athletics|as;20
UConn women's basketball winning streak (games)|uconn|uconn women;111
UCLA men's basketball winning streak (games)|ucla;88
Oklahoma football's winning streak (games)|oklahoma|sooners;47
Stephen Curry's three-pointers in one season|curry|steph curry|stephen curry;402
Klay Thompson's points in one quarter|klay|klay thompson;37
Scott Skiles's assists in one game|skiles|scott skiles;30
Kareem Abdul-Jabbar's career points|kareem|kareem abdul jabbar;38387
John Stockton's career assists|stockton|john stockton;15806
Pete Maravich's college scoring average|maravich|pistol pete|pete maravich;44.2
Caitlin Clark's college career points|caitlin clark|clark;3951
Coach K's career wins|coach k|krzyzewski|mike krzyzewski;1202
Pat Summitt's career wins|pat summitt|summitt;1098
Don Shula's career wins|shula|don shula;347
John Wooden's national titles|wooden|john wooden;10
Nick Saban's national titles|saban|nick saban;7
Phil Jackson's NBA titles as a coach|phil jackson;11
New York Yankees' World Series titles|yankees|new york yankees;27
Boston Celtics' NBA titles|celtics|boston celtics;18
Montreal Canadiens' Stanley Cups|canadiens|montreal canadiens|habs;24
Chicago Cubs' title drought (years)|cubs|chicago cubs;108
Boston Red Sox's Curse of the Bambino (years)|red sox|boston red sox|curse of the bambino;86
Usain Bolt's 100 meters (seconds)|bolt|usain bolt;9.58
Florence Griffith Joyner's 100 meters (seconds)|flo jo|florence griffith joyner|flojo;10.49
Bob Beamon's long jump (feet)|beamon|bob beamon;29.2
Javier Sotomayor's high jump (feet)|sotomayor|high jump record;8
Edwin Moses's winning streak (races)|edwin moses|moses;122
Michael Phelps's Olympic gold medals|phelps|michael phelps;23
Mark Spitz's gold medals at one Olympics|spitz|mark spitz;7
Jesse Owens's gold medals in Berlin|jesse owens|owens;4
Simone Biles's World and Olympic medals|biles|simone biles;41
Nadia Comaneci's perfect score|nadia|comaneci|nadia comaneci;10
Jack Nicklaus's major wins|nicklaus|jack nicklaus;18
Tiger Woods's major wins|tiger|tiger woods;15
Byron Nelson's straight tournament wins|byron nelson;11
Jim Furyk's record round|furyk|jim furyk;58
Novak Djokovic's Grand Slam singles titles|djokovic|novak djokovic;24
Serena Williams's Grand Slam singles titles|serena|serena williams;23
Roger Federer's Grand Slam singles titles|federer|roger federer;20
Rafael Nadal's French Open titles|nadal|rafael nadal|rafa;14
Martina Navratilova's Wimbledon singles titles|navratilova|martina navratilova;9
Isner vs. Mahut, the longest tennis match (hours)|isner|isner mahut|longest tennis match|john isner;11
Joey Chestnut's hot dogs in 10 minutes|chestnut|joey chestnut|hot dog record;76
Secretariat's winning margin at the Belmont (lengths)|secretariat;31
Richard Petty's NASCAR wins|petty|richard petty;200
Floyd Mayweather's unbeaten record (wins)|mayweather|floyd mayweather;50
Rocky Marciano's unbeaten record (wins)|marciano|rocky marciano;49
Khabib Nurmagomedov's unbeaten record (wins)|khabib;29
Joe Louis's title defenses|joe louis;25
The Undertaker's WrestleMania streak (wins)|undertaker|the undertaker;21
Lionel Messi's goals in one calendar year|messi|lionel messi;91
Pelé's career goals|pele;1279
Just Fontaine's goals at one World Cup|fontaine|just fontaine;13
Miroslav Klose's World Cup goals|klose|miroslav klose;16
Brazil's World Cup titles|brazil;5
Tony Hawk's 900 (degrees of spin)|tony hawk|the 900|900;900
Evel Knievel's broken bones|evel knievel|knievel;433
Felix Baumgartner's jump from the edge of space (miles up)|baumgartner|felix baumgartner|red bull stratos;24
Alex Honnold's free solo of El Capitan (feet)|honnold|alex honnold|free solo;3000
""", SP)
for _t, _s in ((50, '50'), (15, '15'), (100, '100'), (2500, '2,500'), (300, '300')):
    closest(f"Name a famous sports record, streak or milestone (like DiMaggio's 56-game hitting streak) with a number closest to {_s}", SP,
            'k-sportrecord', 'sportrecord', _t, _s, SRC, _num, 'ratio', 4)
NATO = numlist('nato', "\n".join(f'{w};{i + 1}' for i, w in enumerate(
    ['Alfa|alpha', 'Bravo', 'Charlie', 'Delta', 'Echo', 'Foxtrot', 'Golf', 'Hotel', 'India', 'Juliett|juliet', 'Kilo', 'Lima', 'Mike', 'November',
     'Oscar', 'Papa', 'Quebec', 'Romeo', 'Sierra', 'Tango', 'Uniform', 'Victor', 'Whiskey|whisky', 'X-ray|xray|x ray', 'Yankee', 'Zulu'])), MIX)
assert len(NATO) == 26
for _t in (20, 8, 14, 23, 5):
    closest(f'Name the NATO phonetic alphabet word (like "Bravo" for B) whose letter comes closest to {ordinal(_t)} in the alphabet', MIX,
            'k-nato', 'nato', _t, ordinal(_t) + ' letter', NATO, lambda v: f'{chr(64 + int(v))} is No. {int(v)}', 'abs', 13)
_EVERY = {0.00017: 'about every 90 minutes', 0.0014: 'about every 12 hours', 0.00274: 'every day', 0.019: 'every week', 0.038: 'every 2 weeks',
          0.081: 'every 29.5 days', 0.083: 'every month', 0.153: 'every 8 weeks', 0.25: 'every 3 months', 0.5: 'every 6 months', 1: 'every year',
          1.5: 'about every 18 months'}
def _fmt_every(v):
    if v in _EVERY: return _EVERY[v]
    if v >= 1e6: return f'about every {v / 1e6:g} million years'
    return ('about ' if v in (2.7, 4.5, 8.5, 2500, 6800, 100000, 700000) else '') + 'every ' + _num(v) + ' years'
EVY = numlist('howoften', """
Summer Olympics|olympics|the olympics|summer games;4
Winter Olympics|winter games;4
World Cup|fifa world cup|soccer world cup|mens world cup;4
Women's World Cup|womens world cup;4
Leap year|leap day|february 29|feb 29;4
US presidential election|presidential election|president election|election|inauguration|election day;4
Governor's election (Virginia and most states)|governor election|governors election|governor|virginia governor;4
US House elections|house election|congressional election|congress election|midterms|house of representatives election;2
A US Senate seat's election|senate election|senator election|senate seat|senator|senate;6
US Census|census|the census|redistricting;10
Halley's Comet|halleys comet|haleys comet|halley;76
17-year cicadas (Brood X)|cicadas|cicada|17 year cicadas|brood x;17
13-year cicadas|13 year cicadas;13
Ryder Cup;2
Presidents Cup;2
Solheim Cup;2
Rugby World Cup;4
Cricket World Cup;4
The Euros (soccer)|euros|euro|european championship;4
Commonwealth Games;4
Pan American Games|pan am games;4
Club World Cup|fifa club world cup;4
World's Fair (World Expo)|worlds fair|world expo|expo;5
Venice Biennale|biennale|biennial;2
Oberammergau Passion Play|oberammergau|passion play;10
Kumbh Mela;12
Your Chinese zodiac animal's year|chinese zodiac|zodiac year|year of the dragon|chinese zodiac cycle;12
Anything yearly (Christmas, your birthday, the Super Bowl)|christmas|birthday|your birthday|super bowl|new years|thanksgiving|anniversary|world series|oscars|tax day|halloween|easter|fourth of july|valentines day|new years eve|kentucky derby|the masters|wimbledon|march madness|black friday|hanukkah|passover|rosh hashanah|yom kippur|summer|winter|spring|fall|taxes|tour de france|stanley cup|nba finals|nfl draft|state of the union|annual physical|physical;1
Anything monthly (rent, the mortgage)|rent|mortgage|mortgage payment|monthly bill|bills|rent payment|car payment;0.083
Full moon|new moon|the moon cycle|lunar cycle;0.081
Anything weekly (Shabbat, trash day, the weekend)|shabbat|sabbath|trash day|garbage day|the weekend|weekend|sunday|friday|monday|church|trash pickup|saturday|sunday night football;0.019
A biweekly paycheck|paycheck|payday|pay day;0.038
Anything daily (sunrise, bedtime)|sunrise|sunset|bedtime|day|daily|noon|midnight|morning|the sun rises|lunch|dinner|breakfast;0.00274
High tide|tides|tide|low tide;0.0014
Old Faithful erupting|old faithful;0.00017
Daylight saving time change|daylight saving|daylight savings|clocks change|time change|daylight saving time|daylight savings time;0.5
Dental cleaning|dentist|dental checkup|teeth cleaning|dentist visit;0.5
Quarterly estimated taxes|quarterly taxes|estimated taxes|quarterly earnings|quarter|seasons change|a new season;0.25
Replacing your toothbrush|toothbrush|new toothbrush;0.25
Donating blood|donate blood|blood donation|giving blood;0.153
Total solar eclipse (somewhere on Earth)|solar eclipse|total solar eclipse|eclipse;1.5
Blue moon|once in a blue moon;2.7
El Niño|el nino;4.5
Corpse flower blooming|corpse flower;8.5
Driver's license renewal (Virginia)|drivers license|license renewal|drivers license renewal|renew license;8
Adult passport renewal|passport|passport renewal|renew passport;10
Tetanus booster|tetanus shot|tetanus;10
Colonoscopy|colonoscopy screening;10
High school reunion|class reunion|reunion;10
Solar cycle (sunspots)|solar cycle|sunspot cycle|solar maximum|sunspots;11
Shmita, the sabbatical year|shmita|sabbatical|sabbatical year|shemitah;7
Vulcan pon farr (Star Trek)|pon farr;7
Biblical Jubilee|jubilee|jubilee year|yovel;50
Catholic Holy Year|holy year|catholic jubilee;25
The Quarter Quell (The Hunger Games)|quarter quell;25
The Creeper (Jeepers Creepers)|jeepers creepers|the creeper;23
Pennywise (It)|pennywise|it;27
UK general election (at the latest)|uk election|british election|uk general election;5
French presidential election|french election;5
Mexican presidential election|mexican election|mexico election;6
Triwizard Tournament (Harry Potter)|triwizard tournament|triwizard;5
Quidditch World Cup;4
Brigadoon appearing|brigadoon;100
Comet Hale-Bopp|hale bopp;2500
Comet NEOWISE|neowise;6800
Ice ages|ice age;100000
Yellowstone supervolcano eruption|yellowstone|supervolcano|yellowstone eruption;700000
The Sun going around the galaxy|galactic year|sun orbits the galaxy;230000000
""", MIX)
for _t, _s in ((15, 'every 15 years'), (30, 'every 30 years'), (3, 'every 3 years'), (75, 'every 75 years'), (0.5, 'every 6 months')):
    closest(f'Name something that comes around on a regular schedule (like the Olympics every 4 years), closest to {_s}', MIX,
            'k-howoften', 'howoften', _t, _s, EVY, _fmt_every, 'ratio', 4)
SNOW = numlist('snowfall', """
Buffalo, New York|buffalo;95
Syracuse, New York|syracuse;128
Rochester, New York|rochester;102
Albany, New York|albany;59
New York City|new york|nyc|manhattan;30
Erie, Pennsylvania|erie;104
Pittsburgh|pittsburgh pa;44
Philadelphia|philly;23
Boston;49
Worcester, Massachusetts|worcester;73
Providence, Rhode Island|providence;37
Hartford, Connecticut|hartford;52
Burlington, Vermont|burlington;87
Portland, Maine|portland maine;69
Caribou, Maine|caribou;116
Mount Washington, New Hampshire|mount washington|mt washington;281
Washington, DC|washington dc|dc|washington;14
Baltimore;19
Richmond, Virginia|richmond|rva;9
Norfolk and Virginia Beach|norfolk|virginia beach;6
Roanoke, Virginia|roanoke;15
Charlotte;4
Raleigh;5
Atlanta;2
Nashville;5
Memphis;3
Louisville;13
Birmingham, Alabama|birmingham;1
Miami;0
Orlando;0
Tampa;0
New Orleans;0
Houston;0
Dallas|dallas fort worth;2
Oklahoma City|okc;8
Cleveland;64
Columbus, Ohio|columbus;28
Cincinnati;23
Detroit;45
Grand Rapids, Michigan|grand rapids;78
Marquette, Michigan|marquette;200
Sault Ste. Marie, Michigan|sault ste marie|sault sainte marie;120
Indianapolis|indy;26
South Bend, Indiana|south bend;65
Chicago;38
Milwaukee;49
Green Bay|green bay wisconsin;55
Minneapolis|minneapolis st paul|twin cities|st paul;51
Duluth, Minnesota|duluth;90
Des Moines;36
St. Louis|saint louis;16
Kansas City;18
Omaha;28
Fargo, North Dakota|fargo;51
Bismarck, North Dakota|bismarck;50
Sioux Falls, South Dakota|sioux falls;45
Denver;56
Boulder, Colorado|boulder;93
Colorado Springs;33
Aspen, Colorado|aspen;180
Cheyenne, Wyoming|cheyenne;60
Billings, Montana|billings;57
Salt Lake City|slc;52
Alta, Utah (ski area)|alta;540
Boise;18
Albuquerque;9
Flagstaff, Arizona|flagstaff;90
Phoenix;0
Tucson;0
Las Vegas|vegas;0
Reno;21
Lake Tahoe (Tahoe City)|lake tahoe|tahoe|truckee;190
Los Angeles|la;0
San Diego;0
San Francisco;0
Seattle;6
Portland, Oregon|portland|portland oregon;4
Spokane;45
Paradise, Mount Rainier|mount rainier|mt rainier|rainier;640
Anchorage;77
Fairbanks;65
Juneau;87
Valdez, Alaska|valdez;300
Honolulu|hawaii;0
""", 'Geography')
for _t in (30, 100, 5, 60, 200):
    closest(f'Name a US city or town that gets closest to {_t} inches of snow in a typical year', 'Geography', 'k-snowfall', 'snowfall', _t,
            f'{_t} inches', SNOW, lambda v: 'almost none' if v == 0 else f'about {int(v)} in', 'abs', max(25, _t * 0.7))
CHN = numlist('chains', """
McDonald's|mcdonalds|mickey ds;13500
Starbucks;17000
Subway;19500
Dunkin'|dunkin|dunkin donuts;9700
Taco Bell;7900
Burger King|bk;6700
Wendy's|wendys;6000
Domino's|dominos;7000
Pizza Hut;6500
Little Caesars;4200
Papa Johns|papa john's;3500
Chick-fil-A|chick fil a|chickfila;3100
Chipotle;3800
KFC|kentucky fried chicken;3700
Popeyes;3100
Arby's|arbys;3400
Sonic|sonic drive in;3500
Dairy Queen|dq;4200
Jack in the Box;2200
Hardee's|hardees;1650
Panera|panera bread;2200
Jersey Mike's|jersey mikes;3000
Jimmy John's|jimmy johns;2650
Wingstop;2200
Five Guys;1500
Culver's|culvers;1000
Whataburger;1100
Zaxby's|zaxbys;950
Raising Cane's|raising canes|canes;900
Bojangles;830
In-N-Out|in n out|in and out;420
Cava;400
Shake Shack;380
Cook Out|cookout;340
White Castle;340
Sweetgreen;250
Portillo's|portillos;95
Dutch Bros|dutch brothers;1000
Krispy Kreme;360
Baskin-Robbins|baskin robbins;2250
Waffle House;2000
IHOP;1700
Denny's|dennys;1300
Applebee's|applebees;1500
Chili's|chilis;1100
Buffalo Wild Wings|bdubs|b dubs;1300
Olive Garden;930
Texas Roadhouse;700
Outback Steakhouse|outback;670
Cracker Barrel;660
LongHorn Steakhouse|longhorn;590
Red Lobster;500
Red Robin;480
Golden Corral;350
The Cheesecake Factory|cheesecake factory;215
Dave & Buster's|dave and busters;170
Chuck E. Cheese|chuck e cheese|chuckie cheese;470
Topgolf|top golf;100
TGI Fridays|fridays|tgi fridays;85
Rainforest Cafe;16
Walmart|wal mart;4600
Target;1990
Costco;630
Sam's Club|sams club;600
BJ's Wholesale|bjs;250
Dollar General;20600
Dollar Tree;9000
7-Eleven|7 eleven|seven eleven|7 11;12500
CVS;9000
Walgreens;8000
Home Depot|the home depot;2000
Lowe's|lowes;1750
Ace Hardware|ace;5000
Tractor Supply;2300
AutoZone|auto zone;6400
Best Buy;900
Apple Store|apple stores|apple;272
Barnes & Noble|barnes and noble;650
Kohl's|kohls;1150
JCPenney|jc penney|penneys;650
Macy's|macys;400
Nordstrom (full-size stores)|nordstrom;93
IKEA;52
REI;195
Dick's Sporting Goods|dicks sporting goods|dicks;720
Bath & Body Works|bath and body works;1900
Ulta|ulta beauty;1450
Great Clips;4400
Planet Fitness;2700
AMC Theatres|amc|amc theaters;540
Kroger (all its store names)|kroger;2700
Publix;1400
Aldi;2500
Food Lion;1100
Trader Joe's|trader joes;600
Whole Foods;530
Wegmans;111
Wawa;1100
Sheetz;800
Buc-ee's|buc ees|bucees|buckys;55
Kmart (mainland US)|kmart|k mart;1
Blockbuster;1
""", MIX)
for _t, _s in ((2000, '2,000'), (500, '500'), (10000, '10,000'), (100, '100'), (5000, '5,000')):
    closest(f'Name a store or restaurant chain with closest to {_s} locations in the US', MIX, 'k-chains', 'chains', _t, _s + ' locations', CHN,
            lambda v: ('' if v <= 1 else 'about ') + f'{int(v):,}', 'ratio', 5)
CST = numlist('coaster', """
Kingda Ka (Six Flags Great Adventure, torn down in 2025)|kingda ka;456
Top Thrill 2 (Cedar Point)|top thrill 2|top thrill dragster|top thrill;420
Superman: Escape from Krypton|superman escape from krypton|superman;415
Falcon's Flight (Six Flags Qiddiya, Saudi Arabia)|falcons flight;640
Red Force (Ferrari Land, Spain)|red force;367
Fury 325 (Carowinds)|fury 325|fury;325
Steel Dragon 2000 (Japan)|steel dragon 2000|steel dragon;318
Millennium Force (Cedar Point)|millennium force;310
Pantherian, formerly Intimidator 305 (Kings Dominion)|intimidator 305|pantherian|intimidator|i305;305
Leviathan (Canada's Wonderland)|leviathan;306
Orion (Kings Island)|orion;287
Formula Rossa (Ferrari World Abu Dhabi)|formula rossa;171
Steel Vengeance (Cedar Point)|steel vengeance;205
Magnum XL-200 (Cedar Point)|magnum xl 200|magnum;205
Valravn (Cedar Point)|valravn;223
GateKeeper (Cedar Point)|gatekeeper;170
Maverick (Cedar Point)|maverick;105
Raptor (Cedar Point)|raptor;137
Siren's Curse (Cedar Point)|sirens curse;160
Nitro (Six Flags Great Adventure)|nitro;230
El Toro (Six Flags Great Adventure)|el toro;181
Goliath (Six Flags Magic Mountain)|goliath;235
X2 (Six Flags Magic Mountain)|x2;175
Tatsu (Six Flags Magic Mountain)|tatsu;170
Full Throttle (Six Flags Magic Mountain)|full throttle;160
Titan (Six Flags Over Texas)|titan;245
Texas Giant (Six Flags Over Texas)|texas giant|new texas giant;153
Mr. Freeze (Six Flags)|mr freeze;218
Batman: The Ride (Six Flags)|batman the ride|batman;105
Diamondback (Kings Island)|diamondback;230
The Beast (Kings Island)|the beast|beast;110
Banshee (Kings Island)|banshee;167
Griffon (Busch Gardens Williamsburg)|griffon;205
Apollo's Chariot (Busch Gardens Williamsburg)|apollos chariot;170
Alpengeist (Busch Gardens Williamsburg)|alpengeist;195
Loch Ness Monster (Busch Gardens Williamsburg)|loch ness monster|loch ness;130
Verbolten (Busch Gardens Williamsburg)|verbolten;88
Pantheon (Busch Gardens Williamsburg)|pantheon;178
Tempesto (Busch Gardens Williamsburg)|tempesto;154
Dominator (Kings Dominion)|dominator;157
Twisted Timbers (Kings Dominion)|twisted timbers;111
Grizzly (Kings Dominion)|grizzly;87
Racer 75, the old Rebel Yell (Kings Dominion)|racer 75|rebel yell;85
Rapterra (Kings Dominion)|rapterra;145
Volcano: The Blast Coaster (Kings Dominion, closed)|volcano|volcano the blast coaster;155
Drop Tower (Kings Dominion)|drop tower;305
Cyclone (Coney Island)|cyclone|coney island cyclone;85
Wonder Wheel (Coney Island)|wonder wheel;150
Iron Gwazi (Busch Gardens Tampa)|iron gwazi|gwazi;206
SheiKra (Busch Gardens Tampa)|sheikra;200
Montu (Busch Gardens Tampa)|montu;150
Kumba (Busch Gardens Tampa)|kumba;143
Mako (SeaWorld Orlando)|mako;200
Manta (SeaWorld Orlando)|manta;140
VelociCoaster (Universal Orlando)|velocicoaster|jurassic world velocicoaster;155
The Incredible Hulk Coaster (Universal Orlando)|hulk|incredible hulk|the hulk|incredible hulk coaster;110
Hagrid's Magical Creatures Motorbike Adventure|hagrids|hagrid|hagrids motorbike;65
Hollywood Rip Ride Rockit (Universal Orlando, closed)|rip ride rockit|hollywood rip ride rockit;167
Stardust Racers (Epic Universe)|stardust racers;133
Expedition Everest (Animal Kingdom)|expedition everest|everest;199
Tower of Terror (Hollywood Studios)|tower of terror|twilight zone tower of terror;199
Rock 'n' Roller Coaster (Hollywood Studios)|rock n roller coaster|rockin roller coaster;80
Slinky Dog Dash (Hollywood Studios)|slinky dog dash|slinky dog;50
The Barnstormer (Magic Kingdom)|barnstormer;30
Space Mountain (the building, Magic Kingdom)|space mountain;183
Splash Mountain, now Tiana's Bayou Adventure|splash mountain|tianas bayou adventure|tianas bayou;87
Matterhorn Bobsleds (Disneyland)|matterhorn|matterhorn bobsleds;147
Incredicoaster (Disney California Adventure)|incredicoaster|california screamin;122
Desperado (Primm, Nevada)|desperado;209
Big Shot, on top of the Strat (Las Vegas)|big shot|stratosphere|the strat;1081
High Roller observation wheel (Las Vegas)|high roller;550
London Eye;443
Ain Dubai (Ferris wheel)|ain dubai|dubai eye;820
Singapore Flyer;541
The Orlando Eye (ICON Park wheel)|orlando eye|icon park wheel|the wheel orlando;400
The original Ferris Wheel (Chicago, 1893)|original ferris wheel|ferris wheel|first ferris wheel;264
Centennial Wheel (Navy Pier, Chicago)|navy pier|centennial wheel|navy pier ferris wheel;196
Capital Wheel (National Harbor)|capital wheel|national harbor;180
SkyWheel (Myrtle Beach)|skywheel|myrtle beach skywheel;187
Zumanjaro: Drop of Doom (closed)|zumanjaro;415
Lex Luthor: Drop of Doom|lex luthor|drop of doom;400
Phantom's Revenge (Kennywood)|phantoms revenge;160
Skyrush (Hersheypark)|skyrush;200
Candymonium (Hersheypark)|candymonium;210
Storm Runner (Hersheypark)|storm runner;150
Wild Eagle (Dollywood)|wild eagle;210
Behemoth (Canada's Wonderland)|behemoth;230
Yukon Striker (Canada's Wonderland)|yukon striker;223
The Big One (Blackpool, England)|the big one|big one|pepsi max big one;213
Stealth (Thorpe Park, England)|stealth;205
Hyperia (Thorpe Park, England)|hyperia;236
Hyperion (Poland)|hyperion;253
Shambhala (Spain)|shambhala;249
Silver Star (Germany)|silver star;239
Fujiyama (Japan)|fujiyama;259
Thunder Dolphin (Tokyo)|thunder dolphin;262
""", MIX)
for _t in (200, 100, 300, 450, 150):
    closest(f'Name a roller coaster, drop ride or Ferris wheel that stands closest to {_t} feet tall', MIX, 'k-coaster', 'coaster', _t,
            f'{_t} ft', CST, lambda v: f'{int(v):,} ft', 'ratio', 3)
def _fmt_age(v):
    if v == 3.5: return '3½ years old'
    return ('about ' if v in (589, 600, 1750, 24) else '') + f'{int(v):,}' + (' year old' if v == 1 else ' years old')
AGE = numlist('charage', """
Bart Simpson|bart;10
Lisa Simpson|lisa;8
Maggie Simpson|maggie;1
Homer Simpson|homer;39
Marge Simpson|marge;36
Mr. Burns|burns|montgomery burns;104
Grampa Simpson|grampa|abe simpson|grandpa simpson;83
Ned Flanders|flanders;60
Stewie Griffin|stewie;1
Peter Griffin|peter;43
Meg Griffin|meg;18
Charlie Brown;8
Dora the Explorer|dora;7
Peppa Pig|peppa;4
Bluey (at the start)|bluey;6
Bingo (Bluey's sister)|bingo;4
Caillou;4
Arthur the aardvark|arthur|arthur read;8
Elmo;3.5
Big Bird;6
Harry Potter (in the first book)|harry potter|harry;11
Albus Dumbledore (when he died)|dumbledore|albus dumbledore;115
Lord Voldemort (when he died)|voldemort;71
Nicolas Flamel (in the first book)|nicolas flamel|flamel;665
Katniss Everdeen|katniss;16
Bella Swan|bella;17
Edward Cullen (his real age)|edward cullen|edward;104
Yoda (when he died)|yoda;900
Grogu (Baby Yoda)|grogu|baby yoda|the child;50
Chewbacca (in the original Star Wars)|chewbacca|chewie;200
Jabba the Hutt|jabba;600
Luke Skywalker (in the original Star Wars)|luke skywalker|luke;19
Anakin Skywalker (in The Phantom Menace)|anakin|anakin skywalker;9
Bilbo Baggins (at his birthday party)|bilbo|bilbo baggins;111
Frodo Baggins (when he leaves the Shire)|frodo|frodo baggins;50
Aragorn;87
Gimli;139
Gollum;589
Thor;1500
Captain America (in The Winter Soldier)|captain america|steve rogers;95
Peter Parker (when the spider bites him)|peter parker|spider man|spiderman;15
Ariel (The Little Mermaid)|ariel|little mermaid;16
Snow White;14
Aurora (Sleeping Beauty)|aurora|sleeping beauty;16
Cinderella;19
Jasmine;15
Mulan;16
Rapunzel;18
Moana;16
Merida (Brave)|merida;16
Elsa (at her coronation)|elsa;21
Anna (Frozen)|anna;18
Mirabel Madrigal (Encanto)|mirabel;15
Riley (Inside Out)|riley;11
Lilo (Lilo & Stitch)|lilo;6
Carl Fredricksen (Up)|carl fredricksen|carl|old man from up;78
Russell (Up)|russell;8
Andy (Toy Story 3)|andy;17
Boo (Monsters, Inc.)|boo;2
Crush the sea turtle (Finding Nemo)|crush;150
WALL-E (years spent cleaning up Earth)|wall e|walle;700
The Genie (years stuck in the lamp)|genie|the genie;10000
Alice (in Wonderland)|alice;7
Annie (Little Orphan Annie)|annie|little orphan annie;11
Kevin McCallister (Home Alone)|kevin mccallister|kevin;8
Ralphie (A Christmas Story)|ralphie;9
Cindy Lou Who|cindy lou;2
Buddy the Elf|buddy;30
Santa Claus (St. Nicholas was born around the year 270)|santa|santa claus;1750
Marty McFly;17
Doc Brown (in 1985)|doc brown|doc;65
Rocky Balboa (in the first movie)|rocky|rocky balboa;30
Jack Dawson (Titanic)|jack dawson;20
Rose (Titanic, on the ship)|rose dewitt bukater|rose;17
Cady Heron (Mean Girls)|cady heron|cady;16
Eleven (Stranger Things, season 1)|eleven;12
Sheldon Cooper (when Young Sheldon starts)|young sheldon|sheldon|sheldon cooper;9
Doogie Howser (when his show starts)|doogie howser|doogie;16
Sophia Petrillo (The Golden Girls)|sophia petrillo|sophia;80
Michelle Tanner (at the end of Full House)|michelle tanner|michelle;8
Kevin Arnold (when The Wonder Years starts)|kevin arnold;12
Arnold Jackson (when Diff'rent Strokes starts)|arnold jackson;8
Lizzie McGuire;13
Hannah Montana (when her show starts)|hannah montana|miley stewart;14
Holden Caulfield;16
Scout Finch (at the start)|scout finch|scout;6
Atticus Finch;50
Jay Gatsby|gatsby;32
Juliet (Romeo and Juliet)|juliet;13
Hamlet;30
King Lear;80
Huckleberry Finn|huck finn|huck;13
Ponyboy Curtis (The Outsiders)|ponyboy;14
Jonas (The Giver)|jonas;12
Anne Shirley (when Anne of Green Gables starts)|anne shirley|anne of green gables;11
Percy Jackson (in The Lightning Thief)|percy jackson|percy;12
Ender Wiggin (at the start)|ender wiggin|ender;6
Nancy Drew;18
Encyclopedia Brown;10
Christopher Robin;6
Pippi Longstocking|pippi;9
Ramona Quimby|ramona;8
Eloise;6
Junie B. Jones|junie b;5
Calvin (Calvin and Hobbes)|calvin;6
Dennis the Menace|dennis;5
Tommy Pickles|tommy;1
Chuckie Finster|chuckie;2
Angelica Pickles|angelica;3
Timmy Turner;10
Jimmy Neutron;11
Doug Funnie|doug;11
Arnold (Hey Arnold!)|hey arnold|arnold;9
The Powerpuff Girls|powerpuff girls|blossom|bubbles|buttercup;5
Ben Tennyson (Ben 10)|ben 10|ben tennyson;10
Aang (not counting the iceberg)|aang;12
Ash Ketchum|ash;10
The South Park boys (Stan, Kyle, Cartman, Kenny)|south park kids|stan marsh|cartman|kyle broflovski|kenny mccormick|south park boys;10
Tina Belcher|tina;13
Gene Belcher|gene;11
Louise Belcher|louise;9
Bob Belcher|bob belcher;46
Rick Sanchez|rick;70
Morty Smith|morty;14
Scooby-Doo|scooby doo|scooby;7
Shaggy;17
ALF;229
Mario|super mario;24
Sonic the Hedgehog|sonic;15
""", POP)
for _t, _s in ((13, '13'), (100, '100'), (7, '7'), (1000, '1,000'), (40, '40')):
    closest(f'Name a fictional character whose age is closest to {_s} (the age their story gives them)', POP, 'k-charage', 'charage', _t,
            _s + ' years old', AGE, _fmt_age, 'ratio', 3)
def _fmt_mo(v):
    if v < 1: return 'about 2 weeks old'
    if v < 24: return f'about {v:g} months old'
    y = v / 12
    return 'about ' + (f'{int(y)}½' if y != int(y) else f'{int(y)}') + ' years old'
BBY = numlist('babymile', """
Umbilical cord stump falls off|umbilical cord|cord falls off|umbilical cord falls off|belly button;0.5
First real smile|smile|smiling|first smile|smiles;2
Holds head up steadily|holds head up|head up|head control|holding head up;4
First laugh|laugh|laughing|laughs|giggle;4
Rolls over|rolling over|roll over|rolling;5
Doubles birth weight|doubles weight|double birth weight;5
Sits up without help|sitting up|sit up|sits up|sitting|sits;6
Starts solid food|solid food|solids|baby food|eating solids|solid foods;6
First tooth|teething|teeth|tooth|first teeth;6
Sleeps through the night|sleeping through the night|sleep through the night;6
Babbles "mama" and "dada" sounds|babbling|babble|babbles;7
Crawls|crawling|crawl;9
Plays peekaboo|peekaboo|peek a boo;9
Pulls up to stand|pulling up|stands|standing|pull to stand|stand;10
Waves bye-bye|waving|wave|waves;10
Picks up food with thumb and finger|pincer grasp|finger foods|picks up cheerios;10
First word|first words|talking|talk|says mama|says dada|words|speaking|talks;12
First steps|walking|walk|walks|first step|walks alone;12
First birthday smash cake|first birthday|smash cake|birthday cake;12
Switches from formula to cow's milk|cows milk|whole milk|off formula|off the bottle|regular milk;12
First dentist visit|dentist|first dentist appointment;12
Triples birth weight|triples weight|triple birth weight;12
Uses a spoon|spoon|feeds self|fork|using utensils|utensils;18
Runs|running|run;18
Scribbles with a crayon|scribbling|scribble|coloring|draws|drawing;18
Soft spot on the head closes|soft spot|fontanelle|soft spot closes;18
Puts two words together|two word sentences|sentences|phrases|two words|talking in sentences;24
Kicks a ball|kicking a ball|kick|kicks;24
The "terrible twos"|terrible twos|tantrums|terrible 2s;24
Car seat turns forward-facing (Virginia law)|forward facing car seat|forward facing|car seat;24
Jumps with both feet|jumping|jump|jumps;30
Potty trained|potty training|potty|toilet trained|out of diapers|toilet training;30
Moves from the crib to a bed|toddler bed|big kid bed|out of the crib|crib to bed|big bed;30
Has all 20 baby teeth|all baby teeth|full set of teeth|all teeth;33
Rides a tricycle|tricycle|trike;36
Starts preschool|preschool;36
Gives up the pacifier|pacifier|binky|no more pacifier;36
Stops napping|drops the nap|no more naps|nap|naps;48
Starts pre-K|pre k|prek;48
Starts kindergarten|kindergarten|starts school|school;60
Counts to 10|counting|count to ten|counts to ten|count to 10;60
Writes own name|write name|writes name|writing name;60
Hops on one foot|hopping|hop|skipping;60
Rides a bike without training wheels|ride a bike|bike|bicycle|training wheels off|riding a bike;66
Ties own shoes|tying shoes|tie shoes|shoelaces|ties shoes;72
Loses first baby tooth|loses a tooth|lose first tooth|losing teeth|tooth fairy|loses first tooth|loose tooth;72
Learns to read|reading|read|reads;72
Rides in the front seat|front seat;156
""", MIX)
for _t, _s in ((6, '6 months old'), (12, '1 year old'), (24, '2 years old'), (3, '3 months old'), (60, '5 years old')):
    closest(f'Name a baby or kid milestone that typically happens closest to {_s}', MIX, 'k-babymile', 'babymile', _t, _s, BBY, _fmt_mo, 'ratio', 3)
