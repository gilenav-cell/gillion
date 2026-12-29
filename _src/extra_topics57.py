# Batch 57 (27 Dec): Closest round 31, eight brand-new subjects. The number players see is the SECOND target. No example sits near that number.

RBD = _nl('rebounds', """
Wilt Chamberlain|wilt|chamberlain;23924
Bill Russell|russell;21620
Kareem Abdul-Jabbar|kareem;17440
Elvin Hayes;16279
Moses Malone;16212
Tim Duncan|duncan;15091
Karl Malone;14968
Robert Parish|parish;14715
Kevin Garnett|garnett|kg;14662
Dwight Howard;14627
Hakeem Olajuwon|hakeem|olajuwon;13748
Shaquille O'Neal|shaq|shaquille oneal;13099
Charles Barkley|barkley;12546
Dikembe Mutombo|mutombo;12359
Dennis Rodman|rodman;11954
Patrick Ewing|ewing;11607
Dirk Nowitzki|dirk|nowitzki;11489
Pau Gasol;11305
David Robinson;10497
Ben Wallace;10482
Larry Bird|bird;8974
Jason Kidd|kidd;8725
Carmelo Anthony|carmelo|melo;7808
Oscar Robertson;7804
Scottie Pippen|pippen;7494
Kobe Bryant|kobe;7047
Michael Jordan|jordan|mj;6672
Magic Johnson|magic;6559
Jerry West;5366
Dwyane Wade|wade;4933
Yao Ming|yao;4494
John Stockton|stockton;4051
Steve Nash|nash;3642
Allen Iverson|iverson|ai;3394
""", SP, ['A general word (name one player)|player|center|basketball player', 'Still playing in 2025 (retired players only)|lebron|lebron james|steph curry|curry|kevin durant|durant|giannis|jokic|nikola jokic|embiid|anthony davis|james harden|harden|russell westbrook|westbrook|chris paul|luka|wembanyama|draymond green|rudy gobert|gobert|andre drummond|drummond'])
for _t, _s in ((15000, '15,000'), (12000, '12,000'), (7000, '7,000'), (4000, '4,000'), (22000, '22,000')):
    closest(f'Name a retired NBA player who grabbed closest to {_s} rebounds in his career (regular season)', SP, 'k-rebounds', 'rebounds', _t, _s + ' rebounds', RBD, lambda v: f'{int(v):,} rebounds', 'ratio', 2.5)

SEA = _nl('seaarea', """
The Pacific Ocean|pacific|pacific ocean;63800000
The Atlantic Ocean|atlantic|atlantic ocean;41000000
The Indian Ocean|indian ocean;27000000
The Southern Ocean|southern ocean|antarctic ocean;7800000
The Arctic Ocean|arctic ocean|arctic;5400000
The Philippine Sea|philippine sea;2000000
The Coral Sea|coral sea;1850000
The Arabian Sea|arabian sea;1490000
The South China Sea|south china sea;1350000
The Caribbean Sea|caribbean|caribbean sea;1060000
The Mediterranean Sea|mediterranean|mediterranean sea|the med;970000
The Bering Sea|bering sea;890000
The Bay of Bengal|bay of bengal;840000
The Gulf of Mexico|gulf of mexico|gulf of america|the gulf;600000
Hudson Bay;470000
The Sea of Japan|sea of japan;380000
The North Sea|north sea;220000
The Red Sea|red sea;169000
The Black Sea|black sea;168000
The Baltic Sea|baltic|baltic sea;146000
The Caspian Sea|caspian|caspian sea;143000
The Persian Gulf|persian gulf;97000
The Aegean Sea|aegean|aegean sea;83000
The Gulf of California|gulf of california|sea of cortez;62000
The Adriatic Sea|adriatic|adriatic sea;53000
The English Channel|english channel;29000
The Irish Sea|irish sea;18000
The Chesapeake Bay|chesapeake bay|chesapeake;4480
Long Island Sound;1268
Puget Sound;1020
The Dead Sea|dead sea;234
The Sea of Galilee|sea of galilee;64
""", GEO, ['A general word (name one sea, gulf or bay)|sea|ocean|bay|gulf|water'])
def _fmt_sea(v): return f'about {v / 1e6:g} million square miles' if v >= 1e6 else f'about {int(v):,} square miles'
for _t, _s in ((1000000, '1 million'), (150000, '150,000'), (20000, '20,000'), (1000, '1,000'), (30000000, '30 million')):
    closest(f'Name an ocean, sea, gulf or bay that covers closest to {_s} square miles', GEO, 'k-seaarea', 'seaarea', _t, _s + ' square miles', SEA, _fmt_sea, 'ratio', 10)

