# Batch 13 (26 Dec): Closest rounds 14 and 15. Figures are the standard published ones; each answer shows the figure used.
def _ord(n):
    n = int(n); return str(n) + ('th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th'))

# ── Round 14 ──
CMP = numlist('compass', """
North|n;0,360
North-northeast|nne|north north east|north northeast;22.5
Northeast|ne|north east;45
East-northeast|ene|east north east|east northeast;67.5
East|e;90
East-southeast|ese|east south east|east southeast;112.5
Southeast|se|south east;135
South-southeast|sse|south south east|south southeast;157.5
South|s;180
South-southwest|ssw|south south west|south southwest;202.5
Southwest|sw|south west;225
West-southwest|wsw|west south west|west southwest;247.5
West|w;270
West-northwest|wnw|west north west|west northwest;292.5
Northwest|nw|north west;315
North-northwest|nnw|north north west|north northwest;337.5
""", MIX)
for _t in (200, 120, 300, 60, 250):
    closest(f'Name a compass direction closest to {_t} degrees (north is 0, east is 90)', MIX, 'k-compass', 'compass', _t, f'{_t} degrees', CMP,
            lambda v: ('%.1f' % (v % 360)).rstrip('0').rstrip('.') + ' degrees', 'abs', 90)
HEI = numlist('heisman', """
Tim Tebow|tebow;2007
Lamar Jackson;2016
Joe Burrow|burrow;2019
Cam Newton;2010
Johnny Manziel|manziel|johnny football;2012
Robert Griffin III|rg3|rgiii|robert griffin;2011
Baker Mayfield|baker;2017
Kyler Murray;2018
Reggie Bush;2005
Derrick Henry;2015
Jayden Daniels;2023
Caleb Williams;2022
Bryce Young;2021
Travis Hunter;2024
Fernando Mendoza|mendoza;2025
DeVonta Smith|devonta smith;2020
Marcus Mariota|mariota;2014
Jameis Winston|jameis;2013
Mark Ingram;2009
Sam Bradford|bradford;2008
Troy Smith;2006
Matt Leinart|leinart;2004
Jason White;2003
Carson Palmer;2002
Eric Crouch|crouch;2001
Chris Weinke|weinke;2000
Ron Dayne|dayne;1999
Ricky Williams;1998
Charles Woodson|woodson;1997
Danny Wuerffel|wuerffel;1996
Eddie George;1995
Rashaan Salaam|salaam;1994
Charlie Ward;1993
Gino Torretta|torretta;1992
Desmond Howard;1991
Ty Detmer|detmer;1990
Andre Ware;1989
Barry Sanders;1988
Tim Brown;1987
Vinny Testaverde|testaverde;1986
Bo Jackson;1985
Doug Flutie|flutie;1984
Mike Rozier|rozier;1983
Herschel Walker;1982
Marcus Allen;1981
George Rogers;1980
Charles White;1979
Billy Sims;1978
Earl Campbell;1977
Tony Dorsett|dorsett;1976
Archie Griffin;1974,1975
John Cappelletti|cappelletti;1973
Johnny Rodgers;1972
Pat Sullivan;1971
Jim Plunkett|plunkett;1970
Steve Owens;1969
O.J. Simpson|oj simpson|oj;1968
Gary Beban|beban;1967
Steve Spurrier|spurrier;1966
Mike Garrett;1965
John Huarte|huarte;1964
Roger Staubach|staubach;1963
Terry Baker;1962
Ernie Davis;1961
Joe Bellino|bellino;1960
Billy Cannon;1959
Paul Hornung|hornung;1956
Jay Berwanger|berwanger;1935
""", SP)
for _t in (2005, 1990, 2018, 1975):
    closest(f'Name a Heisman Trophy winner from closest to {_t}', SP, 'k-heisman', 'heisman', _t, str(_t), HEI, lambda v: f'{int(v)}', 'abs', 25)
