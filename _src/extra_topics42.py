# Batch 42 (26 Dec, late evening): Closest round 25. Each answer shows the figure used. Figures are from memory; rounded ones say "about".
import re as _re
def _nl(ds, text, cat, decoys=()):
    """numlist plus rows that are only listed so they get turned down by name ("X doesn't fit this one")."""
    V = numlist(ds, '\n'.join(text.strip().split('\n') + [d + ';1' for d in decoys]), cat)
    for _ in decoys: V.pop(max(V))
    return V
def _mss(text):
    return '\n'.join(_re.sub(r';(\d+):(\d\d)$', lambda m: ';%.4f' % (int(m.group(1)) + int(m.group(2)) / 60), l) for l in text.strip().split('\n'))

BRL = _nl('bridgelen', """
Danyang-Kunshan Grand Bridge (China)|danyang kunshan|danyang kunshan grand bridge;102
Gotthard Base Tunnel|gotthard|gotthard tunnel;35.5
Bang Na Expressway (Bangkok)|bang na expressway|bang na;34
Hong Kong-Zhuhai-Macau Bridge|hong kong zhuhai macau|hong kong macau bridge|hong kong bridge;34
Seikan Tunnel (Japan)|seikan|seikan tunnel;33.5
The Channel Tunnel (the Chunnel)|chunnel|channel tunnel|eurotunnel|english channel tunnel;31.4
Lake Pontchartrain Causeway|pontchartrain causeway|causeway|lake pontchartrain|pontchartrain;23.9
Manchac Swamp Bridge;22.8
Hangzhou Bay Bridge;22
Atchafalaya Basin Bridge|atchafalaya;18.2
Chesapeake Bay Bridge-Tunnel|chesapeake bay bridge tunnel|cbbt|bay bridge tunnel;17.6
Jiaozhou Bay Bridge (Qingdao)|jiaozhou bay bridge|qingdao bridge;16.6
King Fahd Causeway|king fahd;15.5
Laerdal Tunnel (Norway)|laerdal|laerdal tunnel;15.2
Penang Bridge;8.4
Rio-Niteroi Bridge|rio niteroi;8.3
Confederation Bridge;8
Mont Blanc Tunnel|mont blanc;7.2
San Mateo-Hayward Bridge|san mateo bridge;7
Seven Mile Bridge|7 mile bridge;6.8
Richmond-San Rafael Bridge|richmond san rafael;5.5
Virginia Dare Bridge;5.2
Mackinac Bridge|mackinac|mighty mac;5
Oresund Bridge|øresund bridge|oresund;4.9
Monitor-Merrimac Bridge-Tunnel|monitor merrimac|monitor-merrimac|mmbt;4.6
San Francisco-Oakland Bay Bridge|bay bridge|san francisco bay bridge|oakland bay bridge;4.5
James River Bridge (Newport News)|james river bridge;4.4
Chesapeake Bay Bridge (Maryland)|chesapeake bay bridge|maryland bay bridge;4.3
Great Belt Bridge (Denmark)|great belt bridge|great belt;4.2
Sunshine Skyway Bridge|sunshine skyway|skyway;4.1
Astoria-Megler Bridge|astoria bridge;4.1
Hampton Roads Bridge-Tunnel|hampton roads bridge tunnel|hrbt|hampton roads tunnel;3.5
Tappan Zee Bridge (Mario Cuomo Bridge)|tappan zee|mario cuomo bridge;3.1
Verrazzano-Narrows Bridge|verrazzano|verrazano|verrazano narrows;2.6
Arthur Ravenel Jr. Bridge (Charleston)|ravenel bridge|cooper river bridge|arthur ravenel bridge;2.5
Anton Anderson Memorial Tunnel (Whittier, Alaska)|whittier tunnel|anton anderson tunnel;2.5
Akashi Kaikyo Bridge|akashi kaikyo|akashi;2.4
Coronado Bridge|san diego coronado bridge;2.1
Delaware Memorial Bridge;2
Ben Franklin Bridge|benjamin franklin bridge;1.8
Golden Gate Bridge|golden gate;1.7
Eisenhower Tunnel|eisenhower johnson tunnel;1.7
Brooklyn-Battery Tunnel (Hugh L. Carey)|brooklyn battery tunnel|hugh carey tunnel;1.7
Holland Tunnel;1.6
Ted Williams Tunnel;1.6
Francis Scott Key Bridge (Baltimore)|key bridge|francis scott key bridge;1.6
Lincoln Tunnel;1.5
Millau Viaduct;1.5
Forth Bridge (Scotland)|forth bridge|forth rail bridge;1.5
Williamsburg Bridge;1.4
Queensboro (59th Street) Bridge|queensboro bridge|59th street bridge;1.4
Ambassador Bridge;1.4
25 de Abril Bridge (Lisbon)|25 de abril|lisbon bridge;1.4
Humber Bridge;1.4
Fort McHenry Tunnel;1.4
Evergreen Point Floating Bridge (Seattle's 520)|520 bridge|evergreen point|floating bridge;1.4
Manhattan Bridge;1.3
Eads Bridge;1.2
Queens-Midtown Tunnel|midtown tunnel;1.2
Brooklyn Bridge|brooklyn;1.1
Tacoma Narrows Bridge|tacoma narrows;1.1
Peace Bridge;1.1
Lions Gate Bridge;1.1
Bayonne Bridge;1.1
Zion-Mount Carmel Tunnel|zion tunnel;1.1
Detroit-Windsor Tunnel;1
Bosphorus Bridge|bosporus bridge;0.97
George Washington Bridge|gw bridge|gwb|gw;0.9
Sydney Harbour Bridge|sydney harbor bridge;0.71
Coleman Bridge (Yorktown)|coleman bridge|yorktown bridge;0.71
New River Gorge Bridge;0.57
Nickel Bridge (Richmond's Boulevard Bridge)|nickel bridge|boulevard bridge;0.38
Hoover Dam Bypass Bridge|hoover dam bridge|hoover dam bypass|pat tillman bridge;0.36
Charles Bridge (Prague)|charles bridge;0.32
T. Tyler Potterfield Bridge (Richmond's T-Pot)|t pot bridge|t-pot|tpot|potterfield bridge|t tyler potterfield bridge;0.3
Perrine Bridge;0.28
Zakim Bridge (Boston)|zakim;0.27
Rainbow Bridge (Niagara Falls)|rainbow bridge;0.27
Zhangjiajie Glass Bridge|glass bridge;0.27
Royal Gorge Bridge;0.24
Edmund Pettus Bridge|selma bridge;0.24
Millennium Bridge (London)|millennium bridge;0.2
London Bridge;0.17
Pont du Gard;0.17
Westminster Bridge;0.16
Tower Bridge;0.15
Pont Neuf;0.14
Bixby Creek Bridge|bixby bridge;0.14
Chapel Bridge (Lucerne)|chapel bridge;0.13
Sundial Bridge;0.13
Pont Alexandre III;0.1
Golden Bridge (Vietnam, held up by giant hands)|golden bridge|hands bridge;0.09
Capilano Suspension Bridge|capilano;0.085
Ponte Vecchio;0.057
Mile High Swinging Bridge (Grandfather Mountain)|mile high swinging bridge|grandfather mountain bridge;0.043
Rialto Bridge;0.02
Stari Most (Mostar)|stari most|mostar bridge;0.018
Natural Bridge (Virginia)|natural bridge;0.017
Bridge of Sighs;0.007
""", GEO, ['A general word (name one specific bridge or tunnel)|bridge|tunnel|a bridge|a tunnel|suspension bridge|covered bridge|drawbridge',
          'That Richmond-area bridge (no checked length on file yet)|lee bridge|robert e lee bridge|belvidere bridge|mayo bridge|14th street bridge|manchester bridge|9th street bridge|huguenot bridge|willey bridge|powhite bridge|varina-enon bridge|varina enon bridge|pocahontas parkway bridge|benjamin harrison bridge'])
