# Batch 31 (26 Dec): Closest round 20. Each answer shows the figure used.
import re as _re
# Long words: the letter count is worked out from the word itself (letters only), unless a number is given.
_LW = [
 ('Supercalifragilisticexpialidocious', None, 'supercalifragilistic|supercali|mary poppins word'),
 ('Antidisestablishmentarianism', None, 'antidisestablishment'),
 ('Pneumonoultramicroscopicsilicovolcanoconiosis', None, 'pneumonoultramicroscopic|the lung disease word|longest word in the dictionary'),
 ('Floccinaucinihilipilification', None, 'floccinaucini'),
 ('Hippopotomonstrosesquippedaliophobia', None, 'fear of long words|hippopotomonstro'),
 ('Pseudopseudohypoparathyroidism', None, ''),
 ('Honorificabilitudinitatibus', None, 'the long shakespeare word'),
 ('Llanfairpwllgwyngyllgogerychwyrndrobwllllantysiliogogogoch', None, 'llanfair|llanfairpwll|llanfairpwllgwyngyll|that welsh town|welsh town'),
 ('Taumatawhakatangihangakoauauotamateaturipukakapikimaungahoronukupokaiwhenuakitanatahu', None, 'taumata|the new zealand hill|new zealand hill'),
 ('Chargoggagoggmanchauggagoggchaubunagungamaugg (the lake)', 'Chargoggagoggmanchauggagoggchaubunagungamaugg', 'lake chargoggagogg|chargoggagogg|webster lake'),
 ('The full chemical name of titin', 189819, 'titin|longest word ever'),
 ('Humuhumunukunukuapuaa (the Hawaiian fish)', 'Humuhumunukunukuapuaa', 'humuhumu|humuhumunukunukuapuaa|hawaiian state fish'),
 ('Otorhinolaryngologist', None, 'ear nose and throat doctor word'),
 ('Sternocleidomastoid', None, ''),
 ('Sphygmomanometer', None, 'blood pressure cuff word'),
 ('Micropachycephalosaurus', None, ''),
 ('Pachycephalosaurus', None, ''),
 ('Methylchloroisothiazolinone', None, ''),
 ('Hydroxychloroquine', None, ''),
 ('Diphenhydramine', None, 'benadryl'),
 ('Acetaminophen', None, ''),
 ('Incomprehensibilities', None, ''),
 ('Counterrevolutionaries', None, ''),
 ('Uncharacteristically', None, ''),
 ('Electroencephalogram', None, ''),
 ('Australopithecus', None, ''),
 ('Deoxyribonucleic', None, 'dna word'),
 ('Uncopyrightable', None, ''),
 ('Rumpelstiltskin', None, ''),
 ('Physiotherapist', None, ''),
 ('Charlottesville', None, ''),
 ('Worcestershire', None, ''),
 ('Constantinople', None, ''),
 ('Czechoslovakia', None, ''),
 ('Schwarzenegger', None, 'arnold schwarzenegger'),
 ('Roethlisberger', None, 'ben roethlisberger'),
 ('Nebuchadnezzar', None, ''),
 ('Fredericksburg', None, ''),
 ('Mechanicsville', None, ''),
 ('Sesquipedalian', None, ''),
 ('Houshmandzadeh', None, 'tj houshmandzadeh'),
 ('Saltalamacchia', None, 'jarrod saltalamacchia'),
 ('Massachusetts', None, ''),
 ('Antetokounmpo', None, 'giannis antetokounmpo'),
 ('Liechtenstein', None, ''),
 ('Chattahoochee', None, ''),
 ('Schadenfreude', None, ''),
 ('Chrysanthemum', None, ''),
 ('Thessalonians', None, ''),
 ('Tyrannosaurus', None, ''),
 ('Gastrocnemius', None, ''),
 ('Pennsylvania', None, ''),
 ('Onomatopoeia', None, ''),
 ('Punxsutawney', None, ''),
 ('Rappahannock', None, ''),
 ('Chincoteague', None, ''),
 ('Galifianakis', None, 'zach galifianakis'),
 ('Williamsburg', None, ''),
 ('Chesterfield', None, ''),
 ('Kindergarten', None, ''),
 ('Entrepreneur', None, ''),
 ('Expelliarmus', None, ''),
 ('Hakuna Matata', None, ''),
 ('Rosh Hashanah', None, ''),
 ('Mississippi', None, ''),
 ('Albuquerque', None, ''),
 ('Connecticut', None, ''),
 ('Tallahassee', None, ''),
 ('Schenectady', None, ''),
 ('Massanutten', None, ''),
 ('Tchaikovsky', None, ''),
 ('Yastrzemski', None, 'carl yastrzemski'),
 ('Cumberbatch', None, 'benedict cumberbatch'),
 ('McConaughey', None, 'matthew mcconaughey'),
 ('Ratatouille', None, ''),
 ('Abracadabra', None, ''),
 ('Gillionaire', None, ''),
 ('Tutankhamun', None, ''),
 ('Deuteronomy', None, ''),
 ('Cincinnati', None, ''),
 ('Shenandoah', None, ''),
 ('Appomattox', None, ''),
 ('Kyrgyzstan', None, ''),
 ('Krzyzewski', None, 'coach k'),
 ('Tagovailoa', None, 'tua tagovailoa'),
 ('Gyllenhaal', None, 'jake gyllenhaal'),
 ('Zuckerberg', None, ''),
 ('Khrushchev', None, ''),
 ('Bookkeeper', None, ''),
 ('Fahrenheit', None, ''),
 ('Gesundheit', None, ''),
 ('Midlothian', None, ''),
 ('Chesapeake', None, ''),
 ('Kalamazoo', None, ''),
 ('Strengths', None, ''),
 ('Wednesday', None, ''),
 ('September', None, ''),
 ('Buttigieg', None, ''),
 ('Nietzsche', None, ''),
 ('Shyamalan', None, ''),
 ('Mxyzptlk', None, 'mr mxyzptlk'),
 ('Hanukkah', None, ''),
 ('Chutzpah', None, ''),
 ('Tuckahoe', None, ''),
 ('Richmond', None, ''),
 ('Virginia', None, ''),
 ('Poquoson', None, ''),
 ('Gillion', None, ''),
 ('Henrico', None, ''),
 ('Rhythm', None, ''),
 ('Zzyzx', None, ''),
 ('Ohio', None, 'iowa|utah'),
 ('The alphabet (A to Z)', 26, 'alphabet|the alphabet|abcs'),
]
def _letters(s): return len(_re.sub(r'[^A-Za-z]', '', s))
LWD = numlist('longword', "\n".join(
    (d + ('|' + a if a else '')) + ';' + str(c if isinstance(c, int) else _letters(c or d)) for d, c, a in _LW), MIX)