HIT = numlist('hitsong', """
Billie Jean;1983
Smells Like Teen Spirit;1991
Bohemian Rhapsody;1975
I Will Always Love You|i will always love you whitney;1992
...Baby One More Time|baby one more time|hit me baby one more time;1998
Hey Ya!|hey ya;2003
Crazy in Love;2003
Umbrella;2007
Single Ladies|single ladies put a ring on it;2008
Rolling in the Deep;2010
Gangnam Style;2012
Happy (Pharrell)|happy;2013
Uptown Funk;2014
Despacito;2017
Blinding Lights;2019
Bad Guy;2019
Drivers License;2021
As It Was;2022
Flowers (Miley Cyrus)|flowers;2023
Espresso;2024
Stayin' Alive|staying alive;1977
Sweet Caroline;1969
Don't Stop Believin'|dont stop believing;1981
Livin' on a Prayer|living on a prayer;1986
Wonderwall;1995
Wannabe;1996
My Heart Will Go On;1997
I Want It That Way;1999
Bye Bye Bye;2000
Lose Yourself;2002
Yeah!|yeah|yeah usher;2004
Hips Don't Lie|hips dont lie;2006
I Gotta Feeling;2009
Party in the U.S.A.|party in the usa;2009
Tik Tok;2009
Firework;2010
Somebody That I Used to Know;2011
Royals;2013
Hello (Adele)|hello;2015
Shape of You;2017
God's Plan|gods plan;2018
Levitating;2020
Imagine;1971
Respect;1967
Johnny B. Goode|johnny b goode;1958
Hound Dog;1956
(I Can't Get No) Satisfaction|satisfaction|i cant get no satisfaction;1965
Purple Rain;1984
Like a Virgin;1984
Girls Just Want to Have Fun;1983
Take On Me;1985
Never Gonna Give You Up|rickroll;1987
U Can't Touch This|u cant touch this|cant touch this;1990
Ice Ice Baby;1990
Baby Got Back;1992
Gangsta's Paradise|gangstas paradise;1995
No Scrubs;1999
Hot in Herre|hot in here;2002
In da Club|in the club;2003
Gold Digger;2005
SexyBack|sexy back;2006
Poker Face;2008
Empire State of Mind;2009
Thrift Shop;2012
Blurred Lines;2013
All of Me;2013
Thinking Out Loud;2014
Sorry (Justin Bieber)|sorry;2015
One Dance;2016
Havana;2017
Sicko Mode;2018
Sunflower;2018
Watermelon Sugar;2019
WAP;2020
Good 4 U|good for you;2021
Not Like Us;2024
Y.M.C.A.|ymca;1978
Dancing Queen;1976
Stairway to Heaven;1971
Born to Run;1975
Sweet Home Alabama;1974
Piano Man;1973
American Pie;1971
Bridge over Troubled Water;1970
Good Vibrations;1966
My Girl;1964
Jailhouse Rock;1957
What's Going On|whats going on;1971
Superstition;1972
I Will Survive;1978
Another One Bites the Dust;1980
Eye of the Tiger;1982
Every Breath You Take;1983
Born in the U.S.A.|born in the usa;1984
Careless Whisper;1984
We Are the World;1985
Walk Like an Egyptian;1986
With or Without You;1987
Faith (George Michael)|faith;1987
Straight Up;1988
Like a Prayer;1989
Vogue;1990
Losing My Religion;1991
Black or White;1991
Achy Breaky Heart;1992
Whoomp! (There It Is)|whoomp there it is|whoomp;1993
I Swear (All-4-One)|i swear;1994
Waterfalls;1995
You Oughta Know;1995
Killing Me Softly (Fugees)|killing me softly;1996
MMMBop;1997
Tubthumping|i get knocked down;1997
Believe (Cher)|believe;1998
Livin' la Vida Loca|living la vida loca;1999
Genie in a Bottle;1999
Smooth;1999
Oops!... I Did It Again|oops i did it again;2000
Who Let the Dogs Out;2000
Ms. Jackson|ms jackson;2000
Fallin'|fallin|falling;2001
Complicated;2002
Mr. Brightside|mr brightside;2003
Since U Been Gone|since you been gone;2004
Hollaback Girl;2005
Crazy (Gnarls Barkley)|crazy;2006
Rehab;2006
Low (Flo Rida)|low|apple bottom jeans;2007
I Kissed a Girl;2008
Viva la Vida;2008
Bad Romance;2009
Baby (Justin Bieber)|baby;2010
Party Rock Anthem;2011
We Are Young;2011
Radioactive;2012
Wrecking Ball;2013
All About That Bass;2014
Fancy;2014
Can't Feel My Face|cant feel my face;2015
Closer (The Chainsmokers)|closer;2016
Bodak Yellow;2017
Thank U, Next|thank u next|thank you next;2018
Savage;2020
Stay (The Kid Laroi and Justin Bieber)|stay;2021
About Damn Time;2022
Vampire;2023
Last Night (Morgan Wallen)|last night;2023
A Bar Song (Tipsy)|a bar song|tipsy|bar song;2024
Birds of a Feather;2024
Die with a Smile;2024
""", POP)
for _t in (1995, 2010, 1980, 2020, 1965):
    closest(f'Name a huge hit song released closest to {_t}', POP, 'k-hitsong', 'hitsong', _t, str(_t), HIT, lambda v: f'{int(v)}', 'abs', 30)
PFX = numlist('prefix', """
Kilo|kilobyte|kilometer|kilogram|k;3
Mega|megabyte|megawatt|megapixel;6
Giga|gigabyte|gigawatt;9
Tera|terabyte;12
Peta|petabyte;15
Exa|exabyte;18
Zetta|zettabyte;21
Yotta|yottabyte;24
Hecto|hectare;2
Deca|deka;1
Ronna;27
Quetta;30
Deci|deciliter|decibel;-1
Centi|centimeter;-2
Milli|millimeter|milligram|milliliter;-3
Micro|microgram|micrometer;-6
Nano|nanometer|nanosecond;-9
Pico;-12
""", SCI)
def _fmt_pfx(v): return f'1 with {int(v)} zeros' if v > 0 else f'a fraction: 1 over a 1 with {int(-v)} zeros'
for _t in (8, 14, 5, 20):
    closest(f'Name a metric prefix (like kilo, which means 1,000) that stands for a 1 followed by closest to {_t} zeros', SCI, 'k-prefix', 'prefix', _t, f'{_t} zeros', PFX, _fmt_pfx, 'abs', 15)
