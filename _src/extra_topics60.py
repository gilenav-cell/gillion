# Batch 60 (27 Dec): Closest round 34, eight brand-new subjects, chosen for exact figures. The number players see is the SECOND target.

BRD = _nl('bardyear', """
The Two Gentlemen of Verona|two gentlemen of verona;1590
Henry VI|henry vi|henry the sixth|henry 6;1591
Richard III|richard iii|richard the third|richard 3;1592
The Taming of the Shrew|taming of the shrew;1592
Titus Andronicus|titus;1592
The Comedy of Errors|comedy of errors;1594
Romeo and Juliet|romeo & juliet;1595
A Midsummer Night's Dream|midsummer nights dream|a midsummer nights dream|midsummer;1595
Richard II|richard ii|richard the second|richard 2;1595
The Merchant of Venice|merchant of venice;1596
The Merry Wives of Windsor|merry wives of windsor;1597
Henry IV|henry iv|henry the fourth|henry 4;1597
Much Ado About Nothing|much ado;1598
Julius Caesar|caesar;1599
Henry V|henry v|henry the fifth|henry 5;1599
As You Like It;1599
Hamlet;1600
Twelfth Night|12th night;1601
Othello;1603
Measure for Measure;1604
King Lear|lear;1605
Macbeth;1606
Antony and Cleopatra|antony & cleopatra;1606
Coriolanus;1608
The Winter's Tale|winters tale|the winters tale;1610
The Tempest|tempest;1611
Henry VIII|henry viii|henry the eighth|henry 8;1613
""", 'Books', ['A general word (name one play)|play|shakespeare|a play|tragedy|comedy', 'Not a Shakespeare play|doctor faustus|waiting for godot|death of a salesman|oedipus|les miserables|the crucible|our town|west side story|the lion king|canterbury tales'])
for _t in (1595, 1605, 1611, 1590, 1600):
    closest(f'Name a Shakespeare play written closest to {_t}', 'Books', 'k-bardyear', 'bardyear', _t, str(_t), BRD, lambda v: f'about {int(v)}', 'abs', 12)

_NPS = {'California': 9, 'Alaska': 8, 'Utah': 5, 'Colorado': 4, 'Arizona': 3, 'Florida': 3, 'Washington': 3, 'Hawaii': 2, 'South Dakota': 2, 'Texas': 2, 'Montana': 2, 'Wyoming': 2, 'New Mexico': 2, 'Nevada': 2,
        'Tennessee': 1, 'North Carolina': 1, 'Virginia': 1, 'Maine': 1, 'Ohio': 1, 'Michigan': 1, 'Minnesota': 1, 'Oregon': 1, 'Kentucky': 1, 'Arkansas': 1, 'South Carolina': 1, 'North Dakota': 1, 'Idaho': 1, 'Indiana': 1,
        'Missouri': 1, 'West Virginia': 1}
_NONE = ['Alabama', 'Connecticut', 'Delaware', 'Georgia', 'Illinois', 'Iowa', 'Kansas', 'Louisiana', 'Maryland', 'Massachusetts', 'Mississippi', 'Nebraska', 'New Hampshire', 'New Jersey', 'New York', 'Oklahoma', 'Pennsylvania',
         'Rhode Island', 'Vermont', 'Wisconsin']
SNP = _nl('statenps', '\n' + '\n'.join(f'{n};{v}' for n, v in _NPS.items()) + '\n' + '\n'.join(f'{n} (none)|{n.lower()};0.01' for n in _NONE) + '\n', GEO, ['A general word (name one state)|state|a state|park'])
for _t in (2, 5, 1, 8, 3):
    closest(f'Name a US state that is home to closest to {_t} national parks (the 63 full "National Parks", counting a park for each state it touches)', GEO, 'k-statenps', 'statenps', _t, f'{_t} national parks', SNP,
            lambda v: 'no national parks' if v < 1 else ('1 national park' if v == 1 else f'{int(v)} national parks'), 'abs', 5)

