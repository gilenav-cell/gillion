# Batch 28 (26 Dec): Closest round 19. Each answer shows the figure used.
DFT = numlist('draftpick', """
Tom Brady|brady;199
Brock Purdy (Mr. Irrelevant)|brock purdy|purdy|mr irrelevant;262
Patrick Mahomes|mahomes;10
Josh Allen;7
Lamar Jackson|lamar;32
Aaron Rodgers|rodgers;24
Drew Brees|brees;32
Russell Wilson;75
Dak Prescott|dak;135
Kirk Cousins|cousins;102
Joe Montana|montana;82
Dan Marino|marino;27
Brett Favre|favre;33
Jalen Hurts|hurts;53
Justin Herbert|herbert;6
Tua Tagovailoa|tua;5
C.J. Stroud|cj stroud|stroud;2
Jayden Daniels;2
Shedeur Sanders|shedeur;144
Peyton Manning|peyton;1
Eli Manning|eli;1
John Elway|elway;1
Troy Aikman|aikman;1
Joe Burrow|burrow;1
Caleb Williams;1
Antonio Brown;195
Julian Edelman|edelman;232
Travis Kelce|kelce;63
Rob Gronkowski|gronk|gronkowski;42
Jerry Rice;16
Randy Moss|moss;21
Emmitt Smith|emmitt;17
Barry Sanders;3
Walter Payton|payton;4
Deion Sanders|deion;5
Ray Lewis;26
Ed Reed;24
Troy Polamalu|polamalu;16
J.J. Watt|jj watt;11
Aaron Donald;13
T.J. Watt|tj watt;30
Micah Parsons|parsons;12
Lawrence Taylor|lt;2
Terrell Davis;196
Shannon Sharpe|sharpe;192
Richard Sherman|sherman;154
Tyreek Hill|tyreek;165
Cooper Kupp|kupp;69
Puka Nacua|puka;177
Amon-Ra St. Brown|amon ra st brown|amon ra;112
Deebo Samuel|deebo;36
Christian McCaffrey|mccaffrey|cmc;8
Saquon Barkley|saquon;2
Derrick Henry;45
LeBron James|lebron;1
Michael Jordan|jordan|mj;3
Kobe Bryant|kobe;13
Stephen Curry|steph curry|curry|steph;7
Giannis Antetokounmpo|giannis;15
Nikola Jokić|jokic|nikola jokic;41
Kawhi Leonard|kawhi;15
Draymond Green|draymond;35
Manu Ginóbili|manu|ginobili|manu ginobili;57
Isaiah Thomas;60
Tony Parker;28
Jimmy Butler;30
Dirk Nowitzki|dirk;9
Paul Pierce|pierce;10
Kevin Garnett|garnett|kg;5
Kevin Durant|durant|kd;2
James Harden|harden;3
Russell Westbrook|westbrook;4
Luka Dončić|luka|luka doncic|doncic;3
Jayson Tatum|tatum;3
Devin Booker|booker;13
Donovan Mitchell;13
Shai Gilgeous-Alexander|sga|shai;11
Victor Wembanyama|wemby|wembanyama;1
Shaquille O'Neal|shaq;1
Tim Duncan|duncan;1
Charles Barkley|barkley;5
Larry Bird|bird;6
Magic Johnson|magic;1
John Stockton|stockton;16
Karl Malone;13
Steve Nash|nash;15
Dwyane Wade|wade|d wade;5
Carmelo Anthony|carmelo|melo;3
Chris Paul|cp3;4
Damian Lillard|lillard|dame;6
Klay Thompson|klay;11
Kyrie Irving|kyrie;1
Anthony Davis;1
Zion Williamson|zion;1
Ja Morant|ja;2
Trae Young|trae;5
Joel Embiid|embiid;3
Jalen Brunson|brunson;33
Mike Piazza|piazza;1390
Paul George;10
Marcus Allen;10
Rod Woodson|woodson;10
Terrell Suggs|suggs;10
CJ McCollum|c.j. mccollum|mccollum;10
Tracy McGrady|t-mac|tmac|mcgrady;9
Brian Urlacher|urlacher;9
Luke Kuechly|kuechly;9
DeMar DeRozan|derozan;9
Ben Roethlisberger|big ben|roethlisberger;11
Reggie Miller;11
Tyrese Haliburton|haliburton;12
Warren Sapp|sapp;12
Marshawn Lynch|beast mode;12
Odell Beckham Jr.|odell beckham|obj;12
Deshaun Watson;12
Albert Pujols|pujols;402
Mike Trout|trout;25
Aaron Judge|judge;32
Derek Jeter|jeter;6
Ken Griffey Jr.|griffey|ken griffey;1
Bryce Harper|harper;1
Clayton Kershaw|kershaw;7
Justin Verlander|verlander;2
Sidney Crosby|crosby;1
Alex Ovechkin|ovechkin|ovi;1
Connor McDavid|mcdavid;1
Pavel Datsyuk|datsyuk;171
Henrik Lundqvist|lundqvist;205
""", SP)
for _t, _s in ((30, '30'), (200, '200'), (10, '10'), (60, '60'), (20, '20')):
    closest(f'Name a famous athlete who was drafted closest to pick number {_s} overall', SP, 'k-draftpick', 'draftpick', _t, 'No. ' + _s, DFT,
            lambda v: f'No. {int(v):,} overall', 'ratio', 6)
