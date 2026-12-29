# Batch 58 (27 Dec): Closest round 32, eight brand-new subjects. The number players see is the SECOND target. No example sits near that number.

TN1 = _nl('tennis1', """
Novak Djokovic|djokovic|novak;428
Steffi Graf|graf;377
Martina Navratilova|navratilova;332
Serena Williams|serena;319
Roger Federer|federer;310
Pete Sampras|sampras;286
Ivan Lendl|lendl;270
Jimmy Connors|connors;268
Chris Evert|evert;260
Rafael Nadal|nadal|rafa;209
Martina Hingis|hingis;209
Monica Seles|seles;178
John McEnroe|mcenroe;170
Iga Swiatek|swiatek|iga świątek;125
Ashleigh Barty|barty|ash barty;121
Justine Henin|henin;117
Bjorn Borg|borg|björn borg;109
Andre Agassi|agassi;101
Lindsay Davenport|davenport;98
Lleyton Hewitt|hewitt;80
Stefan Edberg|edberg;72
Caroline Wozniacki|wozniacki;71
Simona Halep|halep;64
Jim Courier|courier;58
Victoria Azarenka|azarenka;51
Andy Murray|murray;41
Naomi Osaka|osaka;25
Maria Sharapova|sharapova;21
Kim Clijsters|clijsters;20
Daniil Medvedev|medvedev;16
Andy Roddick|roddick;13
Boris Becker|becker;12
Venus Williams|venus;11
""", SP, ['A general word (name one player)|tennis player|player', 'Which Williams sister? (Serena or Venus)|williams',
          'Climbing the list right now, so the count will not hold still|alcaraz|carlos alcaraz|sinner|jannik sinner|sabalenka|aryna sabalenka', 'Never ranked No. 1 in singles|coco gauff|gauff|anna kournikova|kournikova|nick kyrgios|kyrgios|zverev|michael chang|billie jean king|arthur ashe'])
for _t in (300, 100, 20, 200, 400):
    closest(f'Name a tennis player who spent closest to {_t} weeks ranked No. 1 in the world (singles, through 2025)', SP, 'k-tennis1', 'tennis1', _t, f'{_t} weeks', TN1, lambda v: f'{int(v)} weeks', 'ratio', 3)

RNG = _nl('rangelen', """
The Mid-Atlantic Ridge (under the ocean)|mid-atlantic ridge|mid atlantic ridge;10000
The Andes|andes;4300
The Rocky Mountains|rockies|rocky mountains|rocky mountain;3000
The Transantarctic Mountains|transantarctic mountains|transantarctic;2200
The Great Dividing Range (Australia)|great dividing range;2175
The Atlas Mountains|atlas mountains|atlas;1600
The Ural Mountains|urals|ural mountains;1550
The Himalayas|himalayas|himalaya;1500
The Appalachians|appalachians|appalachian mountains|appalachian;1500
The Tian Shan|tian shan;1500
The Scandinavian Mountains|scandinavian mountains;1100
The Carpathians|carpathians|carpathian mountains;930
The Apennines|apennines;870
The Alps|alps;750
The Caucasus|caucasus|caucasus mountains;750
The Cascades|cascades|cascade range;700
The Drakensberg|drakensberg;700
The Blue Ridge Mountains|blue ridge|blue ridge mountains;550
The Hindu Kush|hindu kush;500
The Sierra Nevada|sierra nevada|sierras;400
The Alaska Range|alaska range;400
The Karakoram|karakoram;310
The Pyrenees|pyrenees;270
The Adirondacks|adirondacks;160
The Black Hills|black hills;125
The Tetons|tetons|grand tetons|teton range;40
The Great Smoky Mountains|smokies|smoky mountains|great smoky mountains|smokey mountains;36
""", GEO, ['A general word (name one range)|mountains|mountain range|range|a mountain', 'A single mountain, not a range|everest|mount everest|k2|kilimanjaro|denali|mount rainier|matterhorn|mount fuji|mont blanc|pikes peak'])
for _t, _s in ((3000, '3,000'), (750, '750'), (1500, '1,500'), (150, '150'), (300, '300')):
    closest(f'Name a mountain range that stretches closest to {_s} miles', GEO, 'k-rangelen', 'rangelen', _t, _s + ' miles', RNG, lambda v: f'about {int(v):,} miles', 'ratio', 4)

