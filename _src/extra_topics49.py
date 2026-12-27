# Batch 49 (27 Dec): four more brand-new Closest subjects for the old repeat slots (row r=2). The number players see is the SECOND target.

DST = _nl('deserts', """
Antarctica (the biggest desert on Earth)|antarctica|antarctic desert|antarctic;5500000
The Arctic|arctic|arctic desert;5400000
The Sahara|sahara|sahara desert;3600000
The Arabian Desert|arabian desert|arabian;900000
The Gobi|gobi|gobi desert;500000
The Libyan Desert|libyan desert;420000
The Kalahari|kalahari|kalahari desert;360000
The Patagonian Desert|patagonian desert|patagonia;260000
The Empty Quarter (Rub' al Khali)|empty quarter|rub al khali|rub' al khali;250000
The Chihuahuan Desert|chihuahuan desert|chihuahuan|chihuahua desert;193000
The Great Basin Desert|great basin|great basin desert;190000
The Syrian Desert|syrian desert;190000
The Nubian Desert|nubian desert;150000
The Great Victoria Desert|great victoria desert|great victoria;135000
The Karakum|karakum|karakum desert;135000
The Colorado Plateau|colorado plateau;130000
The Taklamakan|taklamakan|taklamakan desert|taklimakan;130000
The Kyzylkum|kyzylkum|kyzylkum desert;115000
The Great Sandy Desert|great sandy desert|great sandy;110000
The Sonoran Desert|sonoran desert|sonoran|sonora desert;100000
The Thar Desert|thar desert|thar|great indian desert;77000
The Tanami Desert|tanami;71000
The Simpson Desert|simpson desert|simpson;68000
The Gibson Desert|gibson desert|gibson;60000
The Danakil Desert|danakil;52000
The Mojave|mojave|mojave desert|mohave;48000
The Atacama|atacama|atacama desert;41000
The Ordos Desert|ordos;35000
The Namib|namib|namib desert;31000
Joshua Tree National Park|joshua tree;1240
Monument Valley;140
Dasht-e Kavir (Iran's Great Salt Desert)|dasht-e kavir|dasht e kavir|kavir|great salt desert;30000
The Nefud|nefud|an nafud|nafud;25000
The Sinai|sinai|sinai desert;23000
Dasht-e Lut|dasht e lut|lut desert|lut;20000
The Cholistan Desert|cholistan;10000
The Red Desert (Wyoming)|red desert;9300
The Painted Desert|painted desert;7500
The Colorado Desert (California)|colorado desert;7000
The Negev|negev|negev desert;5000
Salar de Uyuni (the Bolivian salt flat)|salar de uyuni|uyuni|bolivian salt flats;4086
The Great Salt Lake Desert|great salt lake desert|bonneville desert;4000
Death Valley;3000
The Black Rock Desert (home of Burning Man)|black rock desert|black rock|burning man;1000
Lencois Maranhenses (Brazil's dunes)|lencois maranhenses|lençóis maranhenses;600
The Judean Desert|judean desert|judaean desert;580
Wadi Rum;280
White Sands (New Mexico)|white sands;275
The Tabernas Desert (Spain)|tabernas;110
The Alvord Desert (Oregon)|alvord desert|alvord;84
The Bonneville Salt Flats|bonneville salt flats|bonneville|salt flats;46
Great Sand Dunes (Colorado)|great sand dunes;30
The Carcross Desert (Yukon, called the world's smallest)|carcross desert|carcross;1
The Desert of Maine (40 acres)|desert of maine;0.06
""", GEO, ['A general word (name one specific desert)|desert|a desert|sand|dunes|dune|oasis',
           'That is the sweet kind (one S for sand, two for seconds)|dessert|ice cream|cake|pie|brownie',
           'A region, not a desert (name one of the deserts in it)|outback|australian outback|australia|arizona|nevada|egypt|africa|middle east|las vegas|texas|new mexico|utah|siberia|great plains|tundra|saudi arabia|mongolia|chile|india|israel|china|mexico|california|namibia|libya|iran|peru|morocco|dubai|baja|colorado'])