ADR = numlist('addresses', """
221B Baker Street (Sherlock Holmes)|221b baker street|baker street|sherlock holmes|sherlock;221
1600 Pennsylvania Avenue (the White House)|1600 pennsylvania avenue|pennsylvania avenue|white house|the white house;1600
742 Evergreen Terrace (The Simpsons)|742 evergreen terrace|evergreen terrace|simpsons|the simpsons|simpsons house;742
4 Privet Drive (Harry Potter)|4 privet drive|privet drive|harry potter|dursleys;4
10 Downing Street (UK prime minister)|10 downing street|downing street|number 10|prime minister;10
124 Conch Street (SpongeBob)|124 conch street|conch street|spongebob|spongebob squarepants;124
123 Sesame Street|sesame street;123
30 Rockefeller Plaza (30 Rock)|30 rock|rockefeller plaza|rockefeller center|30 rockefeller plaza;30
21 Jump Street|jump street;21
1313 Mockingbird Lane (The Munsters)|1313 mockingbird lane|mockingbird lane|munsters|the munsters;1313
31 Spooner Street (Family Guy)|31 spooner street|spooner street|family guy|griffins;31
350 Fifth Avenue (Empire State Building)|350 fifth avenue|empire state building|350 5th avenue;350
671 Lincoln Avenue (Home Alone)|671 lincoln avenue|lincoln avenue|home alone|mccallister house|home alone house;671
1428 Elm Street (A Nightmare on Elm Street)|1428 elm street|elm street|nightmare on elm street|freddy krueger;1428
12 Grimmauld Place (Harry Potter)|12 grimmauld place|grimmauld place;12
17 Cherry Tree Lane (Mary Poppins)|17 cherry tree lane|cherry tree lane|mary poppins;17
0001 Cemetery Lane (The Addams Family)|0001 cemetery lane|cemetery lane|addams family|the addams family;1
308 Negra Arroyo Lane (Breaking Bad)|308 negra arroyo lane|negra arroyo lane|breaking bad|walter white house;308
1060 West Addison (Wrigley Field)|1060 west addison|west addison|wrigley field|wrigley;1060
10 Cloverfield Lane|cloverfield lane|cloverfield;10
77 Sunset Strip|sunset strip;77
112 Ocean Avenue (The Amityville Horror)|112 ocean avenue|ocean avenue|amityville|amityville horror;112
4222 Clinton Way (The Brady Bunch)|4222 clinton way|clinton way|brady bunch|the brady bunch;4222
129 West 81st Street (Seinfeld)|129 west 81st street|west 81st street|seinfeld|jerrys apartment;129
90 Bedford Street (the Friends building)|90 bedford street|bedford street|friends|friends apartment|friends building;90
84 Beacon Street (the Cheers bar)|84 beacon street|beacon street|cheers|cheers bar;84
Room 237 (The Shining)|room 237|the shining|overlook hotel;237
Room 101 (1984)|room 101;101
Studio 54 (254 West 54th Street)|studio 54;254
8 Mile Road (8 Mile)|8 mile|eight mile|8 mile road;8
3764 Elvis Presley Boulevard (Graceland)|3764 elvis presley boulevard|elvis presley boulevard|graceland;3764
725 Fifth Avenue (Trump Tower)|725 fifth avenue|trump tower;725
1600 Amphitheatre Parkway (Google)|1600 amphitheatre parkway|amphitheatre parkway|google|googleplex|google headquarters;1600
1 Infinite Loop (Apple)|1 infinite loop|infinite loop|apple|apple headquarters;1
1 Hacker Way (Facebook)|1 hacker way|hacker way|facebook|meta|facebook headquarters;1
One Microsoft Way|1 microsoft way|microsoft way|microsoft|microsoft headquarters;1
11 Wall Street (New York Stock Exchange)|11 wall street|new york stock exchange|nyse|stock exchange;11
1 Police Plaza (NYPD)|1 police plaza|police plaza|nypd|one police plaza;1
4 Pennsylvania Plaza (Madison Square Garden)|4 penn plaza|penn plaza|madison square garden|msg;4
4 Jersey Street (Fenway Park)|4 jersey street|jersey street|fenway park|fenway|yawkey way;4
1265 Lombardi Avenue (Lambeau Field)|1265 lombardi avenue|lombardi avenue|lambeau field|lambeau;1265
1000 Vin Scully Avenue (Dodger Stadium)|1000 vin scully avenue|dodger stadium|vin scully avenue;1000
3 Abbey Road (Abbey Road Studios)|3 abbey road|abbey road|abbey road studios;3
10086 Sunset Boulevard (Sunset Boulevard)|10086 sunset boulevard|sunset boulevard|norma desmond;10086
32 Windsor Gardens (Paddington)|32 windsor gardens|windsor gardens|paddington|paddington bear;32
62 West Wallaby Street (Wallace & Gromit)|62 west wallaby street|west wallaby street|wallace and gromit;62
344 Clinton Street (Superman's apartment)|344 clinton street|clinton street|superman|clark kent;344
1407 Graymalkin Lane (the X-Men mansion)|1407 graymalkin lane|graymalkin lane|x men|xavier school|x mansion;1407
6151 Richmond Street (The Golden Girls)|6151 richmond street|richmond street|golden girls|the golden girls;6151
9764 Jeopardy Lane (Married... with Children)|9764 jeopardy lane|jeopardy lane|married with children|bundys;9764
1164 Morning Glory Circle (Bewitched)|1164 morning glory circle|morning glory circle|bewitched;1164
623 East 68th Street (I Love Lucy)|623 east 68th street|east 68th street|i love lucy|ricardos;623
301 Cobblestone Way (The Flintstones)|301 cobblestone way|cobblestone way|flintstones|the flintstones;301
2311 North Los Robles Avenue (The Big Bang Theory)|2311 north los robles|los robles|big bang theory|sheldons apartment;2311
698 Candlewood Lane (Murder, She Wrote)|698 candlewood lane|candlewood lane|murder she wrote|jessica fletcher;698
1640 Riverside Drive (Doc Brown, Back to the Future)|1640 riverside drive|riverside drive|back to the future|doc brown;1640
2630 Hegal Place (The X-Files)|2630 hegal place|hegal place|x files|mulder;2630
565 North Clinton Drive (Happy Days)|565 north clinton drive|happy days|cunninghams;565
633 Stag Trail Road (The Sopranos)|633 stag trail road|stag trail road|sopranos|the sopranos|tony soprano;633
1630 Revello Drive (Buffy the Vampire Slayer)|1630 revello drive|revello drive|buffy|buffy the vampire slayer;1630
432 Park Avenue|432 park;432
85 Albert Embankment (MI6)|85 albert embankment|mi6|mi6 headquarters;85
""", POP)
for _t, _s in ((500, '500'), (100, '100'), (1500, '1,500'), (20, '20')):
    closest(f'Name a famous address, real or fictional (like 221B Baker Street), with a number closest to {_s}', POP, 'k-addresses', 'addresses', _t, _s, ADR,
            lambda v: f'number {int(v):,}', 'ratio', 4)
