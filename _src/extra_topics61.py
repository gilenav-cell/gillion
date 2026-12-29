# Batch 61 (27 Dec): Closest round 35, eight brand-new subjects. The number players see is the SECOND target.

TVN = _nl('tvnum', """
Beverly Hills, 90210|beverly hills 90210|90210;90210
The 4400|4400;4400
Mystery Science Theater 3000|mst3k|mystery science theater;3000
Space: 1999|space 1999;1999
1923;1923
1883;1883
9-1-1|911|9 1 1;911
Reno 911!|reno 911;911
227;227
Room 222;222
The 100|100;100
Brooklyn Nine-Nine|brooklyn 99|brooklyn nine nine;99
60 Minutes;60
Studio 60 on the Sunset Strip|studio 60;60
Car 54, Where Are You?|car 54;54
48 Hours;48
30 Rock;30
24;24
21 Jump Street;21
20/20|20 20|twenty twenty;20
19 Kids and Counting;19
13 Reasons Why|thirteen reasons why;13
Adam-12|adam 12;12
Eight Is Enough;8
Jon & Kate Plus 8|jon and kate plus 8|kate plus 8;8
7th Heaven|seventh heaven;7
Six Feet Under;6
Party of Five;5
Hawaii Five-0|hawaii five-o|hawaii five o|hawaii 5-0;5
Babylon 5;5
3rd Rock from the Sun|third rock from the sun|3rd rock;3
Three's Company|threes company;3
My Three Sons;3
Two and a Half Men|2 and a half men;2.5
2 Broke Girls|two broke girls;2
One Tree Hill;1
""", POP, ['A general word (name one show)|show|tv show|sitcom|a show'])
for _t in (5, 20, 100, 2, 1000):
    closest(f'Name a TV show with a number in its title, closest to {_t}', POP, 'k-tvnum', 'tvnum', _t, str(_t), TVN, lambda v: f'{v:,g}', 'ratio', 3)

MST = _nl('masters', """
Horton Smith (the first winner)|horton smith;1934
Gene Sarazen|sarazen;1935
Sam Snead|snead;1949,1952,1954
Ben Hogan|hogan;1951,1953
Arnold Palmer|palmer|arnie;1958,1960,1962,1964
Gary Player|player;1961,1974,1978
Jack Nicklaus|nicklaus|jack;1963,1965,1966,1972,1975,1986
Raymond Floyd|floyd;1976
Tom Watson|watson;1977,1981
Fuzzy Zoeller|zoeller;1979
Seve Ballesteros|seve|ballesteros;1980,1983
Ben Crenshaw|crenshaw;1984,1995
Bernhard Langer|langer;1985,1993
Larry Mize|mize;1987
Sandy Lyle|lyle;1988
Nick Faldo|faldo;1989,1990,1996
Ian Woosnam|woosnam;1991
Fred Couples|couples;1992
Jose Maria Olazabal|olazabal|josé maría olazábal;1994,1999
Tiger Woods|tiger|woods;1997,2001,2002,2005,2019
Mark O'Meara|mark omeara|omeara;1998
Vijay Singh|vijay|singh;2000
Mike Weir|weir;2003
Phil Mickelson|mickelson|phil|lefty;2004,2006,2010
Zach Johnson;2007
Trevor Immelman|immelman;2008
Angel Cabrera|cabrera|ángel cabrera;2009
Charl Schwartzel|schwartzel;2011
Bubba Watson|bubba;2012,2014
Adam Scott;2013
Jordan Spieth|spieth;2015
Danny Willett|willett;2016
Sergio Garcia|sergio|garcia;2017
Patrick Reed|reed;2018
Dustin Johnson|dj;2020
Hideki Matsuyama|matsuyama|hideki;2021
Scottie Scheffler|scheffler|scottie;2022,2024
Jon Rahm|rahm;2023
Rory McIlroy|rory|mcilroy;2025
""", SP, ['A general word (name one golfer)|golfer|a golfer|champion', 'Never won the Masters|greg norman|norman|brooks koepka|koepka|justin thomas|rickie fowler|fowler|john daly|daly|ernie els|els|lee trevino|trevino|xander schauffele|bryson dechambeau|bryson|collin morikawa|happy gilmore|payne stewart|johnny miller'])
for _t in (2000, 1990, 1965, 2015, 1978):
    closest(f'Name a golfer who won the Masters closest to {_t}', SP, 'k-masters', 'masters', _t, str(_t), MST, lambda v: str(int(v)), 'abs', 25)

