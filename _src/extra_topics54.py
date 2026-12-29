# Batch 54 (27 Dec): Closest round 28, eight brand-new subjects. The number players see is the SECOND target.

SHI = _nl('statehigh', """
Alaska (Denali)|alaska;20310
California (Mount Whitney)|california;14505
Colorado (Mount Elbert)|colorado;14440
Washington (Mount Rainier)|washington;14411
Wyoming;13804
Hawaii (Mauna Kea)|hawaii;13803
Utah;13528
New Mexico;13161
Nevada;13147
Montana;12807
Idaho;12662
Arizona;12633
Oregon (Mount Hood)|oregon;11249
Texas;8751
South Dakota;7244
North Carolina (Mount Mitchell)|north carolina;6684
Tennessee;6643
New Hampshire (Mount Washington)|new hampshire;6288
Virginia (Mount Rogers)|virginia;5729
Nebraska;5424
New York (Mount Marcy)|new york;5344
Maine (Katahdin)|maine;5269
Oklahoma;4973
West Virginia;4863
Georgia;4784
Vermont;4393
Kentucky;4145
Kansas;4039
South Carolina;3560
North Dakota;3506
Massachusetts;3489
Maryland;3360
Pennsylvania;3213
Arkansas;2753
Alabama;2413
Connecticut;2380
Minnesota;2301
Michigan;1979
Wisconsin;1951
New Jersey;1803
Missouri;1772
Iowa;1670
Ohio;1549
Indiana;1257
Illinois;1235
Rhode Island;812
Mississippi;806
Louisiana;535
Delaware;448
Florida (Britton Hill, the lowest high point)|florida;345
""", GEO, ['A general word (name one state)|state|a state|mountain'])
for _t, _s in ((12000, '12,000'), (5000, '5,000'), (2000, '2,000'), (500, '500'), (14000, '14,000')):
    closest(f'Name a US state whose highest point is closest to {_s} feet above sea level', GEO, 'k-statehigh', 'statehigh', _t, _s + ' feet', SHI, lambda v: f'{int(v):,} feet', 'ratio', 4)

NHG = _nl('nhlgoals', """
Wayne Gretzky|gretzky;894
Gordie Howe|howe;801
Jaromir Jagr|jagr|jaromír jágr;766
Brett Hull;741
Marcel Dionne|dionne;731
Phil Esposito|esposito;717
Mike Gartner|gartner;708
Mark Messier|messier;694
Steve Yzerman|yzerman;692
Mario Lemieux|lemieux;690
Teemu Selanne|selanne;684
Luc Robitaille|robitaille;668
Brendan Shanahan|shanahan;656
Joe Sakic|sakic;625
Jarome Iginla|iginla;625
Bobby Hull;610
Mike Bossy|bossy;573
Mats Sundin|sundin;564
Mike Modano|modano;561
Guy Lafleur|lafleur;560
Maurice "Rocket" Richard|maurice richard|rocket richard;544
Sergei Fedorov|fedorov;483
Pavel Bure|bure;437
Paul Kariya|kariya;402
Eric Lindros|lindros;372
Pavel Datsyuk|datsyuk;314
Bobby Orr|orr;270
Nicklas Lidstrom|lidstrom;264
Peter Forsberg|forsberg;249
Chris Chelios|chelios;185
""", SP, ['A general word (name one player)|hockey player|player|goalie', 'Still playing in 2025 (retired players only)|ovechkin|alex ovechkin|crosby|sidney crosby|mcdavid|connor mcdavid|malkin|stamkos|kane|patrick kane|matthews|auston matthews|draisaitl|mackinnon'])
for _t in (500, 600, 300, 750, 900):
    closest(f'Name a retired NHL player who scored closest to {_t} goals in his career (regular season)', SP, 'k-nhlgoals', 'nhlgoals', _t, f'{_t} goals', NHG, lambda v: f'{int(v)} goals', 'ratio', 2.5)