AGT = numlist('ageat', """
Mozart, when he wrote his first music|mozart;5
Shirley Temple, when she got her Oscar|shirley temple;6
Drew Barrymore, in E.T.|drew barrymore;7
Macaulay Culkin, in Home Alone|macaulay culkin|culkin;10
Tatum O'Neal, when she won her Oscar|tatum oneal;10
Michael Jackson, at his first No. 1 hit|michael jackson|mj;11
Anna Paquin, when she won her Oscar|anna paquin;11
Daniel Radcliffe, in the first Harry Potter film|daniel radcliffe|radcliffe;12
Millie Bobby Brown, when Stranger Things came out|millie bobby brown;12
Stevie Wonder, at his first No. 1 hit|stevie wonder;13
Anne Frank, when she started her diary|anne frank;13
Justin Bieber, when he was discovered on YouTube|justin bieber|bieber;13
Nadia Comaneci, at her perfect 10|nadia comaneci|nadia|comaneci;14
Freddy Adu, at his pro soccer debut|freddy adu|adu;14
Tara Lipinski, when she won Olympic gold|tara lipinski|lipinski;15
Bobby Fischer, when he became a grandmaster|bobby fischer|fischer;15
Greta Thunberg, when she started her school strike|greta thunberg|greta;15
Taylor Swift, when her first album came out|taylor swift|taylor;16
Malala, when she won the Nobel Peace Prize|malala|malala yousafzai;17
Pelé, when he won his first World Cup|pele;17
Boris Becker, when he won Wimbledon|boris becker|becker;17
Joan of Arc, when she led the French army|joan of arc;17
Kobe Bryant, when he was drafted|kobe|kobe bryant;17
LeBron James, when he was drafted|lebron|lebron james;18
Queen Victoria, when she became queen|queen victoria|victoria;18
Billie Eilish, when she won Album of the Year|billie eilish|billie;18
Mark Zuckerberg, when he launched Facebook|zuckerberg|mark zuckerberg|zuck;19
Bill Gates, when he started Microsoft|bill gates|gates;19
Simone Biles, at her first Olympic golds|simone biles|biles;19
Coco Gauff, when she won the US Open|coco gauff|gauff;19
Alexander the Great, when he became king|alexander the great;20
Mike Tyson, when he became heavyweight champ|mike tyson|tyson;20
Magic Johnson, as Finals MVP in his rookie year|magic johnson|magic;20
Tiger Woods, at his first Masters win|tiger woods|tiger;21
Steve Jobs, when he started Apple|steve jobs|jobs;21
Usain Bolt, when he ran 9.58|usain bolt|bolt;22
Michael Phelps, when he won 8 golds in Beijing|michael phelps|phelps;23
Patrick Mahomes, at his first Super Bowl win|mahomes|patrick mahomes;24
Queen Elizabeth II, when she became queen|queen elizabeth|elizabeth ii|the queen;25
Charles Lindbergh, when he flew the Atlantic|lindbergh|charles lindbergh;25
Albert Einstein, at E = mc²|einstein|albert einstein;26
Jackie Robinson, when he broke the color barrier|jackie robinson;28
Michael Jordan, at his first NBA title|michael jordan|jordan;28
Jeff Bezos, when he started Amazon|bezos|jeff bezos;30
J.K. Rowling, when the first Harry Potter came out|jk rowling|rowling;31
Oprah, when her show went national|oprah|oprah winfrey;32
Orville Wright, at the first flight|orville wright|wright brothers;32
Thomas Jefferson, when he wrote the Declaration|thomas jefferson|jefferson;33
Martin Luther King Jr., at "I Have a Dream"|mlk|martin luther king|martin luther king jr;34
Amelia Earhart, at her solo Atlantic flight|amelia earhart|earhart;34
Lionel Messi, when he won the World Cup|messi;35
Serena Williams, at her last Grand Slam win|serena|serena williams;35
Neil Armstrong, when he walked on the Moon|neil armstrong|armstrong;38
Stan Lee, when he created the Fantastic Four|stan lee;38
Vera Wang, when she started designing dresses|vera wang;40
Christopher Columbus, in 1492|columbus;41
Rosa Parks, on the bus|rosa parks;42
John F. Kennedy, when he became president|jfk|kennedy|john f kennedy;43
Tom Brady, at his last Super Bowl win|tom brady|brady;43
Nolan Ryan, at his last no-hitter|nolan ryan;44
George Foreman, when he won the title back|george foreman|foreman;45
Samuel L. Jackson, in Pulp Fiction|samuel l jackson|sam jackson;45
Henry Ford, when the Model T came out|henry ford|ford;45
Jack Nicklaus, at his last Masters win|jack nicklaus|nicklaus;46
Julia Child, when her TV show started|julia child;50
Phil Mickelson, when he won the PGA Championship|phil mickelson|mickelson;50
Gordie Howe, in his last NHL season|gordie howe|howe;52
Ray Kroc, when he opened his first McDonald's|ray kroc|kroc;52
Walt Disney, when Disneyland opened|walt disney|disney;53
Sully Sullenberger, at the Miracle on the Hudson|sully|sullenberger;57
Satchel Paige, at his last big-league game|satchel paige;59
Colonel Sanders, when he took KFC on the road|colonel sanders|sanders|the colonel;65
Winston Churchill, when he became prime minister|churchill|winston churchill;65
Laura Ingalls Wilder, when her first book came out|laura ingalls wilder;65
Ronald Reagan, when he became president|reagan|ronald reagan;69
Benjamin Franklin, when he signed the Declaration|ben franklin|benjamin franklin|franklin;70
Nelson Mandela, when he became president|mandela|nelson mandela;75
John Glenn, when he went back to space|john glenn|glenn;77
Joe Biden, when he became president|biden|joe biden;78
Donald Trump, at his second inauguration|trump|donald trump;78
Jimmy Carter, when he won the Nobel Peace Prize|jimmy carter|carter;78
Grandma Moses, when she took up painting|grandma moses;78
Harrison Ford, in his last Indiana Jones movie|harrison ford;80
Jessica Tandy, when she won her Oscar|jessica tandy;80
Anthony Hopkins, at his second Oscar|anthony hopkins|hopkins;83
Betty White, when she hosted SNL|betty white;88
William Shatner, when he went to space|shatner|william shatner;90
Clint Eastwood, directing Juror #2|clint eastwood|eastwood;94
Dick Van Dyke, when he won an Emmy in 2024|dick van dyke;98
Fauja Singh, when he ran a marathon|fauja singh;100
King Tut, when he became pharaoh|king tut|tutankhamun|tut;9
Louis XIV, when he became king|louis xiv|sun king|louis the 14th;4
""", MIX)
for _t in (15, 45, 80, 25, 60):
    closest(f'Name someone famous for doing something big at a young or old age (like Tiger Woods winning the Masters at 21), closest to age {_t}', MIX,
            'k-ageat', 'ageat', _t, f'age {_t}', AGT, lambda v: f'age {int(v)}', 'abs', 25)