def _fmt_brl(v): return f'about {v:g} miles' if v >= 1 else f'about {int(round(v * 5280, -1)):,} feet'
for _t, _s in ((1, '1 mile'), (5, '5 miles'), (20, '20 miles'), (0.19, '1,000 feet'), (2.5, '2.5 miles')):
    closest(f'Name a famous bridge or tunnel that is closest to {_s} long, end to end', GEO, 'k-bridgelen', 'bridgelen', _t, _s, BRL, _fmt_brl, 'ratio', 10)

TMT = _nl('teamtitles', """
New York Yankees|yankees;27
Montreal Canadiens|canadiens|habs;24
Boston Celtics|celtics;18
Los Angeles Lakers|lakers;17
Toronto Maple Leafs|maple leafs|leafs;13
St. Louis Cardinals|st louis cardinals|saint louis cardinals;11
Detroit Red Wings|red wings;11
Boston Red Sox|red sox;9
Athletics (Oakland / Philadelphia A's)|athletics|oakland athletics|oakland as|a's;9
Los Angeles Dodgers|dodgers;9
San Francisco Giants|sf giants;8
Golden State Warriors|warriors;7
New England Patriots|patriots|pats;6
Pittsburgh Steelers|steelers;6
Chicago Bulls|bulls;6
Boston Bruins|bruins;6
Chicago Blackhawks|blackhawks;6
San Francisco 49ers|49ers|niners;5
Dallas Cowboys|cowboys;5
San Antonio Spurs|spurs;5
Cincinnati Reds|reds;5
Pittsburgh Pirates|pirates;5
Edmonton Oilers|oilers;5
Pittsburgh Penguins|penguins|pens;5
Kansas City Chiefs|chiefs;4
New York Giants (NFL)|new york giants|ny giants;4
Green Bay Packers|packers;4
Detroit Tigers|tigers;4
Atlanta Braves|braves;4
New York Rangers|ny rangers;4
New York Islanders|islanders;4
Denver Broncos|broncos;3
Las Vegas Raiders|raiders|oakland raiders;3
Washington Commanders|commanders|redskins|washington football team;3
Philadelphia 76ers|76ers|sixers;3
Detroit Pistons|pistons;3
Miami Heat|heat;3
Chicago Cubs|cubs;3
Baltimore Orioles|orioles;3
Minnesota Twins|twins;3
Chicago White Sox|white sox;3
New Jersey Devils|devils;3
Tampa Bay Lightning|lightning;3
Colorado Avalanche|avalanche|avs;3
Philadelphia Eagles|eagles;2
Los Angeles Rams|rams;2
Baltimore Ravens|ravens;2
Miami Dolphins|dolphins;2
Indianapolis Colts|colts;2
Tampa Bay Buccaneers|buccaneers|bucs;2
New York Knicks|knicks;2
Houston Rockets|rockets;2
Milwaukee Bucks|bucks;2
Oklahoma City Thunder (counting 1979 as the Seattle SuperSonics)|oklahoma city thunder|thunder|okc thunder|okc|sonics|supersonics|seattle supersonics;2
Philadelphia Phillies|phillies;2
New York Mets|mets;2
Kansas City Royals|royals;2
Houston Astros|astros;2
Miami Marlins|marlins;2
Toronto Blue Jays|blue jays|jays;2
Cleveland Guardians|guardians|cleveland indians|indians;2
Los Angeles Kings (NHL)|los angeles kings|la kings;2
Philadelphia Flyers|flyers;2
Florida Panthers|florida panthers;2
Seattle Seahawks|seahawks;1
New Orleans Saints|saints;1
Chicago Bears|bears;1
New York Jets|ny jets|new york jets;1
Cleveland Cavaliers|cavaliers|cavs;1
Dallas Mavericks|mavericks|mavs;1
Toronto Raptors|raptors;1
Denver Nuggets|nuggets;1
Atlanta Hawks|hawks;1
Washington Wizards|wizards|bullets;1
Portland Trail Blazers|trail blazers|blazers;1
Sacramento Kings|sacramento kings;1
Washington Nationals|nationals|nats|expos|montreal expos;1
Arizona Diamondbacks|diamondbacks|dbacks|d-backs;1
Los Angeles Angels|angels;1
Texas Rangers|texas rangers;1
Washington Capitals|capitals|caps;1
St. Louis Blues|blues;1
Vegas Golden Knights|golden knights|knights;1
Anaheim Ducks|ducks;1
Carolina Hurricanes|hurricanes|canes;1
Dallas Stars|stars;1
Calgary Flames|flames;1
Buffalo Bills|bills;0
Minnesota Vikings|vikings;0
Cincinnati Bengals|bengals;0
Detroit Lions|lions;0
Cleveland Browns|browns;0
Houston Texans|texans;0
Jacksonville Jaguars|jaguars|jags;0
Carolina Panthers|carolina panthers;0
Atlanta Falcons|falcons;0
Tennessee Titans|titans;0
Los Angeles Chargers|chargers;0
Arizona Cardinals|arizona cardinals;0
Phoenix Suns|suns;0
Utah Jazz|jazz;0
Brooklyn Nets|nets;0
Indiana Pacers|pacers;0
Orlando Magic|magic;0
Los Angeles Clippers|clippers;0
Minnesota Timberwolves|timberwolves|wolves|twolves;0
Memphis Grizzlies|grizzlies;0
Charlotte Hornets|hornets;0
New Orleans Pelicans|pelicans;0
San Diego Padres|padres;0
Seattle Mariners|mariners;0
Milwaukee Brewers|brewers;0
Tampa Bay Rays|rays;0
Colorado Rockies|rockies;0
Vancouver Canucks|canucks;0
Buffalo Sabres|sabres;0
San Jose Sharks|sharks;0
Minnesota Wild|wild;0
Nashville Predators|predators|preds;0
Winnipeg Jets|winnipeg jets;0
Ottawa Senators (the modern team)|ottawa senators|senators;0
Columbus Blue Jackets|blue jackets;0
Seattle Kraken|kraken;0
Giants (New York has 4 Super Bowls, San Francisco has 8 World Series)|giants;4,8
Cardinals (St. Louis has 11 World Series, Arizona has no Super Bowls)|cardinals;11,0
Rangers (New York has 4 Stanley Cups, Texas has 1 World Series)|rangers;4,1
Kings (Los Angeles has 2 Stanley Cups, Sacramento has 1 NBA title)|kings;2,1
Panthers (Florida has 2 Stanley Cups, Carolina has no Super Bowls)|panthers;2,0
Jets (New York has 1 Super Bowl, Winnipeg has no Stanley Cups)|jets;1,0
""", SP, ['A general word (name one specific team)|team|a team|nfl|nba|mlb|nhl|football team|baseball team',
          'A city with more than one team (name the team)|dallas|new york|boston|chicago|los angeles|la|philadelphia|philly|washington|washington dc|dc|detroit|miami|denver|houston|atlanta|pittsburgh|cleveland|minnesota|seattle|tampa bay|tampa|arizona|phoenix|baltimore|st louis|kansas city|colorado|carolina|florida|texas|buffalo|new orleans|las vegas|vegas|toronto|san francisco|cincinnati|milwaukee|oakland|new jersey|charlotte|indiana',
          'A college or soccer team (this one sticks to the NFL, NBA, MLB and NHL)|alabama|notre dame|uconn|duke|virginia tech|hokies|uva|real madrid|manchester united|barcelona|liverpool|arsenal|inter miami|dc united|richmond kickers'])