CHR = _nl('chromosomes', """
An adder's-tongue fern (the most of any living thing)|adders tongue fern|fern;1260
A king crab|king crab|crab;208
A crayfish|crayfish|crawfish;200
A goldfish|goldfish|carp;100
A hedgehog|hedgehog;90
A pigeon|pigeon;80
A turkey|turkey;80
A duck|duck;80
A dog|dog|wolf|coyote;78
A chicken|chicken;78
A horse|horse;64
A mule (one from each parent's odd set)|mule;63
A donkey|donkey;62
A cow|cow|cattle;60
A goat|goat;60
An elephant|elephant;56
A sheep|sheep;54
A pineapple|pineapple;50
A chimpanzee|chimpanzee|chimp|gorilla|orangutan|ape;48
A potato|potato;48
A human|human|person|people|man|woman|me;46
A rabbit|rabbit|bunny;44
A dolphin|dolphin;44
A rat|rat;42
Wheat|wheat;42
A mouse|mouse;40
A cat|cat|lion|tiger;38
A pig|pig;38
A banana|banana;33
A honeybee (a female)|bee|honeybee;32
Yeast|yeast;32
A frog|frog;26
A tomato|tomato;24
Rice|rice;24
Corn|corn|maize;20
A kangaroo|kangaroo;16
A pea plant (Mendel's peas)|pea|peas|pea plant;14
A fruit fly|fruit fly|fly;8
A jack jumper ant (the fewest possible)|jack jumper ant|ant;2
""", SCI, ['A general word (name one living thing)|animal|plant|chromosome|dna|cell', 'Which kind? The count differs from species to species|monkey|fish|bird|snake|whale|bear|bug|insect|tree|flower|worm|spider'])
for _t in (60, 40, 20, 80, 8):
    closest(f'Name an animal or plant with closest to {_t} chromosomes in each cell', SCI, 'k-chromosomes', 'chromosomes', _t, f'{_t} chromosomes', CHR, lambda v: f'{int(v):,} chromosomes', 'ratio', 3)

DOC = _nl('docyear', """
The Edict of Milan|edict of milan;313
The Domesday Book|domesday book;1086
Magna Carta|the magna carta;1215
The Gutenberg Bible|gutenberg bible;1455
The Treaty of Tordesillas|treaty of tordesillas;1494
Martin Luther's 95 Theses|95 theses|ninety-five theses|ninety five theses;1517
The Mayflower Compact|mayflower compact;1620
The Peace of Westphalia|peace of westphalia|treaty of westphalia;1648
The Stamp Act|stamp act;1765
The Declaration of Independence|declaration of independence|declaration;1776
Common Sense (Thomas Paine)|common sense;1776
The Treaty of Paris (ending the Revolution)|treaty of paris;1783
The US Constitution|constitution|us constitution;1787
The Federalist Papers|federalist papers;1788
The Bill of Rights|bill of rights;1791
The Louisiana Purchase|louisiana purchase;1803
Marbury v. Madison|marbury v madison|marbury vs madison;1803
The Missouri Compromise|missouri compromise;1820
The Monroe Doctrine|monroe doctrine;1823
The Communist Manifesto|communist manifesto;1848
The Kansas-Nebraska Act|kansas nebraska act;1854
The Dred Scott decision|dred scott;1857
The Homestead Act|homestead act;1862
The Emancipation Proclamation|emancipation proclamation;1863
The Gettysburg Address|gettysburg address;1863
The Sherman Antitrust Act|sherman antitrust act|sherman act;1890
Plessy v. Ferguson|plessy v ferguson|plessy vs ferguson|plessy;1896
The Balfour Declaration|balfour declaration;1917
The Treaty of Versailles|treaty of versailles|versailles;1919
The Social Security Act|social security act|social security;1935
The GI Bill|gi bill;1944
The UN Charter|un charter|united nations charter;1945
The Truman Doctrine|truman doctrine;1947
The Marshall Plan|marshall plan;1948
The Geneva Conventions|geneva conventions|geneva convention;1949
Brown v. Board of Education|brown v board|brown vs board of education|brown v board of education;1954
The Civil Rights Act|civil rights act;1964
The Voting Rights Act|voting rights act;1965
Miranda v. Arizona|miranda|miranda v arizona|miranda rights;1966
Title IX|title ix|title 9|title nine;1972
Roe v. Wade|roe v wade|roe vs wade;1973
The Endangered Species Act|endangered species act;1973
The Camp David Accords|camp david accords|camp david;1978
The Americans with Disabilities Act|ada|americans with disabilities act;1990
The Maastricht Treaty|maastricht treaty|maastricht;1992
NAFTA|north american free trade agreement;1994
The Kyoto Protocol|kyoto protocol|kyoto;1997
The Good Friday Agreement|good friday agreement;1998
The Patriot Act|patriot act;2001
The Affordable Care Act|affordable care act|obamacare|aca;2010
Dodd-Frank|dodd frank;2010
The Paris Agreement|paris agreement|paris climate agreement|paris accords;2015
""", 'History', ['A general word (name one document, law or ruling)|law|document|treaty|act|court case|a law'])
for _t in (1800, 1950, 1990, 1500, 1900):
    closest(f'Name a famous document, treaty, law or court ruling from closest to {_t}', 'History', 'k-docyear', 'docyear', _t, str(_t), DOC, lambda v: str(int(v)), 'abs', 60)

