# Batch 47 (27 Dec): four more brand-new Closest subjects for the old repeat slots (row r=1). The number players see is the SECOND target.

LKA = _nl('lakearea', """
The Caspian Sea (the biggest lake of all)|caspian sea|caspian;143000
Lake Superior|superior;31700
Lake Victoria|victoria;26600
Lake Huron|huron;23000
Lake Michigan|michigan;22400
Lake Tanganyika|tanganyika;12700
Lake Baikal|baikal;12200
Great Bear Lake|great bear;12000
Lake Malawi|malawi|lake nyasa;11400
Great Slave Lake|great slave;10500
Lake Erie|erie;9910
Lake Winnipeg|winnipeg;9465
Lake Ontario|ontario;7340
Lake Ladoga|ladoga;6800
Lake Balkhash|balkhash;6300
Lake Maracaibo|maracaibo;5100
Lake Onega|onega;3700
Lake Volta (the biggest man-made lake by area)|lake volta|volta;3283
Lake Titicaca|titicaca;3230
Lake Nicaragua;3190
Lake Athabasca|athabasca;3030
Reindeer Lake;2570
Lake Turkana|turkana;2470
Lake Vanern (Sweden)|vanern|vänern|lake vanern;2180
Lake Kariba|kariba;2150
Lake Albert;2050
Lake Nasser|nasser;2030
Lake Nipigon|nipigon;1870
Great Salt Lake (it swings from under 1,000 to over 3,000)|great salt lake|salt lake;1700
Lake of the Woods;1680
Lake Van|van;1450
Lake Tana;1200
Lake Kivu|kivu;1040
Iliamna Lake (Alaska)|iliamna|lake iliamna;1010
Lake Edward;898
Lake Okeechobee|okeechobee;730
Lake Pontchartrain|pontchartrain;630
Lake Oahe|oahe;580
Lake Champlain|champlain;490
Lake Sakakawea|sakakawea;480
Lake Toba|toba;440
Lake St. Clair|lake st clair|st clair;430
Red Lake (Minnesota)|red lake;427
Lake Chapala|chapala;420
The Salton Sea|salton sea;343
Toledo Bend Reservoir|toledo bend;289
Lake Biwa|biwa;259
Lake Powell|powell;254
Kentucky Lake;250
Lake Mead|mead;247
Lake Taupo|taupo;238
The Dead Sea|dead sea;234
Lake Balaton|balaton;229
Lake Geneva|geneva|lac leman;224
Lake Winnebago|winnebago;215
Lake Constance|constance|bodensee;207
Mille Lacs Lake|mille lacs;207
Flathead Lake|flathead;197
Lake Tahoe|tahoe;191
Pyramid Lake;188
Lake Marion (South Carolina)|lake marion;173
Lough Neagh;151
Utah Lake;148
Lake Pend Oreille|pend oreille;148
Lake Garda|garda;143
Lake Texoma|texoma;139
Yellowstone Lake;136
Lake Te Anau|te anau;133
Moosehead Lake|moosehead;117
Lake Wakatipu|wakatipu;112
Bear Lake;109
Lake Guntersville|guntersville;108
Lake Cumberland;102
Lake Moultrie;94
Lake Hartwell|hartwell;87
Lake of the Ozarks|ozarks|lake ozark;84
Lake Maggiore|maggiore;82
Oneida Lake;80
Kerr Lake (Buggs Island Lake)|kerr lake|buggs island lake|buggs island|john h kerr reservoir;78
Lake Murray;78
Lake Wanaka|wanaka;74
Lake Winnipesaukee|winnipesaukee;71
Mono Lake;70
Lake Martin;69
Clear Lake (California)|clear lake;68
Seneca Lake;67
Table Rock Lake|table rock;67
Cayuga Lake;66
Flaming Gorge Reservoir|flaming gorge;66
The Sea of Galilee|sea of galilee|galilee|kinneret;64
Lake Lanier|lanier;59
Lake Como|como|lake como italy;56
Lake Chelan|chelan;52
Lake Norman;50
Lake Coeur d'Alene|coeur d'alene|coeur dalene;50
Lake Atitlan|atitlan|atitlán;50
Sebago Lake;47
Shasta Lake|lake shasta|shasta;46
Lake George;44
Lake Lucerne|lucerne;44
Caddo Lake;40
Lake Washington;34
Lake Zurich;34
Lake Tekapo|tekapo;34
Smith Mountain Lake|smith mountain;32
Lake Gaston|gaston;31
Houghton Lake;31
Lake Havasu|havasu;30
Lake Travis|travis;30
Torch Lake;29
Loch Lomond;27
Lake Minnetonka|minnetonka;23
Loch Ness;22
Crater Lake;21
Chautauqua Lake|chautauqua;20.5
Lake Anna;20
Lake Natron;400
Lake Livingston;130
Lake Lewisville;46
Lake Conroe;33
Lake Keowee;29
Jordan Lake (North Carolina)|jordan lake|lake jordan;22
Lake Wylie;21
Falls Lake;19
Fontana Lake|lake fontana;16
South Holston Lake|south holston;12
Lake Jocassee|jocassee;12
Lake James;10.6
Lake Monticello;10.6
Claytor Lake|claytor;7
West Okoboji Lake|lake okoboji|okoboji;6
Lake Drummond (Great Dismal Swamp)|lake drummond;4.9
Lake Chesdin|chesdin;4.8
Philpott Lake|philpott;4.5
Lake Moomaw|moomaw;4
Lake Hopatcong|hopatcong;3.9
Swift Creek Reservoir|swift creek;2.6
Lake Burley Griffin;2.6
Lake Wallenpaupack|wallenpaupack;8.9
Lake Geneva (Wisconsin)|lake geneva wisconsin;8.2
Deep Creek Lake|deep creek;6.1
Windermere|lake windermere;5.7
Big Bear Lake|big bear;4.6
Lake Placid;3.4
Lake Lure;1.2
Lake Arrowhead;1.2
Lake Louise;0.35
Walden Pond|walden;0.1
""", GEO, ['A general word (name one specific lake)|lake|a lake|pond|reservoir|great lakes|the great lakes|finger lakes',
           'A sea or ocean, not a lake|atlantic ocean|pacific ocean|mediterranean|mediterranean sea|black sea|red sea|gulf of mexico|chesapeake bay|hudson bay|atlantic|pacific|ocean',
           'Its size changes too much to give a number|lake chad|aral sea|lake eyre|tonle sap|lake urmia'])
