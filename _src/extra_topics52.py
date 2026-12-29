# Batch 52 (27 Dec): seven brand-new Closest subjects for the old repeat slots (row r=4; lane 1 was never a repeat). The number players see is the SECOND target.

SUB = _nl('subway', """
Shanghai;500
Beijing;490
New York City|new york|nyc|manhattan;472
Paris;320
Seoul;300
Madrid;300
London (the Tube)|london;272
Moscow;270
Delhi|new delhi;260
Mexico City;195
Tokyo (Tokyo Metro, or 285 with the Toei lines)|tokyo;180,285
Berlin (U-Bahn)|berlin;175
Barcelona;165
Chicago (the L)|chicago;146
Singapore;140
Istanbul;140
Boston (the T's subway lines)|boston;125
Milan;120
Vienna;109
Los Angeles|la|los angeles;107
Stockholm;100
Munich;100
Hong Kong;99
Washington, D.C. (Metro)|washington dc|dc|washington|dc metro;98
Sao Paulo|são paulo;91
Buenos Aires;90
Philadelphia|philly;75
Rome;75
Toronto;70
Montreal;68
Athens;66
Prague;61
Dubai;55
San Francisco Bay Area (BART)|san francisco|bart|oakland;50
Budapest;48
Atlanta (MARTA)|atlanta|marta;38
Miami (Metrorail)|miami;23
Sydney (Metro)|sydney;21
Cleveland;18
Glasgow;15
Baltimore;14
Honolulu (Skyline)|honolulu;13
Las Vegas (the Monorail)|las vegas|vegas;7
Walt Disney World (the monorail)|disney world|disney|walt disney world;6
Seattle (the Monorail)|seattle;2
Lisbon;56
Kyiv|kiev;52
Copenhagen;44
Warsaw;39
Amsterdam;39
Brussels;59
Helsinki;30
Oslo;101
""", GEO, ['A general word (name one city)|subway|metro|train|city|a city',
           'No subway there|richmond|houston|dallas|phoenix|detroit|nashville|orlando|denver|charlotte|virginia beach|norfolk'])
for _t in (300, 100, 50, 15, 500):
    closest(f'Name a city whose subway or metro has closest to {_t} stations', GEO, 'k-subway', 'subway', _t, f'{_t} stations', SUB,
            lambda v: f'about {int(v)} stations', 'ratio', 3)

ALB = _nl('albums', """
Willie Nelson;100
Dolly Parton|dolly;49
Bob Dylan|dylan;40
Prince;39
Elton John|elton;32
The Beach Boys|beach boys;29
Celine Dion|céline dion;27
David Bowie|bowie;26
The Rolling Stones|rolling stones|stones;26
Elvis Presley|elvis;24
The Bee Gees|bee gees;22
Bruce Springsteen|springsteen;21
Kiss;20
Rush;19
AC/DC|acdc|ac dc;17
Fleetwood Mac;17
Mariah Carey|mariah;16
Bon Jovi;16
Queen;15
Pink Floyd;15
U2;15
Aerosmith;15
Journey;15
Madonna;14
Green Day;14
Ramones|the ramones;14
Jay-Z|jay z|jayz;13
Billy Joel;13
Red Hot Chili Peppers|chili peppers|rhcp;13
The Beatles|beatles;12
Taylor Swift|taylor|swift;12
Eminem;12
Pearl Jam;12
Van Halen;12
Metallica;11
Foo Fighters;11
Kanye West|kanye|ye;11
Michael Jackson|mj;10
Coldplay;10
Backstreet Boys;10
ABBA;9
Radiohead;9
Led Zeppelin|zeppelin;8
Beyonce|beyoncé;8
Rihanna;8
Drake;8
Ed Sheeran;8
Linkin Park;8
The Eagles|eagles;7
Whitney Houston|whitney;7
Lady Gaga|gaga;7
Ariana Grande|ariana;7
Katy Perry;7
Justin Bieber|bieber;7
Oasis;7
Creedence Clearwater Revival|creedence|ccr;7
The Doors (6 with Jim Morrison)|the doors|doors;6
Guns N' Roses|guns n roses|gnr;6
Kendrick Lamar|kendrick;6
The Weeknd|weeknd;6
Post Malone;6
Outkast;6
Shania Twain|shania;6
The Clash|clash;6
One Direction;5
The Police|police;5
Destiny's Child|destinys child;5
Simon & Garfunkel|simon and garfunkel;5
Adele;4
Lorde;4
Daft Punk;4
Travis Scott;4
Nirvana;3
Bruno Mars;3
Billie Eilish|billie;3
Harry Styles;3
The Jimi Hendrix Experience|jimi hendrix|hendrix;3
Spice Girls;3
NSYNC|*nsync|n sync;3
Olivia Rodrigo;2
Amy Winehouse;2
Frank Ocean;2
SZA;2
Cardi B;2
Lauryn Hill (one solo album)|lauryn hill;1
The Sex Pistols|sex pistols;1
""", POP, ['A general word (name one artist)|singer|band|rapper|artist|musician|album'])
for _t in (25, 12, 6, 3, 40):
    closest(f'Name a singer or band who had released closest to {_t} studio albums by the end of 2025', POP, 'k-albums', 'albums', _t, f'{_t} studio albums', ALB,
            lambda v: '1 studio album' if v == 1 else f'about {int(v)} studio albums', 'ratio', 3)