assert LWD[0] == [34.0] and LWD[2] == [45.0] and LWD[7] == [58.0] and LWD[8] == [85.0], (LWD[0], LWD[2], LWD[7], LWD[8])
for _t in (13, 20, 30, 17, 45):
    closest(f'Name a famously long or hard-to-spell word, name or place with closest to {_t} letters', MIX, 'k-longword', 'longword', _t,
            f'{_t} letters', LWD, lambda v: f'{int(v):,} letters', 'ratio', 2.5)
def _fmt_train(v):
    if v >= 1:
        if v != int(v) and v * 12 == int(v * 12) and v < 3 and v not in (1.5, 2.5): return f'about {int(v * 12)} months'
        return ('about ' if v != int(v) else '') + ('%g' % v) + (' year' if v == 1 else ' years')
    m = v * 12
    if m >= 2: return f'about {round(m)} months'
    return f'about {round(v * 52)} weeks'
TRN = numlist('training', """
Kindergarten;1
Preschool|pre k;2
Elementary school (K through 5)|elementary school|grade school;6
Middle school|junior high;3
High school;4
K through 12|k-12|k 12|kindergarten through 12th grade;13
An associate degree|associates degree|community college|associate degree;2
A bachelor's degree|college|bachelors|undergrad|college degree|bachelors degree;4
A master's degree|masters|grad school|masters degree;2
An MBA|mba|business school;2
Law school|jd|law degree;3
Becoming a lawyer (college plus law school)|becoming a lawyer|lawyer;7
Medical school|med school;4
Becoming a doctor (college, med school and a short residency)|becoming a doctor|doctor|md;11
Becoming a surgeon (college, med school and residency)|becoming a surgeon|surgeon;13
A family medicine residency|residency|medical residency|family medicine residency;3
A neurosurgery residency|neurosurgery residency|neurosurgery;7
A PhD|phd|doctorate;6
Physical therapy school (the DPT)|pt school|physical therapy school|dpt;3
Becoming a physical therapist (college plus PT school)|becoming a physical therapist|physical therapist|pt;7
Pharmacy school|pharmd;4
Becoming a dentist (college plus dental school)|becoming a dentist|dentist|dental school;8
Becoming a veterinarian (college plus vet school)|becoming a veterinarian|veterinarian|vet|vet school;8
Nursing school (a BSN)|nursing school|bsn|nursing degree|nurse;4
An LPN program|lpn;1
Physician assistant school|pa school|physician assistant;2.25
Paramedic school|paramedic;1.5
An EMT course|emt|emt training;0.33
Cosmetology school|beauty school|hairdresser|cosmetology;1
Massage therapy school|massage school|massage therapist;0.75
The police academy|police academy;0.42
Army basic training|basic training|army boot camp|boot camp;0.19
Marine Corps boot camp|marine boot camp|marines boot camp;0.25
Navy SEAL training (BUD/S)|navy seal training|buds|seal training;0.5
West Point or another service academy|west point|naval academy|service academy|air force academy;4
A standard military enlistment|military enlistment|enlistment|army enlistment;4
An electrician's or plumber's apprenticeship|apprenticeship|electrician|plumber|electrician apprenticeship;5
Truck-driving (CDL) school|cdl|truck driving school|trucking school|cdl school;0.13
A coding bootcamp|coding bootcamp|bootcamp;0.25
Flight attendant training|flight attendant;0.12
Becoming an airline pilot (getting to 1,500 hours)|pilot|airline pilot|pilot training;2.5
Air traffic controller training|air traffic controller;3
NASA astronaut candidate training|astronaut training|astronaut;2
A real estate license course|real estate license|real estate course|realtor license;0.1
Bartending school|bartending school|bartender;0.04
Yoga teacher training|yoga teacher training|yoga instructor;0.08
Becoming a CPA (the 150 credit hours)|cpa;5
A Brazilian jiu-jitsu black belt|bjj black belt|jiu jitsu black belt|brazilian jiu jitsu black belt|bjj;10
A karate or taekwondo black belt|black belt|karate black belt|taekwondo black belt;4
Hogwarts|hogwarts school;7
Rabbinical school|rabbi|becoming a rabbi;5
Catholic seminary (becoming a priest)|priest|seminary|catholic priest|becoming a priest;7
A Mormon mission|mormon mission|lds mission|mission;2
Peace Corps service|peace corps;2.25
A professor's tenure track|tenure|tenure track;6
A cardiology fellowship|fellowship|cardiology fellowship;3
""", MIX)
for _t, _s in ((5, '5 years'), (9, '9 years'), (12, '12 years'), (1, '1 year'), (0.25, '3 months')):
    closest(f'Name a school, degree or training program that takes closest to {_s} to finish', MIX, 'k-training', 'training', _t, _s, TRN, _fmt_train,
            'ratio', 3)