for _t, _s in ((10000, '10,000'), (500, '500'), (30, '30'), (100, '100'), (25000, '25,000')):
    closest(f'Name a lake that covers closest to {_s} square miles (Lake Tahoe is about 190)', GEO, 'k-lakearea', 'lakearea', _t, _s + ' square miles', LKA,
            lambda v: f'about {v:,g} square miles' if v >= 10 else f'about {v:g} square miles', 'ratio', 10)

CAR = _nl('careerlen', """
Nolan Ryan;27
Gordie Howe (26 NHL seasons)|gordie howe|howe;26
Chris Chelios|chelios;26
George Blanda|blanda;26
Tommy John;26
Rickey Henderson;25
Mark Messier|messier;25
Morten Andersen;25
Jamie Moyer;25
Jaromir Jagr (NHL)|jaromir jagr|jagr;24
Pete Rose;24
Roger Clemens|clemens;24
Ty Cobb|cobb;24
Adam Vinatieri|vinatieri;24
Joe Thornton;24
Zdeno Chara|chara;24
Tom Brady|brady;23
Hank Aaron|aaron;23
Greg Maddux|maddux;23
Carl Yastrzemski|yaz|yastrzemski;23
Brooks Robinson;23
Patrick Marleau|marleau;23
Vince Carter;22
Babe Ruth|ruth;22
Barry Bonds|bonds;22
Ken Griffey Jr.|ken griffey jr|griffey|ken griffey;22
Alex Rodriguez|a-rod|arod;22
Albert Pujols|pujols;22
Willie Mays (MLB)|willie mays|mays;22,23
Randy Johnson;22
Tom Glavine|glavine;22
Martin Brodeur|brodeur;22
Steve Yzerman|yzerman;22
Ray Bourque|bourque;22
Dirk Nowitzki|dirk;21
Kevin Garnett|garnett|kg;21
Robert Parish;21
Cal Ripken Jr.|cal ripken|ripken|cal ripken jr;21
George Brett|brett;21
Reggie Jackson;21
John Smoltz|smoltz;21
Miguel Cabrera;21
Teemu Selanne|selanne;21
Vinny Testaverde|testaverde;21
Kareem Abdul-Jabbar|kareem;20
Kobe Bryant|kobe;20
Jamal Crawford;20
Udonis Haslem|haslem;20
Brett Favre|favre;20
Drew Brees|brees;20
Jerry Rice|rice;20
Darrell Green;20
Derek Jeter|jeter;20
David Ortiz|big papi|ortiz;20
Tony Gwynn|gwynn;20
Robin Yount;20
Wayne Gretzky (NHL)|wayne gretzky|gretzky;20
Nicklas Lidstrom|lidstrom;20
Joe Sakic|sakic;20
Jarome Iginla|iginla;20
Shaquille O'Neal|shaq|shaquille oneal;19
Tim Duncan|duncan;19
John Stockton|stockton;19
Karl Malone;19
Jason Kidd|kidd;19
Paul Pierce;19
Carmelo Anthony|melo|carmelo;19
Bruce Smith;19
Bruce Matthews;19
Ted Williams;19
Ichiro Suzuki (MLB)|ichiro|ichiro suzuki;19
Mariano Rivera|mariano|rivera;19
Chipper Jones|chipper;19
Manny Ramirez|manny;19
Patrick Roy;19
Peyton Manning|peyton;18
Ben Roethlisberger|roethlisberger|big ben;18
Johnny Unitas|unitas;18
Fran Tarkenton|tarkenton;18
Charles Woodson|woodson;18
Ray Allen;18
Reggie Miller;18
Hakeem Olajuwon|hakeem;18
Dwight Howard;18
Steve Nash|nash;18
Grant Hill;18
Mickey Mantle|mantle;18
Roberto Clemente|clemente;18
Mike Schmidt;18
Clayton Kershaw|kershaw;18
Sammy Sosa|sosa;18
Andy Pettitte|pettitte;18
Pedro Martinez;18
Dan Marino|marino;17
Warren Moon (NFL)|warren moon|moon;17
Ray Lewis;17
Larry Fitzgerald|fitzgerald;17
Tony Gonzalez;17
Jason Witten|witten;17
Patrick Ewing|ewing;17
Scottie Pippen|pippen;17
Lou Gehrig|gehrig;17
Johnny Bench|bench;17
Mario Lemieux|lemieux;17
Jose Canseco|canseco;17
John Elway|elway;16
Eli Manning|eli;16
Bart Starr|starr;16
Frank Gore|gore;16
Antonio Gates|gates;16
Charles Barkley|barkley;16
Dwyane Wade|wade|d wade;16
Julius Erving (11 NBA and 5 ABA)|julius erving|dr j|erving;16
Mike Piazza|piazza;16
Mark McGwire|mcgwire;16
Chase Utley|utley;16
Roy Halladay|halladay;16
Dominik Hasek|hasek;16
Michael Jordan|jordan|mj;15
Joe Montana|montana;15
Steve Young;15
Emmitt Smith|emmitt;15
Reggie White;15
Michael Strahan|strahan;15
Terrell Owens|t.o.|terrell owens;15
Champ Bailey;15
Adrian Peterson;15
Matt Ryan;15
Derrick Rose|d rose;15
Tracy McGrady|tmac|t-mac|mcgrady;15,16
Joe Mauer|mauer;15
Terry Bradshaw|bradshaw;14
Tony Romo|romo;14
Randy Moss|moss;14
Deion Sanders (NFL)|deion sanders|deion|prime time;14
Drew Bledsoe|bledsoe;14
Wilt Chamberlain|wilt;14
Jerry West;14
Oscar Robertson;14
Allen Iverson|iverson|ai;14
Dennis Rodman|rodman;14
Muggsy Bogues|muggsy;14
Penny Hardaway|penny|anfernee hardaway;14,15
Don Mattingly|mattingly;14
David Wright;14
Dustin Pedroia|pedroia;14
Larry Bird|bird;13
Magic Johnson|magic;13
Bill Russell|russell;13
Isiah Thomas;13
Walter Payton|payton;13
Lawrence Taylor;13
Joe Namath|namath;13
Michael Vick|vick;13
Donovan McNabb|mcnabb;13
Brian Urlacher|urlacher;13
Jason Kelce;13
Joe DiMaggio|dimaggio;13
Ryan Howard;13
Eric Lindros|lindros;13
Troy Aikman|aikman;12
Kurt Warner;12
Jay Cutler|cutler;12
Marshawn Lynch|beast mode|marshawn;12
J.J. Watt|jj watt|watt;12
Troy Polamalu|polamalu;12
Ed Reed;12
Sandy Koufax|koufax;12
Kirby Puckett|puckett;12
Buster Posey|posey;12
Bobby Orr|orr;12
Spud Webb;12
Roger Staubach|staubach;11
Jim Kelly;11
Rob Gronkowski|gronk|gronkowski;11
LaDainian Tomlinson|tomlinson;11
Cam Newton;11
Darrelle Revis|revis;11
Thurman Munson|munson;11
Barry Sanders;10
Junior Seau|seau;20
Craig Biggio|biggio;20
Jim Thome|thome;22
Cy Young;22
Frank Thomas|big hurt;19
Yogi Berra|yogi;19
Sonny Jurgensen|jurgensen;18
Kerry Collins;17
Jorge Posada|posada;17
Matt Hasselbeck|hasselbeck;17,18
Marcus Allen;16
Art Monk;16
Bernie Williams;16
Carson Palmer;14,15
John Riggins|riggins;14
Franco Harris;13
Thurman Thomas;13
Jerome Bettis|the bus|bettis;13
Joe Greene|mean joe greene;13
Howie Long;13
Tony Dorsett|dorsett;12
Marshall Faulk|faulk;12
Joe Theismann|theismann;12
Eric Dickerson|dickerson;11
Curtis Martin;11
Edgerrin James;11
Dick Butkus|butkus;9
Shaun Alexander;9
Sean Taylor;4
Pat Tillman|tillman;4
Ryan Leaf;3,4
Aaron Donald;10
Jackie Robinson;10
Pete Maravich|pistol pete|maravich;10
Bill Walton (seasons he actually played)|bill walton|walton;10
Manute Bol;10
Mike Bossy|bossy;10
Jim Brown;9
Calvin Johnson|megatron;9
Jeremy Lin|linsanity;9
Yao Ming|yao;8,9
Earl Campbell;8
Luke Kuechly|kuechly;8
Patrick Willis;8
Bo Jackson (8 in baseball, 4 in the NFL)|bo jackson|bo;4,8
Gale Sayers|sayers;7
Terrell Davis;7
Andrew Luck|luck;6,7
Colin Kaepernick|kaepernick;6
Brandon Roy;6
Tim Tebow|tebow;3
Greg Oden|oden;3
JaMarcus Russell;3
Johnny Manziel|manziel|johnny football;2
""", SP, ['A general word (name one specific athlete)|player|athlete|quarterback|pitcher|goalie|a player',
          'Still playing at the end of 2025, or came back that year (retired athletes only)|lebron james|lebron|aaron rodgers|rodgers|philip rivers|rivers|stephen curry|steph curry|curry|kevin durant|durant|chris paul|patrick mahomes|mahomes|travis kelce|kelce|justin verlander|verlander|max scherzer|scherzer|sidney crosby|crosby|alex ovechkin|ovechkin|mike trout|trout|shohei ohtani|ohtani|russell wilson|matthew stafford|stafford|joe flacco|flacco|james harden|russell westbrook|westbrook|kyle lowry|al horford|marc-andre fleury|bryce harper|harper|aaron judge|judge|mookie betts|josh allen|lamar jackson|joe burrow|dak prescott|connor mcdavid|mcdavid|giannis|nikola jokic|jokic|luka doncic|luka',
          'Not from the NFL, NBA, MLB or NHL|tiger woods|serena williams|roger federer|federer|pele|messi|ronaldo|cristiano ronaldo|tom watson|jack nicklaus|muhammad ali|ali|usain bolt|michael phelps|phelps|richard petty|dale earnhardt|david beckham|beckham|rafael nadal|nadal'])