HRT = _nl('heartrate', """
A pygmy shrew|shrew|pygmy shrew;1200
A hummingbird|hummingbird;1200
A canary|canary;1000
A bat in flight|bat;700
A mouse|mouse;600
A hamster|hamster;400
A rat|rat;400
A squirrel|squirrel;300
A chicken|chicken|hen;275
A guinea pig|guinea pig;250
A rabbit|rabbit|bunny;200
A cat|cat|kitten;150
A baby in the womb|fetus|unborn baby;150
A newborn baby|baby|newborn|infant;140
A small dog (big dogs run about 80)|dog|puppy|small dog|chihuahua;100,80
A child|kid|child;90
An adult person|human|person|adult|man|woman|me;70
A pig|pig;70
A giraffe|giraffe;65
A cow|cow;60
A tiger|tiger;60
A bear (about 10 when hibernating)|bear|grizzly|black bear;55,10
A lion|lion;50
A trained endurance athlete|athlete|marathon runner|cyclist|runner;40
A horse|horse;35
An elephant|elephant;30
A crocodile|crocodile|alligator;30
A tortoise|tortoise|turtle;25
A whale (a blue whale, 2 to 37)|whale|blue whale;20,6
A sloth|sloth;50
""", SCI, ['A general word (name one creature)|animal|heart|pet|bird|a bird|mammal',
           'No heart to count|jellyfish|starfish|sponge|tree|plant|coral'])
for _t in (60, 150, 30, 400, 1000):
    closest(f'Name an animal (or kind of person) whose heart beats closest to {_t} times a minute at rest', SCI, 'k-heartrate', 'heartrate', _t, f'{_t} beats a minute', HRT,
            lambda v: f'about {int(v):,} beats a minute', 'ratio', 4)

