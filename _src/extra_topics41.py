# Batch 41 (26 Dec, late evening): Closest round 24. Each answer shows the figure used. Figures are from memory; rounded ones say "about".
ELV = numlist('cityelev', """
El Alto;13615
Potosi|potosí;13420
Lhasa;11990
La Paz;11940
Leh;11560
Cusco|cuzco;11150
Leadville;10152
Breckenridge;9600
Quito;9350
Telluride;8750
Bogota|bogotá;8660
Vail;8150
Machu Picchu;7970
Aspen;7908
Mammoth Lakes|mammoth;7880
Addis Ababa;7726
Thimphu;7656
Asmara;7628
Shimla;7470
Sana'a|sanaa;7380
Mexico City;7350
Santa Fe;7199
Laramie;7165
Park City;7000
Taos;6969
Flagstaff;6909
Big Bear Lake|big bear;6752
Steamboat Springs|steamboat;6732
Darjeeling;6700
Durango;6512
Jackson, Wyoming|jackson hole|jackson;6237
Kunming;6200
St. Moritz|saint moritz;6090
Cheyenne;6062
Colorado Springs;6035
Sun Valley;5920
Nairobi;5889
Kabul;5876
Truckee;5817
Johannesburg;5751
Butte;5538
Windhoek;5430
Boulder;5328
Albuquerque;5312
Zermatt;5310
Denver|mile high city|mile high;5280
Srinagar;5200
Kigali;5141
Guadalajara;5138
Fort Collins;5003
Medellin|medellín;4905
Guatemala City;4900
Harare;4865
Bozeman;4820
Kathmandu;4600
Banff;4537
Reno;4505
Ulaanbaatar;4430
Pretoria;4390
Sedona;4350
Salt Lake City|slc;4226
Lusaka;4196
Tehran;3900
Kampala;3900
Brasilia|brasília;3845
San Jose, Costa Rica|san jose costa rica;3840
El Paso;3740
Amarillo;3605
Calgary;3428
Andorra la Vella|andorra;3356
Boone;3333
Tegucigalpa;3250
Missoula;3209
Lubbock;3202
Rapid City;3202
Billings;3123
Bangalore|bengaluru;3020
Boise;2730
Sao Paulo|são paulo;2493
Jerusalem;2474
Tucson;2389
Madrid;2188
Asheville;2134
Blacksburg;2080
Las Vegas|vegas;2001
Innsbruck;1880
Santiago;1870
Lake Placid;1801
Bern;1778
Monterrey;1770
Islamabad;1770
Munich;1700
Zurich;1340
Harrisonburg;1325
Gatlinburg;1289
Geneva;1230
Oklahoma City|okc;1201
Omaha;1090
Phoenix;1086
Atlanta;1050
Roanoke;935
Kansas City;910
Minneapolis;830
Prague;771
Charlotte;751
Indianapolis;715
Cleveland;653
San Antonio;650
Birmingham;644
Lynchburg;630
Vienna;620
Detroit;600
Nashville;597
Chicago;594
Charlottesville;594
Moscow;512
Austin;489
Cincinnati;482
St. Louis|saint louis;466
Louisville;466
Dallas;430
Memphis;337
Los Angeles|la;305
Seattle;175
Richmond|richmond virginia|rva;166
Beijing;143
Tokyo;131
Paris;115
Berlin;112
Houston;80
Cairo;75
Rome;69
San Francisco;52
Philadelphia|philly;39
London;36
New York City|new york|nyc;33
Honolulu;19
Miami;6
San Jose, California|san jose|san jose ca|san jose california;82
Jacksonville;16
Boston;19,46
Portland, Oregon|portland|portland oregon;50
San Diego;62
Orlando;82
Tampa;48
Raleigh;315
Virginia Beach;10
Toronto;249
Edmonton;2116
Delhi|new delhi;709
South Lake Tahoe|lake tahoe|tahoe;6237
Estes Park;7522
Spokane;1843
Knoxville;886
Buffalo;600
Milwaukee;617
Bend;3623
Moab;4026
Provo;4551
A mountain (name a city or town)|mountain|mountains|everest|mount everest|mt everest|pikes peak|kilimanjaro|denali|a mountain;1
New Orleans (most of it is at or below sea level, so it has no score here)|new orleans|nola;1
Amsterdam (at or below sea level, so it has no score here)|amsterdam;1
Death Valley and the Dead Sea (below sea level, and not towns)|death valley|dead sea;1
Colorado (a state — name a city or town)|colorado|utah|wyoming|new mexico|nepal|tibet|bolivia|peru|switzerland;1
""", GEO)
for _ in range(5): ELV.pop(max(ELV))   # listed only so they are turned down by name
for _t, _s in ((5000, '5,000'), (1000, '1,000'), (10000, '10,000'), (100, '100'), (2500, '2,500')):
    closest(f'Name a city or town that sits closest to {_s} feet above sea level', GEO, 'k-cityelev', 'cityelev', _t, _s + ' feet', ELV,
            lambda v: f'about {int(v):,} feet', 'ratio', 4)