for _t in (20, 10, 15, 25, 5):
    closest(f'Name a retired athlete who played closest to {_t} seasons in the NFL, NBA, MLB or NHL', SP, 'k-careerlen', 'careerlen', _t, f'{_t} seasons', CAR,
            lambda v: f'{int(v)} seasons', 'abs', 10)

WLD = _nl('wildcount', """
Northern white rhino (two left, both female)|northern white rhino|northern white rhinoceros;2
Vaquita (a tiny porpoise)|vaquita;10
Red wolf;20
Sumatran rhino|sumatran rhinoceros;40
Javan rhino|javan rhinoceros;50,76
Maui dolphin;50
Southern resident orcas (the Puget Sound pods)|southern resident orcas|puget sound orcas|southern resident killer whales;73
Mekong river dolphin|irrawaddy dolphin|mekong dolphin;90
Amur leopard;120
Florida panther;200
Kakapo;240
Axolotl (in the wild, around Mexico City)|axolotl;50,1000
California condor (flying free)|california condor|condor;350
Black-footed ferret;350
North Atlantic right whale|right whale;370
Ethiopian wolf;500
Takahe;500
Whooping crane;550
Tapanuli orangutan;800
Wild Bactrian camel|wild camel|bactrian camel;950
Mountain gorilla;1063
Yangtze finless porpoise|finless porpoise;1250
Hawaiian monk seal|monk seal;1600
Giant panda|panda|pandas;1864
Iberian lynx;2000
Galapagos penguin;2000
Przewalski's horse|przewalskis horse|przewalski horse;2000
Komodo dragon;3000
Indian rhino (greater one-horned)|indian rhino|one-horned rhino|greater one-horned rhino;4000
Snow leopard;5000
Kea;5000
Tiger|tigers|bengal tiger;5500
Black rhino|black rhinoceros;6400
African wild dog|wild dog|painted dog;6600
Cheetah;7000
Florida manatee|manatee|manatees;9000
Red panda;2500,10000
Sumatran orangutan;13800
Gray whale|grey whale;13000,19000
Blue whale;10000,25000
White rhino (southern)|white rhino|rhino|rhinoceros|rhinos|southern white rhino;16000
Tasmanian devil;17000
Spotted hyena|hyena|hyenas;27000,47000
Bonobo;18000
African penguin;20000
Galapagos tortoise|giant tortoise;20000
Lion|lions|african lion;23000
Polar bear|polar bears;26000
Snowy owl;28000
Cougar|mountain lion|puma;40000
Asian elephant;45000
Orca|killer whale|orcas;50000
Kiwi;68000
Wild horse (American mustangs)|wild horse|mustang|mustangs|wild horses;73000
Bighorn sheep;80000
Fin whale;100000
Mountain goat;100000
Bornean orangutan|orangutan|orangutans;104000
Giraffe|giraffes;117000
Jaguar;64000,173000
Hippo|hippopotamus|hippos;125000
Humpback whale|humpback;84000,135000
Beluga whale|beluga;150000
Narwhal;170000
Grizzly or brown bear (55,000 in North America, about 200,000 worldwide)|grizzly|grizzly bear|brown bear;55000,200000
Chimpanzee|chimp|chimps|chimpanzees;170000,300000
Gray wolf|wolf|wolves|grey wolf;250000
Walrus;250000
California sea lion|sea lion;257000
Koala|koalas;100000,500000
Platypus;30000,300000
Western lowland gorilla|gorilla|gorillas;300000
Bald eagle|bald eagles;316000
Plains zebra|zebra|zebras;250000,500000
African elephant|elephant|elephants;415000
Emperor penguin|penguin|penguins;500000
Sperm whale;300000,840000
Black bear|american black bear;800000
Pronghorn;1000000
Elk;1000000
Wildebeest;1500000
Moose;2000000
Lesser flamingo|flamingo|flamingos;2500000
Bobcat;3000000
American alligator|alligator|alligators|gator;5000000
Harp seal;7600000
Adelie penguin|adélie penguin;10000000
Atlantic puffin|puffin|puffins;12000000
American bison (about 30,000 run wild, 400,000 counting ranch herds)|bison|buffalo|american bison;30000,400000
White-tailed deer|deer|whitetail deer;30000000
Kangaroo|kangaroos;40000000
House sparrow|sparrow;1000000000
Red-billed quelea (the most numerous wild bird)|quelea|red-billed quelea;1500000000
Human|humans|people|person|homo sapiens;8200000000
Ant (about 20 quadrillion)|ant|ants;20000000000000000
""", SCI, ['A general word (name one specific animal)|animal|animals|bird|fish|whale|bear|monkey|shark|insect|big cat',
           'A farm animal or pet (wild animals only)|dog|cat|cow|chicken|pig|horse|sheep|goat|cattle|dogs|cats|cows|chickens|pigs|horses|hamster|goldfish|llama|alpaca|donkey|turkey|duck',
           'Extinct, so the count is zero|dodo|passenger pigeon|mammoth|woolly mammoth|t rex|tasmanian tiger|thylacine|dinosaur|saber tooth tiger|great auk|ivory-billed woodpecker',
           'Nobody has a dependable count|great white shark|leopard|pangolin|saola|sloth|squirrel|rat|mouse|pigeon|crow|coyote|raccoon|fox|rabbit|octopus|giant squid|monarch butterfly|bee|mosquito|snake|frog|crocodile|sea turtle|turtle|dolphin|seal|otter|sea otter|owl|eagle|hawk|bat|beaver|skunk|opossum|wolverine|lemur|aye aye|okapi|addax|bongo|saiga|peregrine falcon|spotted owl|spider monkey|proboscis monkey|golden lion tamarin',
           'Not a real animal|unicorn|bigfoot|dragon|loch ness monster|yeti|sasquatch'])