def _fmt_tmt(v): return 'no championships' if v == 0 else ('1 championship' if v == 1 else f'{int(v)} championships')
for _t in (1, 3, 6, 11, 18):
    closest(f'Name a team from the NFL, NBA, MLB or NHL that had won closest to {_t} championship{"" if _t == 1 else "s"} by the end of 2025 (Super Bowls only for the NFL)',
            SP, 'k-teamtitles', 'teamtitles', _t, f'{_t} championship{"" if _t == 1 else "s"}', TMT, _fmt_tmt, 'abs', 8)

CAR = _nl('caryear', """
Benz Patent-Motorwagen (the first car)|benz patent motorwagen|first car|motorwagen;1886
Ford Model T|model t;1908
Ford Model A|model a;1927
Duesenberg Model J|duesenberg;1928
Chevrolet Suburban|suburban|chevy suburban;1935
Volkswagen Beetle|vw beetle|beetle|bug|vw bug;1938
Lincoln Continental|continental;1939
Willys Jeep (the original Army Jeep)|willys jeep|willys|army jeep|jeep;1941
Ford F-Series (the F-150 line)|f-150|f150|ford f-150|f series|ford f150|f-series;1948
Land Rover (the Defender line)|land rover|defender|land rover defender;1948
Tucker 48|tucker;1948
Volkswagen Bus (Microbus)|vw bus|volkswagen bus|microbus|vw van;1950
Chevrolet Bel Air|bel air|chevy bel air;1950
Toyota Land Cruiser|land cruiser;1951
Chevrolet Corvette|corvette|vette|chevy corvette;1953
Cadillac Eldorado|eldorado;1953
Mercedes 300SL Gullwing|gullwing|300sl;1954
Ford Thunderbird|thunderbird|t-bird|t bird;1955
Edsel;1957
Fiat 500|fiat;1957
Chevrolet Impala|impala|chevy impala;1958
Mini (the original Mini Cooper line)|mini|mini cooper;1959
Chevrolet El Camino|el camino;1959
Chevrolet Corvair|corvair;1959
International Scout|scout;1960
Jaguar E-Type|e-type|e type|xke;1961
Shelby Cobra (AC Cobra)|shelby cobra|cobra|ac cobra;1962
Ferrari 250 GTO|250 gto;1962
Jeep Wagoneer|wagoneer;1962
Aston Martin DB5|db5|aston martin;1963
Porsche 911|911;1964
Ford Mustang|mustang;1964
Pontiac GTO|gto;1964
Plymouth Barracuda|barracuda|cuda;1964
Chevrolet Chevelle|chevelle;1964
Ford Bronco|bronco;1965
Toyota Corolla|corolla;1966
Chevrolet Camaro|camaro|chevy camaro;1966
Dodge Charger|charger;1966
Lamborghini Miura|miura;1966
Pontiac Firebird|firebird|trans am;1967
Plymouth Road Runner|road runner|roadrunner;1968
Toyota Hilux|hilux;1968
Chevrolet Blazer (K5)|blazer|k5 blazer;1969
Datsun 240Z (the first Nissan Z)|240z|datsun z|nissan z|datsun 240z;1969
Dodge Challenger|challenger;1970
Range Rover;1970
AMC Gremlin|gremlin;1970
Ford Pinto|pinto;1970
Honda Civic|civic;1972
Volkswagen Golf (Rabbit)|vw golf|golf|rabbit|vw rabbit;1974
Lamborghini Countach|countach;1974
Jeep Cherokee (the first one)|cherokee|jeep cherokee;1974
Volvo 240;1974
BMW 3 Series|3 series|bmw 3 series;1975
AMC Pacer|pacer;1975
Honda Accord|accord;1976
Toyota Supra|supra;1978
Mazda RX-7|rx7|rx-7;1978
Mercedes G-Wagen (G-Class)|g wagon|g-wagon|g wagen|g class|g-class|mercedes g wagon;1979
Volkswagen Jetta|jetta;1979
Audi Quattro|quattro;1980
DeLorean (DMC-12)|delorean|dmc-12;1981
Dodge Ram|ram|ram truck;1981
Lincoln Town Car|town car;1981
Toyota Camry|camry;1982
Ford Ranger|ranger;1982
Buick Grand National|grand national;1982
Dodge Caravan (the first minivan)|caravan|dodge caravan|minivan|grand caravan;1983
Pontiac Fiero|fiero;1983
Ferrari Testarossa|testarossa;1984
Toyota 4Runner|4runner;1984
Toyota MR2|mr2;1984
Ford Taurus|taurus;1985
Hyundai Excel|excel;1985
Yugo (in the US)|yugo;1985
Jeep Wrangler|wrangler;1986
Acura Legend|legend|acura;1986
BMW M3|m3;1986
Ferrari F40|f40;1987
Mazda Miata (MX-5)|miata|mx-5|mx5;1989
Lexus LS 400 (the first Lexus)|lexus|ls400|ls 400|lexus ls;1989
Ford Explorer|explorer;1990
Acura NSX|nsx;1990
Saturn (S-Series)|saturn;1990
Dodge Viper|viper;1992
Hummer H1 (the civilian Hummer)|hummer|h1|hummer h1;1992
Jeep Grand Cherokee|grand cherokee;1992
McLaren F1|mclaren f1|mclaren;1992
Nissan Altima|altima;1992
Nissan Maxima|maxima;1981
Nissan Sentra|sentra;1982
Nissan Pathfinder|pathfinder;1985
Nissan Xterra|xterra;1999
Nissan Rogue|rogue;2007
Ford Fiesta|fiesta;1976
Ford Focus|focus;1998
Ford Fusion|fusion;2005
Chevrolet Cavalier|cavalier;1981
Dodge Neon|neon;1994
Dodge Dakota|dakota;1986
Dodge Durango|durango;1997
Subaru WRX (Impreza WRX)|wrx|subaru wrx;1992
Toyota RAV4|rav4;1994
Honda Odyssey|odyssey;1994
Subaru Outback|outback;1994
Toyota Tacoma|tacoma;1995
Chevrolet Tahoe|tahoe|chevy tahoe;1995
Honda CR-V|crv|cr-v;1995
Ford Expedition|expedition;1996
Porsche Boxster|boxster;1996
Toyota Prius|prius;1997
Subaru Forester|forester;1997
Lincoln Navigator|navigator;1997
Toyota Sienna|sienna;1997
Cadillac Escalade|escalade;1998
Chevrolet Silverado|silverado|chevy silverado;1998
Smart Fortwo (the Smart car)|smart car|smart|fortwo;1998
Kia Carnival (Sedona)|kia carnival|carnival|sedona|kia sedona;1998
Audi TT|tt|audi tt;1998
Toyota Tundra|tundra;1999
Honda Insight|insight;1999
BMW X5|x5;1999
Chrysler PT Cruiser|pt cruiser;2000
Pontiac Aztek|aztek;2000
Toyota Highlander|highlander;2000
Hummer H2|h2;2002
Honda Pilot|pilot;2002
Honda Element|element;2002
Porsche Cayenne|cayenne;2002
Ferrari Enzo|enzo;2002
Scion xB|scion;2003
Bugatti Veyron|veyron|bugatti;2005
Honda Ridgeline|ridgeline;2005
Toyota FJ Cruiser|fj cruiser;2006
Nissan GT-R (R35)|gtr|gt-r|nissan gtr;2007
Tesla Roadster|roadster|tesla roadster;2008
Kia Soul|soul;2008
Chevrolet Volt|volt|chevy volt;2010
Nissan Leaf|leaf;2010
Lamborghini Aventador|aventador;2011
Tesla Model S|model s;2012
Subaru Crosstrek|crosstrek;2012
Tesla Model X|model x;2015
Chevrolet Bolt|bolt|chevy bolt;2016
Tesla Model 3|model 3;2017
Kia Telluride|telluride;2019
Jeep Gladiator|gladiator;2019
Porsche Taycan|taycan;2019
Tesla Model Y|model y;2020
Ford Mustang Mach-E|mach-e|mach e|mustang mach-e;2020
Rivian R1T|rivian|r1t;2021
GMC Hummer EV|hummer ev;2021
Hyundai Ioniq 5|ioniq 5|ioniq;2021
Lucid Air|lucid;2021
Ford Maverick (the small pickup)|maverick|ford maverick;2021
Ford F-150 Lightning|lightning|f-150 lightning|f150 lightning;2022
Tesla Cybertruck|cybertruck;2023
""", 'History', ['A brand, not a model (name one specific model)|ford|chevy|chevrolet|toyota|honda|tesla|bmw|mercedes|porsche|ferrari|lamborghini|dodge|nissan|kia|hyundai|subaru|volkswagen|vw|audi|cadillac|gmc|volvo|mazda|car|truck|a car'])
for _t in (1955, 1967, 1985, 2000, 2015):
    closest(f'Name a car or truck model that first went on sale closest to {_t} (the very first version of that model)', 'History', 'k-caryear', 'caryear', _t, str(_t), CAR,
            lambda v: f'about {int(v)}', 'abs', 30)