GEN = numlist('generation', """
Baby Boomers|boomers|baby boom|boomer|baby boomer;1946
Millennials|gen y|generation y|millennial;1981
Generation X|gen x|genx;1965
Generation Z|gen z|zoomers|zoomer;1997
Generation Alpha|gen alpha|alpha;2010
Silent Generation|silent|silents|the silent generation;1928
Greatest Generation|gi generation|greatest|the greatest generation;1901
Generation Beta|gen beta|beta;2025
Lost Generation|the lost generation;1883
""", MIX)
for _t in (1975, 1940, 2005, 1915):
    closest(f'Name a generation (like the Baby Boomers) whose first birth year is closest to {_t}', MIX, 'k-generation', 'generation', _t, str(_t), GEN,
            lambda v: f'starts in {int(v)}', 'abs', 40)
BRN = numlist('brandnum', """
7UP|seven up|7 up;7
7-Eleven|7 11|seven eleven|711;7,11
WD-40|wd40|wd 40;40
Heinz 57|heinz 57 sauce|57 varieties|heinz;57
V8|v8 juice;8
Levi's 501|501 jeans|levis 501s|levis|501s;501
Chanel No. 5|chanel number 5|chanel no 5|chanel;5
Forever 21;21
Motel 6;6
Super 8;8
Five Guys|5 guys;5
3 Musketeers|three musketeers;3
Formula 409|409;409
Baskin-Robbins 31 flavors|baskin robbins|31 flavors;31
Jack Daniel's Old No. 7|jack daniels|old no 7|old number 7;7
Dr Pepper (23 flavors)|dr pepper|23 flavors;23
KFC's 11 herbs and spices|kfc|11 herbs and spices;11
Porsche 911;911
Boeing 747|747;747
Six Flags|6 flags;6
5-hour Energy|5 hour energy|five hour energy;5
Colt 45;45
A.1. Sauce|a1|a1 sauce|a 1 sauce;1
Century 21;21
24 Hour Fitness;24
20th Century Fox|twentieth century fox;20
3M;3
Phillips 66;66
76 gas stations|76|union 76;76
Saks Fifth Avenue|saks;5
100 Grand bar|100 grand|hundred grand;100
1-800-Flowers|1 800 flowers|1800 flowers;1800
1800 Tequila|1800;1800
1-800 Contacts|1 800 contacts|1800 contacts;1800
Pier 1|pier 1 imports|pier one;1
Dos Equis|xx;2
Nine West|9 west;9
7 For All Mankind|seven jeans|sevens|seven for all mankind;7
Seventh Generation;7
Eight O'Clock Coffee|8 oclock coffee|eight oclock coffee;8
Fortune 500;500
S&P 500|s and p 500|sp 500;500
Maker's 46|makers 46;46
Wild Turkey 101|wild turkey;101
Seagram's 7|seagrams 7|seven and seven;7
Bacardi 151|151;151
Rolling Rock (33)|rolling rock;33
Miller64|miller 64;64
Olde English 800|old e|olde english;800
Steel Reserve 211|steel reserve|211;211
MD 20/20|mad dog 20 20|mad dog|md 2020;20
Four Loko|4 loko;4
Vicks Formula 44|vicks 44|formula 44;44
Ivory soap (99.44% pure)|ivory|ivory soap;99.44
Product 19;19
Take 5|take five;5
5 Gum|five gum;5
Five Alive|5 alive;5
Five Below|5 below;5
99 Cents Only|99 cent store|99 cents only store;99
84 Lumber;84
4moms|4 moms;4
C4 Energy|c4;4
Purina ONE|purina one;1
One A Day|one a day vitamins;1
Ford F-150|f 150|f150;150
Ram 1500;1500
Boeing 737|737;737
Boeing 787|787|dreamliner;787
Airbus A380|a380;380
B-52|b52;52
F-16|f16;16
Nike Air Force 1|air force 1|af1|air force ones;1
Nike Air Max 90|air max 90|air max;90
New Balance 990|new balance|990s;990
No. 2 pencil|number 2 pencil|#2 pencil|number two pencil;2
Crayola 64 box|box of 64 crayons|crayola 64;64
2% milk|two percent milk|2 percent milk;2
Windows 95;95
""", MIX)
for _t, _s in ((50, '50'), (100, '100'), (10, '10'), (500, '500'), (1000, '1,000')):
    closest(f'Name a brand or product with a number in its name (like 7UP) closest to {_s}', MIX, 'k-brandnum', 'brandnum', _t, _s, BRN,
            lambda v: ('%.2f' % v).rstrip('0').rstrip('.') if v < 1000 else f'{int(v):,}', 'ratio', 4)