def _fmt_dst(v):
    if v >= 1e6: return f'about {v / 1e6:g} million square miles'
    return f'about {int(v):,} square miles' if v >= 1 else 'about 40 acres'
for _t, _s in ((1000000, '1 million'), (50000, '50,000'), (3000000, '3 million'), (200000, '200,000'), (5000, '5,000')):
    closest(f'Name a desert that covers closest to {_s} square miles', GEO, 'k-deserts', 'deserts', _t, _s + ' square miles', DST, _fmt_dst, 'ratio', 10)

BXW = _nl('boxwins', """
Willie Pep;229
Archie Moore;186
Sugar Ray Robinson;174
Julio Cesar Chavez|julio césar chávez|chavez|jc chavez;107
Roberto Duran|roberto durán|duran;103
Carlos Monzon|carlos monzón|monzon;87
Emile Griffith;85
Jake LaMotta|lamotta|raging bull;83
Hector Camacho|héctor camacho|macho camacho|camacho;79
Butterbean (Eric Esch)|butterbean|eric esch;77
Alexis Arguello|alexis argüello|arguello;77
George Foreman|foreman;76
George Chuvalo|chuvalo;73
Larry Holmes|holmes;69
Marco Antonio Barrera|barrera;67
Rocky Graziano|graziano;67
Max Baer|baer;66
Gene Tunney|tunney;65
Roy Jones Jr.|roy jones jr|roy jones;66
Joe Louis|louis|brown bomber;66
Wladimir Klitschko|wladimir|klitschko;64
Marvin Hagler|hagler|marvelous marvin hagler;62
Thomas Hearns|hearns|tommy hearns;61
Shannon Briggs|briggs;60
Rocky Balboa (57 wins by the end of the films)|rocky balboa|rocky;57
Muhammad Ali|ali|cassius clay;56
Max Schmeling|schmeling;56
Juan Manuel Marquez|juan manuel márquez|marquez;56
Carmen Basilio|basilio;56
Bernard Hopkins|hopkins;55
Floyd Patterson|patterson;55
Tim Witherspoon|witherspoon;55
Jack Dempsey|dempsey;54,61
Jerry Quarry|quarry;53
Erik Morales|érik morales|morales;52
Winky Wright;51
Mike Tyson|tyson|iron mike;50
Floyd Mayweather Jr.|floyd mayweather|mayweather|money mayweather|floyd;50
Sonny Liston|liston;50
Vinny Paz (Pazienza)|vinny paz|vinny pazienza|pazienza;50
Rocky Marciano|marciano;49
Shane Mosley|mosley|sugar shane mosley;49
Christy Martin;49
Tommy Morrison|morrison;48
Peter McNeeley|mcneeley;47
Joe Calzaghe|calzaghe;46
James J. Braddock (the Cinderella Man)|james braddock|braddock|cinderella man|jim braddock;46
Ricky Hatton|hatton;45
Vitali Klitschko|vitali;45
Chris Eubank|eubank;45
Evander Holyfield|holyfield;44
Salvador Sanchez|salvador sánchez;44
Zab Judah|judah;44
Bonecrusher Smith|james bonecrusher smith|bonecrusher;44
Riddick Bowe|bowe;43
Ron Lyle|lyle;43
Terence Crawford|crawford|bud crawford;42
Gennady Golovkin|ggg|golovkin|triple g;42
Ken Norton|norton;42
Felix Trinidad|félix trinidad|trinidad|tito trinidad;42
Nigel Benn|benn;42
Tex Cobb|randall tex cobb;42
Lennox Lewis|lewis;41
Miguel Cotto|cotto;41
Pernell Whitaker|whitaker|sweet pea;40
Arturo Gatti|gatti;40
Kell Brook|brook;40
Frank Bruno|bruno;40
Henry Cooper|cooper;40
Jimmy Ellis;40
Oscar De La Hoya|de la hoya|golden boy;39
Aaron Pryor|pryor;39
Buster Douglas|james buster douglas|douglas;38
Micky Ward|irish micky ward|mickey ward;38
Sugar Ray Leonard|leonard|ray leonard;36
Naseem Hamed|prince naseem|naseem;36
Ray Mercer|mercer;36
Amir Khan|khan;34
Carl Froch|froch;33
Joe Frazier|frazier|smokin joe;32
Andre Ward;32
Barry McGuigan|mcguigan;32
Michael Spinks;31
Tony Bellew|bellew;30
Ray Mancini|boom boom mancini|mancini;29
Gerry Cooney|cooney;28
Rubin "Hurricane" Carter|hurricane carter|rubin carter|the hurricane;27
Jack Johnson (54 on the record books, 73 counting newspaper decisions)|jack johnson;54,73
David Haye|haye;28
Leon Spinks|spinks;26
Ingemar Johansson|johansson;26
Laila Ali;24
Ann Wolfe;24
Vasiliy Lomachenko|lomachenko|loma|vasyl lomachenko;18
Lucia Rijker|rijker;17
Conor McGregor (0 wins as a pro boxer)|conor mcgregor|mcgregor;0.5
Logan Paul (0 wins as a pro boxer)|logan paul;0.5
""", SP, ['A general word (name one specific boxer)|boxer|a boxer|fighter|heavyweight|champion|champ',
          'Still fighting at the end of 2025 (retired boxers only)|canelo|canelo alvarez|saul alvarez|manny pacquiao|pacquiao|pacman|tyson fury|fury|oleksandr usyk|usyk|anthony joshua|joshua|deontay wilder|wilder|jake paul|gervonta davis|tank davis|devin haney|haney|ryan garcia|shakur stevenson|naoya inoue|inoue|dmitry bivol|bivol|artur beterbiev|beterbiev|david benavidez|benavidez|errol spence|claressa shields|katie taylor|amanda serrano|andy ruiz|teofimo lopez|manny paquiao|manny pacquio|pacquio|paquiao|canelo álvarez',
          'Which Sugar Ray? (Leonard or Robinson)|sugar ray',
          'Not a boxer (boxing wins only)|khabib|jon jones|ronda rousey|hulk hogan|john cena|the rock|bruce lee|chuck norris|apollo creed|ivan drago|clubber lang|creed|adonis creed|mr t|tommy gunn'])