EUJ = _nl('eujoin', """
France;1957
Germany;1957
Italy;1957
Belgium;1957
The Netherlands|netherlands|holland;1957
Luxembourg;1957
The United Kingdom (it left in 2020)|uk|united kingdom|britain|england|great britain;1973
Ireland;1973
Denmark;1973
Greece;1981
Spain;1986
Portugal;1986
Austria;1995
Sweden;1995
Finland;1995
Poland;2004
Czechia|czech republic|czech;2004
Hungary;2004
Slovakia;2004
Slovenia;2004
Estonia;2004
Latvia;2004
Lithuania;2004
Malta;2004
Cyprus;2004
Romania;2007
Bulgaria;2007
Croatia;2013
""", GEO, ['A general word (name one country)|country|europe|a country', 'In Europe, but never a member|switzerland|norway|iceland|russia|turkey|ukraine|serbia|scotland|monaco|vatican|albania|belarus|bosnia|liechtenstein|montenegro'])
for _t in (1975, 1990, 2010, 1957, 2000):
    closest(f'Name a country that joined the European Union (or the community that became it) closest to {_t}', GEO, 'k-eujoin', 'eujoin', _t, str(_t), EUJ, lambda v: str(int(v)), 'abs', 30)

FCS = _nl('faces', """
Spaceship Earth at Epcot (triangle panels)|spaceship earth|epcot|epcot ball;11324
A golf ball (dimples)|golf ball;336
A soccer ball (panels)|soccer ball|buckyball|truncated icosahedron;32
An icosahedron (a 20-sided die)|icosahedron|d20|20 sided die|twenty sided die;20
A volleyball (panels)|volleyball;18
A dodecahedron (a 12-sided die)|dodecahedron|d12|12 sided die;12
A 10-sided die|d10|10 sided die|ten sided die;10
An octahedron (an 8-sided die)|octahedron|d8|8 sided die;8
A basketball (panels)|basketball;8
A hexagonal prism (an unsharpened pencil)|hexagonal prism|pencil;8
A cube|cube|die|dice|box|brick|rubiks cube|cuboid|rectangular prism;6
A square pyramid (the Great Pyramid)|pyramid|square pyramid|great pyramid;5
A triangular prism (a tent, a Toblerone box)|triangular prism|prism|tent|toblerone;5
A tetrahedron (a 4-sided die)|tetrahedron|d4|triangular pyramid|4 sided die;4
A football (panels)|football;4
A cylinder (a can)|cylinder|can;3
A cone|cone|ice cream cone|traffic cone;2
A hemisphere (half a ball)|hemisphere|dome;2
A baseball (two pieces of leather)|baseball;2
A sphere|sphere|ball|globe|orb;1
A donut shape (a torus)|torus|donut|doughnut;1
""", SCI, ['A general word (name one solid shape or ball)|shape|solid|3d shape|polygon', 'Flat shapes have sides, not faces (name a solid)|square|triangle|circle|hexagon|octagon|pentagon|rectangle|stop sign'])
for _t in (6, 12, 20, 2, 300):
    closest(f'Name a solid shape or a ball with closest to {_t} faces (flat or curved) or panels', SCI, 'k-faces', 'faces', _t, f'{_t} faces', FCS, lambda v: '1 face' if v == 1 else f'{int(v):,} faces or panels', 'ratio', 3)