WNG = _nl('wingspan', """
Stratolaunch (the biggest plane ever flown)|stratolaunch;385
Spruce Goose (Hughes H-4)|spruce goose;320
Antonov An-225 Mriya|an-225|antonov|mriya|an 225;290
Airbus A380|a380;262
C-5 Galaxy|c-5|c5;223
Boeing 777|777;212
Airbus A350|a350;212
Boeing 747|747|jumbo jet;211
Boeing 787 Dreamliner|787|dreamliner;197
Air Force One (a 747)|air force one;196
B-52|b52|b-52 bomber;185
B-2 Spirit (the stealth bomber)|b-2|b2|stealth bomber;172
C-17|c17;170
DC-10|dc10;165
Boeing 767|767;156
Boeing 707|707;146
B-29 Superfortress (Enola Gay)|b-29|b29|enola gay;141
B-1 Lancer|b-1|b1;137
C-130 Hercules|c-130|c130|hercules;133
Global Hawk drone|global hawk;131
Boeing 757|757;125
Boeing 737|737;117
Airbus A320|a320;115
Boeing 727|727;108
B-17 Flying Fortress|b-17|b17|flying fortress;104
U-2 spy plane|u-2|u2|spy plane;103
Lancaster bomber|lancaster;102
Gulfstream G650|gulfstream;100
DC-3|dc3;95
Concorde;84
Space Shuttle|shuttle;78
MQ-9 Reaper drone|reaper|reaper drone;66
F-14 Tomcat|f-14|f14|tomcat;64
A-10 Warthog|a-10|a10|warthog;57.5
SR-71 Blackbird|sr-71|sr71|blackbird;55.5
MQ-1 Predator drone|predator|predator drone;55
Glider (sailplane)|glider|sailplane;49
Spirit of St. Louis|spirit of saint louis;46
F-22 Raptor|f-22|f22|raptor;44.5
Wright Flyer (the Wright brothers' plane)|wright flyer|wright brothers plane|wright brothers;40
F/A-18 Hornet (the Blue Angels' jet)|f-18|f18|fa-18|hornet|blue angels;40
Learjet|lear jet|private jet;40
Mitsubishi Zero|zero;39
P-51 Mustang|p-51|p51;37
Spitfire;37
Cessna 172|cessna;36
Piper Cub;35
Quetzalcoatlus (the giant pterosaur)|quetzalcoatlus;35
F-35|f35;35
F-16|f16;33
Hang glider;33
Bell X-1|x-1|x1;28
Sopwith Camel;28
The Red Baron's Fokker triplane|fokker|red baron|fokker triplane;23.5
Pteranodon (the classic "pterodactyl")|pteranodon|pterodactyl;20
Wandering albatross|albatross;11
Andean condor;10.5
California condor|condor;9.5
American white pelican|pelican|white pelican;9
Trumpeter swan|swan;8
Whooping crane;7.5
Frigatebird|frigate bird;7.5
Bald eagle|eagle;7
Golden eagle;7
Brown pelican;7
Harpy eagle;6.5
Sandhill crane|crane;6.5
Ostrich;6.5
Turkey vulture|vulture|buzzard;6
Great blue heron|heron|blue heron;6
White stork|stork;6
Osprey;5.5
Canada goose|goose|canadian goose;5.5
Flamingo;5
Snowy owl;5
Flying fox (the giant fruit bat)|flying fox|fruit bat;5
Great horned owl|owl;4.5
Wild turkey|turkey;4.5
Seagull (herring gull)|seagull|gull|herring gull;4.5
Red-tailed hawk|hawk|red tailed hawk;4
Raven;4
Peregrine falcon|falcon|peregrine;3.5
Barn owl;3.5
Crow|american crow;3
Mallard duck|mallard|duck;3
Scarlet macaw|macaw|parrot;3.3
Peacock|peafowl;5
Chicken|rooster;2
Emperor penguin (flipper tip to flipper tip)|penguin|emperor penguin;2.5
Pileated woodpecker|woodpecker;2.3
Pigeon|rock pigeon;2.2
Atlantic puffin|puffin;1.8
Mourning dove|dove;1.5
Blue jay|bluejay;1.3
American robin|robin;1.2
Northern cardinal|cardinal;1
Eastern bluebird|bluebird;1
Barn swallow|swallow;1
Atlas moth;0.85
Little brown bat|bat;0.8
House sparrow|sparrow;0.75
American goldfinch|goldfinch;0.7
Chickadee;0.6
Luna moth|moth;0.375
Ruby-throated hummingbird|hummingbird;0.35
Monarch butterfly|monarch|butterfly;0.33
Dragonfly;0.3
Bee hummingbird (the smallest bird)|bee hummingbird;0.22
""", SCI, ['A general word (name one specific flier)|bird|plane|airplane|jet|bug|insect|a bird|a plane|aircraft|drone|fighter jet|bomber',
           'Something with no wings to measure|helicopter|blimp|goodyear blimp|hot air balloon|balloon|rocket|hindenburg|zeppelin|ufo|superman|kiwi'])