def _fmt_odds(v):
    if v >= 1e18: return f'1 in {v / 1e18:g} quintillion'
    if v >= 1e9: return f'about 1 in {v / 1e9:g} billion'
    if v >= 1e6: return f'about 1 in {v / 1e6:g} million'
    return ('1 in ' if v < 40 or v in (52, 365, 1296, 1461, 10000, 649740, 221, 694, 509, 255, 4165, 72193) else 'about 1 in ') + f'{int(v):,}'
ODD = numlist('odds', """
A coin flip landing heads|coin flip|heads|flipping a coin|coin toss;2
Rolling a six on one die|rolling a six|rolling a 6|dice roll|rolling a die;6
Rolling a seven with two dice|rolling a seven|rolling a 7;6
Being left-handed|left handed|lefty|left handedness;10
Having blue eyes (worldwide)|blue eyes;11
A man being color blind|color blind|colorblind|color blindness;12
Drawing an ace from a deck|drawing an ace|ace;13
Picking the Kentucky Derby winner at random|kentucky derby|picking the derby winner;20
Being dealt a blackjack|blackjack|natural blackjack;21
A baby arriving on its due date|born on due date|due date;25
Getting into Harvard|harvard|harvard admission;28
Having twins|twins;32
Rolling snake eyes|snake eyes|boxcars|double sixes;36
Hitting one number in roulette|roulette|roulette number;38
Being a natural redhead|red hair|redhead|ginger;50
Qualifying for Mensa|mensa;50
Drawing the ace of spades|ace of spades|a specific card;52
Dying in a car crash (over a lifetime)|car crash|car accident|dying in a car crash;95
Being ambidextrous|ambidextrous;100
Winning one quarter of Super Bowl squares with one square|super bowl squares|squares;100
Being dealt pocket aces|pocket aces;221
Having identical twins|identical twins;250
Being audited by the IRS|irs audit|audit|audited|getting audited;250
A straight in five cards|straight;255
Sharing one particular person's birthday|same birthday|sharing a birthday|birthday;365
A flush in five cards|flush;509
A full house in five cards|full house;694
Being born with an extra finger or toe|extra finger|six fingers|polydactyly|extra toe;700
Catching a foul ball at a big-league game|foul ball|catching a foul ball;835
Being picked as a NASA astronaut (if you apply)|astronaut|becoming an astronaut;1000
Rolling a Yahtzee on the first roll|yahtzee;1296
Being born on Leap Day|leap day birthday|born on leap day|leap year baby|leap day;1461
A tour pro's hole-in-one|pro hole in one;2500
Four of a kind in five cards|four of a kind;4165
Finding a four-leaf clover|four leaf clover|4 leaf clover;5000
A nickel landing on its edge|coin landing on its edge|coin on edge|coin on its edge;6000
Having triplets (naturally)|triplets;8000
Guessing a four-digit PIN on the first try|guessing a pin|pin code|4 digit pin;10000
Finding a pearl in an oyster|pearl in an oyster|pearl;10000
Having perfect pitch|perfect pitch;10000
An average bowler rolling a 300 game|perfect game bowling|bowling 300|300 game|perfect game;11500
An average golfer's hole-in-one|hole in one|hole in 1;12500
Being struck by lightning (over a lifetime)|struck by lightning|lightning|hit by lightning|lightning strike;15300
Being born with albinism|albinism|albino;18000
Dying from a bee, wasp or hornet sting (over a lifetime)|bee sting|killed by bees;57000
A straight flush in five cards|straight flush;72193
A royal flush in five cards|royal flush;649740
Having quadruplets (naturally)|quadruplets|quads;700000
"One in a million"|one in a million|1 in a million;1000000
Being a billionaire (worldwide)|billionaire|being a billionaire;2800000
Being killed by a shark|shark attack|killed by a shark|shark;3700000
Dying in a plane crash (per flight)|plane crash|dying in a plane crash;11000000
Hitting the Megabucks slot jackpot|megabucks|slot machine jackpot|slot machine|slots;50000000
Winning the Mega Millions jackpot|mega millions;290000000
Winning the Powerball jackpot|powerball|winning the lottery|lottery|the lottery;292000000
Winning the Publishers Clearing House grand prize|publishers clearing house|pch;6200000000
A perfect March Madness bracket (by coin flips)|perfect bracket|march madness bracket|perfect march madness bracket;9.2e18
""", MIX)
for _t, _s in ((10, '10'), (300, '300'), (10000, '10,000'), (1000000, '1 million'), (300000000, '300 million')):
    closest(f'Name something with odds closest to 1 in {_s}', MIX, 'k-odds', 'odds', _t, '1 in ' + _s, ODD, _fmt_odds, 'ratio', 10)