OSN = _nl('oscarnoms', """
Meryl Streep|streep|meryl;21
Jack Nicholson|nicholson;12
Katharine Hepburn|hepburn;12
Bette Davis;10
Laurence Olivier|olivier;10
Denzel Washington|denzel;9
Al Pacino|pacino;9
Paul Newman|newman;9
Spencer Tracy;9
Robert De Niro|de niro|deniro;8
Marlon Brando|brando;8
Cate Blanchett|blanchett;8
Glenn Close;8
Judi Dench;8
Jack Lemmon;8
Peter O'Toole|peter otoole;8
Kate Winslet|winslet;7
Jane Fonda;7
Dustin Hoffman|hoffman;7
Robert Duvall|duvall;7
Leonardo DiCaprio|dicaprio|leo;6
Tom Hanks|hanks;6
Amy Adams;6
Daniel Day-Lewis|daniel day lewis|day-lewis;6
Anthony Hopkins|hopkins;6
Michael Caine|caine;6
Frances McDormand|mcdormand;6
Nicole Kidman|kidman;5
Morgan Freeman;5
Bradley Cooper;5
Jodie Foster;5
Michelle Williams;5
Annette Bening;5
Audrey Hepburn;5
Julia Roberts;4
Brad Pitt;4
Joaquin Phoenix;4
Emma Stone;4
Viola Davis;4
Jennifer Lawrence;4
George Clooney|clooney;4
Christian Bale|bale;4
Diane Keaton;4
Saoirse Ronan;4
Tom Cruise|cruise;3
Johnny Depp|depp;3
Will Smith;3
Matt Damon (acting only)|matt damon|damon;3
Robert Downey Jr.|robert downey jr|rdj|downey;3
Natalie Portman;3
Charlize Theron;3
Ryan Gosling|gosling;3
Sally Field;3
Clint Eastwood (as an actor)|clint eastwood|eastwood;2
Sylvester Stallone (as an actor)|stallone|sylvester stallone;2
Scarlett Johansson;2
Margot Robbie;2
Sandra Bullock;2
Angelina Jolie;2
Anne Hathaway;2
Heath Ledger;2
Timothee Chalamet|timothée chalamet|chalamet;2
Samuel L. Jackson|samuel l jackson|sam jackson;1
Harrison Ford;1
Bill Murray;1
Eddie Murphy;1
Halle Berry;1
Jim Carrey (never nominated)|jim carrey;0.5
Keanu Reeves (never nominated)|keanu reeves|keanu;0.5
Adam Sandler (never nominated)|adam sandler|sandler;0.5
Dwayne Johnson (never nominated)|dwayne johnson|the rock;0.5
Marilyn Monroe (never nominated)|marilyn monroe;0.5
Zendaya (never nominated)|zendaya;0.5
Ryan Reynolds (never nominated)|ryan reynolds;0.5
Ben Affleck (none for acting)|ben affleck|affleck;0.5
""", POP, ['A general word (name one actor)|actor|actress|movie star|an actor'])
for _t in (4, 8, 2, 12, 20):
    closest(f'Name an actor with closest to {_t} Oscar nominations for acting (through the 2025 ceremony)', POP, 'k-oscarnoms', 'oscarnoms', _t, f'{_t} acting nominations', OSN,
            lambda v: 'no acting nominations' if v < 1 else ('1 acting nomination' if v == 1 else f'{int(v)} acting nominations'), 'ratio', 3)

KEY = _nl('keys', """
An accordion (120 bass buttons and 41 keys)|accordion;161
A full-size computer keyboard|keyboard|computer keyboard|computer;104
A piano|piano|grand piano;88
A laptop keyboard|laptop|macbook;78
A synthesizer or church-organ manual|synthesizer|synth|organ|keyboard instrument;61
A graphing calculator (TI-84)|graphing calculator|ti-84|ti 84;50
A typewriter|typewriter;44
A TV remote|remote|tv remote|remote control;40
A melodica|melodica;32
A toy piano|toy piano;25
A basic calculator|calculator;24
A saxophone|saxophone|sax;23
A stenotype (court reporter's machine)|stenotype|stenograph|court reporter;22
A microwave|microwave;20
A clarinet|clarinet;17
A PlayStation or Xbox controller|playstation controller|xbox controller|controller|game controller|ps5 controller;17
An ATM keypad|atm;16
A phone keypad|phone|telephone|keypad|flip phone;12
A Super Nintendo controller|snes controller|super nintendo|snes;12
A rotary phone (10 finger holes)|rotary phone;10
A Game Boy|game boy|gameboy;8
An NES controller|nes controller|nintendo controller|nes|nintendo;8
A dress shirt|shirt|dress shirt;8
An iPhone|iphone;5
A car key fob|key fob|car key|car keys;4
Simon (the memory game)|simon;4
A trumpet (3 valves)|trumpet;3
A computer mouse|mouse;3
A suit jacket|suit|suit jacket|blazer;2
A doorbell|doorbell;1
An Easy Button|easy button;1
A light switch|light switch;1
A pair of jeans (one button)|jeans|pants;1
""", 'Gadgets', ['A general word (name one thing)|button|key|keys|buttons|gadget|instrument|thing'])
for _t in (10, 20, 100, 4, 50):
    closest(f'Name a gadget, instrument or other thing with closest to {_t} keys or buttons', 'Gadgets', 'k-keys', 'keys', _t, f'{_t} keys or buttons', KEY,
            lambda v: '1 button' if v == 1 else f'about {int(v)} keys or buttons', 'ratio', 3)