def _fmt_wng(v): return f'about {v:g} feet' if v >= 3 else f'about {v * 12:.0f} inches'
for _t, _s in ((7, '7 feet'), (40, '40 feet'), (200, '200 feet'), (1, '1 foot'), (100, '100 feet')):
    closest(f'Name a bird, bat, bug, plane or anything else with wings whose wingspan is closest to {_s}', SCI, 'k-wingspan', 'wingspan', _t, _s, WNG, _fmt_wng, 'ratio', 10)

SLN = _nl('songlen', _mss("""
You Suffer (Napalm Death)|you suffer;0:01
Her Majesty (The Beatles)|her majesty;0:23
Fell in Love with a Girl;1:50
Great Balls of Fire;1:52
Old Town Road;1:53
We Will Rock You;2:02
Song 2;2:02
Yesterday;2:05
Eleanor Rigby;2:06
Blitzkrieg Bop;2:12
Baby Shark;2:16
Hound Dog;2:16
Help!|help;2:18
What a Wonderful World;2:21
Stay (The Kid LAROI and Justin Bieber)|stay;2:21
I Want to Hold Your Hand;2:24
Immigrant Song;2:26
Respect;2:27
Surfin' U.S.A.|surfin usa|surfing usa;2:28
Fly Me to the Moon;2:28
Twist and Shout;2:33
Ring of Fire;2:38
Yellow Submarine;2:38
Sunflower;2:38
Johnny B. Goode|johnny b goode|johnny be good;2:41
Jolene;2:42
As It Was;2:47
Blowin' in the Wind|blowin in the wind|blowing in the wind;2:48
A Bar Song (Tipsy)|a bar song|tipsy|bar song;2:51
Wannabe;2:53
Truth Hurts;2:53
Watermelon Sugar;2:54
One Dance;2:54
Espresso;2:55
HUMBLE.|humble;2:57
good 4 u|good for you|good 4 u;2:58
Cruel Summer;2:58
We Are the Champions;2:59
Penny Lane;3:00
Imagine;3:03
Here Comes the Sun;3:05
The Sound of Silence|sound of silence|sounds of silence;3:05
Since U Been Gone|since you been gone;3:08
Take Me Home, Country Roads|country roads|take me home country roads;3:10
Royals;3:10
Single Ladies|single ladies put a ring on it;3:13
Call Me Maybe;3:13
In Da Club;3:13
Bad Guy;3:14
Golden (KPop Demon Hunters)|golden;3:14
God's Plan|gods plan;3:19
Toxic;3:19
Blinding Lights;3:20
Flowers;3:20
Anti-Hero|anti hero|antihero;3:20
Bye Bye Bye;3:20
Sweet Caroline;3:21
Party in the U.S.A.|party in the usa;3:22
Levitating;3:23
Gold Digger;3:28
Highway to Hell;3:28
Don't Stop Me Now|dont stop me now;3:29
You Shook Me All Night Long;3:30
Birds of a Feather;3:30
...Baby One More Time|baby one more time|hit me baby one more time;3:31
Take It Easy;3:31
I Want It That Way;3:33
Another One Bites the Dust;3:35
Good Vibrations;3:35
Shallow;3:35
Never Gonna Give You Up;3:35
Shake It Off;3:39
Come as You Are;3:39
Vampire;3:39
Alright;3:39
Mr. Brightside|mr brightside;3:42
(I Can't Get No) Satisfaction|satisfaction|i cant get no satisfaction;3:43
Firework;3:47
Despacito;3:48
Rolling in the Deep;3:48
Take On Me;3:48
Blank Space;3:51
Dancing Queen;3:51
You Belong with Me;3:52
Shape of You;3:53
Happy (Pharrell)|happy;3:53
Love Story;3:55
Hey Ya!|hey ya;3:55
Crazy in Love;3:56
Creep;3:56
Poker Face;3:57
Heat Waves;3:58
Another Brick in the Wall (Part 2)|another brick in the wall;3:59
Gangsta's Paradise|gangstas paradise;4:00
All I Want for Christmas Is You|all i want for christmas;4:01
Viva la Vida;4:01
drivers license|drivers license|driver's license;4:02
Let It Be;4:03
Somebody That I Used to Know;4:04
Your Song;4:04
Fantasy;4:04
Strawberry Fields Forever|strawberry fields;4:07
Bad;4:07
Under Pressure;4:08
Livin' on a Prayer|livin on a prayer|living on a prayer;4:09
Don't Stop Believin'|dont stop believin|dont stop believing;4:10
Die with a Smile;4:11
Back in Black;4:15
Smooth Criminal;4:17
Wonderwall;4:18
Beat It;4:18
Friends in Low Places;4:18
Pink Pony Club;4:18
Come Together;4:19
Halo;4:21
Perfect (Ed Sheeran)|perfect;4:23
Hotline Bling;4:27
Yellow;4:29
Uptown Funk;4:30
Born to Run;4:30
Ms. Jackson|ms jackson;4:30
Gimme Shelter;4:31
I Will Always Love You;4:31
I Am the Walrus;4:33
Not Like Us;4:34
Welcome to the Jungle;4:34
My Way;4:35
Umbrella;4:36
Empire State of Mind;4:36
Born in the U.S.A.|born in the usa;4:39
My Heart Will Go On;4:40
Thinking Out Loud;4:41
Rocket Man;4:41
The Real Slim Shady|real slim shady;4:44
Sweet Home Alabama;4:45
Someone Like You;4:45
Stayin' Alive|stayin alive|staying alive;4:45
Don't Look Back in Anger|dont look back in anger;4:48
Thunder Road;4:49
Without Me;4:50
We Didn't Start the Fire|we didnt start the fire;4:50
I Wanna Dance with Somebody;4:52
Bridge over Troubled Water;4:52
Thunderstruck;4:52
Tennessee Whiskey;4:53
Billie Jean;4:54
Bad Romance;4:54
Hello (Adele)|hello;4:55
Africa;4:55
Black Dog;4:55
Fix You;4:55
Smells Like Teen Spirit;5:01
Juicy;5:02
Sicko Mode;5:12
Stronger;5:12
Man in the Mirror;5:19
Bennie and the Jets;5:23
Lose Yourself;5:26
Enter Sandman;5:31
Nothing Else Matters;6:28
Baby (Justin Bieber)|baby;3:34
Whole Lotta Love;5:34
Wish You Were Here;5:34
A Day in the Life;5:35
Piano Man;5:39
When Doves Cry;5:54
Bohemian Rhapsody;5:55
Sweet Child o' Mine|sweet child of mine|sweet child o mine;5:56
Thriller;5:57
Rap God;6:04
Like a Rolling Stone;6:13
1999;6:15
Tiny Dancer;6:17
Sympathy for the Devil;6:18
Money (Pink Floyd)|money;6:22
Comfortably Numb;6:23
Paranoid Android;6:27
Hotel California;6:30
Stan;6:44
Paradise City;6:46
Hallelujah (Jeff Buckley's version)|hallelujah;6:53
Layla;7:03
Light My Fire;7:06
Hey Jude;7:11
Riders on the Storm;7:14
One (Metallica)|one;7:27
Champagne Supernova;7:27
Scenes from an Italian Restaurant;7:37
Stairway to Heaven|stairway;8:02
Paradise by the Dashboard Light;8:28
American Pie;8:33
Hurricane (Bob Dylan)|hurricane;8:33
Master of Puppets;8:35
Kashmir;8:37
Purple Rain;8:41
November Rain;8:57
Free Bird|freebird;9:08
Runaway (Kanye West)|runaway;9:08
Jesus of Suburbia;9:08
Jungleland;9:33
Bat Out of Hell;9:48
All Too Well (10 Minute Version)|all too well|all too well 10 minute version;10:13
Marquee Moon;10:40
Desolation Row;11:21
The End (The Doors)|the end;11:43
I'd Do Anything for Love (But I Won't Do That)|id do anything for love|i would do anything for love;12:01
Shine On You Crazy Diamond (Parts I-V)|shine on you crazy diamond;13:31
Do You Feel Like We Do (live)|do you feel like we do;14:15
Rapper's Delight|rappers delight;14:35
Voodoo Chile;15:00
In-A-Gadda-Da-Vida|in a gadda da vida|inagaddadavida;17:05
Alice's Restaurant|alices restaurant;18:34
2112;20:33
Echoes (Pink Floyd)|echoes;23:31
Thick as a Brick;43:46
"""), POP, ['A general word (name one specific song)|song|a song|music|single|hit song|the national anthem|national anthem|happy birthday'])
def _fmt_sln(v):
    s_ = int(round(v * 60)); return f'about {s_ // 60}:{s_ % 60:02d}'