def _fmt_last(v):
    if v >= 1: return 'about ' + ('%g' % v) + (' year' if v == 1 else ' years')
    m = v * 12
    if m >= 1: return 'about ' + ('%g' % round(m)) + (' month' if round(m) == 1 else ' months')
    d = round(v * 365)
    return f'about {d // 7} weeks' if d >= 14 else f'about {d} days'
LST = numlist('lasts', """
Smoke detector|smoke alarm;10
Water heater (tank)|water heater|hot water heater;10
Tankless water heater;20
Asphalt shingle roof|roof|shingles|shingle roof;25
Metal roof;50
Slate roof;100
Central air conditioner|ac unit|hvac|air conditioner|central air|ac;15
Furnace;18
Window AC unit|window unit|window air conditioner;9
Refrigerator|fridge;13
Chest freezer|freezer;15
Dishwasher;10
Washing machine|washer;11
Clothes dryer|dryer;13
Microwave;9
Oven or range|stove|oven|range;14
Garbage disposal|disposal;10
Vacuum cleaner|vacuum;8
Coffee maker|keurig|coffee machine;5
Toaster;7
Gas grill|grill|bbq grill;8
Lawn mower|lawnmower;9
Mattress;8
Pillow|pillows;2
Couch|sofa;10
Carpet|carpeting;10
Hardwood floor|hardwood floors|hardwood;100
Kitchen cabinets|cabinets;50
Wooden deck|deck;15
Wood fence|fence;15
Deck stain|deck sealer|deck stain and sealer;3
Exterior paint job|exterior paint|house paint|paint job|paint;7
Asphalt driveway|driveway;20
Vinyl siding|siding;40
Windows|vinyl windows;25
Gutters;20
Garage door opener|garage door;12
Toilet;50
Faucet|kitchen faucet;15
Sump pump;10
Septic system|septic tank|septic;30
Solar panels|solar panel;25
Fire extinguisher;12
Car battery;4
Tires|car tires|tire;5
Brake pads|brakes;4
Timing belt;7
Wiper blades|windshield wipers|wipers;1
Motor oil between changes|oil change|motor oil|oil;0.5
EV battery pack|ev battery|electric car battery|tesla battery;15
The average car on the road (how old it is)|car|a car|average car;12
Smartphone|phone|iphone|cell phone;3
Laptop|computer;5
TV|television;8
LED light bulb (rated life)|led bulb|light bulb|led light bulb;20
Incandescent light bulb|incandescent bulb|incandescent;1
Smoke detector battery|smoke alarm battery|9 volt battery;1
HVAC air filter|air filter|furnace filter|hvac filter;0.25
Toothbrush;0.25
Water pitcher filter (Brita)|brita filter|water filter|brita;0.17
Child car seat (until it expires)|car seat|child car seat;7
Bike helmet|helmet;5
Running shoes|sneakers|shoes;0.5
Kitchen sponge|sponge;0.04
Razor blade|razor;0.02
Monthly contact lenses|contacts|contact lenses;0.083
Mascara|makeup;0.25
Sunscreen;3
Ground spices|spices;3
Canned food|canned goods|cans;3
A Twinkie (shelf life)|twinkie|twinkies;0.12
A real Christmas tree|christmas tree;0.09
Cut flowers|flowers|bouquet;0.02
A carved pumpkin|jack o lantern|pumpkin|carved pumpkin;0.015
Gel manicure|manicure|nail polish|gel nails;0.04
Botox;0.3
Braces;2
Hip or knee replacement|hip replacement|knee replacement;20
Pacemaker battery|pacemaker;10
Nonstick pan|frying pan|nonstick skillet;4
Cast iron skillet|cast iron|cast iron pan;100
A $1 bill in circulation|dollar bill|dollar|one dollar bill;6.6
A coin in circulation|coin|penny|quarter|coins;30
""", MIX)
for _t, _s in ((12, '12 years'), (25, '25 years'), (4, '4 years'), (0.5, '6 months'), (50, '50 years')):
    closest(f'Name something around the house, the car or the medicine cabinet that typically lasts closest to {_s} before it needs replacing', MIX,
            'k-lasts', 'lasts', _t, _s, LST, _fmt_last, 'ratio', 4)
