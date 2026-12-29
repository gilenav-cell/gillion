# Batch 51 (27 Dec): eight brand-new Closest subjects for the old repeat slots (row r=3). The number players see is the SECOND target.

FLS = _nl('flagstars', """
United States|usa|us|america|american flag|stars and stripes|united states;50
Oregon (33, it was the 33rd state);33
Arkansas;29
Brazil;27
Missouri;24
Mississippi (the 2020 flag);20
Indiana;19
Ohio;17
Cook Islands;15
The Star-Spangled Banner flag of 1814|star spangled banner|fort mchenry flag;15
The Betsy Ross flag|betsy ross|original american flag|first american flag;13
Rhode Island;13
Georgia (the state)|georgia;13
The European Union|eu|european union|europe;12
Uzbekistan;12
Cape Verde|cabo verde;10
Dominica;10
Tuvalu;9
Bosnia and Herzegovina (seven whole stars and two halves)|bosnia|bosnia and herzegovina;9
Venezuela;8
Alaska (the Big Dipper and the North Star);8
Tajikistan;7
Grenada;7
Australia;6
Kosovo;6
Equatorial Guinea;6
China;5
Singapore;5
Honduras;5
Samoa;5
Papua New Guinea;5
Solomon Islands;5
New Zealand;4
Micronesia;4
Comoros;4
Chicago;4
The Philippines|philippines;3
Syria;3
Tennessee;3
Washington, D.C.|washington dc|dc|district of columbia;3
Slovenia;3
Burundi;3
Panama;2
Saint Kitts and Nevis|st kitts|saint kitts|st kitts and nevis;2
Sao Tome and Principe|sao tome|são tomé and príncipe;2
Texas (the Lone Star State)|texas;1
Chile;1
Cuba;1
Puerto Rico;1
Vietnam;1
Turkey|turkiye;1
Pakistan;1
Israel (the Star of David)|israel;1
Ghana;1
Somalia;1
Morocco;1
North Korea;1
South Korea (no stars)|south korea|korea;0.5
Russia (no stars)|russia;0.5
India (no stars)|india;0.5
Liberia;1
Senegal;1
Cameroon;1
Jordan;1
Myanmar|burma;1
California (one star and a bear)|california;1
Arizona;1
North Carolina;1
Nevada;1
The Soviet Union|soviet union|ussr;1
Canada (a maple leaf, no stars)|canada;0.5
Japan (a sun disc, no stars)|japan;0.5
The United Kingdom (no stars)|uk|united kingdom|britain|england|union jack|great britain;0.5
Mexico (no stars)|mexico;0.5
France (no stars)|france;0.5
Italy (no stars)|italy;0.5
Germany (no stars)|germany;0.5
Virginia (no stars)|virginia;0.5
""", GEO, ['A general word (name whose flag it is)|flag|a flag|stars|star|country|state', 'No dependable star count for that one|confederate flag|pirate flag|jolly roger'])
for _t in (10, 5, 25, 3, 50):
    closest(f'Name a flag with closest to {_t} stars on it (a country, a state or any famous flag)', GEO, 'k-flagstars', 'flagstars', _t, f'{_t} stars', FLS,
            lambda v: 'no stars' if v < 1 else ('1 star' if v == 1 else f'{int(v)} stars'), 'ratio', 3)