for _t, _s in ((2, '2 minutes'), (3, '3 minutes'), (4.5, '4 and a half minutes'), (7, '7 minutes'), (12, '12 minutes')):
    closest(f'Name a famous song that runs closest to {_s} long (the standard album or single version)', POP, 'k-songlen', 'songlen', _t, _s, SLN, _fmt_sln, 'ratio', 2)

ZIP = _nl('zipcode', """
San Juan, Puerto Rico|san juan|puerto rico;00901
Salem, Massachusetts|salem;01970
Worcester;01608
Boston;02108
Cambridge, Massachusetts|cambridge;02138
Nantucket;02554
Newport, Rhode Island|newport;02840
Providence;02903
Manchester, New Hampshire|manchester;03101
Portland, Maine|portland maine;04101
Bangor;04401
Burlington, Vermont|burlington;05401
Hartford;06103
New Haven;06510
Hoboken;07030
Newark;07102
Atlantic City;08401
Princeton;08540
New York City|new york|nyc|manhattan;10001
Staten Island;10301
The Bronx|bronx;10451
Queens;11101
Brooklyn;11201
Albany;12207
Schenectady (GE's own ZIP is 12345)|schenectady|12345;12345
Syracuse;13202
Cooperstown;13326
Buffalo;14202
Niagara Falls;14301
Rochester, New York|rochester;14604
Pittsburgh;15222
Hershey;17033
Harrisburg;17101
Gettysburg;17325
Scranton;18503
Philadelphia|philly;19102
Wilmington, Delaware|wilmington;19801
Washington, D.C.|washington dc|dc|washington;20001
Baltimore;21201
Annapolis;21401
Ocean City, Maryland|ocean city;21842
Arlington, Virginia|arlington;22201
Alexandria;22314
Leesburg;20175
Manassas;20110
Fairfax;22030
Fredericksburg;22401
Winchester;22601
Harrisonburg;22801
Charlottesville;22902
Ashland;23005
Glen Allen;23060
Mechanicsville;23111
Midlothian;23113
Powhatan;23139
Henrico;23228
Chesapeake;23320
Suffolk;23434
Newport News;23601
Hampton;23669
Yorktown;23690
Chester;23831
Colonial Heights;23834
Hopewell;23860
Farmville;23901
Bristol;24201
Staunton;24401
Danville;24541
Williamsburg;23185
Richmond|richmond va|rva;23219
Short Pump;23233
Virginia Beach;23451
Norfolk;23510
Petersburg;23803
Chesterfield;23832
Roanoke;24011
Blacksburg;24060
Lynchburg;24504
Chapel Hill;27514
Raleigh;27601
Durham;27701
Outer Banks (Kitty Hawk)|outer banks|kitty hawk|obx;27949
Charlotte;28202
Wilmington, North Carolina|wilmington nc|wilmington north carolina;28401
Columbia, South Carolina|columbia;29201
Greenville, South Carolina|greenville;29601
Asheville;28801
Charleston, South Carolina|charleston;29401
Myrtle Beach;29577
Hilton Head;29928
Atlanta;30303
Athens, Georgia|athens;30601
Augusta;30901
Savannah;31401
Jacksonville;32202
Daytona Beach|daytona;32114
St. Augustine|saint augustine;32084
Tallahassee;32301
Pensacola;32502
Gainesville;32601
Naples;34102
Sarasota;34236
Orlando;32801
Key West;33040
Miami;33130
Miami Beach;33139
Fort Lauderdale;33301
Palm Beach;33480
Tampa;33602
Birmingham;35203
Huntsville;35801
Montgomery;36104
Mobile;36602
Nashville;37201
Chattanooga;37402
Gatlinburg;37738
Knoxville;37902
Memphis;38103
Jackson, Mississippi|jackson;39201
Louisville;40202
Lexington, Kentucky|lexington;40507
Columbus, Ohio|columbus;43215
Toledo;43604
Cleveland;44113
Akron;44308
Canton;44702
Cincinnati;45202
Dayton;45402
Indianapolis|indy;46204
South Bend (Notre Dame)|south bend|notre dame;46601
Fort Wayne;46802
Ann Arbor;48104
Detroit;48226
Grand Rapids;49503
Mackinac Island;49757
Des Moines;50309
Iowa City;52240
Milwaukee;53202
Madison;53703
Green Bay;54301
St. Paul|saint paul;55101
Minneapolis;55401
Duluth;55802
Sioux Falls;57104
Rapid City;57701
Fargo;58102
Bismarck;58501
Billings;59101
Bozeman;59715
Missoula;59801
Evanston;60201
Chicago;60601
Peoria;61602
Springfield, Illinois|springfield;62701
St. Louis|saint louis;63101
Kansas City;64106
Branson;65616
Topeka;66603
Wichita;67202
Dodge City;67801
Omaha;68102
Lincoln;68508
New Orleans|nola;70112
Baton Rouge;70801
Little Rock;72201
Bentonville;72712
Oklahoma City|okc;73102
Tulsa;74103
Dallas;75201
Fort Worth;76102
Waco;76701
Houston;77002
San Antonio;78205
Corpus Christi;78401
Austin;78701
Amarillo;79101
Lubbock;79401
El Paso;79901
Denver;80202
Boulder;80302
Colorado Springs;80903
Aspen;81611
Vail;81657
Cheyenne;82001
Jackson Hole, Wyoming|jackson hole|jackson wyoming;83001
Sun Valley;83353
Boise;83702
Park City;84060
Salt Lake City|slc;84101
Provo;84601
Phoenix;85004
Scottsdale;85251
Tucson;85701
Flagstaff;86001
Sedona;86336
Albuquerque;87102
Santa Fe;87501
Roswell;88201
Las Vegas|vegas;89101
Reno;89501
Los Angeles|la;90012
Hollywood;90028
Beverly Hills|90210;90210
Malibu;90265
Santa Monica;90401
Long Beach;90802
Pasadena;91101
San Diego;92101
Palm Springs;92262
Anaheim (Disneyland)|anaheim|disneyland;92802
Santa Barbara;93101
Bakersfield;93301
Fresno;93721
San Francisco|sf;94102
Palo Alto;94301
Napa;94559
Oakland;94612
Berkeley;94704
San Jose;95113
Sacramento;95814
Honolulu;96813
Portland, Oregon|portland oregon;97201
Eugene;97401
Bend;97701
Seattle;98101
Tacoma;98402
Spokane;99201
Anchorage;99501
Fairbanks;99701
North Pole, Alaska|north pole;99705
Juneau;99801
Ketchikan;99901
Portland (Maine is 04101, Oregon is 97201)|portland;04101,97201
""", GEO, ['A state or a general word (name one city or town)|virginia|texas|california|florida|alaska|hawaii|maine|ohio|new jersey|colorado|city|town|zip code|zip|a city|north carolina|georgia'])
for _t, _s in ((10000, '10000'), (30000, '30000'), (50000, '50000'), (75000, '75000'), (95000, '95000')):
    closest(f'Name a US city or town whose ZIP code is closest to {_s} (ZIP codes start near 00000 in New England and climb toward 99999 out West)', GEO, 'k-zipcode', 'zipcode', _t,
            'ZIP ' + _s, ZIP, lambda v: f'ZIP {int(v):05d}', 'abs', 30000)