EVF = numlist('eventfirst', """
The Epsom Derby|epsom derby;1780
The Boat Race (Oxford vs. Cambridge)|the boat race|boat race|oxford cambridge boat race;1829
The Grand National|grand national;1839
The America's Cup|americas cup|america's cup;1851
The British Open (The Open Championship)|british open|the open|open championship;1860
The Melbourne Cup|melbourne cup;1861
The Belmont Stakes|belmont stakes|belmont;1867
The FA Cup|fa cup;1871
The Preakness Stakes|preakness|preakness stakes;1873
The Kentucky Derby|kentucky derby|derby;1875
Wimbledon;1877
The Westminster Dog Show|westminster dog show|westminster;1877
The US Open (tennis)|us open tennis|us open;1881
The Ashes|ashes;1882
The Army-Navy Game|army navy game|army navy|army-navy;1890
The French Open|french open|roland garros;1891
The Stanley Cup|stanley cup|stanley cup final;1893
The Iron Bowl|iron bowl;1893
The US Open (golf)|us open golf;1895
The Penn Relays|penn relays;1895
The modern Olympics (Summer Games)|olympics|summer olympics|the olympics|olympic games;1896
The Boston Marathon|boston marathon;1897
The Davis Cup|davis cup;1900
The Rose Bowl|rose bowl;1902
The World Series|world series;1903
The Tour de France|tour de france;1903
The Australian Open|australian open;1905
The Isle of Man TT|isle of man tt;1907
The Indianapolis 500|indy 500|indianapolis 500;1911
The Calgary Stampede|calgary stampede;1912
The PGA Championship|pga championship|pga;1916
Copa America|copa américa;1916
The 24 Hours of Le Mans|le mans|24 hours of le mans;1923
The Winter Olympics|winter olympics;1924
The National Spelling Bee|spelling bee|scripps spelling bee;1925
The Ryder Cup|ryder cup;1927
The Monaco Grand Prix|monaco grand prix;1929
The World Cup|world cup|fifa world cup|world cup soccer|soccer world cup|mens world cup;1930
The Commonwealth Games|commonwealth games;1930
The Maccabiah Games|maccabiah games|maccabiah;1932
The MLB All-Star Game|mlb all-star game|all-star game|all star game;1933
The Masters|masters;1934
The Sugar Bowl|sugar bowl;1935
The Orange Bowl|orange bowl;1935
The Heisman Trophy|heisman trophy|heisman;1935
The NFL Draft|nfl draft;1936
The Cotton Bowl|cotton bowl;1937
The NIT|nit;1938
March Madness (the NCAA tournament)|march madness|ncaa tournament|final four;1939
The NBA Finals|nba finals;1947
The College World Series|college world series;1947
The Little League World Series|little league world series;1947
The European Cup (Champions League)|champions league|european cup;1955
The Daytona 500|daytona 500;1959
The Euros (European Championship)|euros|european championship|euro;1960
The Paralympics|paralympics;1960
The Super Bowl|super bowl;1967
The Special Olympics|special olympics;1968
The Peach Bowl|peach bowl;1968
The New York City Marathon|new york city marathon|nyc marathon|new york marathon;1970
The Fiesta Bowl|fiesta bowl;1971
Nathan's Hot Dog Eating Contest|nathans hot dog eating contest|hot dog eating contest;1972
The Iditarod|iditarod;1973
The Players Championship|players championship|the players;1974
The Cricket World Cup|cricket world cup;1975
The World's Strongest Man|worlds strongest man;1977
The Ironman Triathlon|ironman|ironman triathlon;1978
The Dakar Rally|dakar rally|dakar;1979
The Slam Dunk Contest (NBA)|slam dunk contest|dunk contest;1984
WrestleMania;1985
The Home Run Derby|home run derby;1985
The Rugby World Cup|rugby world cup;1987
The Royal Rumble|royal rumble;1988
SummerSlam;1988
The Solheim Cup|solheim cup;1990
The Women's World Cup|womens world cup;1991
The UFC (UFC 1)|ufc|ufc 1;1993
The Presidents Cup|presidents cup;1994
The X Games|x games;1995
The MLS Cup|mls cup;1996
The WNBA Finals|wnba finals;1997
The Puppy Bowl|puppy bowl;2005
The World Baseball Classic|world baseball classic;2006
The CrossFit Games|crossfit games;2007
The NHL Winter Classic|winter classic;2008
Tough Mudder;2010
The Invictus Games|invictus games;2014
The College Football Playoff|college football playoff|cfp;2015
The Pro Bowl|pro bowl;1951
The NBA All-Star Game|nba all-star game|nba all star game;1951
The NHL All-Star Game|nhl all-star game|nhl all star game;1947
The NBA Draft|nba draft;1947
Formula 1 (the world championship)|f1|formula 1|formula one;1950
The NASCAR Cup Series|nascar|nascar cup series|nascar cup;1949
The Premier League|premier league|epl;1992
The BCS National Championship Game|bcs|bcs championship|bcs title game|bcs national championship;1999
The Breeders' Cup|breeders cup;1984
The Travers Stakes|travers stakes|travers;1864
The Henley Royal Regatta|henley regatta|henley;1839
A general word (name one specific event)|event|championship|tournament|championships|tournaments|a tournament|a championship|sports|game|playoffs;1
""", SP)
for _ in range(1): EVF.pop(max(EVF))   # listed only so they are turned down by name
for _t in (1900, 1935, 1970, 1995, 1870):
    closest(f'Name a major sporting event, championship or tournament that was first held closest to {_t}', SP, 'k-eventfirst', 'eventfirst', _t, str(_t), EVF,
            lambda v: str(int(v)), 'abs', 45)