SYM = _nl('symphonies', """
Haydn|joseph haydn;104
Alan Hovhaness|hovhaness;67
Mozart|wolfgang amadeus mozart;41
Shostakovich;15
Philip Glass|glass;14
Beethoven|ludwig van beethoven;9
Schubert;9
Mahler;9
Dvorak|dvořák;9
Bruckner;9
Vaughan Williams|ralph vaughan williams;9
Sibelius;7
Prokofiev;7
Tchaikovsky;6
Mendelssohn;5
Brahms;4
Schumann;4
Berlioz;4
Charles Ives|ives;4
Rachmaninoff|rachmaninov;3
Copland|aaron copland;3
Bernstein|leonard bernstein;3
Saint-Saens|saint saens|saint-saëns;3
Rimsky-Korsakov|rimsky korsakov;3
Elgar;2
Liszt;2
Wagner;1
John Williams;1
Bach (none: he lived before the symphony)|bach|js bach;0.4
Chopin (none)|chopin;0.4
Debussy (none)|debussy;0.4
Vivaldi (none)|vivaldi;0.4
Hans Zimmer (film scores, no symphonies)|hans zimmer|zimmer;0.4
Handel (none)|handel;0.4
""", POP, ['A general word (name one composer)|composer|a composer|orchestra|symphony'])
for _t in (4, 9, 40, 1, 100):
    closest(f'Name a composer who wrote closest to {_t} symphonies (the numbered ones)', POP, 'k-symphonies', 'symphonies', _t, f'{_t} symphonies', SYM,
            lambda v: 'no symphonies' if v < 1 else ('1 symphony' if v == 1 else f'{int(v)} symphonies'), 'ratio', 3)

EYE = _nl('eyes', """
A chiton (about 1,000 tiny eyes in its shell)|chiton;1000
A scallop|scallop;200
A peacock's tail (eyespots)|peacock;150
Argus, the giant of Greek myth|argus;100
A box jellyfish|box jellyfish|jellyfish;24
A scorpion|scorpion;12
A horseshoe crab|horseshoe crab;10
A spider|spider|tarantula;8
A bee (two big ones and three small ones)|bee|wasp|honeybee;5
A fly|fly|housefly;5
A grasshopper|grasshopper;5
A praying mantis|praying mantis|mantis;5
A dragonfly|dragonfly;5
A starfish (one at the tip of each arm)|starfish|sea star;5
A tuatara (it has a third eye on top of its head)|tuatara;3
An iguana (with its third "parietal" eye)|iguana;3
A person|human|person|me|man|woman;2
A dog|dog;2
A cat|cat;2
An owl|owl|bird|eagle;2
An octopus|octopus;2
A snail|snail;2
A Cyclops|cyclops|mike wazowski|leela;1
A hurricane|hurricane|storm;1
A needle|needle;1
A pirate with an eye patch|pirate;1
An earthworm (none)|worm|earthworm;0.4
A cave fish (none)|cave fish|blind cave fish;0.4
A mole (two, tiny)|mole;2
""", SCI, ['A general word (name one creature or thing)|animal|eye|eyes|bug|insect|creature', 'No set number|potato|dice|peas|black eyed peas'])
for _t in (2, 5, 8, 100, 20):
    closest(f'Name a creature (real or mythical) or thing with closest to {_t} eyes', SCI, 'k-eyes', 'eyes', _t, f'{_t} eyes', EYE,
            lambda v: 'no eyes' if v < 1 else ('1 eye' if v == 1 else f'{int(v):,} eyes'), 'ratio', 3)

SNL = _nl('snlseasons', """
Kenan Thompson|kenan;23
Joe Piscopo|piscopo;4
Julia Sweeney;4
Ellen Cleghorne;4
Mary Gross;4
Abby Elliott;4
Sasheer Zamata;4
Punkie Johnson;4
Jane Curtin|curtin;5
Garrett Morris;5
Laraine Newman;5
Jan Hooks;5
Nora Dunn;5
Colin Quinn;5
Nasim Pedrad;5
Chris Redd;5
Dennis Miller;6
Victoria Jackson;6
Taran Killam;6
Jay Pharoah;6
Melissa Villasenor|melissa villaseñor;6
Alex Moffat;6
Tim Kazurinsky;3
Jim Breuer|breuer;3
Billy Crystal;1
Martin Short;1
Jenny Slate;1
Chris Kattan|kattan;8
Horatio Sanz;8
Darrell Hammond;14
Seth Meyers;13
Colin Jost;12
Michael Che;12
Fred Armisen;11
Kate McKinnon;11
Cecily Strong;11
Aidy Bryant;10
Tim Meadows;10
Mikey Day;10
Jason Sudeikis;9
Kevin Nealon;9
Bobby Moynihan;9
Kyle Mooney;9
Amy Poehler;8
Bill Hader;8
Phil Hartman;8
Pete Davidson;8
Maya Rudolph;8
Will Forte;8
Chris Parnell;8
Heidi Gardner;8
Beck Bennett;8
Will Ferrell;7
Kristen Wiig;7
Andy Samberg;7
Mike Myers;7
Dana Carvey;7
Tracy Morgan;7
Molly Shannon;7
Rachel Dratch;7
Vanessa Bayer;7
Bowen Yang;7
Ego Nwodim;7
Tina Fey (as a cast member)|tina fey;6
Jimmy Fallon|fallon;6
David Spade;6
Ana Gasteyer;6
Adam Sandler|sandler;5
Chris Farley|farley;5
Gilda Radner;5
Norm Macdonald;5
Jon Lovitz;5
Leslie Jones;5
Cheri Oteri;5
Eddie Murphy;4
Bill Murray;4
Dan Aykroyd;4
John Belushi|belushi;4
Rob Schneider;4
Chris Rock;3
Julia Louis-Dreyfus;3
Chevy Chase;2
Robert Downey Jr.|robert downey jr|rdj;1
Sarah Silverman;1
Ben Stiller;1
Damon Wayans;1
""", POP, ['A general word (name one cast member)|comedian|cast member|actor|snl', 'A host or guest, never in the cast|steve martin|alec baldwin|tom hanks|justin timberlake|john mulaney|lorne michaels|melissa mccarthy'])
for _t in (4, 7, 10, 1, 14):
    closest(f'Name a "Saturday Night Live" cast member who spent closest to {_t} seasons in the cast (through 2025)', POP, 'k-snlseasons', 'snlseasons', _t, f'{_t} seasons', SNL,
            lambda v: '1 season' if v == 1 else f'{int(v)} seasons', 'abs', 6)