ANL = _nl('animallen', """
A bootlace worm (the longest animal ever measured)|bootlace worm;180
A lion's mane jellyfish (with its tentacles)|lions mane jellyfish|jellyfish;120
A blue whale|blue whale|whale;90
A sperm whale|sperm whale;52
A humpback whale|humpback|humpback whale;48
A whale shark|whale shark;40
A giant squid|giant squid|squid;40
An orca|orca|killer whale;26
An oarfish|oarfish;26
An anaconda|anaconda;20
A reticulated python|python|reticulated python;20
An African elephant (trunk to tail)|elephant|african elephant;20
A saltwater crocodile|crocodile|saltwater crocodile|croc;17
A great white shark|great white|great white shark|shark;15
A king cobra|king cobra|cobra;13
An alligator|alligator|gator;12
A tiger (with its tail)|tiger;10
A walrus|walrus;10
A manatee|manatee;10
A swordfish|swordfish;10
A black mamba|black mamba;9
A lion (with its tail)|lion;8
A horse|horse;8
A dolphin|dolphin;8
A polar bear|polar bear;8
A Komodo dragon|komodo dragon|komodo;8
A leatherback sea turtle|leatherback|sea turtle;6
A person|human|person|man|woman|me;5.7
A rattlesnake|rattlesnake;5
An iguana|iguana;5
A giant tortoise|giant tortoise|tortoise;4
A Labrador retriever (nose to tail)|dog|lab|labrador;3.5
A bald eagle|bald eagle|eagle;3
A salmon|salmon;3
A garter snake|garter snake;2
A house cat|cat;1.5
A rabbit|rabbit|bunny;1.3
A goldfish|goldfish;0.5
A mouse|mouse;0.3
A hummingbird|hummingbird;0.3
A fin whale|fin whale;70
A right whale|right whale;50
A gray whale|gray whale|grey whale;45
A colossal squid|colossal squid;33
A minke whale|minke whale;28
A basking shark|basking shark;26
A great hammerhead shark|hammerhead shark|hammerhead;18
A southern elephant seal|elephant seal;18
A Nile crocodile|nile crocodile;16
A Burmese python|burmese python;16
A narwhal (not counting the tusk)|narwhal;16
A giant Pacific octopus (arm tip to arm tip)|giant pacific octopus|octopus;16
A beluga whale|beluga;15
A tiger shark|tiger shark;14
A hippo|hippopotamus|hippo;13
A white rhino|rhino|rhinoceros;13
A bison|buffalo|bison;11
""", SCI, ['A general word (name one animal)|animal|fish|snake|a snake|bird|lizard|a whale', 'Tall rather than long|giraffe|ostrich|flamingo'])
for _t in (50, 10, 20, 3, 100):
    closest(f'Name a living animal that grows closest to {_t} feet long', SCI, 'k-animallen', 'animallen', _t, f'{_t} feet long', ANL, lambda v: f'about {v:g} feet', 'ratio', 3)

CHF = _nl('chainfounded', """
Nathan's Famous|nathans|nathan's;1916
A&W|a and w;1919
White Castle;1921
Krispy Kreme;1937
McDonald's|mcdonalds|mcd;1940
Dairy Queen|dq;1940
Carl's Jr.|carls jr;1941
Baskin-Robbins|baskin robbins;1945
Chick-fil-A|chick fil a|chickfila;1946
In-N-Out Burger|in n out|in-n-out;1948
Dunkin'|dunkin|dunkin donuts;1950
Whataburger;1950
Jack in the Box;1951
KFC|kentucky fried chicken;1952
Sonic;1953
Denny's|dennys;1953
Burger King;1954
Waffle House;1955
Jersey Mike's|jersey mikes;1956
Pizza Hut;1958
IHOP;1958
Little Caesars;1959
Domino's|dominos;1960
Hardee's|hardees;1960
Taco Bell;1962
Arby's|arbys;1964
Tim Hortons;1964
Benihana;1964
Subway;1965
TGI Fridays|fridays|tgi fridays;1965
Red Lobster;1968
Wendy's|wendys;1969
Cracker Barrel;1969
Starbucks;1971
Popeyes;1972
Chili's|chilis;1975
Bojangles;1977
The Cheesecake Factory|cheesecake factory;1978
Applebee's|applebees;1980
LongHorn Steakhouse|longhorn;1981
Olive Garden;1982
Buffalo Wild Wings|bdubs;1982
Hooters;1983
Panda Express;1983
Jimmy John's|jimmy johns;1983
Papa John's|papa johns;1984
Culver's|culvers;1984
Cinnabon;1985
Five Guys;1986
Panera Bread|panera;1987
Outback Steakhouse|outback;1988
Auntie Anne's|auntie annes;1988
Cook Out|cookout;1989
Zaxby's|zaxbys;1990
Chipotle;1993
Texas Roadhouse;1993
Wingstop;1994
Raising Cane's|raising canes|canes;1996
Shake Shack;2004
Sweetgreen;2007
Cava;2011
Church's Chicken|churchs|church's;1952
Bob Evans;1948
Shoney's|shoneys;1947
Sbarro;1956
Perkins;1958
Sizzler;1958
Shakey's Pizza|shakeys|shakey's;1954
Tastee-Freez|tastee freez;1950
Steak 'n Shake|steak n shake|steak and shake;1934
Friendly's|friendlys;1935
Krystal;1932
Big Boy|bob's big boy|frisch's big boy;1936
Wienerschnitzel;1961
Del Taco;1964
Long John Silver's|long john silvers;1969
Red Robin;1969
Ruby Tuesday;1972
Golden Corral;1973
Checkers|rally's|checkers and rally's;1986
""", 'Food & Drink', ['A general word (name one chain)|restaurant|fast food|chain|a restaurant'])
for _t in (1950, 1970, 1990, 1925, 2005):
    closest(f'Name a restaurant chain that got its start closest to {_t}', 'Food & Drink', 'k-chainfounded', 'chainfounded', _t, str(_t), CHF, lambda v: str(int(v)), 'abs', 25)