BWY = numlist('broadwayyear', """
Show Boat;1927
Anything Goes;1934
Porgy and Bess;1935
Oklahoma!|oklahoma;1943
Carousel;1945
Annie Get Your Gun;1946
Kiss Me, Kate|kiss me kate;1948
South Pacific;1949
Guys and Dolls;1950
The King and I|king and i;1951
My Fair Lady;1956
West Side Story;1957
The Music Man|music man;1957
The Sound of Music|sound of music;1959
Gypsy;1959
Bye Bye Birdie;1960
Camelot;1960
Hello, Dolly!|hello dolly;1964
Fiddler on the Roof|fiddler;1964
Funny Girl;1964
Man of La Mancha;1965
Cabaret;1966
Hair;1968
Jesus Christ Superstar;1971
Grease;1972
Pippin;1972
A Chorus Line|chorus line;1975
Chicago;1975
The Wiz|wiz;1975
Annie;1977
Evita;1979
Sweeney Todd;1979
42nd Street;1980
Dreamgirls;1981
Cats;1982
Joseph and the Amazing Technicolor Dreamcoat|joseph;1982
La Cage aux Folles|la cage;1983
Sunday in the Park with George;1984
Les Miserables|les mis|les misérables;1987
Into the Woods;1987
The Phantom of the Opera|phantom of the opera|phantom;1988
Miss Saigon;1991
The Secret Garden|secret garden;1991
Beauty and the Beast;1994
Rent;1996
The Lion King|lion king;1997
Ragtime;1998
Mamma Mia!|mamma mia;2001
The Producers|producers;2001
Hairspray;2002
Wicked|wicked the musical;2003
Avenue Q;2003
Spamalot|monty python's spamalot;2005
Jersey Boys;2005
The Color Purple|color purple;2005
Spring Awakening;2006
Legally Blonde;2007
In the Heights;2008
Billy Elliot;2008
Shrek the Musical|shrek;2008
Next to Normal;2009
American Idiot;2010
The Book of Mormon|book of mormon;2011
Newsies;2012
Once;2012
Kinky Boots;2013
Matilda;2013
Aladdin;2014
Hamilton|hamilton the musical;2015
Fun Home;2015
School of Rock;2015
Dear Evan Hansen;2016
Waitress;2016
Come From Away;2017
Anastasia;2017
Frozen;2018
Mean Girls;2018
Hadestown;2019
Moulin Rouge!|moulin rouge;2019
Beetlejuice;2019
Six;2021
MJ the Musical|mj;2022
& Juliet|and juliet;2022
Back to the Future: The Musical|back to the future;2023
The Outsiders|outsiders;2024
Hell's Kitchen|hells kitchen;2024
Pal Joey;1940
On the Town;1944
Brigadoon;1947
Finian's Rainbow|finians rainbow;1947
Peter Pan;1954
The Pajama Game|pajama game;1954
Damn Yankees;1955
How to Succeed in Business Without Really Trying|how to succeed;1961
Oliver!|oliver;1963
Sweet Charity;1966
Mame;1966
1776;1969
Company;1970
Follies;1971
A Little Night Music|little night music;1973
The Rocky Horror Show|rocky horror|rocky horror show|rocky horror picture show;1975
Godspell;1976
Merrily We Roll Along|merrily;1981
Big River;1985
Starlight Express;1987
Chess;1988
City of Angels;1989
Crazy for You;1992
The Who's Tommy|tommy|whos tommy;1993
Sunset Boulevard|sunset blvd;1994
Big;1996
Titanic;1997
Jekyll & Hyde|jekyll and hyde;1997
Footloose;1998
Fosse;1999
Aida;2000
Seussical;2000
The Full Monty|full monty;2000
Urinetown;2001
Thoroughly Modern Millie|modern millie;2002
Movin' Out|movin out|moving out;2002
The Boy from Oz|boy from oz;2003
Little Shop of Horrors|little shop;2003
Dirty Rotten Scoundrels;2005
The Light in the Piazza|light in the piazza;2005
Mary Poppins;2006
Tarzan;2006
The Drowsy Chaperone|drowsy chaperone;2006
Grey Gardens;2006
Xanadu;2007
Young Frankenstein;2007
The Little Mermaid|little mermaid;2008
13;2008
9 to 5|nine to five;2009
Rock of Ages;2009
Memphis;2009
The Addams Family|addams family;2010
Elf;2010
Million Dollar Quartet;2010
Catch Me If You Can;2011
Sister Act;2011
Spider-Man: Turn Off the Dark|spider-man|spiderman|spider man;2011
Bring It On;2012
Cinderella;2013
Big Fish;2013
A Gentleman's Guide to Love and Murder|gentlemans guide;2013
Beautiful: The Carole King Musical|beautiful;2014
Rocky;2014
If/Then|if then;2014
An American in Paris|american in paris;2015
On Your Feet!|on your feet;2015
Something Rotten!|something rotten;2015
Finding Neverland;2015
The Band's Visit|bands visit;2017
SpongeBob SquarePants|spongebob|spongebob the musical;2017
Groundhog Day;2017
Charlie and the Chocolate Factory|charlie and the chocolate factory;2017
The Prom|prom;2018
Pretty Woman;2018
The Cher Show|cher show;2018
King Kong;2018
Tootsie;2019
Ain't Too Proud|aint too proud;2019
Tina: The Tina Turner Musical|tina;2019
Jagged Little Pill;2019
Diana;2021
Mrs. Doubtfire|mrs doubtfire;2021
A Strange Loop|strange loop;2022
Kimberly Akimbo;2022
Some Like It Hot;2022
Shucked;2023
The Great Gatsby|great gatsby|gatsby;2024
The Notebook|notebook;2024
Water for Elephants;2024
A general word (name one specific musical)|musical|show|play|broadway|broadway musical|the musical|a musical|broadway show|theater|theatre;1
Harry Potter and the Cursed Child (a play, not a musical)|harry potter|cursed child|harry potter and the cursed child;1
Heathers (it never ran on Broadway)|heathers|the fantasticks|fantasticks;1
""", POP)
for _ in range(3): BWY.pop(max(BWY))   # listed only so they are turned down by name
for _t in (1950, 1975, 1990, 2005, 2018):
    closest(f'Name a musical that opened on Broadway closest to {_t} (its first Broadway run)', POP, 'k-broadwayyear', 'broadwayyear', _t, str(_t), BWY,
            lambda v: str(int(v)), 'abs', 30)