FNM = numlist('foreignnum', """
Uno (Spanish, Italian)|uno;1
Dos (Spanish)|dos;2
Tres (Spanish)|tres;3
Cuatro (Spanish)|cuatro;4
Cinco (Spanish)|cinco;5
Seis (Spanish)|seis;6
Siete (Spanish)|siete;7
Ocho (Spanish)|ocho;8
Nueve (Spanish)|nueve;9
Diez (Spanish)|diez;10
Once (Spanish)|once;11
Doce (Spanish)|doce;12
Trece (Spanish)|trece;13
Catorce (Spanish)|catorce;14
Quince (Spanish)|quince;15
Veinte (Spanish)|veinte;20
Treinta (Spanish)|treinta;30
Cuarenta (Spanish)|cuarenta;40
Cincuenta (Spanish)|cincuenta;50
Cien (Spanish)|cien|ciento;100
Mil (Spanish)|mil;1000
Un (French)|un;1
Deux (French)|deux;2
Trois (French)|trois;3
Quatre (French)|quatre;4
Cinq (French)|cinq;5
Sept (French)|sept;7
Huit (French)|huit;8
Neuf (French)|neuf;9
Dix (French)|dix;10
Onze (French)|onze;11
Douze (French)|douze;12
Quinze (French)|quinze;15
Vingt (French)|vingt;20
Trente (French)|trente;30
Cent (French)|cent;100
Mille (French, Italian)|mille;1000
Eins (German)|eins;1
Zwei (German)|zwei;2
Drei (German)|drei;3
Vier (German)|vier;4
Fünf (German)|funf|fuenf;5
Sechs (German)|sechs;6
Sieben (German)|sieben;7
Acht (German)|acht;8
Neun (German)|neun;9
Zehn (German)|zehn;10
Elf (German)|elf;11
Zwölf (German)|zwolf|zwoelf;12
Zwanzig (German)|zwanzig;20
Hundert (German)|hundert;100
Due (Italian)|due;2
Tre (Italian)|tre;3
Quattro (Italian)|quattro;4
Cinque (Italian)|cinque;5
Sei (Italian)|sei;6
Sette (Italian)|sette;7
Otto (Italian)|otto;8
Nove (Italian)|nove;9
Dieci (Italian)|dieci;10
Venti (Italian)|venti;20
Cento (Italian)|cento;100
Echad (Hebrew)|echad|ehad;1
Shtayim (Hebrew)|shtayim|shnayim;2
Shalosh (Hebrew)|shalosh;3
Arba (Hebrew)|arba;4
Chamesh (Hebrew)|chamesh|hamesh;5
Shesh (Hebrew)|shesh;6
Sheva (Hebrew)|sheva;7
Shmoneh (Hebrew)|shmoneh|shmone|shmona;8
Tesha (Hebrew)|tesha;9
Eser (Hebrew)|eser;10
Esrim (Hebrew)|esrim;20
Me'ah (Hebrew)|meah|mea;100
Elef (Hebrew)|elef;1000
Ichi (Japanese)|ichi;1
Ni (Japanese)|ni;2
San (Japanese, Chinese)|san;3
Yon (Japanese)|yon;4
Go (Japanese)|go;5
Roku (Japanese)|roku;6
Nana (Japanese)|nana|shichi;7
Hachi (Japanese)|hachi;8
Kyu (Japanese)|kyu|kyuu;9
Ju (Japanese)|ju|juu;10
Hyaku (Japanese)|hyaku;100
Hana (Korean)|hana;1
Dul (Korean)|dul;2
Set (Korean)|set;3
Net (Korean)|net;4
Daseot (Korean)|daseot;5
Yeoseot (Korean)|yeoseot;6
Ilgop (Korean)|ilgop;7
Yeodeol (Korean)|yeodeol;8
Ahop (Korean)|ahop;9
Yeol (Korean)|yeol;10
Odin (Russian)|odin;1
Dva (Russian)|dva;2
Tri (Russian)|tri;3
Chetyre (Russian)|chetyre;4
Pyat (Russian)|pyat;5
Shest (Russian)|shest;6
Sem (Russian)|sem;7
Vosem (Russian)|vosem;8
Devyat (Russian)|devyat;9
Desyat (Russian)|desyat;10
Yi (Chinese)|yi;1
Er (Chinese)|er;2
Si (Chinese)|si;4
Wu (Chinese)|wu;5
Liu (Chinese)|liu;6
Qi (Chinese)|qi;7
Ba (Chinese)|ba;8
Jiu (Chinese)|jiu;9
Unus (Latin)|unus;1
Duo (Latin)|duo;2
Quattuor (Latin)|quattuor;4
Quinque (Latin)|quinque;5
Septem (Latin)|septem;7
Octo (Latin)|octo;8
Novem (Latin)|novem;9
Decem (Latin)|decem;10
Centum (Latin)|centum;100
""", MIX)
for _t in (8, 15, 30, 100, 6):
    closest(f'Name a number in another language (like "tres" in Spanish) closest to {_t}', MIX, 'k-foreignnum', 'foreignnum', _t, str(_t), FNM, lambda v: f'means {int(v):,}', 'ratio', 4)