VWR = numlist('viewers', """
The Apollo 11 moon landing|moon landing|apollo 11;150
The O.J. Simpson verdict|oj verdict|oj simpson verdict|oj simpson trial;150
Super Bowl LIX (2025)|super bowl|super bowl lix|the super bowl|super bowl 59;128
Super Bowl LVIII (2024)|super bowl lviii|super bowl 58;124
Super Bowl XLIX (2015)|super bowl xlix|super bowl 49;114
Nixon's resignation speech|nixon resignation|nixon resigns;110
The M*A*S*H finale|mash finale|mash;106
The Roots finale|roots;100
The Day After (the 1983 TV movie)|the day after;100
The O.J. Simpson Bronco chase|oj chase|bronco chase|white bronco chase|white bronco;95
The 2016 Trump-Clinton debate (the most-watched debate)|trump clinton debate|presidential debate|2016 debate;84
Dallas: "Who shot J.R.?"|who shot jr|dallas;83
The Cheers finale|cheers finale|cheers;80
The Fugitive finale (1967)|the fugitive|fugitive finale;78
The Seinfeld finale|seinfeld finale|seinfeld;76
The Beatles on Ed Sullivan|beatles on ed sullivan|ed sullivan|beatles;73
Election night 2008|election night 2008|obama election night;71.5
The 2024 Harris-Trump debate|harris trump debate|2024 debate|trump harris debate;67
The Kennedy-Nixon debate (1960)|kennedy nixon debate|jfk nixon debate;66
The Tyson-Paul fight on Netflix (peak streams)|tyson paul|mike tyson jake paul|jake paul fight|tyson fight;65
Elvis on Ed Sullivan|elvis on ed sullivan|elvis;60
The 1998 Oscars (the Titanic year)|1998 oscars|titanic oscars;57
The 2025 Thanksgiving Chiefs-Cowboys game|thanksgiving football|thanksgiving game|chiefs cowboys;57
The Friends finale|friends finale|friends;52.5
The first Survivor finale|survivor finale|survivor;51.7
The 2024 Biden-Trump debate|biden trump debate;51.3
Super Bowl I (on two networks)|super bowl i|first super bowl|super bowl 1;51
Johnny Carson's last Tonight Show|carson finale|johnny carson|carsons last show;50
The Tonya-and-Nancy Olympic skate (1994)|tonya and nancy|tonya harding|nancy kerrigan;48.5
The Frost-Nixon interview|frost nixon;45
Lucy has her baby on I Love Lucy|i love lucy|lucy has a baby|lucy goes to the hospital;44
Election night 2024|election night|election night 2024;42.3
Reagan's 1981 inauguration (the record)|reagan inauguration;41.8
The London 2012 Olympics opening ceremony|london olympics opening ceremony|2012 opening ceremony;40.7
Game 7 of the 2016 World Series|2016 world series|cubs game 7|world series game 7;40
Tiny Tim's wedding on The Tonight Show|tiny tim wedding|tiny tim;40
The American Idol season 2 finale (Ruben vs. Clay)|american idol finale|american idol;38.1
Obama's first inauguration|obama inauguration|inauguration;37.8
Trump's 2025 address to Congress|address to congress|trump address to congress;36.6
The Miracle on Ice (1980)|miracle on ice;34
The most-watched Simpsons episode ("Bart Gets an F")|simpsons|bart gets an f;33.6
Princess Diana's funeral|diana funeral|princess diana funeral;33.2
Macy's Thanksgiving Day Parade|macys parade|thanksgiving parade|macys thanksgiving day parade;33
Michael Jackson's memorial|michael jackson memorial|michael jackson funeral;31.1
Geraldo opening Al Capone's vault|al capones vault|geraldo|capones vault;30
A typical State of the Union|state of the union;30
Harry and Meghan's wedding|harry and meghan wedding|royal wedding 2018|harry and meghan;29.2
The Paris 2024 Olympics opening ceremony|paris olympics opening ceremony|olympics opening ceremony|opening ceremony;28.6
The 2010 Olympic hockey final (USA vs. Canada)|usa canada hockey|2010 gold medal game;27.6
The 2022 World Cup final|world cup final|world cup;26
The 2015 Women's World Cup final|womens world cup final|2015 womens world cup|womens world cup;25.4
Trump's 2025 inauguration|trump inauguration|2025 inauguration;24.6
William and Kate's wedding|william and kate wedding|royal wedding|royal wedding 2011;22.8
The College Football Playoff title game|cfp championship|college football national championship|college football championship|national championship;22
A typical Sunday Night Football game|sunday night football|snf;22
The Game of Thrones finale|game of thrones finale|game of thrones|got finale;19.3
A recent Oscars telecast|oscars|academy awards|the oscars;19
The 2024 women's title game (Caitlin Clark vs. South Carolina)|caitlin clark|womens final|iowa south carolina|womens championship game;18.9
The Big Bang Theory finale|big bang theory finale|big bang theory;18.5
The men's March Madness title game|march madness final|ncaa championship game|march madness|final four;18
The Kentucky Derby|kentucky derby|the derby;17.7
Oprah's interview with Harry and Meghan|oprah harry and meghan|harry and meghan interview;17.1
The 2022 Oscars (the Slap)|the slap|will smith slap|2022 oscars;16.6
The Oprah finale|oprah finale|oprah;16.4
A typical World Series game lately|world series;15.5
The Grammys|grammys|the grammys;15.4
A typical Monday Night Football game|monday night football|mnf;15
The Lost finale|lost finale|lost;13.5
The Masters final round|masters|the masters;12.7
The Yellowstone season 5 premiere|yellowstone;12.1
The Sopranos finale|sopranos finale|sopranos;11.9
Queen Elizabeth's funeral|queens funeral|queen elizabeth funeral|queen elizabeths funeral;11.4
An average NBA Finals game|nba finals;11
The 2021 Oscars (the all-time low)|2021 oscars;10.4
The Breaking Bad finale|breaking bad finale|breaking bad;10.3
The Golden Globes|golden globes;9.3
Jeopardy! on a typical night|jeopardy;9
60 Minutes in a typical week|60 minutes;8
The Emmys|emmys|the emmys;7.2
The Indy 500|indy 500|indianapolis 500;7
The Daytona 500|daytona 500;6.8
The Office finale|the office finale|office finale|the office;5.7
""", POP)
for _t in (20, 50, 100, 10, 35):
    closest(f'Name a TV broadcast or event watched by closest to {_t} million people in the US', POP, 'k-viewers', 'viewers', _t, f'{_t} million viewers',
            VWR, lambda v: 'about ' + ('%g' % v) + ' million', 'ratio', 3)