MOH = numlist('mohs', """
Talc|baby powder;1
Soapstone;1
Graphite|pencil lead;1.5
Lead;1.5
Tin;1.5
Ice;1.5
Gypsum|drywall;2
Sulfur;2
Salt (halite)|salt|halite|rock salt;2.25
Amber;2.25
A fingernail|fingernail|nail;2.5
Gold;2.5
Ivory;2.5
Silver;2.75
Aluminum|aluminium;2.75
Copper;3
Pearl;3
Calcite;3
Marble;3
Limestone;3
A penny|penny|copper penny;3.5
Malachite;3.75
Fluorite;4
Platinum;4.25
Iron;4.5
Apatite;5
Tooth enamel|teeth|tooth;5
Obsidian;5.25
Lapis lazuli|lapis;5.25
Turquoise;5.5
Glass|window glass;5.5
A knife blade|knife blade|knife|steel knife;5.5
Opal;6
Moonstone;6
Feldspar|orthoclase;6
Titanium;6
Hematite;6
Pyrite (fool's gold)|pyrite|fools gold;6.25
Jade;6.5
Tanzanite;6.5
Granite;6.5
A steel file (hardened steel)|steel file|hardened steel|file;6.5
Steel (ordinary)|steel|stainless steel;4.5
Peridot;6.75
Quartz|rose quartz|smoky quartz;7
Amethyst;7
Citrine;7
Onyx;7
Agate;7
Garnet;7
Flint;7
Sand;7
Tourmaline;7.25
Zircon;7.5
Tungsten;7.5
Emerald;7.75
Aquamarine;7.75
Topaz;8
Spinel;8
Cubic zirconia|cz|zirconia;8.25
Ruby;9
Sapphire;9
Corundum;9
Tungsten carbide;9
Moissanite;9.25
Diamond;10
Slate;3
Sandstone;6.5
Morganite;7.75
Alexandrite;8.5
Chrysoberyl;8.5
Beryl;7.75
Zirconium;5
Bone;5
Brass;3
Bronze;3
Nickel;4
Zinc;2.5
Coal;2.5
Chromium|chrome;8.5
Osmium;7
Palladium;4.75
Cobalt;5
Magnesium;2.5
Jasper;7
Tiger's eye|tigers eye|tiger eye;7
Carnelian;7
Aventurine;7
Labradorite;6
Pumice;6
Basalt;6
Porcelain;7
Silicon carbide|carborundum;9.25
Iolite;7.25
Kunzite;6.75
Sodalite;5.75
Rhodonite;6
Amazonite;6.25
A general word (name one specific material)|gem|metal|mineral|stone|rock|crystal|gemstone|jewel|rocks|a rock|gems;1
""", SCI)
for _ in range(1): MOH.pop(max(MOH))   # listed only so they are turned down by name
for _t in (7, 3, 9, 5, 2):
    closest(f'Name a gem, metal, mineral or other material with a hardness closest to {_t} on the Mohs scale (talc is 1, diamond is 10)', SCI, 'k-mohs', 'mohs', _t,
            f'{_t} on the Mohs scale', MOH, lambda v: f'about {v:g} on the Mohs scale', 'abs', 4)