# ── Round 15 ──
ALT = numlist('altitude', """
International Space Station|iss|space station;250
Passenger jet at cruising altitude|airplane|plane|jet|airliner|commercial jet|cruising altitude|passenger jet;6.6
The Moon|moon;238855
The Sun|sun;93000000
GPS satellites|gps|gps satellite;12550
TV and weather satellites (geostationary orbit)|geostationary orbit|geostationary satellite|tv satellite|weather satellite|satellite tv|satellites;22236
Hubble Space Telescope|hubble;335
The edge of space (Karman line)|edge of space|karman line|space|outer space;62
James Webb Space Telescope|james webb|webb telescope|jwst|webb;930000
Starlink satellites|starlink;340
Weather balloon;20
Skydivers jumping out|skydiving|skydiver|parachute jump|skydive;2.5
Concorde at cruising altitude|concorde;11
SR-71 Blackbird spy plane|sr 71|blackbird|spy plane;16
Felix Baumgartner's Red Bull jump|felix baumgartner|red bull jump|stratos|space jump;24
Ozone layer|ozone;15
Voyager 1|voyager;15000000000
Legal drone ceiling|drone|drones;0.076
Blue Origin tourist flight|blue origin|new shepard;66
Virgin Galactic flight|virgin galactic;54
Hot air balloon ride|hot air balloon;0.4
Shooting stars burning up|shooting star|shooting stars|meteors|meteor;50
China's Tiangong space station|tiangong;240
""", SCI)
def _fmt_alt(v):
    if v < 1: return f'about {v * 5280:,.0f} feet up'
    if v >= 1e9: return f'about {v / 1e9:.0f} billion miles'
    if v >= 1e6: return f'about {v / 1e6:.0f} million miles'
    return f'about {v:,.0f} miles up' if v >= 100 else 'about ' + ('%.1f' % v).rstrip('0').rstrip('.') + ' miles up'
for _t, _s in ((250, '250'), (10, '10'), (20000, '20,000'), (50, '50'), (1000000, '1 million')):
    closest(f'Name something in the sky or in space that is closest to {_s} miles above the ground', SCI, 'k-altitude', 'altitude', _t, f'{_s} miles', ALT, _fmt_alt, 'ratio', 10)
AMD = numlist('amendment', """
Freedom of speech, religion and the press|freedom of speech|free speech|freedom of religion|freedom of the press|first amendment|1st amendment|right to assemble;1
Right to bear arms|guns|gun rights|second amendment|2nd amendment;2
Women's right to vote|womens suffrage|women vote|womens right to vote|nineteenth amendment|19th amendment|women voting;19
Abolished slavery|abolition of slavery|end of slavery|slavery|ended slavery|thirteenth amendment|13th amendment;13
Prohibition|ban on alcohol|eighteenth amendment|18th amendment|banned alcohol;18
Repeal of Prohibition|end of prohibition|twenty first amendment|21st amendment|repealed prohibition;21
Right to remain silent and no double jeopardy|plead the fifth|pleading the fifth|self incrimination|double jeopardy|right to remain silent|fifth amendment|5th amendment;5
No unreasonable searches|search and seizure|unreasonable search|unreasonable searches and seizures|warrants|fourth amendment|4th amendment;4
Federal income tax|income tax|sixteenth amendment|16th amendment;16
Two-term limit for presidents|term limits|presidential term limits|two term limit|twenty second amendment|22nd amendment;22
Voting age lowered to 18|voting age|voting age 18|18 year olds vote|twenty sixth amendment|26th amendment;26
Citizenship and equal protection|equal protection|birthright citizenship|citizenship|fourteenth amendment|14th amendment;14
Vote can't be denied because of race|black men vote|right to vote regardless of race|voting rights race|fifteenth amendment|15th amendment;15
No cruel and unusual punishment|cruel and unusual punishment|excessive bail|eighth amendment|8th amendment;8
Right to a speedy trial and a lawyer|speedy trial|right to a lawyer|right to an attorney|right to counsel|sixth amendment|6th amendment;6
Powers left to the states|states rights|powers reserved to the states|tenth amendment|10th amendment;10
No quartering of soldiers|quartering soldiers|quartering of soldiers|quartering troops|third amendment|3rd amendment;3
Presidential succession and disability|presidential succession|succession|removing the president|twenty fifth amendment|25th amendment;25
Senators elected by the people|direct election of senators|election of senators|seventeenth amendment|17th amendment;17
No poll taxes|poll tax|poll taxes|twenty fourth amendment|24th amendment;24
Electoral votes for Washington, DC|dc electoral votes|dc vote|washington dc votes|twenty third amendment|23rd amendment;23
Inauguration moved to January 20|lame duck amendment|lame duck|inauguration day|twentieth amendment|20th amendment;20
Jury trial in civil cases|civil jury trial|seventh amendment|7th amendment;7
Rights not listed still belong to the people|unenumerated rights|rights retained by the people|ninth amendment|9th amendment;9
Separate ballots for president and vice president|electoral college|twelfth amendment|12th amendment;12
States can't be sued in federal court|sovereign immunity|eleventh amendment|11th amendment;11
Congressional pay raises wait for an election|congressional pay|congress pay raise|twenty seventh amendment|27th amendment;27
""", MIX)
for _t in (20, 15, 10, 25, 5):
    closest(f"Name what a constitutional amendment did (like \"women's right to vote\"), closest to the {_ord(_t)} Amendment", MIX, 'k-amendment', 'amendment', _t, f'{_ord(_t)} Amendment', AMD,
            lambda v: f'the {_ord(v)} Amendment', 'abs', 12)