def _fmt_words(v):
    if v >= 1e9: return f'about {v / 1e9:g} billion words'
    if v >= 1e6: return f'about {v / 1e6:g} million words'
    return (f'{int(v):,} words' if v < 700 else f'about {int(v):,} words')
WRD = numlist('wordcount', """
Hemingway's six-word story|six word story|hemingway six word story|baby shoes;6
The Pledge of Allegiance|pledge of allegiance|the pledge;31
Green Eggs and Ham (different words used)|green eggs and ham;50
The Preamble to the Constitution|preamble|the preamble;52
The Lord's Prayer|lords prayer|our father;66
The Star-Spangled Banner (first verse)|star spangled banner|national anthem;80
Goodnight Moon;130
Washington's second inaugural address (the shortest)|washingtons second inaugural|shortest inaugural address;135
The Very Hungry Caterpillar|very hungry caterpillar|hungry caterpillar;224
The Cat in the Hat (different words used)|cat in the hat;236
One typed page, double-spaced|one page|a page|page;250
The Gettysburg Address|gettysburg address;272
The Ten Commandments (King James Version)|ten commandments|10 commandments;300
Where the Wild Things Are;338
'Twas the Night Before Christmas|night before christmas|twas the night before christmas|a visit from st nicholas;500
A Common App college essay (the limit)|college essay|common app essay;650
Lincoln's Second Inaugural Address|lincolns second inaugural|second inaugural;700
The Emancipation Proclamation|emancipation proclamation;720
The Declaration of Independence|declaration of independence|the declaration;1320
JFK's inaugural address|jfk inaugural|kennedy inaugural;1366
"Rap God" by Eminem|rap god;1560
Martin Luther King Jr.'s "I Have a Dream" speech|i have a dream|i have a dream speech|mlk speech;1667
The US Constitution (as first written)|constitution|us constitution|the constitution;4500
William Henry Harrison's inaugural address (the longest)|william henry harrison|harrison inaugural|longest inaugural address;8445
The Little Prince|little prince;16500
Macbeth;17000
Diary of a Wimpy Kid;20000
Hamilton (the whole musical)|hamilton;20500
Romeo and Juliet;24500
Alice's Adventures in Wonderland|alice in wonderland;26500
The Old Man and the Sea|old man and the sea;27000
A Christmas Carol|christmas carol;28500
Of Mice and Men;29000
Animal Farm;30000
Hamlet;30500
Charlotte's Web|charlottes web;32000
The Lion, the Witch and the Wardrobe|lion the witch and the wardrobe|narnia book one;38000
The Wonderful Wizard of Oz|wizard of oz;39000
The Giver;43600
Fahrenheit 451;46000
The Great Gatsby|great gatsby|gatsby;47000
Holes;47000
The Outsiders|outsiders;48500
NaNoWriMo's goal (a novel in a month)|nanowrimo;50000
Lord of the Flies;60000
The Fault in Our Stars|fault in our stars;66000
The Catcher in the Rye|catcher in the rye;73000
Frankenstein;75000
Harry Potter and the Sorcerer's Stone|sorcerers stone|harry potter and the sorcerers stone|philosophers stone|first harry potter;77000
1984|nineteen eighty four;89000
A typical novel|average novel|novel|typical novel;90000
The Hobbit|hobbit;95000
The Hunger Games|hunger games;100000
To Kill a Mockingbird;100000
The Adventures of Huckleberry Finn|huckleberry finn|huck finn;110000
Twilight;119000
Pride and Prejudice;122000
A Tale of Two Cities|tale of two cities;135000
The Da Vinci Code|da vinci code;139000
Dracula;160000
Jane Eyre;184000
The Fellowship of the Ring|fellowship of the ring;188000
Dune;188000
Moby-Dick|moby dick;209000
Harry Potter and the Order of the Phoenix|order of the phoenix;257000
Ulysses;265000
A Game of Thrones (book one)|a game of thrones|game of thrones;298000
The Chronicles of Narnia (all seven books)|chronicles of narnia|narnia;345000
Gone with the Wind;418000
It by Stephen King|it|stephen kings it;445000
The Lord of the Rings (all three books)|lord of the rings|lotr;480000
Infinite Jest;544000
Les Misérables|les miserables|les mis;545000
Atlas Shrugged;562000
War and Peace;587000
The King James Bible|bible|the bible|king james bible;783000
The whole Harry Potter series|harry potter series|harry potter|all the harry potter books;1084000
In Search of Lost Time (Proust)|in search of lost time|proust;1267000
A Song of Ice and Fire (the five books so far)|a song of ice and fire|song of ice and fire;1770000
The US tax code|tax code|internal revenue code|irs tax code;4000000
The Wheel of Time (all 14 books)|wheel of time;4410000
Encyclopaedia Britannica (the last print edition)|encyclopedia britannica|britannica|encyclopedia;44000000
English Wikipedia|wikipedia;5000000000
""", MIX)
for _t, _s in ((300, '300'), (50000, '50,000'), (500000, '500,000'), (2000, '2,000'), (100000, '100,000')):
    closest(f'Name a famous book, speech or other piece of writing that runs closest to {_s} words', MIX, 'k-wordcount', 'wordcount', _t,
            _s + ' words', WRD, _fmt_words, 'ratio', 6)