TDP = _nl('tdpasses', """
Tom Brady|brady;649
Drew Brees|brees;571
Peyton Manning|peyton|manning;539
Brett Favre|favre;508
Dan Marino|marino;420
Ben Roethlisberger|roethlisberger|big ben;418
Matt Ryan;381
Eli Manning|eli;366
Fran Tarkenton|tarkenton;342
John Elway|elway;300
Carson Palmer|palmer;294
Warren Moon|moon;291
Johnny Unitas|unitas;290
Vinny Testaverde|testaverde;275
Joe Montana|montana;273
Dave Krieg|krieg;261
Sonny Jurgensen|jurgensen;255
Dan Fouts|fouts;254
Drew Bledsoe|bledsoe;251
Tony Romo|romo;248
Boomer Esiason|esiason|boomer;247
Len Dawson|dawson;239
Jim Kelly|kelly;237
Donovan McNabb|mcnabb;234
Steve Young|young;232
Jay Cutler|cutler;227
Terry Bradshaw|bradshaw;212
Matt Hasselbeck|hasselbeck;212
Kurt Warner|warner;208
Randall Cunningham|cunningham;207
Phil Simms|simms;199
Cam Newton|newton;194
Ken Stabler|stabler;194
Bob Griese|griese;192
Sammy Baugh|baugh;187
Alex Smith;199
Steve McNair|mcnair;174
Joe Namath|namath|broadway joe;173
Andrew Luck|luck;171
Troy Aikman|aikman;165
Joe Theismann|theismann;160
Roger Staubach|staubach;153
Bart Starr|starr;152
Jim McMahon|mcmahon;100
Michael Vick|vick;133
Doug Flutie (in the NFL)|flutie|doug flutie;86
Nick Foles|foles;82
Mark Sanchez|sanchez;86
Colin Kaepernick|kaepernick;72
Robert Griffin III|rg3|robert griffin|rgiii;43
Johnny Manziel|manziel|johnny football;7
Jeff Garcia;161
Jeff George;154
Brian Sipe|sipe;154
Trent Green;162
Steve Bartkowski|bartkowski;156
Danny White;155
Billy Kilmer|kilmer;152
Tommy Kramer;159
Daryle Lamonica|lamonica;164
Earl Morrall|morrall;161
Ken Anderson;197
Jim Everett|everett;203
Kerry Collins;208
Ron Jaworski|jaws|jaworski;179
Jon Kitna|kitna;169
Chris Chandler;170
Jim Harbaugh;129
Bernie Kosar|kosar;124
Jake Delhomme|delhomme;126
Marc Bulger|bulger;122
Matt Schaub|schaub;136
Neil Lomax|lomax;136
Bobby Hebert|hebert;135
Lynn Dickey;141
Bobby Layne|layne;196
Norm Van Brocklin|van brocklin;173
Jim Hart;209
John Hadl|hadl;244
John Brodie|brodie;214
Roman Gabriel;201
Craig Morton;183
Steve Grogan|grogan;182
Steve DeBerg|deberg;196
Joe Ferguson;196
Mark Rypien|rypien;115
Bert Jones;124
Neil O'Donnell|neil odonnell;120
Aaron Brooks;123
Tim Tebow|tebow;17
JaMarcus Russell|jamarcus russell;18
Ryan Leaf|leaf;14
Brock Osweiler|osweiler;37
Ryan Fitzpatrick|fitzpatrick|fitzmagic;223
Chad Pennington|pennington;102
Jake Plummer|plummer;161
Daunte Culpepper|culpepper;149
Trent Dilfer|dilfer;113
Brad Johnson;166
Rich Gannon|gannon;180
Mark Brunell|brunell;184
Doug Williams;100
Archie Manning|archie;125
Jim Plunkett|plunkett;164
Y.A. Tittle|ya tittle|tittle;242
Otto Graham (NFL seasons only)|otto graham;88
""", SP, ['A general word (name one quarterback)|quarterback|qb|a quarterback',
          'Still playing in 2025 (retired quarterbacks only)|patrick mahomes|mahomes|aaron rodgers|rodgers|josh allen|lamar jackson|lamar|joe burrow|burrow|matthew stafford|stafford|russell wilson|dak prescott|dak|jalen hurts|hurts|kirk cousins|cousins|joe flacco|flacco|philip rivers|rivers|justin herbert|baker mayfield|jared goff|goff|derek carr|carr|geno smith|daniel jones|tua|tua tagovailoa|jayden daniels|caleb williams|cj stroud|brock purdy|purdy|trevor lawrence|kyler murray|sam darnold|jameis winston|andy dalton|jimmy garoppolo',
          'Not a quarterback|jerry rice|emmitt smith|barry sanders|walter payton|randy moss|lawrence taylor|deion sanders|bo jackson|travis kelce|rob gronkowski|gronk|oj simpson'])
for _t in (400, 250, 150, 500, 50):
    closest(f'Name a retired NFL quarterback who threw closest to {_t} touchdown passes in his career (regular season)', SP, 'k-tdpasses', 'tdpasses', _t, f'{_t} touchdown passes', TDP,
            lambda v: f'{int(v)} touchdown passes', 'ratio', 3)