for _t in (30, 50, 100, 40, 70):
    closest(f'Name a retired boxer who finished with closest to {_t} professional wins', SP, 'k-boxwins', 'boxwins', _t, f'{_t} wins', BXW,
            lambda v: 'no wins' if v < 1 else f'{int(v)} wins', 'ratio', 3)

STP = _nl('stairs', """
The Niesen Railway stairs (Switzerland, the longest stairway anywhere)|niesen|niesen railway stairs|niesenbahn;11674
Mount Tai (China)|mount tai|mt tai|tai shan|taishan;6660
Adam's Peak (Sri Lanka)|adams peak|sri pada;5500
The Florli stairs (Norway)|florli|flørli|florli stairs;4444
The Haiku Stairs (Oahu's Stairway to Heaven)|haiku stairs|stairway to heaven|haiku;3922
Mount Sinai's Steps of Penitence|mount sinai|steps of penitence|mt sinai;3750
The Chand Baori stepwell (India)|chand baori|stepwell;3500
The Burj Khalifa (to level 160)|burj khalifa;2909
The Manitou Incline (Colorado)|manitou incline|manitou springs incline|the incline;2744
One World Trade Center|one world trade center|freedom tower|world trade center|one wtc;2226
The Willis (Sears) Tower|willis tower|sears tower;2109
Taipei 101;2046
The CN Tower|cn tower;1776
The Eiffel Tower|eiffel tower;1665
The Empire State Building (to the 86th floor)|empire state building|empire state;1576
Kotohira Shrine (Japan)|kotohira|kotohiragu|konpira;1368
The Sydney Harbour Bridge climb|sydney harbour bridge|sydney harbor bridge|bridgeclimb;1332
The Tiger Cave Temple (Thailand)|tiger cave temple|tiger temple;1260
Sigiriya (Sri Lanka's Lion Rock)|sigiriya|lion rock;1200
The Gateway Arch (its emergency stairs)|gateway arch|st louis arch|the arch;1076
The Koko Head stairs (Hawaii)|koko head|koko crater;1048
Yamadera (Japan)|yamadera;1015
Heaven's Gate at Tianmen Mountain|tianmen mountain|heavens gate|tianmen;999
The Washington Monument|washington monument;897
The Space Needle|space needle;848
875 North Michigan, Chicago (the John Hancock Center)|john hancock center|hancock tower|hancock center|john hancock building|hancock;1632
The Strat (Las Vegas)|stratosphere|the strat|strat;1455
Tokyo Tower (to the main deck)|tokyo tower;600
The Monastery at Petra|petra|petra monastery;800
Ulm Minster (the tallest church)|ulm minster|ulm cathedral|ulm;768
The Rock of Guatape (Colombia)|guatape|el penol|guatapé|el peñol;740
Santorini (the port up to Fira)|santorini|fira;588
St. Peter's Basilica (to the top of the dome)|st peters basilica|st peters|vatican|saint peters basilica|st peters dome;551
Cologne Cathedral|cologne cathedral;533
St. Paul's Cathedral (London)|st pauls cathedral|st pauls|saint pauls;528
The Asinelli Tower (Bologna)|asinelli tower|bologna tower|asinelli;498
Florence's Duomo|florence duomo|duomo|florence cathedral|brunelleschis dome|il duomo;463
Giotto's Bell Tower (Florence)|giottos bell tower|giottos campanile|giotto;414
Siena's Torre del Mangia|torre del mangia|siena tower;400
Notre-Dame's towers|notre dame|notre-dame|notre dame towers;387,424
The Statue of Liberty (to the crown)|statue of liberty;354,377
Bruges Belfry|belfry of bruges|bruges belfry|bruges;366
El Castillo at Chichen Itza (91 on each side, one for each day of the year)|chichen itza|el castillo|chichén itzá|mayan pyramid;365
The US Capitol dome|us capitol|capitol|capitol dome|capitol building;365
Mont-Saint-Michel|mont saint michel|mont st michel;350
St. Stephen's Cathedral (Vienna)|st stephens cathedral|stephansdom|st stephens;343
Big Ben (to the belfry)|big ben|elizabeth tower;334
The Monument (London)|the monument|monument to the great fire;311
Sacre-Coeur's dome (Paris)|sacre coeur|sacré-cœur|sacre-coeur;300
The Bunker Hill Monument|bunker hill monument|bunker hill;294
The Scott Monument (Edinburgh)|scott monument;287
The Arc de Triomphe|arc de triomphe;284
The Batu Caves (Malaysia)|batu caves;272
The Tian Tan Buddha (Hong Kong)|tian tan buddha|big buddha|giant buddha;268
The Cape Hatteras Lighthouse|cape hatteras lighthouse|cape hatteras|hatteras lighthouse;257
The Leaning Tower of Pisa|leaning tower of pisa|tower of pisa|leaning tower|pisa;251,294
Milan Cathedral (to the roof)|milan cathedral|milan duomo|duomo di milano;251
The Montmartre stairs (Rue Foyatier)|montmartre|montmartre stairs|rue foyatier;222
Christ the Redeemer (the climb before the escalators)|christ the redeemer;220
The Currituck Beach Lighthouse|currituck lighthouse|currituck beach lighthouse|currituck|corolla lighthouse;220
The St. Augustine Lighthouse|st augustine lighthouse|saint augustine lighthouse;219
The Bodie Island Lighthouse|bodie island lighthouse|bodie island|bodie lighthouse;214
Tower Bridge (up to the walkways)|tower bridge;206
The Assateague Lighthouse|assateague lighthouse|assateague|chincoteague lighthouse;175
Covent Garden tube station|covent garden|covent garden station;193
The Potemkin Stairs (Odesa)|potemkin stairs|potemkin steps|odessa steps;192
The Spanish Steps (Rome)|spanish steps;135
The "Joker" stairs (the Bronx)|joker stairs|joker steps;132
The Lincoln Memorial (from the reflecting pool)|lincoln memorial;87
The "Exorcist" steps (Georgetown)|exorcist steps|exorcist stairs|the exorcist steps;75
The "Rocky" steps (Philadelphia Museum of Art)|rocky steps|philadelphia museum of art|rocky stairs|art museum steps|philadelphia art museum;72
""", GEO, ['A general word (name one specific place)|stairs|staircase|steps|tower|lighthouse|skyscraper|stadium|a staircase|escalator',
           'No stairs to count (or no dependable number)|great wall of china|great wall|great pyramid|pyramids|pyramid|mount everest|everest|machu picchu|grand canyon|hogwarts|stonehenge|golden gate bridge|hoover dam|taj mahal|colosseum|mount rushmore|white house|sagrada familia|angkor wat|mount fuji|monticello|jefferson memorial|chrysler building|sydney opera house|london eye|tower of london|petronas towers|shanghai tower|tokyo skytree|sistine chapel|tower of babel|rapunzel tower|rapunzels tower|old point comfort lighthouse|temple of the sun|buckingham palace|louvre|pentagon|disney castle|cinderella castle|niagara falls|carillon|byrd park carillon'])