VOL = _nl('volcano', """
Vesuvius (it buried Pompeii)|vesuvius|mount vesuvius|pompeii;79
Mount Fuji|fuji|mt fuji;1707
Laki (Iceland)|laki;1783
Tambora|mount tambora;1815
Krakatoa|krakatau;1883
Mount Pelee (Martinique)|mount pelee|pelee|mont pelée;1902
Novarupta (Alaska, the biggest of the 1900s)|novarupta|katmai;1912
Lassen Peak|lassen|mount lassen;1915
Paricutin (it grew out of a Mexican cornfield)|paricutin|parícutin;1943
Surtsey (a new island off Iceland)|surtsey;1963
Mount St. Helens|mount st helens|st helens|mt st helens|saint helens;1980
El Chichon|el chichón|chichon;1982
Nevado del Ruiz|nevado del ruiz;1985
Mount Pinatubo|pinatubo;1991
Mount Redoubt|redoubt;2009
Eyjafjallajokull (it grounded Europe's flights)|eyjafjallajokull|iceland volcano|eyjafjallajökull;2010
Kilauea (the big 2018 eruption)|kilauea;2018
La Palma (Cumbre Vieja)|la palma|cumbre vieja;2021
Mauna Loa;2022
Hunga Tonga|tonga|hunga tonga;2022
""", SCI, ['A general word (name one volcano)|volcano|a volcano|eruption|lava', 'No single famous eruption year to go by|yellowstone|mount everest|mount rainier|rainier|mount hood|etna|mount etna|stromboli|olympus mons|mount doom|kilimanjaro|popocatepetl'])
for _t in (1980, 1900, 2015, 1800, 100):
    closest(f'Name a volcano whose famous eruption came closest to the year {_t}', SCI, 'k-volcano', 'volcano', _t, str(_t), VOL, lambda v: str(int(v)), 'abs', 60)

_DIS = ['Snow White and the Seven Dwarfs', 'Pinocchio', 'Fantasia', 'Dumbo', 'Bambi', 'Saludos Amigos', 'The Three Caballeros', 'Make Mine Music', 'Fun and Fancy Free', 'Melody Time', 'The Adventures of Ichabod and Mr. Toad',
        'Cinderella', 'Alice in Wonderland', 'Peter Pan', 'Lady and the Tramp', 'Sleeping Beauty', 'One Hundred and One Dalmatians', 'The Sword in the Stone', 'The Jungle Book', 'The Aristocats', 'Robin Hood',
        'The Many Adventures of Winnie the Pooh', 'The Rescuers', 'The Fox and the Hound', 'The Black Cauldron', 'The Great Mouse Detective', 'Oliver & Company', 'The Little Mermaid', 'The Rescuers Down Under',
        'Beauty and the Beast', 'Aladdin', 'The Lion King', 'Pocahontas', 'The Hunchback of Notre Dame', 'Hercules', 'Mulan', 'Tarzan', 'Fantasia 2000', 'Dinosaur', "The Emperor's New Groove", 'Atlantis: The Lost Empire',
        'Lilo & Stitch', 'Treasure Planet', 'Brother Bear', 'Home on the Range', 'Chicken Little', 'Meet the Robinsons', 'Bolt', 'The Princess and the Frog', 'Tangled', 'Winnie the Pooh (2011)', 'Wreck-It Ralph', 'Frozen',
        'Big Hero 6', 'Zootopia', 'Moana', 'Ralph Breaks the Internet', 'Frozen II', 'Raya and the Last Dragon', 'Encanto', 'Strange World', 'Wish', 'Moana 2', 'Zootopia 2']