DAY = numlist('daycount', """
Hanukkah|chanukah|eight crazy nights;8
The Twelve Days of Christmas|12 days of christmas|twelve days of christmas;12
Lent;40
Ramadan;30
Passover|pesach;8
Sukkot;7
Sitting shiva|shiva;7
Counting the Omer|omer|the omer|sefirat haomer;49
The High Holy Days (Rosh Hashanah through Yom Kippur)|high holy days|days of awe|high holidays|ten days of repentance;10
Kwanzaa;7
An Advent calendar|advent calendar|advent;24
Chinese New Year (through the Lantern Festival)|chinese new year|lunar new year;15
Diwali;5
Navratri;9
The Hajj|hajj;5
Creation in Genesis (with the day of rest)|creation|the creation|genesis;7
Noah's flood (40 days and 40 nights of rain)|noahs ark|noahs flood|the flood|40 days and 40 nights;40
Moses on Mount Sinai|moses|mount sinai;40
Jonah in the whale|jonah;3
The original quarantine (Venice)|quarantine;40
The first COVID isolation guidance|covid quarantine|covid isolation|covid;14
Oktoberfest;16
Woodstock;3
Coachella (one weekend)|coachella;3
Burning Man;9
Carnival in Rio|carnival|rio carnival;5
Sturgis Motorcycle Rally|sturgis;10
The State Fair of Virginia|state fair|virginia state fair|state fair of virginia;10
San Diego Comic-Con|comic con;4
The Masters|masters;4
A Test cricket match|test match|cricket|cricket match;5
Wimbledon;14
The Tour de France|tour de france;23
The Olympics (opening to closing ceremony)|olympics|summer olympics|the olympics;17
The 2026 World Cup|world cup;39
March Madness (First Four to the final)|march madness|ncaa tournament;21
The Iditarod (winning time)|iditarod;9
Spring break;7
A typical cruise|cruise;7
Two weeks' notice|two weeks notice|two week notice|fortnight;14
Summer vacation from school|summer vacation|summer break;75
A school year|school year;180
Hurricane season;183
Daylight saving time each year|daylight saving time|daylight savings|daylight saving;238
Summer (solstice to equinox)|summer;94
Winter (solstice to equinox)|winter;89
The dog days of summer|dog days of summer|dog days;40
February;28
A lunar month|full moon to full moon|lunar cycle|moon cycle|lunar month;29.5
A human pregnancy|pregnancy;280
A chicken egg hatching|chicken egg|egg hatching|hatching|incubation;21
Puppies staying with their mother|puppies|puppy;56
A cast on a broken bone|cast|broken bone;42
A course of antibiotics|antibiotics;7
The common cold|cold|a cold;9
An IRS refund (e-filed)|tax refund|irs refund;21
Closing on a house|closing|escrow|house closing;45
A 1031 exchange (deadline to close)|1031 exchange|1031;180
The Six-Day War|six day war;6
The Yom Kippur War|yom kippur war;19
The Cuban Missile Crisis ("Thirteen Days")|cuban missile crisis|thirteen days;13
The Iran hostage crisis|iran hostage crisis|iranian hostage crisis;444
FDR's first "Hundred Days"|hundred days|first 100 days|first hundred days;100
The Battle of Gettysburg|gettysburg|battle of gettysburg;3
The siege of the Alamo|alamo|the alamo;13
The siege of Yorktown|yorktown;21
The longest US government shutdown (2025)|government shutdown|shutdown;43
The 2023 Hollywood writers' strike|writers strike|wga strike;148
The 1994 baseball strike|baseball strike|mlb strike;232
The Chilean miners trapped underground|chilean miners;69
Apollo 11 (launch to splashdown)|apollo 11|moon landing;8
The Mayflower's crossing|mayflower;66
Columbus's first crossing (from the Canary Islands)|columbus;36
The Titanic's only voyage|titanic;5
Around the World in 80 Days|around the world in 80 days|phileas fogg|around the world in eighty days;80
Nellie Bly's trip around the world|nellie bly;72
Magellan's voyage around the world|magellan;1082
The Lewis and Clark expedition|lewis and clark;862
An Appalachian Trail thru-hike|appalachian trail|thru hike;165
A Mount Everest expedition|everest|climbing everest|mount everest;60
A trip to Mars (one way)|mars|trip to mars;210
Frank Rubio's record American spaceflight|frank rubio|rubio;371
Butch and Suni's "8-day" Starliner trip|starliner|butch and suni|suni williams|butch wilmore;286
Scott Kelly's "Year in Space"|scott kelly|year in space;340
90 Day Fiancé (the K-1 visa clock)|90 day fiance;90
How to Lose a Guy in 10 Days;10
28 Days Later;28
(500) Days of Summer|500 days of summer;500
Whole30|whole 30;30
75 Hard;75
P90X;90
Dry January;31
No-Shave November|no shave november|movember;30
The MLB regular season|baseball season|mlb season;186
The NFL regular season|nfl season|football season;126
""", MIX)
for _t in (25, 100, 300, 15, 60):
    closest(f'Name an event, holiday, trip or stretch of time that lasts closest to {_t} days', MIX, 'k-daycount', 'daycount', _t, f'{_t} days', DAY,
            lambda v: ('%g' % v if v < 1000 else f'{int(v):,}') + ' days', 'ratio', 4)