GRM = _nl('grammys', """
Beyonce|beyoncé|queen b;35
Georg Solti (the conductor)|georg solti|solti;31
Quincy Jones;28
Alison Krauss;27
Chick Corea;27
John Williams (the film composer)|john williams;26
Stevie Wonder|stevie;25
Jay-Z|jay z|jayz;25
Kanye West|kanye|ye;24
U2;22
Kendrick Lamar|kendrick;22
Vince Gill;22
Bruce Springsteen|springsteen|the boss;20
Pat Metheny;20
Paul McCartney|mccartney;18
Aretha Franklin|aretha;18
Tony Bennett;18
Ray Charles;17
Eric Clapton|clapton;17
Sting;17
Alicia Keys;16
Adele;16
Bruno Mars;16
Paul Simon;16
Eminem;15
Foo Fighters|dave grohl;15
Taylor Swift|swift|taylor;14
Lady Gaga|gaga;14
Michael Jackson|mj;13
Pharrell Williams|pharrell;13
Ella Fitzgerald;13
Johnny Cash;13
John Legend;12
Willie Nelson;12
Frank Sinatra|sinatra;11
Chris Stapleton;11
Dolly Parton|dolly;10
Bob Dylan|dylan;10
Metallica;10
Justin Timberlake;10
Santana|carlos santana;10
Norah Jones;10
Billie Eilish|billie;9
Rihanna;9
Usher;8
Carrie Underwood;8
The Beatles|beatles;7
Madonna;7
Prince;7
Coldplay;7
Whitney Houston|whitney;6
The Eagles|eagles;6
Drake;5
Mariah Carey|mariah;5
Celine Dion|céline dion;5
SZA;5
Ed Sheeran;4
The Rolling Stones|rolling stones|stones;4
Lizzo;4
Shakira;4
Elvis Presley (all three for gospel recordings)|elvis|elvis presley;3
Harry Styles;3
Olivia Rodrigo;3
Dua Lipa;3
Justin Bieber|bieber;2
Fleetwood Mac;2
Sabrina Carpenter;2
Led Zeppelin;1
Nirvana;1
Cardi B;1
Chappell Roan;1
Katy Perry (13 nominations, no wins)|katy perry;0.5
Snoop Dogg (no wins)|snoop dogg|snoop;0.5
Nicki Minaj (no wins)|nicki minaj|nicki;0.5
Queen (no competitive wins)|queen;0.5
Tupac (no wins)|tupac|2pac;0.5
Bob Marley (none in his lifetime)|bob marley;0.5
Jimi Hendrix (none in his lifetime)|jimi hendrix|hendrix;0.5
Diana Ross (no competitive wins)|diana ross;0.5
ABBA (no wins)|abba;0.5
Journey (no wins)|journey;0.5
""", POP, ['A general word (name one artist)|singer|band|rapper|artist|musician|grammy'])
for _t in (10, 20, 5, 30, 1):
    closest(f'Name a musician or group with closest to {_t} Grammy wins (through the 2025 ceremony)', POP, 'k-grammys', 'grammys', _t, f'{_t} Grammys', GRM,
            lambda v: 'no Grammy wins' if v < 1 else ('1 Grammy' if v == 1 else f'{int(v)} Grammys'), 'ratio', 3)