_DAL = {'Snow White and the Seven Dwarfs': 'snow white', 'One Hundred and One Dalmatians': '101 dalmatians|one hundred and one dalmatians', 'The Sword in the Stone': 'sword in the stone', 'The Jungle Book': 'jungle book',
        'The Aristocats': 'aristocats', 'The Many Adventures of Winnie the Pooh': 'winnie the pooh|many adventures of winnie the pooh', 'The Rescuers': 'rescuers', 'The Fox and the Hound': 'fox and the hound',
        'The Black Cauldron': 'black cauldron', 'The Great Mouse Detective': 'great mouse detective', 'Oliver & Company': 'oliver and company', 'The Little Mermaid': 'little mermaid', 'The Rescuers Down Under': 'rescuers down under',
        'The Lion King': 'lion king', 'The Hunchback of Notre Dame': 'hunchback of notre dame|hunchback', "The Emperor's New Groove": 'emperors new groove', 'Atlantis: The Lost Empire': 'atlantis', 'Lilo & Stitch': 'lilo and stitch',
        'The Princess and the Frog': 'princess and the frog', 'Winnie the Pooh (2011)': 'winnie the pooh 2011', 'Wreck-It Ralph': 'wreck it ralph', 'Ralph Breaks the Internet': 'wreck it ralph 2', 'Frozen II': 'frozen 2',
        'Raya and the Last Dragon': 'raya', 'The Three Caballeros': 'three caballeros', 'The Adventures of Ichabod and Mr. Toad': 'ichabod and mr toad|ichabod'}
DSN = _nl('disneyorder', '\n' + '\n'.join((n + ('|' + _DAL[n] if n in _DAL else '') + ';' + str(i + 1)) for i, n in enumerate(_DIS)) + '\n', POP,
          ['A general word (name one movie)|disney|movie|disney movie|princess movie', 'Not from Walt Disney Animation Studios (Pixar and live action do not count)|toy story|finding nemo|coco|up|cars|inside out|the incredibles|monsters inc|ratatouille|mary poppins|shrek|a goofy movie|the nightmare before christmas|enchanted|luca|soul|brave|elemental|turning red'])
for _t in (50, 30, 15, 1, 62):
    closest(f'Name a Walt Disney Animation Studios movie that was closest to number {_t} in release order (Snow White was 1)', POP, 'k-disneyorder', 'disneyorder', _t, f'number {_t}', DSN, lambda v: f'number {int(v)}', 'abs', 20)