ALB = numlist('albumyear', """
Kind of Blue;1959
Highway 61 Revisited;1965
Pet Sounds;1966
Revolver;1966
Blonde on Blonde;1966
Sgt. Pepper's Lonely Hearts Club Band|sgt pepper|sgt peppers|sergeant pepper;1967
Are You Experienced;1967
The Doors|doors;1967
The White Album|white album;1968
Abbey Road;1969
Tommy;1969
Let It Be;1970
Bridge over Troubled Water;1970
Paranoid;1970
Led Zeppelin IV|led zeppelin 4|zeppelin iv;1971
Tapestry;1971
What's Going On|whats going on;1971
Who's Next|whos next;1971
Sticky Fingers;1971
Blue (Joni Mitchell)|blue;1971
Exile on Main St.|exile on main street;1972
The Dark Side of the Moon|dark side of the moon|dark side|moon;1973
Innervisions;1973
Born to Run;1975
Blood on the Tracks;1975
Hotel California;1976
Songs in the Key of Life;1976
Boston;1976
Rumours|rumors;1977
Saturday Night Fever;1977
Bat Out of Hell;1977
Van Halen (the debut album)|van halen;1978
Off the Wall;1979
The Wall|wall;1979
Back in Black;1980
Thriller;1982
Pyromania;1983
Synchronicity;1983
She's So Unusual|shes so unusual;1983
Purple Rain;1984
Born in the U.S.A.|born in the usa;1984
Like a Virgin;1984
Private Dancer;1984
Whitney Houston (the debut album)|whitney houston;1985
Master of Puppets;1986
Graceland;1986
Slippery When Wet;1986
Licensed to Ill;1986
Control;1986
True Blue;1986
The Joshua Tree|joshua tree;1987
Bad;1987
Appetite for Destruction;1987
Hysteria;1987
Faith;1987
Straight Outta Compton;1988
Like a Prayer;1989
Rhythm Nation 1814|rhythm nation;1989
Paul's Boutique|pauls boutique;1989
No Fences;1990
Nevermind;1991
Ten;1991
Metallica (The Black Album)|black album|the black album|metallica;1991
Achtung Baby;1991
The Chronic|chronic;1992
The Bodyguard (soundtrack)|the bodyguard|bodyguard;1992
Doggystyle;1993
Enter the Wu-Tang (36 Chambers)|enter the wu-tang|36 chambers;1993
Music Box;1993
Illmatic;1994
Ready to Die;1994
Dookie;1994
CrazySexyCool;1994
Cracked Rear View;1994
Jagged Little Pill;1995
(What's the Story) Morning Glory?|whats the story morning glory|morning glory;1995
Tragic Kingdom;1995
Daydream;1995
All Eyez on Me;1996
The Score|score;1996
Reasonable Doubt;1996
Spice;1996
OK Computer;1997
Come On Over;1997
Baduizm;1997
The Miseducation of Lauryn Hill|miseducation of lauryn hill|miseducation;1998
Ray of Light;1998
Wide Open Spaces;1998
...Baby One More Time|baby one more time;1999
Millennium;1999
Enema of the State;1999
Fly;1999
The Marshall Mathers LP|marshall mathers lp;2000
Hybrid Theory;2000
No Strings Attached;2000
Kid A;2000
Parachutes;2000
Stankonia;2000
Oops!... I Did It Again|oops i did it again;2000
The Blueprint|blueprint;2001
Is This It;2001
Discovery;2001
The Eminem Show|eminem show;2002
Justified;2002
A Rush of Blood to the Head|rush of blood to the head;2002
Get Rich or Die Tryin'|get rich or die tryin|get rich or die trying;2003
Speakerboxxx/The Love Below|speakerboxxx|the love below;2003
The Black Album (Jay-Z)|jay-z black album;2003
The College Dropout|college dropout;2004
American Idiot;2004
Confessions;2004
Hot Fuss;2004
Back to Black;2006
FutureSex/LoveSounds|futuresex lovesounds;2006
Graduation;2007
Tha Carter III|tha carter 3|carter iii|carter 3;2008
The Fame|fame;2008
19;2008
My Beautiful Dark Twisted Fantasy|mbdtf;2010
Teenage Dream;2010
21;2011
Take Care;2011
Born This Way;2011
good kid, m.A.A.d city|good kid maad city|gkmc;2012
Channel Orange;2012
Random Access Memories;2013
To Pimp a Butterfly;2015
25;2015
Traveller;2015
Lemonade;2016
Blonde;2016
Views;2016
Starboy;2016
DAMN.|damn;2017
Divide|÷|divide ed sheeran;2017
Astroworld;2018
Scorpion;2018
Golden Hour;2018
Thank U, Next|thank u next;2019
When We All Fall Asleep, Where Do We Go?|when we all fall asleep;2019
Fine Line;2019
After Hours;2020
Future Nostalgia;2020
Sour;2021
30;2021
Happier Than Ever;2021
Dangerous (Michael Jackson 1991, Morgan Wallen 2021)|dangerous|dangerous the double album;1991,2021
Renaissance;2022
Harry's House|harrys house;2022
Un Verano Sin Ti;2022
Guts;2023
One Thing at a Time;2023
Brat;2024
Cowboy Carter;2024
Short n' Sweet|short n sweet|short and sweet;2024
Hit Me Hard and Soft;2024
Elvis Presley (the debut album)|elvis presley|elvis;1956
Please Please Me;1963
A Hard Day's Night|hard days night;1964
Help!|help;1965
Rubber Soul;1965
A Love Supreme|love supreme;1965
Magical Mystery Tour;1967
At Folsom Prison|folsom prison;1968
Electric Ladyland;1968
Let It Bleed;1969
Led Zeppelin II|led zeppelin 2|zeppelin ii;1969
Moondance;1970
Déjà Vu|deja vu;1970
Layla and Other Assorted Love Songs|layla;1970
American Beauty;1970
Harvest;1972
Machine Head;1972
Talking Book;1972
The Rise and Fall of Ziggy Stardust|ziggy stardust;1972
Houses of the Holy;1973
Goodbye Yellow Brick Road;1973
Physical Graffiti;1975
Wish You Were Here;1975
A Night at the Opera|night at the opera;1975
Toys in the Attic;1975
Red Headed Stranger;1975
Destroyer;1976
Frampton Comes Alive!|frampton comes alive;1976
Their Greatest Hits 1971-1975 (Eagles)|their greatest hits|eagles greatest hits;1976
Animals;1977
The Stranger|stranger;1977
Aja;1977
News of the World;1977
Never Mind the Bollocks|never mind the bollocks heres the sex pistols;1977
52nd Street;1978
Some Girls;1978
Parallel Lines;1978
Damn the Torpedoes;1979
Highway to Hell;1979
London Calling;1979
Glass Houses;1980
Remain in Light;1980
Moving Pictures;1981
Escape (Journey)|escape;1981
Greatest Hits (Queen)|queen greatest hits|queens greatest hits;1981
1999 (Prince)|1999;1982
Let's Dance|lets dance;1983
1984 (Van Halen)|1984;1984
Legend (Bob Marley)|legend|bob marley legend;1984
Brothers in Arms;1985
Songs from the Big Chair;1985
So (Peter Gabriel)|so;1986
The Queen Is Dead|queen is dead;1986
Sign o' the Times|sign o the times|sign of the times;1987
Full Moon Fever;1989
Disintegration;1989
Violator;1990
Out of Time;1991
Blood Sugar Sex Magik|blood sugar sex magic;1991
Use Your Illusion|use your illusion i|use your illusion ii;1991
Automatic for the People;1992
ABBA Gold|abba gold;1992
In Utero;1993
Siamese Dream;1993
MTV Unplugged in New York|nirvana unplugged|unplugged in new york;1994
Superunknown;1994
The Downward Spiral|downward spiral;1994
Weezer (The Blue Album)|blue album|the blue album|weezer;1994
Definitely Maybe;1994
Mellon Collie and the Infinite Sadness|mellon collie;1995
HIStory|history;1995
Odelay;1996
Sublime (the self-titled album)|sublime;1996
Falling into You;1996
Let's Talk About Love|lets talk about love;1997
The Slim Shady LP|slim shady lp;1999
Californication;1999
Supernatural;1999
All That You Can't Leave Behind|all that you cant leave behind;2000
Invincible;2001
Elephant;2003
Dangerously in Love;2003
Funeral;2004
Late Registration;2005
Demon Days;2005
X&Y|x and y;2005
From Under the Cork Tree;2005
Continuum;2006
The Black Parade|black parade;2006
Good Girl Gone Bad;2007
Riot!|riot;2007
In Rainbows;2007
Oracular Spectacular;2007
808s & Heartbreak|808s and heartbreak|808s;2008
I Am... Sasha Fierce|i am sasha fierce|sasha fierce;2008
Viva la Vida|viva la vida or death and all his friends;2008
Only by the Night;2008
Lungs;2009
Recovery;2010
Loud;2010
Pink Friday;2010
4 (Beyoncé)|4;2011
+ (Ed Sheeran's "Plus")|plus;2011
Watch the Throne;2011
Born to Die;2012
Unorthodox Jukebox;2012
Night Visions;2012
Beyoncé (the self-titled album)|beyonce|beyonce self titled;2013
Yeezus;2013
Nothing Was the Same;2013
Pure Heroine;2013
AM (Arctic Monkeys)|am;2013
The 20/20 Experience|20/20 experience|2020 experience;2013
Bangerz;2013
x (Ed Sheeran's "Multiply")|x|multiply;2014
In the Lonely Hour;2014
Blurryface;2015
Purpose;2015
Beauty Behind the Madness;2015
The Life of Pablo|life of pablo;2016
Anti;2016
24K Magic|24k magic;2016
Melodrama;2017
Invasion of Privacy;2018
Certified Lover Boy|clb;2021
Planet Her;2021
SOS;2022
Mr. Morale & the Big Steppers|mr morale|mr morale and the big steppers;2022
Utopia;2023
Endless Summer Vacation;2023
The Rise and Fall of a Midwest Princess|rise and fall of a midwest princess|midwest princess;2023
GNX;2024
Eternal Sunshine;2024
Mayhem;2025
Man's Best Friend|mans best friend;2025
I'm the Problem|im the problem;2025
A general word (name one specific album)|album|record|greatest hits|the album|cd|vinyl|lp|an album|soundtrack;1
A Taylor Swift album (her albums have their own question)|taylor swift|fearless|speak now|red|1989|reputation|lover|folklore|evermore|midnights|tortured poets department|the tortured poets department|ttpd|tortured poets|life of a showgirl|the life of a showgirl|taylor swift album|debut;1
""", POP)
for _ in range(2): ALB.pop(max(ALB))   # listed only so they are turned down by name
for _t in (1970, 1984, 1995, 2008, 2020):
    closest(f'Name a famous album released closest to {_t}', POP, 'k-albumyear', 'albumyear', _t, str(_t), ALB, lambda v: str(int(v)), 'abs', 20)