FBG = _nl('filmbudget', """
Star Wars: The Force Awakens|force awakens|the force awakens;447
Avengers: Endgame|endgame|avengers endgame;356
Avatar: The Way of Water|avatar 2|way of water;350
Justice League;300
John Carter;264
Avatar;237
Titanic;200
The Dark Knight|dark knight;185
Waterworld;175
Top Gun: Maverick|top gun maverick|maverick;170
Inception;160
Frozen;150
Mad Max: Fury Road|fury road;150
Barbie;145
Oppenheimer;100
Terminator 2|t2|terminator 2 judgment day;100
The Matrix|matrix;63
Jurassic Park;63
Deadpool;58
Forrest Gump;55
Joker;55
The Lion King (1994)|lion king|the lion king;45
The Hangover|hangover;35
Bridesmaids;32
Toy Story;30
La La Land;30
Ghostbusters;30
Superbad;20
Back to the Future;19
Home Alone;18
Mean Girls;17
Star Wars (1977)|star wars|a new hope;11
Parasite;11
E.T.|et|e.t. the extra-terrestrial;10.5
Jaws;9
Pulp Fiction;8
Little Miss Sunshine;8
Juno;7.5
The Terminator|terminator;6.4
The Godfather|godfather;6
My Big Fat Greek Wedding;5
Get Out;4.5
Gone with the Wind;3.9
Whiplash;3.3
The Wizard of Oz|wizard of oz;2.8
Moonlight;1.5
Saw;1.2
Rocky;1
Psycho;0.8
Napoleon Dynamite;0.4
Halloween (1978)|halloween;0.3
The Blair Witch Project|blair witch|blair witch project;0.06
Clerks;0.027
Paranormal Activity;0.015
Speed;30
Knocked Up;30
Crazy Rich Asians;30
The Notebook|notebook;29
Aladdin (1992)|aladdin;28
Die Hard;28
The 40-Year-Old Virgin|40 year old virgin;26
Anchorman;26
Rain Man;25
The Shawshank Redemption|shawshank redemption|shawshank;25
Goodfellas;25
Beauty and the Beast (1991)|beauty and the beast;25
Mrs. Doubtfire|mrs doubtfire;25
Hidden Figures;25
Ghost;22
Schindler's List|schindlers list;22
Elf;33
Se7en|seven;33
Return of the Jedi;32.5
It (2017)|it;35
A Star Is Born (2018)|a star is born;36
Twilight;37
The Sixth Sense|sixth sense;40
Wedding Crashers;40
Knives Out;40
Raiders of the Lost Ark|raiders;20
The Silence of the Lambs|silence of the lambs;19
A Quiet Place|quiet place;17
Pitch Perfect;17
Dumb and Dumber;17
Top Gun;15
Slumdog Millionaire;15
The King's Speech|kings speech;15
Beetlejuice;15
Pretty Woman;14
Black Swan;13
Clueless;12
American Pie;11
Good Will Hunting;10
Lady Bird;10
Fargo;7
Grease;6
Dirty Dancing;6
Shrek;60
The Hunger Games|hunger games;78
Finding Nemo;94
Gladiator;103
""", POP, ['A general word (name one movie)|movie|film|blockbuster|indie movie'])
def _fmt_fbg(v): return f'about ${v:g} million' if v >= 1 else f'about ${int(round(v * 1000)):,},000'
for _t, _s in ((100, '$100 million'), (10, '$10 million'), (1, '$1 million'), (300, '$300 million'), (30, '$30 million')):
    closest(f'Name a movie that cost closest to {_s} to make (its reported budget, not adjusted for inflation)', POP, 'k-filmbudget', 'filmbudget', _t, _s, FBG, _fmt_fbg, 'ratio', 5)