WIN = _nl('towin', """
Farkle;10000
Canasta;5000
Spades;500
Rummy 500|rummy;500
Uno (by the official rules)|uno;500
Darts (a game of 501)|darts;501
Pinochle;150
Cribbage;121
Gin rummy|gin;100
Shuffleboard;75
Volleyball (a normal set)|volleyball;25
Blackjack|21;21
Cornhole;21
Badminton;21
Horseshoes;21
Spikeball;21
Racquetball;15
Ultimate Frisbee|ultimate|ultimate frisbee;15
Fencing (a knockout bout)|fencing;15
Bocce;12
Table tennis|ping pong|ping-pong;11
Pickleball;11
Squash;11
Euchre;10
Beer pong (cups to clear)|beer pong;10
Air hockey;7
A tennis tiebreak|tiebreak|tie break|tennis tiebreak;7
A tennis set (games)|tennis set|tennis|set;6
Foosball;5
H-O-R-S-E (letters to lose)|horse;5
A tennis game (points)|tennis game;4
Tic-tac-toe (in a row)|tic tac toe|tic-tac-toe;3
Rock paper scissors (best of three)|rock paper scissors;2
""", SP, ['A general word (name one game)|game|sport|card game|a game', 'Played to a clock or a finish, not to a set score|football|basketball|soccer|hockey|baseball|golf|chess|monopoly|poker|bowling|boxing|scrabble'])
for _t in (21, 15, 100, 5, 500):
    closest(f'Name a game or sport that is played until someone reaches closest to {_t} points', SP, 'k-towin', 'towin', _t, f'{_t} points', WIN, lambda v: f'{int(v):,} to win', 'ratio', 3)

NTO = _nl('natojoin', """
The United States|usa|us|america|united states;1949
The United Kingdom|uk|united kingdom|britain|england|great britain;1949
Canada;1949
France;1949
Italy;1949
Belgium;1949
The Netherlands|netherlands|holland;1949
Luxembourg;1949
Denmark;1949
Norway;1949
Iceland;1949
Portugal;1949
Greece;1952
Turkey|turkiye;1952
Germany (as West Germany)|germany|west germany;1955
Spain;1982
Poland;1999
Czechia|czech republic|czech;1999
Hungary;1999
Bulgaria;2004
Estonia;2004
Latvia;2004
Lithuania;2004
Romania;2004
Slovakia;2004
Slovenia;2004
Albania;2009
Croatia;2009
Montenegro;2017
North Macedonia|macedonia;2020
Finland;2023
Sweden;2024
""", GEO, ['A general word (name one country)|country|a country|nato', 'Not a NATO member|russia|ukraine|switzerland|austria|ireland|japan|australia|mexico|china|israel|serbia|south korea|new zealand|india|brazil'])
for _t in (1950, 2000, 2022, 1980, 2010):
    closest(f'Name a country that joined NATO closest to {_t}', GEO, 'k-natojoin', 'natojoin', _t, str(_t), NTO, lambda v: str(int(v)), 'abs', 30)