PKA = numlist('parkarea', """
Wrangell-St. Elias|wrangell st elias|wrangell|wrangell-st elias national park|wrangell-st elias np;13005
Gates of the Arctic|gates of the arctic national park|gates of the arctic np;11756
Denali|denali national park|denali np;7408
Katmai|katmai national park|katmai np;5741
Death Valley|death valley national park|death valley np;5326
Glacier Bay|glacier bay national park|glacier bay np;5037
Lake Clark|lake clark national park|lake clark np;4090
Yellowstone|yellowstone national park|yellowstone np;3470
Kobuk Valley|kobuk valley national park|kobuk valley np;2730
Everglades|the everglades|everglades national park|everglades np;2360
Grand Canyon|grand canyon national park|grand canyon np;1878
Glacier|glacier national park|glacier np;1580
Olympic|olympic national park|olympic np;1440
Big Bend|big bend national park|big bend np;1250
Joshua Tree|joshua tree national park|joshua tree np;1240
Yosemite|yosemite national park|yosemite np;1190
Kenai Fjords|kenai fjords national park|kenai fjords np;1050
Isle Royale|isle royale national park|isle royale np;890
Great Smoky Mountains|smoky mountains|great smokies|smokies|great smoky mountains national park|great smoky mountains np;816
North Cascades|north cascades national park|north cascades np;790
Kings Canyon|kings canyon national park|kings canyon np;720
Sequoia|sequoia national park|sequoia np;630
Canyonlands|canyonlands national park|canyonlands np;527
Hawaii Volcanoes|volcanoes|hawaii volcanoes national park|hawaii volcanoes np;539
Grand Teton|grand tetons|tetons|grand teton national park|grand teton np;485
Rocky Mountain|rocky mountain national park|rocky mountain np;415
Channel Islands|channel islands national park|channel islands np;390
Badlands|badlands national park|badlands np;379
Capitol Reef|capitol reef national park|capitol reef np;378
Mount Rainier|rainier|mount rainier national park|mount rainier np;369
Petrified Forest|petrified forest national park|petrified forest np;346
Voyageurs|voyageurs national park|voyageurs np;341
Shenandoah|shenandoah national park|shenandoah np;313
Crater Lake|crater lake national park|crater lake np;286
Biscayne|biscayne national park|biscayne np;270
Great Sand Dunes|sand dunes|great sand dunes national park|great sand dunes np;168
Zion|zion national park|zion np;229
White Sands|white sands national park|white sands np;227
Redwood|redwoods|redwood national park|redwood np;217
Lassen Volcanic|lassen|lassen volcanic national park|lassen volcanic np;167
Saguaro|saguaro national park|saguaro np;145
Guadalupe Mountains|guadalupe mountains national park|guadalupe mountains np;135
Great Basin|great basin national park|great basin np;121
Arches|arches national park|arches np;120
New River Gorge|new river gorge national park|new river gorge np;11
Theodore Roosevelt|theodore roosevelt national park|theodore roosevelt np;110
Dry Tortugas|dry tortugas national park|dry tortugas np;101
Mammoth Cave|mammoth cave national park|mammoth cave np;83
Mesa Verde|mesa verde national park|mesa verde np;82
Acadia|acadia national park|acadia np;77
Carlsbad Caverns|carlsbad|carlsbad caverns national park|carlsbad caverns np;73
Bryce Canyon|bryce|bryce canyon national park|bryce canyon np;56
Wind Cave|wind cave national park|wind cave np;53
Haleakala|haleakalā|haleakala national park|haleakala np;52
Cuyahoga Valley|cuyahoga valley national park|cuyahoga valley np;51
Black Canyon of the Gunnison|black canyon|black canyon of the gunnison national park|black canyon of the gunnison np;48
Pinnacles|pinnacles national park|pinnacles np;42
Congaree|congaree national park|congaree np;41
Indiana Dunes|indiana dunes national park|indiana dunes np;24
Virgin Islands|virgin islands national park|virgin islands np;23.5
American Samoa|american samoa national park|american samoa np;13
Hot Springs|hot springs national park|hot springs np;8.7
Gateway Arch|the arch|st louis arch|gateway arch national park|gateway arch np;0.3
A general word (name one specific park)|park|national park|parks|national parks|a national park|a park;1
Niagara Falls (not a national park)|niagara falls|niagara;1
Mount Rushmore (a national memorial, not a national park)|mount rushmore|rushmore|mt rushmore;1
The Statue of Liberty (a national monument, not a national park)|statue of liberty;1
Central Park (a city park)|central park;1
Banff (it is in Canada)|banff|jasper;1
The Blue Ridge Parkway (a parkway, not a national park)|blue ridge parkway|blue ridge;1
Monument Valley (a Navajo tribal park)|monument valley;1
Devils Tower (a national monument)|devils tower|devil's tower;1
""", GEO)
for _ in range(9): PKA.pop(max(PKA))   # listed only so they are turned down by name
for _t, _s in ((3500, '3,500'), (300, '300'), (50, '50'), (10000, '10,000'), (1200, '1,200')):
    closest(f'Name a US national park that covers closest to {_s} square miles (the park itself, not any preserve next to it)', GEO, 'k-parkarea', 'parkarea', _t, _s + ' square miles', PKA,
            lambda v: f'about {v:,.0f} square miles' if v >= 1 else f'about {v:g} square miles', 'ratio', 10)