SQF = numlist('sqft', """
A dollar bill|dollar bill|dollar;0.11
A sheet of printer paper|sheet of paper|piece of paper|paper|printer paper;0.65
A large pizza (14-inch)|large pizza|pizza;1.07
A Monopoly board|monopoly board;2.8
A welcome mat|welcome mat|doormat;3.75
A cornhole board|cornhole board|cornhole;8
A phone booth|phone booth;9
A crib mattress|crib mattress|crib;10
A yoga mat|yoga mat;12
A 3-by-5 flag|american flag|flag;15
A twin bed|twin mattress|twin;20
A standard door|door;20
A sheet of plywood|plywood|sheet of drywall|drywall;32
A pool table (8-foot)|pool table;32
A queen bed|queen mattress|queen|queen size bed;33
An office cubicle|cubicle;36
A king bed|king mattress|king|king size bed;42
A ping-pong table|ping pong table|table tennis table;45
A prison cell|jail cell|cell;48
A hot tub|hot tub|jacuzzi;49
A 14-foot trampoline|trampoline;154
A parking space|parking space|parking spot;162
A college dorm room|dorm room|dorm;180
A bowling lane|bowling lane;210
A one-car garage|one car garage|garage;240
A tiny house|tiny house|tiny home;300
A 40-foot shipping container|shipping container;320
A typical hotel room|hotel room;325
A two-car garage|two car garage;400
A boxing ring|boxing ring|wrestling ring;400
A 53-foot semi trailer|semi trailer|tractor trailer|18 wheeler|semi;450
A studio apartment|studio apartment|studio;500
A highway billboard|billboard;672
The UFC Octagon|octagon|ufc octagon;750
A racquetball court|racquetball court;800
The Oval Office|oval office;816
A pickleball court|pickleball court|pickleball;880
A typical apartment|apartment|average apartment;900
A bocce court|bocce court|bocce;990
A volleyball court|volleyball court;1740
A Starbucks|starbucks;1800
The average new American house|average house|house|average home|a house|home;2400
A 7-Eleven|7 eleven|convenience store;2700
A tennis court|tennis court;2808
An IMAX screen|imax screen|imax;3800
A McDonald's|mcdonalds;4500
An NBA basketball court|basketball court|nba court;4700
The Sistine Chapel floor|sistine chapel;5900
An average golf green|golf green|putting green;6000
A baseball diamond (the infield square)|baseball diamond|infield|baseball infield;8100
Monticello;11000
Mount Vernon (the mansion)|mount vernon;11000
A Trader Joe's|trader joes;12500
An Olympic swimming pool|olympic pool|olympic swimming pool|swimming pool;13455
An NHL hockey rink|hockey rink|ice rink;17000
Graceland;17552
An acre|acre|one acre;43560
The White House|white house;55000
A football field (with the end zones)|football field;57600
A World Cup soccer field|soccer field|soccer pitch;76900
A Target store|target;130000
A Costco warehouse|costco;146000
St. Peter's Basilica|st peters basilica|st peters;163000
The Biltmore House|biltmore|biltmore house|biltmore estate;175000
A Walmart Supercenter|walmart|walmart supercenter;180000
The base of the Great Pyramid|great pyramid|pyramid|pyramids;571000
The Palace of Versailles|versailles;721000
The Louvre (gallery space)|louvre|the louvre;782000
An Amazon fulfillment center|amazon warehouse|amazon fulfillment center;800000
Buckingham Palace|buckingham palace;830000
The Empire State Building (all floors)|empire state building;2770000
Apple Park (the ring)|apple park|apple headquarters;2800000
Boeing's Everett factory|boeing factory|boeing everett;4300000
Vatican City|vatican city|the vatican|vatican;4700000
Mall of America|mall of america;5600000
The Pentagon (all floors)|pentagon|the pentagon;6500000
Tesla's Gigafactory Texas|gigafactory|tesla gigafactory|giga texas;10000000
Central Park|central park;36700000
""", MIX)
for _t, _s in ((30, '30'), (400, '400'), (2500, '2,500'), (50000, '50,000'), (1000000, '1 million')):
    closest(f'Name something with an area (or floor space) closest to {_s} square feet', MIX, 'k-sqft', 'sqft', _t, _s + ' sq ft', SQF,
            lambda v: 'about ' + (('%g' % v) if v < 10 else (f'{v / 1e6:g} million' if v >= 1e6 else f'{int(v):,}')) + ' sq ft', 'ratio', 5)