NOV = _nl('novels', """
Nora Roberts;225
James Patterson;200
Danielle Steel;190
Agatha Christie;66
Stephen King|king;65
Jules Verne|verne;54
H.G. Wells|hg wells|wells;50
John Grisham|grisham;50
Isaac Asimov|asimov;40
William Faulkner|faulkner;19
Vladimir Nabokov|nabokov;17
John Steinbeck|steinbeck;16
Charles Dickens|dickens;15
Kurt Vonnegut|vonnegut;14
Cormac McCarthy;12
Bram Stoker|stoker;12
Mark Twain|twain;11
Toni Morrison|morrison;11
Dostoevsky|fyodor dostoevsky;11
Herman Melville|melville;9
Virginia Woolf|woolf;9
Dan Brown;8
Ernest Hemingway|hemingway;7
J.K. Rowling (the Harry Potter novels)|jk rowling|rowling;7
George Eliot;7
Jane Austen|austen;6
George Orwell|orwell;6
Suzanne Collins (Hunger Games);5
F. Scott Fitzgerald|f scott fitzgerald|fitzgerald;4
Charlotte Bronte|charlotte brontë;4
Ayn Rand;4
J.R.R. Tolkien (The Hobbit and the three Lord of the Rings books)|tolkien|jrr tolkien;4
Leo Tolstoy (the three big ones)|tolstoy|leo tolstoy;3
James Joyce|joyce;3
Franz Kafka|kafka;3
Harper Lee;2
J.D. Salinger|jd salinger|salinger;1
Emily Bronte|emily brontë;1
Margaret Mitchell;1
Oscar Wilde;1
Sylvia Plath|plath;1
Thomas Hardy|hardy;14
Haruki Murakami|murakami;15
Kazuo Ishiguro|ishiguro;8
Sally Rooney;4
Khaled Hosseini|hosseini;3
Gillian Flynn;3
Donna Tartt|tartt;3
""", 'Books', ['A general word (name one author)|author|writer|novelist', 'Famous for plays, poems or picture books, not novels|shakespeare|dr seuss|edgar allan poe|poe|homer|maya angelou|robert frost'])
for _t in (15, 6, 1, 50, 200):
    closest(f'Name a famous author who wrote closest to {_t} novels', 'Books', 'k-novels', 'novels', _t, f'{_t} novels', NOV,
            lambda v: '1 novel' if v == 1 else (f'about {int(v)} novels' if v > 20 else f'{int(v)} novels'), 'ratio', 3)