CAF = numlist('caffeine', """
Cup of brewed coffee (8 oz)|coffee|cup of coffee|brewed coffee|drip coffee;95
Shot of espresso|espresso|espresso shot;63
Can of Coke|coke|coca cola;34
Can of Diet Coke|diet coke;46
Can of Pepsi|pepsi;38
Can of Mountain Dew|mountain dew|mtn dew;54
Can of Dr Pepper|dr pepper;41
Red Bull (8.4 oz)|red bull;80
Monster Energy (16 oz)|monster|monster energy;160
5-hour Energy|5 hour energy|five hour energy;200
Celsius|celsius energy drink;200
Bang energy drink|bang;300
Starbucks grande Pike Place coffee|starbucks coffee|starbucks grande coffee|pike place|starbucks;310
Starbucks grande cold brew|cold brew;205
Starbucks grande latte|latte|starbucks latte;150
Dunkin' medium coffee|dunkin|dunkin coffee;210
Cup of black tea|black tea|tea;47
Cup of green tea|green tea;28
Cup of decaf coffee|decaf|decaf coffee;2
Cup of hot chocolate|hot chocolate|hot cocoa;5
Hershey's milk chocolate bar|chocolate bar|hersheys bar|milk chocolate|chocolate;9
Two Excedrin tablets|excedrin;130
NoDoz tablet|nodoz|caffeine pill;200
Prime Energy|prime;200
Rockstar (16 oz)|rockstar;160
Alani Nu|alani;200
Ghost energy drink|ghost;200
C4 Energy|c4;200
Reign|reign energy;300
Yerba mate (can of Guayaki)|yerba mate|guayaki;150
Can of Barq's root beer|barqs;22
Can of Sprite|sprite|7up|ginger ale;0
""", FOOD)
for _t in (100, 50, 200, 300, 150):
    closest(f'Name a drink (or pill) with closest to {_t} mg of caffeine per serving', FOOD, 'k-caffeine', 'caffeine', _t, f'{_t} mg', CAF, lambda v: f'about {int(v)} mg', 'abs', 200)
SET = numlist('famousset', """
Seven deadly sins|deadly sins|7 deadly sins;7
101 Dalmatians|dalmatians;101
Seven Wonders of the World|seven wonders|wonders of the world|7 wonders;7
Ten Commandments|commandments|10 commandments;10
Three Musketeers|musketeers;3
Twelve apostles|apostles|disciples|12 apostles|twelve disciples;12
Ali Baba's 40 thieves|forty thieves|40 thieves|ali baba;40
A cat's nine lives|nine lives|cat lives|9 lives;9
Three little pigs|little pigs|3 little pigs;3
Three blind mice|blind mice;3
Three wise men|wise men|magi|three kings;3
Four Horsemen of the Apocalypse|four horsemen|horsemen;4
Three Stooges|stooges;3
Letters in the alphabet|alphabet|letters of the alphabet;26
Olympic rings|five olympic rings;5
Forty days and forty nights|40 days and 40 nights|noahs flood|forty days;40
Six wives of Henry VIII|henry viii wives|wives of henry viii|henry the eighth wives|six wives;6
Around the World in 80 Days|80 days|around the world in eighty days;80
20,000 Leagues Under the Sea|twenty thousand leagues|20000 leagues;20000
1,001 Arabian Nights|arabian nights|thousand and one nights|1001 nights;1001
Friday the 13th|friday the thirteenth;13
Sweet sixteen|sweet 16|sixteen candles|16 candles;16
21-gun salute|21 gun salute|twenty one gun salute;21
Twenty Questions|20 questions|twenty questions;20
20/20 vision|20 20 vision|2020 vision|20/20|twenty twenty;20
Catch-22|catch 22;22
The 27 Club|27 club;27
Fifteen minutes of fame|15 minutes of fame;15
Thirty pieces of silver|30 pieces of silver;30
Hundred Acre Wood|100 acre wood;100
300 Spartans|spartans|the 300;300
Ten plagues of Egypt|ten plagues|plagues|10 plagues;10
Twelve tribes of Israel|12 tribes|twelve tribes|tribes of israel;12
The four questions (Passover)|four questions|ma nishtana;4
613 commandments (mitzvot)|613 mitzvot|613 commandments|mitzvot;613
Chai (18)|chai;18
Twelve labors of Hercules|labors of hercules|12 labors;12
Nine circles of hell|circles of hell|dantes inferno;9
Nine Muses|muses;9
Notes in an octave|octave;8
Primary colors|three primary colors;3
Four seasons|seasons;4
Four-leaf clover|four leaf clover;4
Six degrees of separation|six degrees|six degrees of kevin bacon;6
Six-pack abs|six pack;6
Seven-year itch|7 year itch;7
Seventh heaven|7th heaven;7
Magic 8 Ball|8 ball|eight ball;8
Cloud nine|cloud 9;9
Eleventh hour|11th hour;11
The Dirty Dozen|dirty dozen;12
12 Angry Men|twelve angry men;12
Seven Samurai (or the Magnificent Seven)|seven samurai|magnificent seven|magnificent 7;7
Three Amigos|amigos;3
The 39 Steps|39 steps|thirty nine steps;39
Top 40|top forty;40
Fifty Shades of Grey|50 shades|fifty shades;50
Area 51;51
Fourscore and seven years|four score and seven|fourscore and seven|four score and seven years ago;87
Fahrenheit 451;451
Number of the Beast (666)|666|number of the beast|mark of the beast;666
10,000 steps a day|10000 steps|ten thousand steps;10000
10,000 hours of practice|10000 hours|ten thousand hours;10000
Five-second rule|5 second rule|five second rule;5
Three-ring circus|three ring circus;3
Two peas in a pod|peas in a pod;2
A Tale of Two Cities|tale of two cities;2
One-hit wonder|one hit wonder;1
The one percent|one percent|1 percent|the 1 percent;1
""", POP)
for _t, _s in ((40, '40'), (100, '100'), (20, '20'), (500, '500'), (10000, '10,000')):
    closest(f'Name something famous that comes with a set number (like the 7 deadly sins or 101 Dalmatians), closest to {_s}', POP, 'k-famousset', 'famousset', _t, _s, SET,
            lambda v: f'{int(v):,}', 'ratio', 4)