def _roman(n):
    out = ''
    for v, s in ((100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
        while n >= v: out += s; n -= v
    return out
NUM = numlist('numeral', """
Henry VIII|henry viii|henry the eighth|henry 8|henry the 8th;8
Louis XIV (the Sun King)|louis xiv|louis the 14th|sun king|louis 14;14
Louis XVI|louis the 16th|louis 16;16
Louis XV|louis the 15th|louis 15;15
Louis XVIII|louis the 18th;18
Louis XIII|louis the 13th;13
Queen Elizabeth II|elizabeth ii|queen elizabeth|elizabeth the second|elizabeth 2;2
Queen Elizabeth I|elizabeth i|elizabeth the first|elizabeth 1;1
King Charles III|charles iii|king charles|charles the third|charles 3;3
King George III|george iii|george the third|king george;3
King George VI|george vi|george the sixth;6
King George V|george v|george the fifth;5
Edward VIII|edward the eighth;8
Edward VII|edward the seventh;7
Richard III|richard the third;3
Richard I (the Lionheart)|richard the lionheart|richard i;1
William I (the Conqueror)|william the conqueror|william i;1
Henry V|henry the fifth;5
Henry IV|henry the fourth;4
Henry VII|henry the seventh;7
William IV|william the fourth;4
James I (King James)|james i|king james;1
Charles I|charles the first;1
Charles II|charles the second;2
Mary I (Bloody Mary)|bloody mary|mary i|queen mary;1
Philip II of Spain|philip ii;2
Charles V (Holy Roman Emperor)|charles v;5
Ivan IV (the Terrible)|ivan the terrible|ivan iv;4
Peter I (the Great)|peter the great;1
Catherine II (the Great)|catherine the great;2
Nicholas II|czar nicholas|tsar nicholas;2
Napoleon I|napoleon bonaparte|napoleon;1
Napoleon III;3
Kaiser Wilhelm II|wilhelm ii|kaiser wilhelm;2
Frederick II (the Great)|frederick the great;2
Alexander III of Macedon (the Great)|alexander the great;3
Cleopatra VII|cleopatra;7
Ramses II|ramesses ii|ramses the great|ramses;2
Kamehameha I|kamehameha;1
Constantine XI (the last Byzantine emperor)|constantine xi;11
Charles XII of Sweden|charles xii;12
Mehmed II (who took Constantinople)|mehmed ii|mehmed the conqueror;2
Leopold II of Belgium|leopold ii|king leopold;2
Haile Selassie I|haile selassie;1
Pope John Paul II|john paul ii|john paul the second|pope john paul;2
Pope John Paul I|john paul i;1
Pope Benedict XVI|benedict xvi|pope benedict;16
Pope Leo XIV|leo xiv|pope leo;14
Pope John XXIII|john xxiii;23
Pope Pius XII|pius xii;12
Pope Paul VI|paul vi;6
Pope Leo XIII|leo xiii;13
Pope Leo X|leo x;10
Pope Gregory XIII (the calendar pope)|gregory xiii|pope gregory;13
Pope Pius IX|pius ix;9
Pope Alexander VI (the Borgia pope)|alexander vi|borgia pope;6
Felipe VI of Spain|felipe vi|king felipe;6
Carl XVI Gustaf of Sweden|carl xvi gustaf|king of sweden;16
Frederik X of Denmark|frederik x|king frederik;10
Margrethe II of Denmark|margrethe ii|queen margrethe;2
Harald V of Norway|harald v|king harald;5
Mohammed VI of Morocco|mohammed vi;6
Abdullah II of Jordan|abdullah ii|king abdullah;2
Albert II of Monaco|prince albert|albert ii;2
Rainier III of Monaco|prince rainier|rainier iii;3
World War II|wwii|world war 2|ww2|second world war|world war two;2
World War I|wwi|world war 1|ww1|first world war|world war one;1
Super Bowl III (Namath's guarantee)|super bowl iii|super bowl 3;3
Super Bowl XX (the '85 Bears)|super bowl xx|super bowl 20;20
Super Bowl XLII (the Giants end the Patriots' perfect season)|super bowl xlii|super bowl 42;42
Super Bowl LIX|super bowl lix|super bowl 59;59
Super Bowl LX|super bowl lx|super bowl 60;60
Super Bowl I|super bowl i|super bowl 1|first super bowl;1
WrestleMania III (Hogan slams Andre)|wrestlemania iii|wrestlemania 3;3
WrestleMania XL|wrestlemania xl|wrestlemania 40;40
Rocky IV|rocky 4;4
Rocky III|rocky 3;3
The Godfather Part II|godfather part ii|godfather 2|godfather part 2|godfather ii;2
Star Wars: Episode I (The Phantom Menace)|episode i|phantom menace|episode 1;1
Star Wars: Episode III (Revenge of the Sith)|episode iii|revenge of the sith|episode 3;3
Star Wars: Episode IV (A New Hope)|episode iv|a new hope|episode 4|star wars;4
Star Wars: Episode V (The Empire Strikes Back)|episode v|empire strikes back|episode 5;5
Star Wars: Episode VI (Return of the Jedi)|episode vi|return of the jedi|episode 6;6
Star Wars: Episode VII (The Force Awakens)|episode vii|force awakens|episode 7;7
Star Wars: Episode IX (The Rise of Skywalker)|episode ix|rise of skywalker|episode 9;9
Star Trek II: The Wrath of Khan|star trek ii|wrath of khan|star trek 2;2
Saw X|saw 10;10
Fast X|fast 10;10
Final Fantasy VII|final fantasy vii|final fantasy 7|ff7;7
Final Fantasy X|final fantasy 10;10
Final Fantasy XVI|final fantasy 16;16
Grand Theft Auto V|gta v|gta 5|grand theft auto 5;5
Grand Theft Auto VI|gta vi|gta 6|grand theft auto 6;6
Grand Theft Auto III|gta iii|gta 3;3
The iPhone X|iphone x|iphone 10;10
Mac OS X|os x|osx;10
The Saturn V rocket|saturn v|saturn 5;5
Title IX|title 9|title nine;9
Vatican II|second vatican council;2
Robert Griffin III (RG3)|rg3|robert griffin iii|rgiii;3
Thurston Howell III|thurston howell;3
Davis Love III|davis love;3
Hank Williams III|hank iii|hank 3;3
Henry Ford II|hank the deuce;2
""", MIX)
for _t in (8, 14, 5, 20, 50):
    closest(f'Name a king, queen, pope, sequel or anything else known by a Roman numeral (like Henry VIII), closest to the number {_t}', MIX, 'k-numeral',
            'numeral', _t, _roman(_t) + f' ({_t})', NUM, lambda v: _roman(int(v)) + f' = {int(v)}', 'abs', max(6, _t * 0.5))
def _fmt_sec(v):
    if v < 100: return ('%g' % v) + (' second' if v == 1 else ' seconds')
    m, s = int(v // 60), int(v % 60)
    return f'{int(v):,} seconds (' + (f'{m} min' if not s else f'{m} min {s} sec') + ')'
SEC = numlist('seconds', """
A blink|blink of an eye|blink;0.3
Human reaction time|reaction time;0.25
A big-league fastball reaching the plate|fastball|pitch to the plate;0.4
Moonlight reaching Earth|moonlight|light from the moon;1.3
A Formula 1 pit stop|f1 pit stop|formula 1 pit stop;2
A wrestling pin (the three count)|three count|pin|pinfall|3 count;3
Three seconds in the paint|three seconds|3 second violation|three in the key|three second rule|3 seconds in the key;3
A yellow traffic light|yellow light|traffic light;4
An elite 40-yard dash|40 yard dash|forty yard dash|40 time;4.3
An NFL punt's hang time|hang time|punt;4.5
The five-second rule|five second rule|5 second rule;5
A YouTube ad before you can skip it|skip ad|youtube ad|skip button;5
Time to answer on Jeopardy!|jeopardy|jeopardy answer;5
Thunder after lightning a mile away|thunder|lightning and thunder;5
A Vine video|vine;6
A bull ride|bull ride|bull riding|8 second ride|rodeo;8
The NBA's backcourt rule|backcourt violation|8 second violation|eight second violation;8
The "attention span of a goldfish" claim|attention span|goldfish attention span;8
A boxing ten count|ten count|10 count|knockout count|knockout;10
A New Year's or rocket-launch countdown|new years countdown|countdown|rocket launch countdown|launch countdown;10
A Snapchat snap (the old limit)|snapchat|snap;10
A NASCAR pit stop|nascar pit stop|pit stop;10
Wheel of Fortune's bonus round|wheel of fortune bonus round|bonus round|wheel of fortune;10
"Happy Birthday" sung once|happy birthday|happy birthday song;10
The 3x3 basketball shot clock|3x3 shot clock|3 on 3 shot clock;12
The NBA shot clock after an offensive rebound|shot clock reset;14
The MLB pitch clock (bases empty)|pitch clock;15
An original TikTok|tiktok|original tiktok;15
Washing your hands|hand washing|washing hands|wash your hands|handwashing;20
Family Feud's Fast Money (first player)|fast money|family feud;20
A Kahoot question|kahoot;20
The NBA shot clock|shot clock|nba shot clock;24
A Gillion question|gillion|gillion question|this question;25
The tennis serve clock|serve clock|tennis serve clock;25
The college basketball shot clock|college shot clock;30
A Super Bowl commercial|super bowl commercial|super bowl ad|tv commercial|commercial;30
An elevator pitch|elevator pitch;30
Final Jeopardy|final jeopardy|think music;30
The microwave's "add 30 seconds" button|add 30 seconds|microwave button|30 seconds button;30
Thirty Seconds to Mars (the band)|30 seconds to mars|thirty seconds to mars;30
The NFL play clock|play clock;40
A hockey shift|hockey shift|shift;45
Holding your breath (an average person)|holding your breath|hold your breath;45
Minute to Win It|minute to win it;60
A turn in Taboo or Pictionary|taboo|pictionary|sand timer;60
The Times Square ball drop|ball drop|times square ball drop|new years eve ball drop;60
Gone in 60 Seconds|gone in sixty seconds;60
Bullet chess (each player's clock)|bullet chess;60
The $100,000 Pyramid Winner's Circle|pyramid|winners circle;60
The men's college lacrosse shot clock|lacrosse shot clock;80
A gymnastics floor routine|floor routine|floor exercise;90
90-second microwave rice|90 second rice|ready rice|microwave rice|uncle bens;90
The national anthem at the Super Bowl|national anthem|star spangled banner;115
The two-minute warning|two minute warning|2 minute warning;120
The Kentucky Derby|kentucky derby;120
A hockey minor penalty|minor penalty|power play|penalty box;120
A bag of microwave popcorn|popcorn|microwave popcorn;150
A cheerleading competition routine|cheer routine|cheerleading routine;150
A boxing round|boxing round;180
Boggle or Scattergories|boggle|scattergories|boggle timer;180
A three-minute egg|three minute egg|soft boiled egg|egg timer;180
An average pop song|pop song|average song;200
A figure skating free skate|free skate|long program;240
John Cage's 4'33"|4 33|john cage|four thirty three;273
A UFC round|ufc round|mma round;300
A hockey major penalty|major penalty|fighting major;300
"Bohemian Rhapsody"|bohemian rhapsody;355
Seven Minutes in Heaven|7 minutes in heaven|seven minutes in heaven;420
8-Minute Abs|8 minute abs|eight minute abs;480
"Stairway to Heaven"|stairway to heaven;482
Sunlight reaching Earth|sunlight|light from the sun;499
Fifteen minutes of fame|15 minutes of fame|fifteen minutes of fame;900
Geico's "15 minutes could save you 15 percent"|geico;900
A TED Talk (the limit)|ted talk;1080
A power nap|power nap|nap;1200
A Pomodoro work session|pomodoro;1500
Domino's old "30 minutes or less"|30 minutes or less|dominos|pizza delivery;1800
Zoom's free meeting limit|zoom|zoom meeting|zoom limit;2400
60 Minutes (the show)|60 minutes|sixty minutes;3600
""", MIX)
for _t in (12, 35, 75, 4, 240):
    closest(f'Name something that is timed in seconds or known for how long it lasts (a shot clock, the five-second rule), closest to {_t} seconds', MIX,
            'k-seconds', 'seconds', _t, f'{_t} seconds', SEC, _fmt_sec, 'ratio', 3)
WRC = numlist('worldrecord', """
Oldest person ever, in years|oldest person|oldest person ever|jeanne calment|oldest human;122
Tallest man ever, in inches|tallest man|tallest person|robert wadlow|tallest man ever;107
Shortest man ever, in inches|shortest man|shortest person;21.5
Heaviest person ever, in pounds|heaviest person|heaviest man;1400
Longest case of the hiccups, in years|hiccups|longest hiccups;68
Longest time staying awake, in hours|longest time awake|no sleep|staying awake|longest without sleep;264
Most children born to one mother|most children|most kids|most babies;69
Most children fathered by one man (so the story goes)|most children fathered|most kids fathered;888
Longest marriage, in years|longest marriage;86
Longest kiss, in hours|longest kiss;58
Longest fingernails ever, in feet (both hands, added up)|longest fingernails|fingernails|longest nails;42
Longest hair, in feet|longest hair;18
Longest beard, in feet|longest beard;17.5
Longest mustache, in feet|longest mustache|longest moustache;14
Longest tongue, in inches|longest tongue;3.97
Longest legs, in inches|longest legs;53
Most fingers and toes on one person|most fingers and toes|most fingers;28
Most body piercings|most piercings|piercings;4225
Tallest dog ever, in inches at the shoulder|tallest dog;44
Oldest dog ever, in years|oldest dog;29
Oldest cat ever, in years|oldest cat;38
Longest house cat, in inches|longest cat;48.5
Longest ears on a dog, in inches|longest dog ears|longest ears on a dog;13.4
Biggest litter of puppies|largest litter of puppies|most puppies|biggest litter;24
Oldest goldfish, in years|oldest goldfish|goldfish;43
Highest fall survived without a parachute, in feet|highest fall survived|longest fall survived|falling without a parachute;33330
Longest breath hold, in minutes|longest breath hold|breath hold record;29
Longest plank, in hours|longest plank|plank;9.5
Most push-ups without stopping|most push ups|push ups|pushups;10507
Fastest talker, in words per minute|fastest talker;637
Fastest typist, in words per minute|fastest typist|typing speed|fastest typing;212
Most Oscars won by one person|most oscars|walt disney oscars;26
Most Grammys won by one person|most grammys|beyonce grammys;35
Heaviest pumpkin, in pounds|heaviest pumpkin|biggest pumpkin|largest pumpkin|pumpkin;2749
Tallest sunflower, in feet|tallest sunflower|sunflower;35
Tallest sandcastle, in feet|tallest sandcastle|sandcastle;69
Tallest snowman, in feet|tallest snowman|biggest snowman|snowman;122
Largest hailstone, in inches across|largest hailstone|biggest hailstone|hailstone;8
Biggest wave ever surfed, in feet|biggest wave surfed|biggest wave|largest wave surfed;86
Most dominoes toppled|most dominoes|dominoes toppled|dominoes;4491863
Largest jigsaw puzzle, in pieces|largest jigsaw puzzle|biggest puzzle|jigsaw puzzle;551232
Most T-shirts worn at once|most t shirts|t shirts worn at once|t shirts;260
Most people crammed into a classic Mini|people in a mini|mini cooper record|most people in a mini;27
Largest rubber band ball, in pounds|rubber band ball|largest rubber band ball;9032
Most pogo stick jumps in a row|pogo stick jumps|pogo stick|most pogo jumps;88047
Longest hula hoop session, in hours|hula hoop|longest hula hooping;100
Longest career at one company, in years|longest career|longest job;84
Oldest person to climb Everest, in years|oldest person to climb everest|oldest everest climber;80
Longest time adrift at sea, in days|adrift at sea|lost at sea|longest time lost at sea;438
Longest wedding dress train, in feet|wedding dress train|longest wedding dress;26559
Largest pizza, in square feet|largest pizza|biggest pizza;13990
Longest pizza, in feet|longest pizza;6333
Farthest paper airplane flight, in feet|paper airplane|farthest paper airplane;290
Largest gathering of people dressed as Smurfs|smurfs|people dressed as smurfs;2762
Largest snowball fight, in people|snowball fight|biggest snowball fight;7681
Longest conga line, in people|conga line|longest conga line;119986
Most Big Macs eaten in a lifetime|most big macs|big macs;35000
Most-viewed YouTube video, in views|baby shark|most viewed youtube video|most watched youtube video;16000000000
""", MIX)
for _t, _s in ((30, '30'), (100, '100'), (2500, '2,500'), (250, '250'), (8, '8')):
    closest(f'Name a famous world record (the Guinness kind, not a sports stat) with a number closest to {_s}', MIX, 'k-worldrecord', 'worldrecord', _t,
            _s, WRC, lambda v: (f'about {v / 1e9:g} billion' if v >= 1e9 else _num(v)), 'ratio', 4)
HLT = numlist('healthnum', """
Steps a day|10000 steps|steps|steps per day|daily steps;10000
Glasses of water a day|glasses of water|8 glasses of water|water;8
Hours of sleep a night|hours of sleep|sleep;8
Calories a day (the food-label standard)|calories a day|daily calories|2000 calories|calories;2000
Normal systolic blood pressure (the top number)|blood pressure|normal blood pressure|systolic;120
Normal diastolic blood pressure (the bottom number)|diastolic|bottom number;80
Typical resting heart rate, in beats per minute|resting heart rate|heart rate|pulse|bpm;70
"220 minus your age" (the max heart rate rule)|max heart rate|220 minus your age|maximum heart rate;220
SPF for everyday sunscreen|spf|sunscreen spf|sunscreen;30
BMI where "overweight" starts|bmi overweight|overweight bmi|bmi;25
BMI where "obese" starts|bmi obese|obese bmi|obesity;30
Total cholesterol to stay under|cholesterol|total cholesterol;200
Fasting blood sugar to stay under|blood sugar|fasting blood sugar|glucose;100
A1C where diabetes starts|a1c|hemoglobin a1c;6.5
Minutes of exercise a week|minutes of exercise a week|exercise per week|150 minutes|exercise;150
Feet apart for social distancing|social distancing|six feet apart|6 feet apart;6
Breaths per minute at rest|breaths per minute|breathing rate|respiratory rate;16
Servings of fruits and vegetables a day|fruits and vegetables|5 a day|servings of fruits and vegetables;5
Milligrams of sodium a day (the limit)|sodium|salt limit|sodium limit|salt;2300
Minutes to brush your teeth|brushing teeth|brush your teeth|tooth brushing;2
Calories in a pound of body fat|calories in a pound of fat|pound of fat|3500 calories;3500
Milligrams of calcium a day|calcium;1000
International units of vitamin D a day|vitamin d;600
Milligrams of vitamin C a day|vitamin c;90
Grams of fiber a day|fiber;28
Grams of protein a day (the label's Daily Value)|protein|grams of protein;50
Grams of added sugar a day (the label's limit)|added sugar|sugar limit|sugar;50
Milligrams of potassium a day|potassium;4700
Milligrams of iron a day|iron;18
The vision score everyone wants (20/20)|20/20 vision|20 20 vision|vision|eyesight|2020 vision;20
Chest compressions per CPR cycle|cpr compressions|chest compressions|cpr;30
CPR compressions per minute (the "Stayin' Alive" tempo)|compressions per minute|stayin alive;110
Ounces of water a day ("8 by 8")|ounces of water|64 ounces;64
Liters of blood in an adult|liters of blood|blood volume|blood;5
Trillions of cells in the body|cells in the body|trillion cells|cells;37
Billions of neurons in the brain|neurons|brain cells|neurons in the brain;86
Days you can survive without water (the "rule of threes")|days without water|rule of threes|without water;3
Minutes the brain can go without oxygen|brain without oxygen|without oxygen|minutes without oxygen;4
Weeks in a full-term pregnancy|weeks of pregnancy|pregnancy weeks|pregnancy;40
Percent oxygen saturation on a pulse oximeter|oxygen saturation|pulse ox|oxygen level|spo2;98
Average IQ|average iq|iq;100
The best Apgar score|apgar|apgar score;10
Hours to master a skill (the "10,000-hour rule")|10000 hour rule|hours to master a skill|ten thousand hours;10000
Days to form a habit (the popular claim)|days to form a habit|21 days|habit;21
Age mammograms start|mammogram age|mammograms|mammogram;40
Age colonoscopies start|colonoscopy age|colonoscopy;45
Age for the shingles vaccine|shingles vaccine|shingles shot|shingles;50
Percent of the body that is water|percent water|body water;60
Heartbeats in a day|heartbeats per day|heart beats a day|heartbeats;100000
Breaths in a day|breaths per day|breaths a day;22000
Hairs on the average head|hairs on your head|hair;100000
Miles of blood vessels in the body|blood vessels|miles of blood vessels;60000
Taste buds on the tongue|taste buds;10000
Muscles in the body|muscles;600
Joints in the body|joints;360
Pounds the brain weighs|brain weight|weight of the brain|brain;3
Pounds a human head weighs|head weight|weight of a head|head;11
Feet of small intestine|small intestine|intestines;20
Pounds gained in a typical pregnancy|pregnancy weight gain;30
Pounds a newborn weighs|birth weight|baby weight|newborn weight;7.5
Inches long a newborn is|newborn length|baby length;20
Milligrams in a baby aspirin|baby aspirin;81
Milligrams in a regular aspirin|aspirin|regular aspirin;325
Milligrams in an Extra Strength Tylenol|tylenol|extra strength tylenol;500
Milligrams in an Advil tablet|advil|ibuprofen;200
""", SCI)
for _t, _s in ((25, '25'), (150, '150'), (2500, '2,500'), (6, '6'), (500, '500')):
    closest(f'Name a health or human-body number most people have heard (like 10,000 steps a day), closest to {_s}', SCI, 'k-healthnum', 'healthnum', _t,
            _s, HLT, _num, 'ratio', 3)