def _fmt_titles(v): return 'no titles' if v == 0 else ('1 title' if v == 1 else f'{int(v)} titles')
CCH = numlist('coachtitles', """
Geno Auriemma|auriemma|geno;12
Phil Jackson;11
John Wooden|wooden;10
Red Auerbach|auerbach;9
Scotty Bowman|bowman;9
Pat Summitt|summitt;8
Toe Blake;8
Nick Saban|saban;7
Casey Stengel|stengel;7
Joe McCarthy;7
Bill Belichick|belichick;6
Bear Bryant|paul bear bryant;6
Mike Krzyzewski|coach k|krzyzewski;5
Gregg Popovich|popovich|pop;5
Pat Riley|riley;5
Vince Lombardi|lombardi;5
Connie Mack;5
Steve Kerr|kerr;4
Chuck Noll|noll;4
Joe Torre|torre;4
Bruce Bochy|bochy;4
Walter Alston;4
Al Arbour;4
Glen Sather;4
Kim Mulkey|mulkey;4
Barry Switzer|switzer;4
Andy Reid;3
Joe Gibbs|gibbs;3
Bill Walsh;3
Jimmy Johnson;3
Urban Meyer;3
Tom Osborne;3
Roy Williams;3
Bob Knight|bobby knight;3
Jim Calhoun|calhoun;3
Dawn Staley|staley;3
Tara VanDerveer|vanderveer;3
Sparky Anderson;3
Tony La Russa|la russa|larussa;3
Dave Roberts;3
Joel Quenneville;3
Knute Rockne|rockne;3
Don Shula|shula;2
Tom Landry|landry;2
Bill Parcells|parcells;2
Tom Coughlin|coughlin;2
Mike Shanahan;2
George Seifert;2
Tom Flores;2
Dabo Swinney|dabo;2
Kirby Smart;2
Bobby Bowden|bowden;2
Joe Paterno|paterno|joepa;2
Erik Spoelstra|spoelstra|spo;2
Larry Brown;2
Chuck Daly;2
Rudy Tomjanovich|rudy t;2
Dean Smith|smith;2
Jay Wright;2
Bill Self;2
Dan Hurley|hurley;2
Terry Francona|francona|tito;2
Tommy Lasorda|lasorda;2
Jon Cooper;2
Mike Sullivan;2
Paul Maurice;2
Muffet McGraw;2
Tony Bennett;1
John Calipari|calipari|coach cal;1
Jim Boeheim|boeheim;1
Tom Izzo|izzo;1
Doc Rivers;1
Rick Carlisle;1
Tyronn Lue|ty lue|lue;1
Nick Nurse;1
Michael Malone|mike malone;1
Joe Mazzulla|mazzulla;1
Mark Daigneault|daigneault;1
Mike Tomlin|tomlin;1
Tony Dungy|dungy;1
Sean Payton;1
John Harbaugh;1
Jim Harbaugh;1
Sean McVay|mcvay;1
Doug Pederson;1
Nick Sirianni|sirianni;1
Mike Ditka|ditka;1
John Madden|madden;1
Mike McCarthy;1
Bruce Arians;1
Jon Gruden|gruden;1
Dick Vermeil|vermeil;1
Barry Trotz|trotz;1
Dusty Baker;1
Dave Martinez|davey martinez;1
Bobby Cox;1
Joe Maddon|maddon;1
Alex Cora;1
Lou Holtz|holtz;1
Steve Spurrier|spurrier;1
Mack Brown;1
Ryan Day;1
Ed Orgeron|coach o;1
Bob Stoops;1
Lenny Wilkens;1
Frank Beamer|beamer;0
Shaka Smart;0
Dan Reeves;0
Jerry Sloan;0
Don Nelson;0
George Karl;0
Mike D'Antoni|dantoni;0
Bo Schembechler|schembechler;0
Kyle Shanahan;0
Pete Carroll (one Super Bowl, two national titles at USC)|pete carroll|carroll;3
Rick Pitino (counting the 2013 title that was later vacated)|rick pitino|pitino;2
Billy Donovan|donovan;2
Jim Tressel|tressel;1
Les Miles;1
Jimbo Fisher;1
Lloyd Carr;1
Gene Chizik|chizik;1
Mike Brown (the NBA coach)|mike brown;0
Monty Williams;0
Tom Thibodeau|thibodeau|thibs;0
Deion Sanders|deion|coach prime|prime;0
Lincoln Riley;0
Lane Kiffin|kiffin;0
Brian Kelly;0
James Franklin;0
A general word (name one specific coach)|coach|manager|head coach|a coach|coaches;1
A soccer manager (this one sticks to the NFL, NBA, MLB, NHL and college)|guardiola|pep guardiola|pep|klopp|jurgen klopp|ferguson|alex ferguson|sir alex ferguson|mourinho|jose mourinho|wenger|arsene wenger|ancelotti|carlo ancelotti|zidane|arteta|mikel arteta;1
Tom Brady (never a head coach)|tom brady|brady;1
Michael Jordan (never a head coach)|michael jordan|jordan;1
Ted Lasso (fictional)|ted lasso|lasso|coach taylor|eric taylor|coach carter;1
""", SP)
for _ in range(5): CCH.pop(max(CCH))   # listed only so they are turned down by name
for _t in (1, 3, 5, 9, 12):
    closest(f'Name a famous coach or manager who has won closest to {_t} championship{"" if _t == 1 else "s"} as a head coach (NFL, NBA, MLB or NHL titles, or major-college national titles, through 2025)',
            SP, 'k-coachtitles', 'coachtitles', _t, f'{_t} title{"" if _t == 1 else "s"}', CCH, _fmt_titles, 'abs', 6)