def _fmt_wld(v):
    if v >= 1e15: return 'about 20 quadrillion'
    if v >= 1e9: return f'about {v / 1e9:g} billion'
    if v >= 1e6: return f'about {v / 1e6:g} million'
    return f'about {int(v):,}'
for _t, _s in ((1000, '1,000'), (5000, '5,000'), (100, '100'), (100000, '100,000'), (1000000, '1 million')):
    closest(f'Name a wild animal with closest to {_s} of them left alive in the wild', SCI, 'k-wildcount', 'wildcount', _t, _s + ' in the wild', WLD, _fmt_wld, 'ratio', 10)

HRZ = _nl('hertz', """
Breathing (about 15 breaths a minute)|breathing|breath|breaths;0.25
A grandfather clock's pendulum|pendulum|grandfather clock;0.5
A resting heartbeat (72 a minute)|heartbeat|heart|heart beat|pulse|heart rate;1.2
A car's turn signal (about 90 blinks a minute)|turn signal|blinker|turn signals|blinkers;1.5
Brain alpha waves|alpha waves|brain waves|brainwaves|brain;10
An elephant's rumble|elephant|elephant rumble;14
The lowest note of a big pipe organ|pipe organ|organ;16
A blue whale's call|blue whale|whale|whale song|whale call;17
The lowest sound people can hear|lowest sound humans can hear|lowest sound|low end of hearing;20
A woodpecker's drumming (about 20 pecks a second)|woodpecker;20
Movie film (24 frames a second)|movie|film|movies|movie projector|film projector|24 frames;24
A cat's purr|cat purr|purr|cat|purring|cat purring;25
The lowest key on a piano|lowest piano key|lowest piano note|lowest key on a piano;27.5
A subwoofer's rumble|subwoofer|sub|bass speaker;40
The low E string on a bass guitar|bass guitar|bass;41
A tuba's low notes|tuba;44
A hummingbird's wings|hummingbird|hummingbird wings;50
The power grid's hum in Europe (50 hertz)|european power|europe power grid|power in europe|european electricity;50
The power grid's hum in the US (60 hertz)|mains hum|power line hum|electricity|ac power|electrical hum|outlet|wall outlet|power grid|power lines|transformer hum|alternating current|fridge|refrigerator|refrigerator hum|transformer;60
A didgeridoo's drone|didgeridoo;70
A TV or monitor's refresh rate|tv|monitor|refresh rate|television|screen|computer monitor|video game;60
A kick drum|kick drum|bass drum|drum;60
A rattlesnake's rattle|rattlesnake|rattle|rattlesnake rattle;60
A cello's lowest string|cello;65
The low E string on a guitar|guitar|low e string|guitar string;82
A light bulb's flicker on US power (120 times a second)|light bulb|fluorescent light|led flicker|lamp|lightbulb;120
A phone's vibration motor|phone vibrate|phone vibration|vibrate|vibration|buzzing phone;175
A typical man's speaking voice|male voice|mans voice|man voice|man talking|voice|speaking voice|talking|human voice|man;110
A violin's lowest string|violin;196
A housefly's buzz|fly|housefly|fly buzzing;200
A typical woman's speaking voice|female voice|womans voice|woman voice|woman talking|woman;210
A bee's buzz|bee|honeybee|bumblebee|bee buzzing|bees;230
A vuvuzela;235
A sonic toothbrush|electric toothbrush|sonic toothbrush|sonicare|toothbrush;260
Middle C on a piano|middle c|piano|flute;262
A child's voice|child voice|kid voice|childs voice|child|kid;300
A US dial tone (350 and 440 hertz together)|dial tone|phone dial tone|landline dial tone;350,440
The A that orchestras tune to (A440)|a440|concert a|tuning note|a 440|orchestra tuning|tuning fork|orchestra|oboe;440
A bagpipe's drone|bagpipes|bagpipe;476
A car horn|car horn|horn;440
A baby's cry|baby|baby crying|baby cry|crying baby;450
A phone's busy signal (480 and 620 hertz together)|busy signal;480,620
A mosquito's whine|mosquito|mosquito buzz;600
The Emergency Alert tone (853 and 960 hertz together)|emergency alert|emergency broadcast|eas tone|amber alert|emergency alert system;853,960
A fire truck or ambulance siren|siren|ambulance|fire truck|police siren|ambulance siren|police car;1000
A hearing-test beep|hearing test|test tone|beep;1000
A soprano's high C|soprano|high c|opera singer|soprano high c;1047
A robin's song|bird|robin|bird song|songbird|bird chirping|birds;3000
Fingernails on a chalkboard|chalkboard|nails on a chalkboard|fingernails on a chalkboard;3000
A smoke alarm's beep|smoke alarm|smoke detector|fire alarm;3100
Mariah Carey's highest whistle note|mariah carey|whistle note|whistle register;3136
A landline call's top end (it cuts off at 3,400)|phone call|telephone|landline|telephone call;3400
A referee's whistle|whistle|referee whistle|coach whistle|ref whistle;3500
Navy sonar pings|sonar;3500
The highest key on a piano|highest piano key|highest piano note|highest key on a piano|piccolo;4186
A cricket's chirp|cricket|crickets|cricket chirp;4500
The whine of an old tube TV (15,734)|crt|old tv|tube tv|crt whine|tv whine|old television;15734
The "mosquito" ringtone only teenagers can hear|mosquito ringtone|teen buzz|teenager ringtone|mosquito tone;17400
The highest sound people can hear|highest sound humans can hear|human hearing|upper limit of hearing|hearing limit|highest sound;20000
A quartz watch crystal (32,768)|quartz watch|quartz crystal|watch|quartz|quartz clock|clock;32768
A dog whistle;35000
A TV remote's infrared flicker|tv remote|remote|remote control;38000
CD audio (44,100 samples a second)|cd|cd audio|cd quality|compact disc;44100
A bat's echolocation|bat|bats|echolocation|bat sonar;50000
A dolphin's clicks|dolphin|dolphin clicks|dolphins|dolphin sonar;120000
AM radio (the middle of the dial)|am radio|am;1000000
Medical ultrasound|ultrasound|sonogram;5000000
Tap-to-pay cards (13.56 megahertz)|contactless card|tap to pay|nfc|credit card tap|apple pay;13560000
CB radio|cb radio|cb;27000000
FM radio (the middle of the dial)|fm radio|fm|radio|radio station;100000000
A garage door opener|garage door opener|garage remote|garage door;315000000
A walkie-talkie|walkie talkie|walkie-talkie|two way radio;462000000
GPS|gps signal;1575000000
A cell phone signal|cell phone|cellphone|phone|mobile phone|4g|lte|cell tower|iphone;1900000000
Wi-Fi (the 2.4 gigahertz band)|wifi|wi-fi|bluetooth|router|wifi router|baby monitor;2400000000
A microwave oven|microwave|microwave oven;2450000000
A computer processor's clock|cpu|processor|computer|computer processor|chip|computer chip;3500000000
5G (the mid-band most phones use)|5g;3500000000
Satellite TV|satellite tv|directv|dish|satellite dish|starlink;12000000000
A police radar gun|radar gun|police radar|speed gun|radar;24000000000
Red light|red light|red;430000000000000
Green light|green light|green|visible light|light;560000000000000
Violet light|violet light|violet|purple light|blue light|purple;750000000000000
""", SCI, ['A general word (name one specific thing)|sound|noise|music|a sound|instrument|note|wave|frequency|animal|appliance',
           'No dependable figure for this one|dog|dog bark|bark|lion|lion roar|thunder|earthquake|scream|whistling|jet engine|lawn mower|vacuum|snoring|x-rays|x rays|xray|singing|whisper|cough|sneeze|snore|meow|roar|howl|buzz|hum|chirp|church bell|bell|doorbell|alarm clock|car alarm|train horn|foghorn|air conditioner|fan|headphones|speaker|hearing|mp3|vinyl|record|laser|sun|ocean waves|tide|metronome|strobe light|lighthouse|windshield wipers|tinnitus|ham radio',
           'An instrument with no single famous pitch (try the note it is known for, or another thing)|trumpet|kazoo|harmonica|saxophone|clarinet|trombone|french horn|cowbell|triangle|glockenspiel|xylophone|snare drum|cymbal|gong|timpani|harp|banjo|ukulele|mandolin|synthesizer|theremin|accordion',
           'That one is counted in turns a minute, not hertz|propeller|engine|car engine|idle|helicopter|ceiling fan|record player|washing machine|hard drive'])
def _fmt_hz(v):
    if v >= 1e12: return f'about {v / 1e12:g} trillion hertz'
    if v >= 1e9: return f'about {v / 1e9:g} gigahertz ({v / 1e9:g} billion hertz)'
    if v >= 1e6: return f'about {v / 1e6:g} megahertz ({v / 1e6:g} million hertz)'
    if v >= 1000: return f'about {int(v):,} hertz'
    return f'about {v:g} hertz' if v >= 1 else f'about one every {round(1 / v)} seconds'
for _t, _s in ((60, '60'), (440, '440'), (20000, '20,000'), (20, '20'), (3000, '3,000')):
    closest(f'Name something that sounds, hums, flickers or broadcasts at closest to {_s} hertz (cycles a second)', SCI, 'k-hertz', 'hertz', _t, _s + ' hertz', HRZ, _fmt_hz, 'ratio', 10)