LEG = _nl('legs', """
A millipede (the record is 1,306, most have a few hundred)|millipede;300,1306
A house centipede (30, other centipedes up to 354)|centipede|house centipede;30,100,354
A velvet worm|velvet worm;30
A caterpillar (6 true legs and 10 prolegs)|caterpillar;16
A pill bug (roly-poly)|pill bug|roly poly|rolly polly|woodlouse|pillbug|roly-poly|potato bug;14
A giant isopod|isopod|giant isopod;14
A barnacle (12 feathery feeding legs)|barnacle;12
A crab|crab|crabs|king crab|blue crab;10
A lobster|lobster;10
A shrimp|shrimp|prawn;10
A crayfish|crayfish|crawfish|crawdad;10
A squid (8 arms and 2 tentacles)|squid;10
A horseshoe crab|horseshoe crab;10
A spider|spider|tarantula|black widow;8
An octopus (8 arms)|octopus;8
A scorpion|scorpion;8
A tick|tick;8
A daddy longlegs|daddy longlegs|daddy long legs|harvestman;8
A tardigrade (water bear)|tardigrade|water bear;8
Sleipnir, Odin's horse|sleipnir|odins horse;8
An ant|ant|ants;6
A bee|bee|wasp|hornet|bumblebee;6
A butterfly|butterfly|moth;6
A beetle|beetle|ladybug|cockroach|roach;6
A fly|fly|mosquito|housefly;6
A grasshopper|grasshopper|cricket|praying mantis|mantis;6
An insect|insect|bug;6
A starfish (5 arms)|starfish|sea star;5
A dog|dog|puppy;4
A cat|cat|kitten;4
A horse|horse|pony;4
A cow|cow;4
An elephant|elephant;4
A table|table;4
A chair|chair;4
A lizard|lizard|gecko|iguana;4
A frog|frog|toad;4
A turtle|turtle|tortoise;4
A relay race (4 legs)|relay|relay race;4
A tripod|tripod;3
A three-legged stool|stool|three legged stool|milking stool;3
A triathlon (3 legs)|triathlon;3
A grand piano|piano|grand piano;3
A person|human|person|man|woman|people|me;2
A bird|bird|chicken|eagle|ostrich|penguin|duck|flamingo;2
A kangaroo|kangaroo;2
A T. rex|t rex|t-rex|tyrannosaurus;2
A pair of pants|pants|jeans|trousers;2
A snail (one foot)|snail|slug;1
A clam (one foot)|clam;1
A pogo stick|pogo stick;1
A snake (none)|snake|python|cobra;0.4
A fish (none)|fish|shark;0.4
A worm (none)|worm|earthworm;0.4
A whale (none)|whale|dolphin;0.4
""", SCI, ['A general word (name one creature or thing)|animal|legs|leg|creature|furniture'])
for _t in (8, 10, 4, 100, 30):
    closest(f'Name an animal or thing with closest to {_t} legs', SCI, 'k-legs', 'legs', _t, f'{_t} legs', LEG,
            lambda v: 'no legs' if v < 1 else ('1 foot' if v == 1 else f'{int(v):,} legs'), 'ratio', 3)

EPS = _nl('episodes', """
General Hospital;15000
Days of Our Lives;15000
Jeopardy! (the Trebek-era run on)|jeopardy;9500
Wheel of Fortune;8000
Sesame Street;4700
Pokemon|pokémon;1300
One Piece;1150
Saturday Night Live|snl;990
Mister Rogers' Neighborhood|mister rogers|mr rogers;895
Doctor Who|dr who;890
The Simpsons|simpsons;790
Gunsmoke;635
Lassie;591
Law & Order: SVU|svu|law and order svu;575
Law & Order (the original)|law and order|law & order;520
NCIS;480
Grey's Anatomy|greys anatomy;450
Family Guy;440
Bonanza;431
Dallas;357
Criminal Minds;340
CSI;337
ER;331
South Park;330
Supernatural;327
SpongeBob SquarePants|spongebob;320
The Big Bang Theory|big bang theory;279
Cheers;275
Frasier (the original)|frasier;264
Two and a Half Men;262
King of the Hill;269
M*A*S*H|mash;256
Happy Days;255
Modern Family;250
Bones;246
Friends;236
The X-Files|x files|x-files;218
How I Met Your Mother|himym;208
The Office (US)|the office|office;201
24;204
Full House;192
Scrubs;182
Seinfeld;180
I Love Lucy;180
The Golden Girls|golden girls;180
Star Trek: The Next Generation|star trek tng|next generation|tng;178
House;177
The Walking Dead|walking dead;177
The Twilight Zone (the original)|twilight zone;156
The West Wing|west wing;154
Gilmore Girls;153
Bluey;154
The Fresh Prince of Bel-Air|fresh prince;148
Buffy the Vampire Slayer|buffy;144
Parks and Recreation|parks and rec;125
Lost;121
Curb Your Enthusiasm|curb;120
The Brady Bunch|brady bunch;117
Gilligan's Island|gilligans island;98
Dexter (the original)|dexter;96
Sex and the City;94
Mad Men;92
The Sopranos|sopranos;86
Saved by the Bell;86
Arrested Development;84
Schitt's Creek|schitts creek;80
Star Trek (the original series)|star trek;79
Game of Thrones|got;73
Better Call Saul;63
Breaking Bad;62
The Wire|wire;60
The Crown|crown;60
Yellowstone;53
Downton Abbey;52
Ozark;44
Stranger Things;42
Succession;39
Ted Lasso;34
The Mandalorian|mandalorian;24
Squid Game;22
Freaks and Geeks;18
Wednesday;16
Firefly;14
The Office (UK)|the office uk|office uk;14
Sherlock;13
Fawlty Towers;12
Fleabag;12
Band of Brothers;10
Chernobyl;5
""", POP, ['A general word (name one show)|show|tv show|sitcom|soap opera|cartoon|a show'])
for _t in (100, 200, 50, 500, 12):
    closest(f'Name a TV show with closest to {_t} episodes (as of the end of 2025)', POP, 'k-episodes', 'episodes', _t, f'{_t} episodes', EPS,
            lambda v: f'about {int(v):,} episodes', 'ratio', 3)