CAP = numlist('capacity', """
A motorcycle|motorcycle;2
A Smart car|smart car;2
A tandem bicycle|tandem bike|tandem bicycle|tandem;2
A golf cart|golf cart;2
A canoe|canoe;2
A DeLorean|delorean;2
The Apollo lunar module|lunar module|lunar lander;2
A kayak|kayak;1
A go-kart|go kart|go cart;1
A Zamboni|zamboni;1
An F-16 fighter jet|f 16|fighter jet|f16;1
The Wright Flyer|wright flyer;1
The Spirit of St. Louis|spirit of st louis;1
Santa's sleigh|santas sleigh|sleigh;1
A tuk-tuk|tuk tuk|rickshaw|auto rickshaw;3
An Apollo capsule|apollo capsule|apollo;3
A Soyuz capsule|soyuz;3
A New York taxi|taxi|cab|yellow cab;4
A ski lift chair (a quad)|ski lift|chairlift|chair lift;4
A four-man bobsled|bobsled;4
An Abrams tank (crew)|tank|abrams tank|m1 abrams;4
A Cessna 172|cessna;4
A hot air balloon|hot air balloon;4
SpaceX Crew Dragon|crew dragon|dragon|spacex dragon;4
A Mini Cooper|mini cooper;4
A typical sedan|car|sedan|a car;5
A Tesla Cybertruck|cybertruck;5
A crew-cab pickup truck|f 150|pickup truck|truck|pickup;5
The Mystery Machine (the whole gang)|mystery machine;5
A Venetian gondola|gondola;5
Blue Origin's New Shepard|new shepard|blue origin;6
The Space Shuttle|space shuttle|shuttle;7
The International Space Station (usual crew)|iss|space station|international space station;7
A minivan|minivan;7
A Chevy Suburban|suburban|suv;8
A ski gondola cabin|ski gondola;8
A Learjet|learjet|private jet;8
A VW Bus|vw bus|volkswagen bus;8
Noah's Ark (the people)|noahs ark|the ark|ark;8
A rowing eight (with the coxswain)|rowing shell|crew boat|rowing eight;9
A stagecoach|stagecoach;9
A stretch limo|limo|limousine|stretch limo;10
A pontoon boat|pontoon boat|pontoon;10
A B-17 bomber (crew)|b 17|b17|b 17 bomber;10
A Black Hawk helicopter (troops)|black hawk|blackhawk;11
The Enola Gay (crew)|enola gay;12
The Goodyear Blimp|goodyear blimp|blimp;14
Marine One|marine one;14
A 15-passenger van|15 passenger van|van|church van;15
A typical elevator|elevator;15
A dragon boat|dragon boat;22
A roller coaster train|roller coaster|roller coaster train;24
A London Eye capsule|london eye;25
A party bus|party bus;30
A Chinook helicopter (troops)|chinook;33
A city bus (seats)|bus|city bus;40
A High Roller cabin (Las Vegas)|high roller;40
The Santa María (crew)|santa maria;40
A Greyhound bus|greyhound|coach bus|charter bus|tour bus;55
A Viking longship|viking ship|longship|viking longship;60
A San Francisco cable car|cable car;60
A Titanic lifeboat|lifeboat|titanic lifeboat;65
A yellow school bus|school bus;72
The Hindenburg (passengers)|hindenburg;72
An Amtrak coach car|amtrak car|train car|amtrak;75
Air Force One (passengers)|air force one;76
A London double-decker bus|double decker bus|double decker;80
The Concorde|concorde;100
The Mayflower (passengers)|mayflower;102
The Roosevelt Island Tram|aerial tram|roosevelt island tram|tram;110
An Ohio-class nuclear submarine (crew)|submarine|nuclear submarine;155
A Boeing 737|737|boeing 737;175
A New York subway car (packed)|subway car|subway;200
A Disney World monorail|monorail|disney monorail;360
A Boeing 747|747|jumbo jet|boeing 747;416
The starship Enterprise (Captain Kirk's crew)|uss enterprise|starship enterprise|enterprise;430
An Airbus A380|a380|airbus a380|airbus;525
The Spruce Goose (troops, as designed)|spruce goose;750
A Eurostar train|eurostar;900
A 16-car Japanese bullet train|bullet train|shinkansen;1323
The Titanic (everyone on board)|titanic;2224
A Staten Island Ferry|staten island ferry|ferry;4500
A Nimitz-class aircraft carrier|aircraft carrier|uss nimitz|nimitz;5500
Icon of the Seas (passengers, when full)|icon of the seas|cruise ship|royal caribbean;7600
""", MIX)
for _t, _s in ((10, '10'), (100, '100'), (1000, '1,000'), (50, '50'), (300, '300')):
    closest(f'Name a vehicle, boat, plane or ride that carries closest to {_s} people at a time', MIX, 'k-capacity', 'capacity', _t, _s + ' people', CAP,
            lambda v: ('' if v <= 20 else 'about ') + f'{int(v):,}' + (' person' if v == 1 else ' people'), 'ratio', 6)