_CZ = ['Rat', 'Ox', 'Tiger', 'Rabbit', 'Dragon', 'Snake', 'Horse', 'Goat|sheep|ram', 'Monkey', 'Rooster|chicken', 'Dog', 'Pig|boar']
CZY = numlist('czyear', '\n'.join('%s;%s' % (a, ','.join(str(1960 + i + 12 * k) for k in range(6))) for i, a in enumerate(_CZ)), MIX)
for _t in (2000, 1995, 2026, 2010, 1985):
    closest(f'Name the Chinese zodiac animal whose year falls closest to {_t}', MIX, 'k-czyear', 'czyear', _t, str(_t), CZY, lambda v: f'{int(v)}', 'abs', 6)
HSE = numlist('house', """
Interior door height|door height|door|standard door height|doorway height;80
Front door width|door width|exterior door width|entry door width;36
Standard ceiling height|ceiling height|ceiling|8 foot ceiling;96
Kitchen counter height|counter height|countertop height|kitchen counter|countertop;36
Bar counter height|bar height|bar top|bar counter;42
Dining table height|table height|dining table|kitchen table;30
Wall stud spacing|stud spacing|studs|16 on center;16
Sheet of drywall or plywood, short side|drywall width|drywall|sheet of drywall|plywood|sheet of plywood;48
Standard bathtub length|bathtub|tub|bathtub length;60
Kitchen range width|stove width|range|stove|oven width;30
Dishwasher width|dishwasher;24
Light switch height|light switch|switch height;48
Shower head height|shower head|showerhead;80
Doorknob height|doorknob|door knob|door handle;36
Stair handrail height|handrail|railing|stair railing|deck railing;36
Privacy fence height|fence|privacy fence|fence height;72
Garage door height|garage door;84
Base cabinet depth|cabinet depth|kitchen cabinet depth|base cabinets;24
Upper cabinet depth|upper cabinets|wall cabinet depth;12
Gap between the counter and the upper cabinets|backsplash height|backsplash;18
Standard brick length|brick;8
Cinder block length|cinder block|concrete block;16
Width of a 2x4 (actual)|2x4|two by four|2 by 4;3.5
Carpet roll width|carpet roll|carpet;144
Queen bed width|queen bed|queen mattress|queen;60
King bed width|king bed|king mattress|king;76
Twin bed width|twin bed|twin mattress|twin;38
Full bed width|full bed|double bed|full mattress|full;54
Crib mattress width|crib|crib mattress;28
California king width|california king|cal king;72
Refrigerator width|refrigerator|fridge|fridge width;36
Washing machine width|washer|washing machine|dryer;27
Toilet rough-in (wall to drain)|toilet rough in|rough in|toilet;12
Hallway width|hallway|hall;36
Stair tread depth|stair tread|tread;10
Stair riser height|stair riser|riser|step height|stair height;7.5
Double kitchen sink width|kitchen sink|sink;33
Closet rod height|closet rod;66
Mailbox height|mailbox;42
Deck board width (actual)|deck board;5.5
Paint roller width|paint roller|roller;9
""", MIX)
for _t in (40, 60, 100, 20, 10):
    closest(f'Name a standard measurement around the house (like the 16 inches between wall studs) closest to {_t} inches', MIX, 'k-house', 'house', _t, f'{_t} inches', HSE,
            lambda v: ('%.1f' % v).rstrip('0').rstrip('.') + ' in', 'ratio', 3)
TAX = numlist('taxnum', """
401(k)|401k;401
W-2|w2;2
1099|form 1099|ten ninety nine;1099
Form 1040|1040|ten forty;1040
W-4|w4;4
529 plan|529|529 college savings;529
W-9|w9;9
Chapter 11 bankruptcy|chapter 11;11
Chapter 7 bankruptcy|chapter 7;7
Chapter 13 bankruptcy|chapter 13;13
Title IX|title 9|title ix;9
Section 8 housing|section 8;8
501(c)(3)|501c3|501 c 3;501
403(b)|403b;403
30-year mortgage|30 year fixed|thirty year mortgage|30 year mortgage;30
15-year mortgage|15 year fixed|15 year mortgage;15
I-9|i9;9
K-1|k1|schedule k 1;1
1031 exchange|1031|like kind exchange;1031
Form 1098|1098;1098
457 plan|457|457b;457
Title VII|title 7|title vii;7
Rule of 72|rule of 72;72
The 4% rule|4 percent rule|four percent rule;4
Section 230|230;230
Section 179 deduction|section 179|179;179
Section 121 home sale exclusion|section 121|121;121
203(k) loan|203k|203k loan|fha 203k;203
SBA 7(a) loan|sba 7a|7a loan;7
SBA 504 loan|sba 504|504 loan;504
HUD-1 settlement statement|hud 1|hud1;1
Form 1003 mortgage application|1003|ten oh three;1003
Form 990|990;990
Form 941|941;941
Form 1065|1065;1065
Form 1120|1120|1120s;1120
Form 4868 (tax extension)|4868|extension form;4868
DD-214|dd214|dd 214;214
10-K annual report|10k|10 k;10
10-Q|10q|10 q;10
8-K|8k;8
S-1 filing|s1|s 1;1
Series 7 license|series 7;7
Series 65 license|series 65;65
Series 63 license|series 63;63
""", MIX)
for _t, _s in ((500, '500'), (10, '10'), (1000, '1,000'), (100, '100'), (200, '200')):
    closest(f'Name a tax form, account, loan or law known by a number (like a 401(k)) closest to {_s}', MIX, 'k-taxnum', 'taxnum', _t, _s, TAX, lambda v: f'{int(v):,}', 'ratio', 4)