BIB = _nl('biblechapters', """
Psalms|psalm;150
Isaiah;66
Jeremiah;52
Genesis;50
Ezekiel;48
Job;42
Exodus;40
Numbers;36
2 Chronicles|second chronicles|2nd chronicles|chronicles;36
Deuteronomy;34
Proverbs;31
1 Samuel|first samuel|1st samuel|samuel;31
1 Chronicles|first chronicles|1st chronicles;29
Matthew;28
Acts;28
Leviticus;27
2 Kings|second kings|2nd kings;25
Luke;24
Joshua;24
2 Samuel|second samuel|2nd samuel;24
Revelation|revelations;22
1 Kings|first kings|1st kings|kings;22
John (the Gospel)|john|gospel of john;21
Judges;21
Mark;16
Romans;16
1 Corinthians|first corinthians|1st corinthians|corinthians;16
Hosea;14
Zechariah;14
2 Corinthians|second corinthians|2nd corinthians;13
Hebrews;13
Nehemiah;13
Daniel;12
Ecclesiastes;12
Esther;10
Ezra;10
Amos;9
Song of Solomon|song of songs;8
Micah;7
Galatians;6
Ephesians;6
1 Timothy|first timothy|timothy;6
Lamentations;5
James;5
1 Peter|first peter|peter;5
1 John|first john;5
1 Thessalonians|first thessalonians|thessalonians;5
Ruth;4
Jonah;4
Philippians;4
Colossians;4
Malachi;4
2 Timothy|second timothy;4
Titus;3
Joel;3
Nahum;3
Habakkuk;3
Zephaniah;3
2 Peter|second peter;3
2 Thessalonians|second thessalonians;3
Haggai;2
Obadiah;1
Philemon;1
Jude;1
2 John|second john;1
3 John|third john;1
""", 'Books', ['A general word (name one book)|bible|old testament|new testament|gospel|torah|book',
               'Not one of the 66 books in most Bibles|maccabees|tobit|judith|enoch|book of mormon|quran|koran|talmud|moses|jesus|noah|adam|paul|david|abraham'])
for _t in (50, 30, 15, 5, 100):
    closest(f'Name a book of the Bible with closest to {_t} chapters', 'Books', 'k-biblechapters', 'biblechapters', _t, f'{_t} chapters', BIB,
            lambda v: '1 chapter' if v == 1 else f'{int(v)} chapters', 'ratio', 3)