COL = numlist('college', """
Virginia Tech|vt|vpi;30500
University of Virginia|uva|virginia;17500
VCU|virginia commonwealth|virginia commonwealth university;21000
James Madison|jmu|james madison university;20500
George Mason|gmu|george mason university;27500
Old Dominion|odu|old dominion university;18000
William & Mary|william and mary|w&m;7000
University of Richmond|richmond|u of r;3100
Liberty University (on campus)|liberty|liberty university;16000
Radford;6000
Longwood;3300
Christopher Newport|cnu;4300
Mary Washington|umw|university of mary washington;3500
Virginia State|vsu;4500
Norfolk State;5500
Hampton University|hampton;3300
Virginia Union|vuu;1300
VMI|virginia military institute;1500
Washington and Lee|w&l|washington and lee university;1900
Hampden-Sydney|hampden sydney;900
Randolph-Macon|randolph macon;1500
Sweet Briar;450
Roanoke College|roanoke;1800
University of Lynchburg|lynchburg;1500
Bridgewater College|bridgewater;1400
Arizona State|asu;65000
UCF|central florida|university of central florida;59000
Texas A&M|texas a and m|a&m|tamu;60000
Ohio State|osu|the ohio state university;46000
Penn State|penn state university park;42000
Texas|university of texas|ut austin|ut;42500
Michigan|university of michigan;34000
Michigan State|msu;41000
Florida|university of florida|uf;35000
Florida State|fsu;33000
Alabama|university of alabama|bama;33500
Georgia|uga|university of georgia;31500
Tennessee|university of tennessee;31000
LSU;31000
Auburn;27000
South Carolina|university of south carolina;29000
Clemson;23000
North Carolina|unc|chapel hill|unc chapel hill;20500
NC State|north carolina state;27500
Duke;6600
Wake Forest;5500
Maryland|university of maryland|umd;31000
West Virginia|wvu;18500
Pitt|pittsburgh|university of pittsburgh;20000
Rutgers;37000
Wisconsin|university of wisconsin;38000
Minnesota|university of minnesota;39000
Illinois|university of illinois;37000
Indiana|indiana university|iu;37500
Purdue;44000
Iowa|university of iowa;22500
Notre Dame;9000
UCLA;33000
UC Berkeley|berkeley|cal;33000
USC|southern california;21000
Stanford;7800
Washington|university of washington|uw;37000
Oregon|university of oregon;20000
Colorado|cu boulder|university of colorado;32000
BYU|brigham young;32500
Oklahoma|university of oklahoma|ou;23000
Kansas|ku|university of kansas;20500
Kentucky|university of kentucky;24000
Ole Miss|mississippi;20000
Texas Tech;33000
Baylor;15000
TCU;11000
Miami|university of miami|the u;13000
Georgia Tech;19500
Harvard;7100
Yale;6800
Princeton;5700
MIT;4600
Columbia;9000
Penn|upenn|university of pennsylvania;10500
Cornell;16000
Brown;7300
Dartmouth;4500
Georgetown;7900
NYU;29500
Boston University|bu;18500
Boston College|bc;9500
Syracuse;15500
Villanova;7000
Vanderbilt;7200
Rice;4800
Northwestern;8800
University of Chicago|uchicago|chicago;7500
Johns Hopkins;6000
Howard;10000
Gonzaga;5200
Caltech;1000
West Point|army|usma;4400
Naval Academy|navy|usna|annapolis;4500
Air Force Academy|air force|usafa;4200
The Citadel|citadel;2700
Juilliard;600
Deep Springs College|deep springs;26
Davidson;2000
Williams;2100
Amherst;1900
Swarthmore;1650
Wellesley;2400
Middlebury;2800
Bucknell;3800
Lehigh;5800
Elon;6300
Appalachian State|app state;19500
East Carolina|ecu;21000
UNC Charlotte|charlotte;24500
UNC Wilmington|uncw;14500
Coastal Carolina;10000
Towson;16500
Delaware|university of delaware;19000
Temple;22000
Drexel;14000
UConn|connecticut;19500
UMass Amherst|umass;24000
San Diego State|sdsu;33000
Boise State;22500
Hawaii|university of hawaii;14500
""", MIX)
for _t, _s in ((25000, '25,000'), (5000, '5,000'), (40000, '40,000'), (2000, '2,000'), (10000, '10,000')):
    closest(f'Name a college or university with closest to {_s} undergraduate students', MIX, 'k-college', 'college', _t, _s + ' undergrads', COL,
            lambda v: 'about ' + f'{int(v):,}' + ' undergrads', 'ratio', 3)