ART = _nl('paintyear', """
Lascaux cave paintings|lascaux|cave paintings;-15000
Bust of Nefertiti|nefertiti;-1345
Terracotta Army|terracotta warriors;-210
Winged Victory of Samothrace|winged victory|nike of samothrace;-190
Venus de Milo;-125
The Ghent Altarpiece|ghent altarpiece;1432
The Arnolfini Portrait|arnolfini portrait;1434
Primavera;1480
The Birth of Venus|birth of venus;1485
Vitruvian Man;1490
Lady with an Ermine;1490
The Last Supper|last supper;1498
Pieta (Michelangelo)|pieta|pietà;1499
Salvator Mundi;1500
Mona Lisa;1503
David (Michelangelo)|david|statue of david|michelangelos david;1504
The Garden of Earthly Delights|garden of earthly delights;1505
The School of Athens|school of athens;1511
The Sistine Chapel ceiling|sistine chapel|sistine chapel ceiling;1512
The Creation of Adam|creation of adam;1512
The Ambassadors (Holbein)|the ambassadors|ambassadors;1533
Venus of Urbino;1538
The Last Judgment (Michelangelo)|last judgment|the last judgment;1541
The Tower of Babel (Bruegel)|tower of babel;1563
The Hunters in the Snow|hunters in the snow;1565
The Calling of St. Matthew|calling of saint matthew|calling of st matthew;1600
The Anatomy Lesson of Dr. Nicolaes Tulp|anatomy lesson;1632
The Night Watch|night watch;1642
The Ecstasy of Saint Teresa|ecstasy of saint teresa|ecstasy of st teresa;1652
Las Meninas;1656
The Milkmaid|milkmaid;1658
Girl with a Pearl Earring;1665
The Swing (Fragonard)|the swing|swing;1767
The Blue Boy|blue boy;1770
The Death of Marat|death of marat;1793
Gilbert Stuart's George Washington (the dollar-bill portrait)|george washington portrait|athenaeum portrait|dollar bill portrait|washington portrait;1796
Napoleon Crossing the Alps;1801
The Third of May 1808|third of may;1814
Wanderer above the Sea of Fog|wanderer above the sea of fog;1818
The Raft of the Medusa|raft of the medusa;1819
The Hay Wain|hay wain;1821
Saturn Devouring His Son;1823
Liberty Leading the People;1830
The Great Wave off Kanagawa|great wave|the great wave|great wave off kanagawa;1831
The Oxbow|oxbow;1836
The Fighting Temeraire|fighting temeraire;1839
Washington Crossing the Delaware;1851
Ophelia (Millais)|ophelia;1852
The Horse Fair|horse fair;1855
The Gleaners|gleaners;1857
Olympia (Manet)|olympia;1863
Luncheon on the Grass (Manet)|luncheon on the grass|dejeuner sur l'herbe|le dejeuner sur l'herbe;1863
Whistler's Mother|whistlers mother;1871
Impression, Sunrise|impression sunrise;1872
The Ballet Class (Degas)|ballet class|the ballet class;1874
Woman with a Parasol (Monet)|woman with a parasol;1875
The Gross Clinic|gross clinic;1875
Bal du moulin de la Galette|moulin de la galette;1876
Paris Street, Rainy Day|paris street rainy day;1877
Luncheon of the Boating Party;1881
A Bar at the Folies-Bergere|bar at the folies bergere;1882
The Kiss (Rodin's sculpture)|rodin kiss|rodin the kiss;1882
Portrait of Madame X|madame x;1884
The Potato Eaters|potato eaters;1885
A Sunday Afternoon on the Island of La Grande Jatte|sunday on la grande jatte|la grande jatte|sunday afternoon|a sunday afternoon;1886
Sunflowers (Van Gogh)|sunflowers;1888
Cafe Terrace at Night|café terrace at night|cafe terrace;1888
Starry Night Over the Rhone|starry night over the rhône;1888
The Lady of Shalott|lady of shalott;1888
The Starry Night|starry night;1889
Irises (Van Gogh)|irises;1889
Haystacks (Monet)|haystacks;1890
Wheatfield with Crows;1890
The Card Players|card players;1893
The Scream|scream;1893
The Sleeping Gypsy|sleeping gypsy;1897
The Japanese Footbridge (Monet)|japanese footbridge|bridge over a pond of water lilies;1899
The Thinker (modeled 1880, first full-size cast 1904)|the thinker|thinker;1880,1904
The Old Guitarist|old guitarist;1903
Dogs Playing Poker;1903
Water Lilies (Monet's big series)|water lilies|waterlilies;1906,1916
Les Demoiselles d'Avignon|demoiselles d'avignon|les demoiselles davignon;1907
Portrait of Adele Bloch-Bauer I (The Woman in Gold)|woman in gold|adele bloch-bauer;1907
The Kiss (Klimt)|the kiss|kiss;1908
The Dance (Matisse)|the dance;1910
Nude Descending a Staircase;1912
Black Square (Malevich)|black square;1915
Fountain (Duchamp's urinal)|fountain|duchamp fountain|duchamps urinal;1917
Three Musicians (Picasso)|three musicians;1921
The Lovers (Magritte)|the lovers;1928
The Treachery of Images ("This is not a pipe")|treachery of images|this is not a pipe|ceci n'est pas une pipe;1929
American Gothic;1930
Composition with Red, Blue and Yellow (Mondrian)|mondrian|composition with red blue and yellow;1930
The Persistence of Memory (the melting clocks)|persistence of memory|melting clocks;1931
Lunch atop a Skyscraper (photograph)|lunch atop a skyscraper|lunch on a skyscraper;1932
Le Reve (Picasso's The Dream)|le reve|the dream|le rêve;1932
Migrant Mother (photograph)|migrant mother;1936
Guernica;1937
The Weeping Woman|weeping woman;1937
The Two Fridas|two fridas;1939
Self-Portrait with Thorn Necklace and Hummingbird (Frida Kahlo)|self portrait with thorn necklace|frida kahlo self portrait;1940
Nighthawks;1942
Rosie the Riveter (Norman Rockwell)|rosie the riveter;1943
Freedom from Want (Rockwell's Thanksgiving)|freedom from want;1943
Broadway Boogie Woogie;1943
Raising the Flag on Iwo Jima (photograph)|raising the flag on iwo jima|iwo jima;1945
V-J Day in Times Square (the kiss photograph)|vj day in times square|v-j day kiss|times square kiss|the kissing sailor;1945
Christina's World|christinas world;1948
No. 5, 1948 (Jackson Pollock)|no 5 1948|number 5|pollock no 5|no 5|no. 5;1948
Flag (Jasper Johns)|jasper johns flag;1955
Campbell's Soup Cans|campbells soup cans|soup cans|campbell soup cans;1962
Marilyn Diptych (Warhol)|marilyn diptych|warhol marilyn|marilyn monroe warhol;1962
Whaam! (Lichtenstein)|whaam;1963
The Son of Man (the man with the apple face)|son of man;1964
Infinity Mirror Room (Yayoi Kusama)|infinity room|infinity mirrors|kusama|infinity mirror room;1965
A Bigger Splash (Hockney)|a bigger splash|bigger splash;1967
Earthrise (photograph)|earthrise;1968
LOVE sculpture (Robert Indiana)|love sculpture|love statue;1970
Spiral Jetty;1970
Basquiat's Untitled (the skull painting)|basquiat|untitled skull|basquiat skull;1982
Afghan Girl (photograph)|afghan girl;1984
Rabbit (Jeff Koons)|koons rabbit;1986
Charging Bull (Wall Street)|charging bull|wall street bull;1989
Tank Man (photograph)|tank man;1989
The Physical Impossibility of Death (Damien Hirst's shark)|damien hirst shark|hirst shark|shark in formaldehyde;1991
Balloon Dog (Jeff Koons)|balloon dog;1994
Girl with Balloon (Banksy)|girl with balloon|banksy;2002
Cloud Gate ("The Bean")|cloud gate|the bean|bean|chicago bean;2006
Obama "Hope" poster|hope poster|obama hope poster|obama hope;2008
Fearless Girl;2017
Comedian (the banana taped to a wall)|comedian|banana taped to a wall|banana taped to wall|the banana;2019
""", POP, ['An artist, not an artwork (name one specific work)|picasso|van gogh|da vinci|leonardo da vinci|leonardo|michelangelo|monet|rembrandt|warhol|andy warhol|dali|salvador dali|banksy art|vermeer|raphael|donatello|pollock|jackson pollock|frida kahlo|frida|matisse|renoir|degas|norman rockwell|rockwell|basquiat art|painting|sculpture|art|a painting|statue',
           'A landmark (those have their own question)|statue of liberty|mount rushmore|christ the redeemer|eiffel tower|the sphinx|sphinx|great sphinx'])