def _fmt_spk(v):
    if v >= 1: return f'about {v:g} million native speakers'
    if v >= 0.001: return f'about {v * 1e6:,.0f} native speakers'
    return 'no native speakers today'
LNG = numlist('speakers', """
Mandarin Chinese|mandarin|chinese;990
Spanish;485
English;390
Arabic;370
Hindi;345
Portuguese;250
Bengali|bangla;242
Punjabi (Western and Eastern together)|punjabi;120
Russian;145
Japanese;124
Vietnamese;86
Cantonese;85
Turkish;84
Marathi;83
Telugu;83
Korean;81
Tamil;79
French;77
German;76
Urdu;70
Javanese;68
Italian;64
Persian (Farsi)|persian|farsi;62
Gujarati;57
Hausa;54
Pashto;50
Yoruba;45
Polish;40
Uzbek;34
Ukrainian;33
Burmese;33
Amharic;32
Igbo;31
Tagalog|filipino;29
Kurdish;26
Dutch|flemish;25
Romanian;24
Somali;22
Thai;21
Nepali;19
Khmer|cambodian;17
Swahili;16
Sinhala|sinhalese;16
Kazakh;14
Greek;13
Hungarian;13
Haitian Creole|creole;13
Zulu;12
Czech;10.5
Swedish;10
Bulgarian;7
Afrikaans;7
Quechua;7
Albanian;6
Danish;6
Finnish;5
Norwegian;5
Hebrew;5
Slovak;5
Mongolian;5
Armenian;5
Catalan;4
Georgian;3.7
Lithuanian;3
Latvian;1.5
Estonian;1.1
Basque;0.75
Yiddish;0.6
Welsh;0.5
Maltese;0.52
American Sign Language|asl|sign language;0.5
Luxembourgish;0.4
Icelandic;0.33
Navajo;0.17
Irish (Gaelic)|irish|gaelic|irish gaelic;0.07
Maori|māori;0.05
Hawaiian;0.002
Latin;0.0000001
Indonesian|bahasa indonesia|bahasa;43
Malay;19
Serbian;8.5
Croatian;5
Aramaic (its modern dialects)|aramaic;0.8
Scottish Gaelic|scots gaelic;0.06
Sanskrit;0.025
Cherokee;0.002
Esperanto;0.001
A general word (name one specific language)|language|languages|a language;1
An invented language (no native speakers to count)|klingon|elvish|dothraki|pig latin|high valyrian|navi|gibberish;1
A programming language (name a spoken or signed one)|python|javascript|java|c++|html|sql;1
English by another name (the answer there is English)|british|american|australian|british english|american english;1
""", GEO)
for _ in range(4): LNG.pop(max(LNG))   # listed only so they are turned down by name
for _t, _s in ((450, '450 million'), (80, '80 million'), (12, '12 million'), (0.5, '500,000'), (150, '150 million')):
    closest(f'Name a language with closest to {_s} native speakers (people who grew up speaking it as a first language)', GEO, 'k-speakers', 'speakers', _t,
            _s + ' native speakers', LNG, _fmt_spk, 'ratio', 10)