TNY = _nl('tonys', """
The Producers|producers;12
Hamilton;11
Billy Elliot;10
Hello, Dolly!|hello dolly;10
South Pacific;10
Moulin Rouge!|moulin rouge;10
The Band's Visit|bands visit;10
The King and I|king and i;5
The Music Man|music man;5
Pippin;5
Nine;5
Titanic (the musical)|titanic;5
Company;6
Dreamgirls;6
La Cage aux Folles|la cage;6
City of Angels;6
The Wiz|wiz;7
Big River;7
Memphis;4
Ragtime;4
MJ the Musical|mj;4
A Gentleman's Guide to Love and Murder|gentlemans guide|a gentleman's guide;4
Bye Bye Birdie;4
Newsies;2
Six;2
A Strange Loop|strange loop;2
The Book of Mormon|book of mormon;9
Fiddler on the Roof|fiddler;9
A Chorus Line|chorus line;9
Les Miserables|les mis|les misérables;8
Hadestown;8
Hairspray;8
Cabaret;8
Sweeney Todd;8
Spring Awakening;8
Once;8
The Phantom of the Opera|phantom of the opera|phantom;7
Cats;7
Annie;7
Evita;7
Sunset Boulevard;7
The Lion King|lion king;6
Dear Evan Hansen;6
Kinky Boots;6
My Fair Lady;6
Thoroughly Modern Millie;6
Maybe Happy Ending;6
The Sound of Music|sound of music;5
Guys and Dolls;5
Fun Home;5
Kimberly Akimbo;5
Rent;4
Jersey Boys;4
In the Heights;4
The Outsiders|outsiders;4
Wicked;3
Avenue Q;3
Spamalot;3
Into the Woods;3
Miss Saigon;3
West Side Story;2
Come From Away;1
Aladdin;1
Mamma Mia! (none)|mamma mia;0.01
Chicago (the 1975 original won none)|chicago;0.01
Grease (none)|grease;0.01
Jesus Christ Superstar (none)|jesus christ superstar;0.01
Beetlejuice (none)|beetlejuice;0.01
Mean Girls (none)|mean girls;0.01
Frozen (none)|frozen;0.01
""", POP, ['A general word (name one musical)|musical|broadway|show|play'])
for _t in (5, 8, 11, 3, 1):
    closest(f'Name a Broadway musical whose original production won closest to {_t} Tony Awards', POP, 'k-tonys', 'tonys', _t, f'{_t} Tonys', TNY, lambda v: 'no Tonys' if v < 1 else ('1 Tony' if v == 1 else f'{int(v)} Tonys'), 'abs', 6)

VER = _nl('versions', """
The first Windows|first windows|windows 1|original windows;1985
Windows 3.1;1992
Windows 95;1995
Windows 98;1998
Windows XP|xp;2001
Mac OS X (the first one)|mac os x|os x;2001
Windows Vista|vista;2007
The first iPhone|first iphone|original iphone|iphone 1|iphone;2007
iPhone 3G;2008
Android 1.0|android|first android;2008
Windows 7;2009
iPhone 4;2010
The first iPad|ipad|first ipad;2010
iPhone 4S|iphone 4s;2011
iPhone 5;2012
Windows 8;2012
iPhone 6;2014
Windows 10;2015
The first Apple Watch|apple watch;2015
iPhone 7;2016
iPhone X|iphone 10|iphone 8;2017
iPhone 11;2019
iPhone 12;2020
iPhone 13;2021
Windows 11;2021
iPhone 14;2022
iPhone 15;2023
iPhone 16;2024
iPhone 17;2025
""", 'Tech', ['A general word (name one version)|phone|computer|windows|apple|microsoft|update'])
for _t in (2000, 2012, 2020, 1990, 2024):
    closest(f'Name a version of the iPhone, Windows or another big-name gadget or system that came out closest to {_t}', 'Tech', 'k-versions', 'versions', _t, str(_t), VER, lambda v: str(int(v)), 'abs', 12)