for _t, _s in ((1500, '1,500'), (300, '300'), (100, '100'), (3000, '3,000'), (600, '600')):
    closest(f'Name a tower, monument or famous staircase you can climb that has closest to {_s} steps', GEO, 'k-stairs', 'stairs', _t, _s + ' steps', STP,
            lambda v: f'{int(v):,} steps', 'ratio', 4)

BDL = _nl('bodylen', """
All your blood vessels laid end to end (the textbook figure is 60,000 miles)|blood vessels|veins|capillaries|all the blood vessels;3800000000
The DNA in one cell, stretched out (about 6.5 feet)|dna|dna strand|dna in a cell;79
The intestines, both together (about 25 feet)|intestines|intestine|guts|bowels;300
The small intestine (about 22 feet)|small intestine;264
An average American man, head to toe|man|height|body|whole body|a man|adult man|person;69
An average American woman, head to toe|woman|a woman|adult woman;63.5
The large intestine (about 5 feet)|large intestine|colon;60
A leg (hip to ankle)|leg|legs;34
An arm (shoulder to fingertip)|arm|arms;30
The spine|spine|backbone|spinal column|back|vertebral column;28
The sartorius (the longest muscle, down the thigh)|sartorius|longest muscle;22
The umbilical cord|umbilical cord;22
The head, measured around (hat size)|head circumference|hat size;22
A newborn baby, head to toe|newborn|baby|newborn baby|infant;20
The femur (thigh bone)|femur|thigh bone|thigh|thighbone;19
The spinal cord|spinal cord;18
The tibia (shin bone)|tibia|shin|shin bone|shinbone;17
The fibula|fibula|calf bone;16
The humerus (upper arm bone)|humerus|upper arm|upper arm bone;14
The aorta|aorta|artery|main artery;12
The ureter (kidney to bladder)|ureter;11
The ulna (forearm bone)|ulna|forearm|forearm bone;11
A foot (an average man's)|foot|feet;10.5
The radius (the other forearm bone)|radius;10
The esophagus|esophagus|throat|food pipe|gullet;10
The stomach|stomach|belly;10
The duodenum (its name means "twelve fingers")|duodenum;10
A lung|lung|lungs;9.5
The longest rib|rib|ribs;9.5
The head, chin to crown|head|skull|face;9
A hand span (thumb tip to pinky tip)|hand span|handspan;8.5
A hand (wrist to fingertip)|hand|hands;7.6
The breastbone (sternum)|sternum|breastbone|breast bone;6.7
The brain (front to back)|brain;6.5
The liver|liver;6
The pancreas|pancreas;6
The collarbone|collarbone|clavicle|collar bone;6
The shoulder blade|shoulder blade|scapula;6
The Achilles tendon|achilles tendon|achilles|achilles heel;6
The heart|heart;5
The neck|neck;4.5
The trachea (windpipe)|trachea|windpipe;4.5
A kidney|kidney|kidneys;4.5
The spleen|spleen;4.5
A fallopian tube|fallopian tube|fallopian tubes;4.5
The tongue (root to tip)|tongue;4
The middle finger|middle finger;3.7
The appendix;3.5
The gallbladder|gallbladder|gall bladder;3.5
The ring finger|ring finger;3.3
The index finger|index finger|finger|fingers|pointer finger;3
The uterus|uterus|womb;3
The thumb|thumb|thumbs;2.7
An ear|ear|ears;2.5
The pinky finger|pinky|pinky finger|little finger;2.4
The nose|nose;2.2
The kneecap|kneecap|knee cap|patella|knee;2
The big toe|big toe|toe|toes;2
The thyroid|thyroid;2
The optic nerve|optic nerve;2
The tailbone|tailbone|coccyx|tail bone;1.5
The Eustachian tube|eustachian tube;1.4
The cochlea, uncoiled|cochlea;1.3
A canine tooth, root and all (the longest tooth)|canine tooth|canine|tooth|teeth|fang;1.06
The eyeball|eyeball|eye|eyes;0.95
The ear canal|ear canal;1
The little toe|little toe|pinky toe|baby toe|pinkie toe;1
The larynx (voice box)|larynx|voice box;1.75
Vocal cords|vocal cords|vocal cord;0.75
The uvula|uvula;0.6
An eyelash|eyelash|eyelashes;0.4
The pituitary gland (about the size of a pea)|pituitary gland|pituitary;0.4
The eardrum|eardrum|ear drum;0.35
The hammer bone in the ear (malleus)|malleus|hammer bone|hammer;0.3
The anvil bone in the ear (incus)|incus|anvil|anvil bone;0.28
The stapes (the stirrup bone in the ear, the smallest bone)|stapes|stirrup|stirrup bone|smallest bone;0.12
""", SCI, ['A general word (name one specific part)|bone|muscle|organ|limb|body part|nerve|vein|a bone|tendon|gland|joint',
           'No fixed length to give|hair|beard|fingernail|nail|nails|skin|blood|belly button|elbow|ankle|wrist|hip|heel|shoulder|jaw|eyebrow|lip|lips|bladder|waist|chest|butt|chin|forehead|cheek|torso|palm|pelvis|bicep|biceps|quad|quads|hamstring|tricep|abs|jawbone|mandible|breast|breasts|boob|boobs|penis|vagina|testicle|testicles|balls|nipple|calf|glute|glutes|buttocks|mouth|eyelid|knuckle'])
def _fmt_bdl(v):
    if v >= 1e6: return 'about 60,000 miles'
    return f'about {v:g} inches' if v != 1 else 'about 1 inch'
for _t, _s in ((3, '3 inches'), (10, '10 inches'), (20, '20 inches'), (1, '1 inch'), (60, '60 inches')):
    closest(f'Name a part of the human body that is closest to {_s} long (in a typical adult)', SCI, 'k-bodylen', 'bodylen', _t, _s, BDL, _fmt_bdl, 'ratio', 4)