ALF = _nl('alphabets', """
Khmer (Cambodian, the longest alphabet)|khmer|cambodian;74
Cherokee (a syllabary)|cherokee;85
Hindi (Devanagari)|hindi|devanagari|sanskrit;47
Japanese hiragana (or katakana)|japanese|hiragana|katakana;46
Slovak;46
Thai (44 consonants)|thai;44
Hungarian;44
Czech;42
Armenian;39
Albanian;36
Russian|cyrillic;33
Ukrainian;33
Georgian;33
Latvian;33
Polish;32
Persian (Farsi)|persian|farsi;32
Icelandic;32
Lithuanian;32
Romanian;31
Serbian;30
Bulgarian;30
Croatian;30
Maltese;30
Turkish;29
Swedish;29
Norwegian;29
Danish;29
Finnish;29
Vietnamese;29
Welsh;29
Arabic;28
Esperanto;28
Tagalog (Filipino)|tagalog|filipino;28
Spanish;27
English;26
French;26
German (30 if you count the umlauts and the sharp s)|german;26,30
Portuguese;26
Dutch;26
Morse code (letters)|morse code|morse;26
Greek;24
Korean (hangul)|korean|hangul;24
Runes (the Elder Futhark)|runes|elder futhark|viking runes|norse;24
Latin (classical)|latin;23
Hebrew|yiddish;22
Italian;21
Irish (traditional)|irish|gaelic;18
Hawaiian;13
Rotokas (Papua New Guinea, the shortest)|rotokas;12
""", 'Words', ['No alphabet: it is written with thousands of characters|chinese|mandarin|cantonese|kanji',
               'A general word (name one language or script)|language|alphabet|letters|abc', 'Not an alphabet with a settled letter count|klingon|sign language|braille|emoji|elvish'])
for _t in (40, 30, 22, 13, 50):
    closest(f'Name a language (or writing system) whose alphabet has closest to {_t} letters', 'Words', 'k-alphabets', 'alphabets', _t, f'{_t} letters', ALF,
            lambda v: f'{int(v)} letters', 'ratio', 2)

AIR = _nl('airports', """
Atlanta (Hartsfield-Jackson)|atlanta|atl|hartsfield;108
Dubai|dxb;92
Dallas/Fort Worth|dallas|dfw|dallas fort worth;88
Tokyo Haneda|tokyo|haneda;86
London Heathrow|london|heathrow;84
Denver|den;82
Istanbul;80
Chicago O'Hare|chicago|ohare|o'hare;80
Delhi|new delhi;78
Los Angeles (LAX)|los angeles|lax;77
Paris Charles de Gaulle|paris|charles de gaulle|cdg;70
Singapore Changi|singapore|changi;68
Amsterdam Schiphol|amsterdam|schiphol;67
New York JFK|jfk|new york|kennedy;63
Frankfurt;62
Charlotte|clt;59
Las Vegas|vegas;58
Orlando|mco;57
Miami|mia;56
Hong Kong;53
Phoenix;52
Seattle|seatac|sea-tac;52
San Francisco|sfo;52
Newark|ewr;49
Houston (Bush Intercontinental)|houston|iah;48
Toronto Pearson|toronto;47
Mexico City;45
Boston Logan|boston|logan;43
Sydney;41
Minneapolis-St. Paul|minneapolis|msp;37
Detroit|dtw;33
New York LaGuardia|laguardia|lga;33
Philadelphia|philly|phl;31
Cancun|cancún;30
Salt Lake City|salt lake;28
Baltimore (BWI)|baltimore|bwi;27
Washington Dulles|dulles|iad;27
Washington Reagan National|reagan|reagan national|dca|national;26
San Diego;25
Nashville|bna;24
Austin;22
Honolulu;21
Chicago Midway|midway;21
Raleigh-Durham|raleigh|rdu;15
New Orleans;13
Richmond (RIC)|richmond|ric;5
Anchorage;5
Norfolk|orf;4.7
Key West;1.4
Tampa;25
Portland (Oregon)|portland|pdx;17
St. Louis|st louis|saint louis;16
Pittsburgh;10
Cleveland;10
""", GEO, ['A general word (name one airport or its city)|airport|an airport|airline|plane', 'Which one? (Dulles, Reagan National or BWI)|washington|washington dc|dc'])
for _t in (80, 50, 25, 100, 5):
    closest(f'Name an airport that handles closest to {_t} million passengers a year (2024 figures)', GEO, 'k-airports', 'airports', _t, f'{_t} million passengers', AIR,
            lambda v: f'about {v:g} million passengers', 'ratio', 3)