NPP = _nl('nobelpeace', """
Theodore Roosevelt|teddy roosevelt|roosevelt;1906
The Red Cross|red cross;1917,1944,1963
Woodrow Wilson|wilson;1919
Jane Addams;1931
Ralph Bunche|bunche;1950
Albert Schweitzer|schweitzer;1952
George Marshall (of the Marshall Plan)|george marshall|marshall;1953
Lester Pearson|pearson;1957
Linus Pauling|pauling;1962
Martin Luther King Jr.|mlk|martin luther king|martin luther king jr|dr king;1964
Willy Brandt|brandt;1971
Henry Kissinger|kissinger;1973
Andrei Sakharov|sakharov;1975
Amnesty International|amnesty;1977
Anwar Sadat and Menachem Begin|sadat|begin|anwar sadat|menachem begin;1978
Mother Teresa;1979
Lech Walesa|walesa|lech wałęsa;1983
Desmond Tutu|tutu;1984
Elie Wiesel|wiesel;1986
The Dalai Lama|dalai lama;1989
Mikhail Gorbachev|gorbachev;1990
Aung San Suu Kyi;1991
Nelson Mandela (with F.W. de Klerk)|nelson mandela|mandela|de klerk;1993
Yasser Arafat, Yitzhak Rabin and Shimon Peres|arafat|rabin|peres|yitzhak rabin|shimon peres|yasser arafat;1994
Doctors Without Borders|doctors without borders|msf;1999
Kofi Annan and the United Nations|kofi annan|annan|united nations|un;2001
Jimmy Carter|carter;2002
Wangari Maathai|maathai;2004
Muhammad Yunus|yunus;2006
Al Gore|gore;2007
Barack Obama|obama;2009
Liu Xiaobo;2010
The European Union|european union|eu;2012
Malala Yousafzai|malala;2014
Abiy Ahmed|abiy;2019
The World Food Programme|world food programme|wfp|world food program;2020
Maria Ressa|ressa;2021
Narges Mohammadi;2023
Maria Corina Machado|machado|maría corina machado;2025
""", 'History', ['A general word (name one winner)|nobel|peace prize|winner', 'Never won the Nobel Peace Prize|gandhi|mahatma gandhi|donald trump|trump|pope francis|the pope|bono|greta thunberg|einstein|albert einstein|john lennon|bill gates|oprah|elon musk|churchill|winston churchill|jfk|john f kennedy|bill clinton|clinton|lincoln|zelensky'])
for _t in (1965, 1990, 2010, 1920, 2024):
    closest(f'Name a person or group that won the Nobel Peace Prize closest to {_t}', 'History', 'k-nobelpeace', 'nobelpeace', _t, str(_t), NPP, lambda v: str(int(v)), 'abs', 30)

DRB = _nl('derby', """
Aristides (the first winner);1875
Sir Barton;1919
Gallant Fox;1930
Omaha;1935
War Admiral;1937
Whirlaway;1941
Count Fleet;1943
Assault;1946
Citation;1948
Northern Dancer;1964
Secretariat;1973
Seattle Slew;1977
Affirmed;1978
Alysheba;1987
Winning Colors;1988
Sunday Silence;1989
Silver Charm;1997
Real Quiet;1998
Charismatic;1999
Fusaichi Pegasus;2000
Monarchos;2001
War Emblem;2002
Funny Cide;2003
Smarty Jones;2004
Giacomo;2005
Barbaro;2006
Street Sense;2007
Big Brown;2008
Mine That Bird;2009
Super Saver;2010
Animal Kingdom;2011
I'll Have Another|ill have another;2012
Orb;2013
California Chrome;2014
American Pharoah|american pharaoh;2015
Nyquist;2016
Always Dreaming;2017
Justify;2018
Country House;2019
Authentic;2020
Mandaloun;2021
Rich Strike;2022
Mage;2023
Mystik Dan;2024
Sovereignty;2025
""", SP, ['A general word (name one horse)|horse|racehorse|a horse|jockey', 'A famous horse that never won the Kentucky Derby|seabiscuit|man o war|zenyatta|ruffian|john henry|mr ed|black beauty|secretariats mom'])
for _t in (2000, 1975, 2020, 1940, 2012):
    closest(f'Name a horse that won the Kentucky Derby closest to {_t}', SP, 'k-derby', 'derby', _t, str(_t), DRB, lambda v: str(int(v)), 'abs', 25)

_CAPS = ['Montgomery', 'Juneau', 'Phoenix', 'Little Rock', 'Sacramento', 'Denver', 'Hartford', 'Dover', 'Tallahassee', 'Atlanta', 'Honolulu', 'Boise', 'Springfield', 'Indianapolis', 'Des Moines', 'Topeka', 'Frankfort', 'Baton Rouge',
         'Augusta', 'Annapolis', 'Boston', 'Lansing', 'Saint Paul', 'Jackson', 'Jefferson City', 'Helena', 'Lincoln', 'Carson City', 'Concord', 'Trenton', 'Santa Fe', 'Albany', 'Raleigh', 'Bismarck', 'Columbus', 'Oklahoma City',
         'Salem', 'Harrisburg', 'Providence', 'Columbia', 'Pierre', 'Nashville', 'Austin', 'Salt Lake City', 'Montpelier', 'Richmond', 'Olympia', 'Charleston', 'Madison', 'Cheyenne']