ISC = _nl('islandscount', """
Sweden;267570
Norway;239057
Finland;178947
Canada;52455
Chile;43471
The United States|usa|us|america|united states;18617
Indonesia;17508
Japan;14125
Australia;8222
The Philippines|philippines;7641
Greece;6000
China;5000
The Thousand Islands (New York and Ontario)|thousand islands|1000 islands;1864
The Florida Keys|florida keys|keys|key west;1700
Thailand;1430
Croatia;1244
The Maldives|maldives;1192
The Marshall Islands|marshall islands;1156
The Bahamas|bahamas;700
Micronesia;607
New Zealand;600
Denmark;406
Palau;340
Fiji;332
Bermuda;181
Tonga;170
Hawaii;137
Venice;118
The Seychelles|seychelles;115
Singapore;64
Kiribati;33
The Galapagos|galapagos|galapagos islands;19
The Faroe Islands|faroe islands|faroes;18
The Azores|azores;9
Tuvalu;9
The Canary Islands|canary islands|canaries;8
The Balearic Islands (Mallorca, Ibiza and two more)|balearic islands|balearics|ibiza|mallorca;4
Malta;3
""", GEO, ['A general word (name one country or island group)|country|islands|island|archipelago'])
for _t, _s in ((10000, '10,000'), (1000, '1,000'), (100, '100'), (200000, '200,000'), (10, '10')):
    closest(f'Name a country or island group made up of closest to {_s} islands', GEO, 'k-islandscount', 'islandscount', _t, _s + ' islands', ISC, lambda v: f'about {int(v):,} islands', 'ratio', 10)

TRM = _nl('terms', """
The Comptroller General of the United States|comptroller general;15
The FBI director|fbi director|director of the fbi;10
The IOC president (first term)|ioc president|president of the ioc;8
A French president before 2002|old french president;7
A US senator|senator|us senator|senate;6
The president of Mexico|mexican president|president of mexico|mexico;6
The president of Russia|russian president|president of russia|putin|russia;6
The president of the Philippines|philippine president|president of the philippines|philippines;6
The president of France|french president|president of france|france|macron;5
The UN Secretary-General|un secretary general|secretary general;5
A British Parliament (the most it can last)|british parliament|uk parliament|parliament|prime minister|uk prime minister;5
The president of South Korea|south korean president|president of south korea|south korea;5
The president of the World Bank|world bank president;5
The president of the United States|us president|president|potus|american president;4
A state governor (most states)|governor;4
The German chancellor (each Bundestag)|german chancellor|chancellor|germany;4
The Federal Reserve chair|fed chair|federal reserve chair|chair of the fed;4
The president of Brazil|brazilian president|brazil;4
The mayor of New York City|nyc mayor|mayor|mayor of new york;4
The FIFA president|fifa president;4
The Surgeon General|surgeon general;4
The Australian House of Representatives|australian parliament|australia;3
The New Zealand Parliament|new zealand parliament|new zealand;3
A US House member|congressman|representative|house of representatives|congresswoman|house member|congress;2
The governor of New Hampshire or Vermont|governor of new hampshire|governor of vermont;2
The US Poet Laureate|poet laureate;1
Miss America;1
A Roman consul|roman consul|consul;1
A Roman dictator (six months)|roman dictator|dictator;0.5
""", 'History', ['A general word (name one office)|politician|office|leader|term', 'Serves for life, so there is no term to count|pope|the pope|supreme court justice|supreme court|king|queen|monarch|federal judge|dalai lama|emperor'])
for _t in (4, 6, 2, 10, 1):
    closest(f'Name an elected or appointed office whose single term lasts closest to {_t} years', 'History', 'k-terms', 'terms', _t, f'{_t} years', TRM,
            lambda v: 'six months' if v < 1 else ('1 year' if v == 1 else f'{int(v)} years'), 'abs', 6)

_TAR = ['The Fool', 'The Magician', 'The High Priestess', 'The Empress', 'The Emperor', 'The Hierophant', 'The Lovers', 'The Chariot', 'Strength', 'The Hermit', 'Wheel of Fortune', 'Justice', 'The Hanged Man', 'Death',
        'Temperance', 'The Devil', 'The Tower', 'The Star', 'The Moon', 'The Sun', 'Judgement', 'The World']
TAR = _nl('tarot', '\n' + '\n'.join(n + '|' + n.lower().replace('the ', '') + ('|judgment' if n == 'Judgement' else '') + ('|wheel' if n.startswith('Wheel') else '') + ';' + (str(i) if i else '0.01') for i, n in enumerate(_TAR)) + '\n', POP,
          ['A general word (name one card)|tarot|card|a card', 'A suit card, not one of the 22 numbered trump cards|ace of cups|queen of swords|king of wands|ten of pentacles|cups|swords|wands|pentacles|ace of spades|joker'])
for _t in (6, 13, 20, 1, 10):
    closest(f'Name the tarot card (one of the 22 major arcana, like The Fool, card 0) whose number is closest to {_t}', POP, 'k-tarot', 'tarot', _t, f'card {_t}', TAR, lambda v: 'card 0' if v < 1 else f'card {int(v)}', 'abs', 8)