POE = _nl('poemlines', """
The Canterbury Tales|canterbury tales;17000
The Iliad|iliad;15693
The Divine Comedy (Dante's Inferno is a third of it)|divine comedy|dantes inferno|inferno|dante;14233
The Odyssey|odyssey;12109
Paradise Lost;10565
Hamlet;4000
Beowulf;3182
Macbeth;2477
The Rime of the Ancient Mariner|rime of the ancient mariner|ancient mariner;625
The Waste Land|waste land;434
Paul Revere's Ride|paul reveres ride|midnight ride of paul revere;130
The Raven|raven;108
'Twas the Night Before Christmas|twas the night before christmas|night before christmas|a visit from st nicholas;56
Casey at the Bat;52
A sestina|sestina;39
If (Kipling)|if|if kipling;32
Jabberwocky;28
I Wandered Lonely as a Cloud (Daffodils)|daffodils|i wandered lonely as a cloud;24
The Road Not Taken|road not taken;20
A villanelle (like "Do not go gentle into that good night")|villanelle|do not go gentle|do not go gentle into that good night;19
Stopping by Woods on a Snowy Evening|stopping by woods|stopping by woods on a snowy evening;16
Invictus;16
A sonnet|sonnet|shakespeare sonnet|shakespearean sonnet;14
Ozymandias;14
Fire and Ice;9
The first verse of The Star-Spangled Banner|star spangled banner|national anthem;8
A limerick|limerick;5
A cinquain|cinquain;5
A quatrain|quatrain;4
Roses Are Red|roses are red;4
Humpty Dumpty|humpty dumpty;4
A haiku|haiku;3
A tercet|tercet;3
A couplet|couplet;2
""", 'Words', ['A general word (name one poem or kind of poem)|poem|poetry|rhyme|verse|a poem|epic|ode|ballad|free verse|nursery rhyme'])
for _t in (100, 14, 4, 30, 3000):
    closest(f'Name a poem or kind of poem with closest to {_t} lines', 'Words', 'k-poemlines', 'poemlines', _t, f'{_t} lines', POE,
            lambda v: f'about {int(v):,} lines' if v > 200 else f'{int(v)} lines', 'ratio', 4)

HOL = _nl('holes', """
"A Day in the Life" by the Beatles (4,000 holes in Blackburn, Lancashire)|a day in the life|blackburn lancashire|beatles;4000
A cribbage board|cribbage board|cribbage;121
Chinese checkers|chinese checkers;121
A Battleship grid|battleship;100
Connect Four|connect four|connect 4;42
A saxophone (tone holes)|saxophone|sax;25
A golf course|golf course|golf;18
Mini golf|mini golf|putt putt|miniature golf;18
A disc golf course|disc golf|frisbee golf;18
A flute|flute;16
A Croc (the shoe)|croc|crocs;13
A saltine cracker|saltine|saltines|cracker;13
An ocarina (the Zelda kind)|ocarina;12
A sneaker's lace holes|sneaker|shoe|shoes|shoelace holes|eyelets;12
A harmonica|harmonica;10
A rotary phone dial|rotary phone;10
A recorder|recorder;8
A Wiffle ball|wiffle ball|whiffle ball;8
A bagpipe chanter|bagpipes|bagpipe;8
A Ritz cracker|ritz|ritz cracker;7
The human head (eyes, ears, nostrils, mouth)|face|head|human head;7
A pool table|pool table|billiards|pool;6
A belt|belt;5
A shirt button|button;4
A bowling ball|bowling ball;3
A three-ring binder|binder|notebook paper|loose leaf paper|hole punch;3
A wall outlet|outlet|electrical outlet|plug;3
A violin (two f-holes)|violin;2
A nose|nose|nostrils;2
A salt shaker|salt shaker;3
A donut|donut|doughnut;1
A bagel|bagel;1
A guitar (the sound hole)|guitar|ukulele;1
A needle|needle;1
A hole-in-one|hole in one;1
A Life Saver|lifesaver|life saver|lifesavers;1
""", 'Odd Counts', ['A general word (name one thing)|hole|holes|thing', 'No set number of holes|swiss cheese|sponge|colander|strainer|net|screen|socks|cheese grater|moon|road|pothole'])
for _t in (18, 12, 3, 100, 6):
    closest(f'Name something with holes in it that has closest to {_t} holes', 'Odd Counts', 'k-holes', 'holes', _t, f'{_t} holes', HOL,
            lambda v: '1 hole' if v == 1 else f'{int(v):,} holes', 'ratio', 3)