CPL = _nl('capletters', '\n' + '\n'.join(n + ('|st paul' if n == 'Saint Paul' else '') + ';' + str(len(n.replace(' ', ''))) for n in _CAPS) + '\n', 'Words', ['A general word (name one capital)|capital|city|state capital'])
for _t in (7, 12, 5, 9, 13):
    closest(f"Name a US state capital whose name has closest to {_t} letters (spaces don't count)", 'Words', 'k-capletters', 'capletters', _t, f'{_t} letters', CPL, lambda v: f'{int(v)} letters', 'abs', 5)

NO1 = _nl('numberones', """
The Beatles|beatles;20
Mariah Carey|mariah;19
Rihanna;14
Michael Jackson|mj;13
Taylor Swift|taylor|swift;13
Drake;13
Madonna;12
The Supremes|supremes;12
Whitney Houston|whitney;11
Janet Jackson|janet;10
Stevie Wonder|stevie;10
The Bee Gees|bee gees;9
Elton John|elton;9
Katy Perry;9
Usher;9
Paul McCartney (with and without Wings)|paul mccartney|mccartney|wings;9
Bruno Mars;9
Beyonce (solo)|beyonce|beyoncé;9
Ariana Grande|ariana;9
The Rolling Stones|rolling stones|stones;8
Justin Bieber|bieber;8
Elvis Presley (since the Hot 100 began in 1958)|elvis|elvis presley;7
Phil Collins;7
The Weeknd|weeknd;7
Lady Gaga|gaga;6
Post Malone;6
Hall & Oates|hall and oates;6
Diana Ross (solo)|diana ross;6
Eminem;5
Adele;5
Prince;5
Britney Spears|britney;5
The Eagles|eagles;5
Lionel Richie;5
Cardi B;5
Bon Jovi;4
Cher;4
Billy Joel;3
Nicki Minaj|nicki;3
Olivia Rodrigo;3
Queen;2
Coldplay;2
U2;2
Harry Styles;2
Miley Cyrus|miley;2
Aretha Franklin|aretha;2
Ed Sheeran;2
Sabrina Carpenter;2
Fleetwood Mac;1
ABBA;1
Barbra Streisand|streisand;5
Christina Aguilera|aguilera;5
Justin Timberlake|timberlake;5
Olivia Newton-John;5
Boyz II Men;5
Ludacris;5
Kanye West|kanye|ye;5
Paula Abdul;6
Maroon 5;4
Pink|p!nk;4
Jennifer Lopez|j lo|jlo;4
TLC;4
Destiny's Child;4
Blondie;4
The Jackson 5|jackson 5|jackson five;4
Jay-Z|jay z;4
Kelly Clarkson;3
Chris Brown;2
Doja Cat;2
Lizzo;2
Nirvana (none)|nirvana;0.4
Bruce Springsteen (none)|bruce springsteen|springsteen;0.4
Bob Dylan (none)|bob dylan|dylan;0.4
Led Zeppelin (none)|led zeppelin|zeppelin;0.4
AC/DC (none)|acdc|ac dc|ac/dc;0.4
Journey (none)|journey;0.4
Backstreet Boys (none)|backstreet boys;0.4
Bob Marley (none)|bob marley;0.4
Creedence Clearwater Revival (none, but five number twos)|creedence|ccr|creedence clearwater revival;0.4
""", POP, ['A general word (name one artist)|singer|band|rapper|artist|musician'])
for _t in (5, 10, 2, 20, 14):
    closest(f'Name a singer or band with closest to {_t} number-one songs on the Billboard Hot 100 (through 2025)', POP, 'k-numberones', 'numberones', _t, f'{_t} number ones', NO1,
            lambda v: 'no number ones' if v < 1 else ('1 number one' if v == 1 else f'{int(v)} number ones'), 'ratio', 3)