CRD = _nl('cardhands', """
Klondike solitaire (28 cards laid out)|solitaire|klondike;28
War (two players)|war;26
Slapjack (two players)|slapjack|egyptian rat screw;26
Rummikub (tiles)|rummikub;14
Bridge|bridge;13
Hearts|hearts;13
Spades|spades;13
Mahjong (tiles)|mahjong;13
Pinochle|pinochle;12
Canasta|canasta;11
Gin rummy|gin rummy|gin;10
Phase 10|phase 10|phase ten;10
Cards Against Humanity|cards against humanity;10
Exploding Kittens|exploding kittens;8
Uno|uno;7
Rummy|rummy;7
Seven-card stud|seven card stud|7 card stud;7
Apples to Apples|apples to apples;7
Magic: The Gathering|magic the gathering|magic;7
The Pokemon card game|pokemon|pokémon|pokemon cards;7
Dominoes (tiles)|dominoes;7
Scrabble (tiles)|scrabble;7
Cribbage|cribbage;6
Golf (the card game)|golf;6
Go Fish|go fish;5
Old Maid (four players)|old maid;13
Five-card draw poker|poker|five card draw|5 card draw;5
Euchre|euchre;5
Crazy Eights|crazy eights|crazy 8s;5
Yu-Gi-Oh!|yugioh|yu-gi-oh;5
Monopoly Deal|monopoly deal;5
Omaha|omaha;4
Spoons|spoons;4
Kemps|kemps;4
Three-card poker|three card poker|3 card poker;3
Texas hold'em|texas holdem|hold em|holdem|texas hold em;2
Blackjack|blackjack|21;2
Baccarat|baccarat;2
""", 'Card Games', ['A general word (name one game)|cards|card game|deck|game'])
for _t in (5, 7, 13, 2, 26):
    closest(f'Name a card or tile game where each player starts with closest to {_t} cards or tiles', 'Card Games', 'k-cardhands', 'cardhands', _t, f'{_t} cards', CRD, lambda v: f'{int(v)} to start', 'ratio', 2.5)

DCD = _nl('dialcodes', """
Israel;972
The United Arab Emirates|uae|dubai|united arab emirates;971
Saudi Arabia;966
Taiwan;886
Hong Kong;852
Ukraine;380
Iceland;354
Ireland;353
Portugal;351
Kenya;254
Nigeria;234
Morocco;212
Iran;98
Pakistan;92
India;91
Turkey|turkiye;90
China;86
Vietnam;84
South Korea|korea;82
Japan;81
Thailand;66
Singapore;65
New Zealand;64
The Philippines|philippines;63
Indonesia;62
Australia;61
Malaysia;60
Venezuela;58
Colombia;57
Chile;56
Brazil;55
Argentina;54
Cuba;53
Mexico;52
Peru;51
Germany;49
Poland;48
Norway;47
Sweden;46
Denmark;45
The United Kingdom|uk|united kingdom|england|britain|great britain|scotland;44
Switzerland;41
Italy;39
Spain;34
France;33
Belgium;32
The Netherlands|netherlands|holland;31
Greece;30
South Africa;27
Egypt;20
Russia;7
The United States and Canada|usa|us|united states|america|canada|jamaica|puerto rico;1
Romania;40
Austria;43
Hungary;36
The Czech Republic|czech republic|czechia;420
Slovakia;421
Finland;358
Croatia;385
Serbia;381
Bulgaria;359
Slovenia;386
Luxembourg;352
Malta;356
Cyprus;357
Lithuania;370
Latvia;371
Estonia;372
Belarus;375
Moldova;373
Albania;355
Bosnia and Herzegovina|bosnia;387
North Macedonia|macedonia;389
Montenegro;382
Kosovo;383
Monaco;377
Liechtenstein;423
Greenland;299
Georgia;995
Armenia;374
Azerbaijan;994
Kazakhstan;7
Uzbekistan;998
Afghanistan;93
Bangladesh;880
Sri Lanka;94
Nepal;977
Myanmar|burma;95
Cambodia;855
Laos;856
Mongolia;976
North Korea;850
Iraq;964
Jordan;962
Lebanon;961
Syria;963
Kuwait;965
Qatar;974
Bahrain;973
Oman;968
Yemen;967
Algeria;213
Tunisia;216
Libya;218
Ghana;233
Ethiopia;251
Tanzania;255
Uganda;256
Senegal;221
Ivory Coast|cote d'ivoire;225
Cameroon;237
DR Congo|democratic republic of the congo|congo;243
Angola;244
Zimbabwe;263
Zambia;260
Sudan;249
Rwanda;250
Somalia;252
Mozambique;258
Madagascar;261
Namibia;264
Botswana;267
Ecuador;593
Bolivia;591
Paraguay;595
Uruguay;598
Guyana;592
Guatemala;502
El Salvador;503
Honduras;504
Nicaragua;505
Costa Rica;506
Panama;507
Belize;501
Haiti;509
Fiji;679
""", GEO, ['A general word (name one country)|country|a country|phone'])
for _t in (40, 50, 90, 350, 1):
    closest(f'Name a country whose international calling code is closest to +{_t}', GEO, 'k-dialcodes', 'dialcodes', _t, f'+{_t}', DCD, lambda v: f'+{int(v)}', 'ratio', 3)