for _t in (1500, 1650, 1830, 1890, 1950):
    closest(f'Name a famous painting, sculpture, photograph or other artwork made closest to {_t}', POP, 'k-paintyear', 'paintyear', _t, str(_t), ART,
            lambda v: f'about {int(-v):,} BC' if v < 0 else f'about {int(v)}', 'abs', 100)

PLT = _nl('plantheight', """
Hyperion (the tallest tree on Earth)|hyperion;380
Coast redwood|redwood|redwoods|california redwood|redwood tree;300
General Sherman (the largest tree on Earth)|general sherman;275
Giant sequoia|sequoia|sequoia tree;250
Douglas fir;220
Eucalyptus (blue gum)|eucalyptus|gum tree;150
Giant kelp|kelp|seaweed;150
Eastern white pine|pine|pine tree|white pine;100
Bald cypress|cypress;100
Tulip poplar|tulip tree|poplar|yellow poplar;100
Loblolly pine;90
Sycamore;90
Eastern cottonwood|cottonwood;90
Pecan tree|pecan;85
White oak|oak|oak tree;80
Banyan tree|banyan;80
Rockefeller Center Christmas tree|rockefeller christmas tree|rockefeller tree|rockefeller center tree;78
Black walnut|walnut tree|walnut;75
Sugar maple|maple|maple tree;70
American elm|elm;70
Southern magnolia|magnolia;70
Hickory;70
Coconut palm|palm tree|palm|coconut tree;70
American beech|beech;65
Ginkgo;65
Angel Oak (South Carolina)|angel oak;65
Red maple;60
Baobab;60
Paper birch|birch;60
Blue spruce|spruce|colorado blue spruce;60
Giant timber bamboo|bamboo;60
Live oak|southern live oak;50
Quaking aspen|aspen;50
Fraser fir|fir|fir tree;45
Eastern red cedar|cedar;45
American holly|holly;45
Saguaro cactus|saguaro|cactus;40
Weeping willow|willow;40
Avocado tree|avocado;40
Yoshino cherry (cherry blossom tree)|cherry tree|cherry blossom|cherry;35
Bradford pear|pear tree;35
Apple tree|apple;25
Orange tree|orange|citrus tree;25
Olive tree|olive;25
Flowering dogwood|dogwood;25
Eastern redbud|redbud;25
Joshua tree;25
Crape myrtle|crepe myrtle;20
Japanese maple;20
Fig tree|fig;20
Cacao tree|cacao|cocoa tree;20
Hops;20
Peach tree|peach;18
Banana plant|banana tree|banana;16
Lemon tree|lemon;15
Sugarcane|sugar cane;13
Lilac;12
Pampas grass;10
Corn stalk|corn;8
Sunflower;8
Rhododendron;8
Corpse flower|titan arum;8
A living-room Christmas tree|christmas tree;7
Cattail|cattails;7
Blueberry bush|blueberry;6
Fiddle-leaf fig (as a houseplant)|fiddle leaf fig;6
Tomato plant|tomato;5
Tobacco plant|tobacco;5
Rose bush|rose|roses;5
Azalea;5
Boxwood hedge|boxwood;4
Pineapple plant|pineapple;4
Tiger lily;4
Peony;3
Zinnia;2.5
Potato plant|potato;2
Hosta;2
Geranium;1.5
Peanut plant|peanut;1.5
Carrot (the leafy top)|carrot;1
Petunia;1
Begonia;1
Strawberry plant|strawberry;0.7
Hydrangea;5
Prickly pear cactus|prickly pear;5
Cotton plant|cotton;4
Rosemary;4
Wheat;3
Rice plant|rice;3
Soybean plant|soybeans|soybean;3
Lily;3
Snake plant;3
Lavender;2.5
Iris;2.5
Daisy;2
Poinsettia;2
Aloe vera|aloe;2
Basil;2
Tulip;1.5
Orchid;1.5
Marigold;1.5
Mint;1.5
Bonsai tree|bonsai;1.5
Daffodil;1.3
Dandelion;0.7
Pansy;0.6
White clover|clover;0.5
Venus flytrap;0.4
Mowed lawn grass|grass|lawn;0.25
Moss;0.08
""", SCI, ['A general word (name one specific plant)|tree|flower|plant|bush|crop|a tree|weed|vine|shrub|houseplant|vegetable|fruit tree'])
def _fmt_plt(v): return f'typically about {v:g} feet' if v >= 1 else f'typically about {v * 12:.0f} inch' + ('' if round(v * 12) == 1 else 'es')
for _t, _s in ((4, '4 feet'), (25, '25 feet'), (80, '80 feet'), (250, '250 feet'), (0.5, '6 inches')):
    closest(f'Name a tree, flower, crop or other plant that typically grows closest to {_s} tall', SCI, 'k-plantheight', 'plantheight', _t, _s, PLT, _fmt_plt, 'ratio', 10)