MVN = _nl('movienum', """
A Million Ways to Die in the West|million ways to die in the west;1000000
20,000 Leagues Under the Sea|20000 leagues under the sea|20000 leagues;20000
10,000 BC|10000 bc;10000
Blade Runner 2049;2049
2012;2012
2001: A Space Odyssey|2001|2001 a space odyssey;2001
1917;1917
1776;1776
1408;1408
500 Days of Summer|(500) days of summer;500
Fahrenheit 451;451
300;300
127 Hours;127
102 Dalmatians;102
101 Dalmatians|one hundred and one dalmatians;101
88 Minutes;88
Around the World in 80 Days;80
Passenger 57;57
54;54
50 First Dates;50
50/50|50 50|fifty fifty;50
47 Ronin;47
42;42
The 40-Year-Old Virgin|40 year old virgin|the 40 year old virgin;40
The 39 Steps|39 steps;39
Miracle on 34th Street;34
28 Days Later;28
27 Dresses;27
22 Jump Street;22
21 Jump Street;21
21 Grams;21
17 Again;17
Stalag 17;17
Sixteen Candles|16 candles;16
Apollo 13;13
13 Going on 30;13
Friday the 13th|friday the thirteenth;13
12 Angry Men|twelve angry men;12
12 Years a Slave|twelve years a slave;12
12 Monkeys|twelve monkeys;12
The Dirty Dozen|dirty dozen;12
Ocean's Twelve|oceans twelve|oceans 12;12
Ocean's Eleven|oceans eleven|oceans 11;11
10 Things I Hate About You|ten things i hate about you;10
The Ten Commandments|ten commandments;10
10 Cloverfield Lane;10
District 9;9
The Whole Nine Yards|whole nine yards;9
8 Mile;8
The Hateful Eight|hateful eight|hateful 8;8
Super 8;8
Ocean's 8|oceans 8|oceans eight;8
Se7en|seven;7
The Magnificent Seven|magnificent seven|magnificent 7;7
Seven Samurai;7
Seven Pounds;7
The Sixth Sense|sixth sense;6
The Fifth Element|fifth element;5
Fast Five;5
Fantastic Four|fantastic 4;4
Four Weddings and a Funeral;4
Three Amigos|the three amigos;3
Three Men and a Baby;3
Three Billboards Outside Ebbing, Missouri|three billboards;3
2 Fast 2 Furious;2
The Two Towers|two towers;2
""", POP, ['A general word (name one movie)|movie|film|sequel'])
for _t in (10, 50, 100, 5, 1000):
    closest(f'Name a movie with a number in its title, closest to {_t} (a sequel number does not count)', POP, 'k-movienum', 'movienum', _t, str(_t), MVN, lambda v: f'{int(v):,}', 'ratio', 3)

TZN = _nl('timezones', """
France (counting its overseas territories)|france;12
Russia;11
The United States (counting its territories)|usa|us|america|united states;11
The United Kingdom (counting its territories)|uk|united kingdom|britain|england;9
Australia (counting its territories)|australia;8
Canada;6
Denmark (counting Greenland)|denmark;5
New Zealand (counting its territories)|new zealand;5
Brazil;4
Mexico;4
Chile;3
Indonesia;3
Kiribati;3
Spain (the Canary Islands are an hour behind)|spain;2
Portugal;2
Mongolia;2
Ecuador (the Galapagos)|ecuador;2
Papua New Guinea;2
China (one, for the whole country)|china;1
India;1
Japan;1
Germany;1
Italy;1
Argentina;1
Egypt;1
South Korea|korea;1
Saudi Arabia;1
Kazakhstan (one since 2024)|kazakhstan;1
""", GEO, ['A general word (name one country)|country|a country|time zone'])
for _t in (6, 4, 1, 11, 2):
    closest(f'Name a country that keeps closest to {_t} time zones', GEO, 'k-timezones', 'timezones', _t, f'{_t} time zones', TZN, lambda v: '1 time zone' if v == 1 else f'{int(v)} time zones', 'abs', 5)

WND = _nl('windscale', """
An EF5 tornado|ef5|ef 5|f5|f5 tornado|ef5 tornado;200
An EF4 tornado|ef4|ef 4|f4|ef4 tornado;166
A Category 5 hurricane|category 5|cat 5|category five|category 5 hurricane;157
An EF3 tornado|ef3|ef 3|f3|ef3 tornado;136
A Category 4 hurricane|category 4|cat 4|category four|category 4 hurricane;130
A Category 3 hurricane|category 3|cat 3|category three|category 3 hurricane;111
An EF2 tornado|ef2|ef 2|f2|ef2 tornado;111
A Category 2 hurricane|category 2|cat 2|category two|category 2 hurricane;96
An EF1 tornado|ef1|ef 1|f1 tornado|ef1 tornado;86
A Category 1 hurricane|category 1|cat 1|category one|hurricane|category 1 hurricane|hurricane force;74
An EF0 tornado|ef0|ef 0|f0|ef0 tornado;65
A severe thunderstorm|severe thunderstorm|thunderstorm|derecho;58
A storm on the Beaufort scale (force 10)|storm|beaufort 10|whole gale;55
A high wind warning|high wind warning;40
A tropical storm|tropical storm;39
A gale|gale;39
A blizzard|blizzard;35
A strong breeze|strong breeze;25
A small craft advisory|small craft advisory;21
A moderate breeze|breeze|moderate breeze;13
A light breeze|light breeze;4
Calm|calm|no wind;0.5
""", SCI, ['A general word (name one storm rating or wind term)|wind|tornado|weather|a storm|windy'])
for _t in (40, 130, 75, 10, 200):
    closest(f'Name a storm rating or official wind term whose winds start at closest to {_t} miles per hour', SCI, 'k-windscale', 'windscale', _t, f'{_t} mph', WND, lambda v: 'under 1 mph' if v < 1 else f'{int(v)} mph and up', 'ratio', 3)

F1T = _nl('f1titles', """
Lewis Hamilton|hamilton;7
Michael Schumacher|schumacher;7
Juan Manuel Fangio|fangio;5
Alain Prost|prost;4
Sebastian Vettel|vettel;4
Max Verstappen|verstappen|max;4
Ayrton Senna|senna;3
Niki Lauda|lauda;3
Nelson Piquet|piquet;3
Jackie Stewart;3
Jack Brabham|brabham;3
Fernando Alonso|alonso;2
Mika Hakkinen|hakkinen|mika häkkinen;2
Jim Clark;2
Emerson Fittipaldi|fittipaldi;2
Jenson Button|button;1
Kimi Raikkonen|raikkonen|kimi|kimi räikkönen;1
Nico Rosberg|rosberg;1
Damon Hill;1
Jacques Villeneuve|villeneuve;1
Nigel Mansell|mansell;1
James Hunt|hunt;1
Mario Andretti|andretti;1
Lando Norris|norris|lando;1
Charles Leclerc (none yet)|charles leclerc|leclerc;0.01
Daniel Ricciardo (none)|daniel ricciardo|ricciardo;0.01
Sergio Perez (none)|sergio perez|perez|checo;0.01
George Russell (none yet)|george russell;0.01
Oscar Piastri (none yet)|oscar piastri|piastri;0.01
Carlos Sainz (none)|carlos sainz|sainz;0.01
Valtteri Bottas (none)|valtteri bottas|bottas;0.01
Stirling Moss (none, the best never to win one)|stirling moss|moss;0.01
Rubens Barrichello (none)|rubens barrichello|barrichello;0.01
""", SP, ['A general word (name one driver)|driver|f1 driver|racer', 'Not a Formula 1 driver|dale earnhardt|jeff gordon|jimmie johnson|richard petty|danica patrick|kyle busch|lightning mcqueen|ricky bobby|speed racer|tony stewart'])
for _t in (2, 3, 7, 1, 5):
    closest(f'Name a Formula 1 driver with closest to {_t} world championships (through 2025)', SP, 'k-f1titles', 'f1titles', _t, f'{_t} titles', F1T,
            lambda v: 'no titles' if v < 1 else ('1 title' if v == 1 else f'{int(v)} titles'), 'abs', 4)
