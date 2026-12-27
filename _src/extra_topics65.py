# Batch 65 (27 Dec): Closest round 39, eight brand-new subjects. The number players see is the SECOND target.

CFB = _nl('cfbchamp', """
Georgia|uga|bulldogs;1980,2021,2022
Clemson;1981,2016,2018
Penn State;1982,1986
Miami|the u|hurricanes|miami hurricanes;1983,1987,1989,1991,2001
BYU|brigham young;1984
Oklahoma|sooners;1985,2000
Notre Dame;1988
Colorado;1990
Georgia Tech;1990
Washington|huskies;1991
Alabama|bama|crimson tide;1992,2009,2011,2012,2015,2017,2020
Florida State|fsu|seminoles;1993,1999,2013
Nebraska|cornhuskers;1994,1995,1997
Florida|gators|uf;1996,2006,2008
Michigan|wolverines;1997,2023
Tennessee|vols;1998
Ohio State|osu|buckeyes;2002,2014,2024
LSU|louisiana state;2003,2007,2019
USC|southern cal|trojans;2003,2004
Texas|longhorns;2005
Auburn;2010
""", SP, ['A general word (name one school)|school|college|team|a school', 'No national title in those seasons|oregon|texas a&m|texas am|wisconsin|iowa|virginia tech|virginia|michigan state|stanford|ucla|arkansas|ole miss|south carolina|north carolina|unc|duke|tcu|utah|boise state|oklahoma state|kansas state|west virginia|pittsburgh|pitt|syracuse|arizona state|missouri|kentucky|indiana|purdue|illinois|minnesota|army|navy|harvard|yale'])
for _t in (2000, 1990, 2015, 1982, 2024):
    closest(f'Name a college football program that won the national title in the season closest to {_t} (1980 through the 2024 season)', SP, 'k-cfbchamp', 'cfbchamp', _t, str(_t), CFB, lambda v: f'{int(v)} season', 'abs', 14)

MVP = _nl('nflmvp', """
John Brodie|brodie;1970
Alan Page|page;1971
Larry Brown;1972
O.J. Simpson|oj simpson|oj;1973
Ken Stabler|stabler;1974
Fran Tarkenton|tarkenton;1975
Bert Jones;1976
Walter Payton|payton|sweetness;1977
Terry Bradshaw|bradshaw;1978
Earl Campbell;1979
Brian Sipe|sipe;1980
Ken Anderson;1981
Mark Moseley|moseley;1982
Joe Theismann|theismann;1983
Dan Marino|marino;1984
Marcus Allen;1985
Lawrence Taylor|lt;1986
John Elway|elway;1987
Boomer Esiason|esiason|boomer;1988
Joe Montana|montana;1989,1990
Thurman Thomas;1991
Steve Young;1992,1994
Emmitt Smith|emmitt;1993
Brett Favre|favre;1995,1996,1997
Barry Sanders;1997
Terrell Davis;1998
Kurt Warner|warner;1999,2001
Marshall Faulk|faulk;2000
Rich Gannon|gannon;2002
Peyton Manning|peyton;2003,2004,2008,2009,2013
Steve McNair|mcnair;2003
Shaun Alexander;2005
LaDainian Tomlinson|tomlinson|ladanian tomlinson;2006
Tom Brady|brady;2007,2010,2017
Aaron Rodgers|rodgers;2011,2014,2020,2021
Adrian Peterson;2012
Cam Newton|newton;2015
Matt Ryan;2016
Patrick Mahomes|mahomes;2018,2022
Lamar Jackson|lamar;2019,2023
Josh Allen;2024
""", SP, ['A general word (name one player)|player|quarterback|qb|mvp', 'Never the league MVP (through 2024)|drew brees|brees|eli manning|eli|ben roethlisberger|roethlisberger|jerry rice|rice|troy aikman|aikman|russell wilson|joe burrow|burrow|jalen hurts|hurts|dak prescott|randy moss|deion sanders|ray lewis|jj watt|travis kelce|kelce|saquon barkley|saquon|derrick henry|philip rivers|tony romo|joe namath|namath|michael vick|vick|jim kelly', 'Which Manning? (give a first name)|manning'])
for _t in (2010, 1995, 1980, 2020, 2003):
    closest(f'Name the player who was NFL MVP in the season closest to {_t} (1970 through the 2024 season)', SP, 'k-nflmvp', 'nflmvp', _t, str(_t), MVP, lambda v: f'{int(v)} season', 'abs', 14)

ACT = _nl('bestactress', """
Maggie Smith;1970
Glenda Jackson;1971,1974
Jane Fonda|fonda;1972,1979
Liza Minnelli|liza;1973
Ellen Burstyn|burstyn;1975
Louise Fletcher;1976
Faye Dunaway|dunaway;1977
Diane Keaton|keaton;1978
Sally Field;1980,1985
Sissy Spacek|spacek;1981
Katharine Hepburn|katherine hepburn|hepburn;1982
Meryl Streep|streep|meryl;1983,2012
Shirley MacLaine|maclaine;1984
Geraldine Page;1986
Marlee Matlin|matlin;1987
Cher;1988
Jodie Foster|foster;1989,1992
Jessica Tandy|tandy;1990
Kathy Bates|bates;1991
Emma Thompson;1993
Holly Hunter;1994
Jessica Lange|lange;1995
Susan Sarandon|sarandon;1996
Frances McDormand|mcdormand;1997,2018,2021
Helen Hunt;1998
Gwyneth Paltrow|paltrow|gwyneth;1999
Hilary Swank|swank|hillary swank;2000,2005
Julia Roberts;2001
Halle Berry;2002
Nicole Kidman|kidman;2003
Charlize Theron|theron|charlize;2004
Reese Witherspoon|witherspoon|reese;2006
Helen Mirren|mirren;2007
Marion Cotillard|cotillard;2008
Kate Winslet|winslet;2009
Sandra Bullock|bullock;2010
Natalie Portman|portman;2011
Jennifer Lawrence|jlaw;2013
Cate Blanchett|blanchett;2014
Julianne Moore;2015
Brie Larson|larson;2016
Emma Stone;2017,2024
Olivia Colman|colman;2019
Renee Zellweger|zellweger|renée zellweger;2020
Jessica Chastain|chastain;2022
Michelle Yeoh|yeoh;2023
Mikey Madison|madison;2025
""", 'Movies', ['A general word (name one actress)|actress|an actress|actor', 'No Best Actress win in those years|glenn close|amy adams|margot robbie|scarlett johansson|saoirse ronan|viola davis|anne hathaway|angelina jolie|jennifer aniston|meg ryan|lady gaga|zendaya|demi moore|michelle pfeiffer|sigourney weaver|annette bening|michelle williams|carey mulligan|keira knightley|jennifer lopez|cameron diaz|julia louis-dreyfus|melissa mccarthy|emily blunt|lily gladstone|audrey hepburn|marilyn monroe', 'Which Emma? Which Jessica? (give the last name)|emma|jessica|helen'])
for _t in (2000, 1985, 2015, 1972, 2024):
    closest(f'Name an actress who won the Best Actress Oscar at the ceremony closest to {_t} (1970 through 2025)', 'Movies', 'k-bestactress', 'bestactress', _t, str(_t), ACT, lambda v: str(int(v)), 'abs', 14)

CST = _nl('coastmiles', """
Alaska;6640
Florida;1350
California;840
Hawaii;750
Louisiana;397
Texas;367
North Carolina|nc;301
Oregon;296
Maine;228
Massachusetts|mass;192
South Carolina|sc;187
Washington|washington state;157
New Jersey|jersey|nj;130
New York|ny;127
Virginia|va;112
Georgia;100
Connecticut;96
Alabama;53
Mississippi;44
Rhode Island;40
Maryland;31
Delaware;28
New Hampshire;13
""", GEO, ['A general word (name one state)|state|a state|coast', 'Great Lakes shore does not count here (ocean and Gulf only)|michigan|ohio|illinois|wisconsin|minnesota|indiana|pennsylvania', 'No ocean coast at all|kansas|nebraska|colorado|utah|nevada|arizona|new mexico|oklahoma|arkansas|missouri|iowa|tennessee|kentucky|west virginia|vermont|idaho|montana|wyoming|north dakota|south dakota'])
for _t in (100, 300, 30, 1000, 150):
    closest(f'Name a coastal US state whose ocean coastline is closest to {_t:,} miles long (the official straight-line figure, which skips bays and inlets)', GEO, 'k-coastmiles', 'coastmiles', _t, f'{_t:,} miles', CST, lambda v: f'{int(v):,} miles', 'ratio', 3)

PRT = _nl('gameparts', """
Soccer (2 halves)|soccer;2
Rugby (2 halves)|rugby;2
College basketball, men's (2 halves)|college basketball|ncaa basketball;2
Handball (2 halves)|handball;2
Roller derby (2 periods)|roller derby;2
Ice hockey (3 periods)|hockey|ice hockey;3
College wrestling (3 periods)|wrestling|college wrestling;3
Triathlon (3 legs)|triathlon;3
Football (4 quarters)|football|american football|nfl;4
Basketball (4 quarters)|basketball|nba;4
Lacrosse (4 quarters)|lacrosse;4
Water polo (4 quarters)|water polo;4
Field hockey (4 quarters)|field hockey;4
Australian rules football (4 quarters)|aussie rules|australian football|australian rules football;4
Volleyball (up to 5 sets)|volleyball;5
Tennis (up to 5 sets at the men's majors)|tennis;5
A UFC title fight (5 rounds)|ufc|mma|ufc title fight;5
Modern pentathlon (5 events)|pentathlon|modern pentathlon;5
Polo (6 chukkers)|polo;6
Little League baseball (6 innings)|little league|little league baseball;6
Softball (7 innings)|softball;7
Table tennis (up to 7 games)|table tennis|ping pong;7
Heptathlon (7 events)|heptathlon;7
Baseball (9 innings)|baseball|mlb;9
Bowling (10 frames)|bowling;10
Curling (10 ends)|curling;10
Decathlon (10 events)|decathlon;10
A boxing title fight (12 rounds)|boxing|boxing title fight;12
Golf (18 holes)|golf;18
""", SP, ['A general word (name one sport)|sport|a sport|game'])
for _t in (4, 9, 2, 12, 18):
    closest(f'Name a sport whose full game or match is split into closest to {_t} parts (innings, quarters, periods, rounds, frames, ends, sets, events or holes)', SP, 'k-gameparts', 'gameparts', _t, f'{_t} parts', PRT, lambda v: f'{int(v)} parts', 'abs', 6)

XMS = _nl('carolyear', """
Joy to the World;1719
Hark! The Herald Angels Sing|hark the herald angels sing|hark the herald;1739
The Twelve Days of Christmas|twelve days of christmas|12 days of christmas;1780
Silent Night;1818
O Holy Night|oh holy night;1847
Jingle Bells;1857
Deck the Halls;1862
Away in a Manger;1885
Carol of the Bells;1914
Winter Wonderland|walking in a winter wonderland;1934
Santa Claus Is Comin' to Town|santa claus is coming to town;1934
The Little Drummer Boy|little drummer boy;1941
White Christmas;1942
I'll Be Home for Christmas|ill be home for christmas;1943
Have Yourself a Merry Little Christmas;1944
Let It Snow;1945
The Christmas Song (Chestnuts Roasting on an Open Fire)|the christmas song|chestnuts roasting on an open fire|chestnuts roasting;1945
Here Comes Santa Claus;1947
Sleigh Ride;1948
Rudolph the Red-Nosed Reindeer|rudolph|rudolph the red nosed reindeer;1949
Frosty the Snowman|frosty;1950
Silver Bells;1950
It's Beginning to Look a Lot Like Christmas|its beginning to look a lot like christmas;1951
I Saw Mommy Kissing Santa Claus;1952
Santa Baby;1953
Jingle Bell Rock;1957
Rockin' Around the Christmas Tree|rocking around the christmas tree;1958
Run Rudolph Run;1958
Do You Hear What I Hear;1962
It's the Most Wonderful Time of the Year|most wonderful time of the year;1963
A Holly Jolly Christmas|holly jolly christmas|holly jolly;1964
Christmas Time Is Here;1965
You're a Mean One, Mr. Grinch|youre a mean one mr grinch|mr grinch|youre a mean one;1966
Feliz Navidad;1970
Happy Xmas (War Is Over)|happy xmas|war is over|happy christmas war is over;1971
Wonderful Christmastime;1979
Grandma Got Run Over by a Reindeer|grandma got run over;1979
Christmas Wrapping;1981
Last Christmas;1984
Do They Know It's Christmas?|do they know its christmas;1984
All I Want for Christmas Is You|all i want for christmas;1994
Mistletoe;2011
Underneath the Tree;2013
Santa Tell Me;2014
""", 'Music', ['A general word (name one song)|song|carol|christmas song|christmas carol|a song'])
for _t in (1950, 1900, 1980, 2010, 1850):
    closest(f'Name a Christmas song or carol that was written or first released closest to {_t}', 'Music', 'k-carolyear', 'carolyear', _t, str(_t), XMS, lambda v: str(int(v)), 'abs', 50)

EUR = _nl('eurotitles', """
Real Madrid|madrid;15
AC Milan|milan;7
Bayern Munich|bayern;6
Liverpool;6
Barcelona|barca;5
Ajax;4
Inter Milan|inter|internazionale;3
Manchester United|man united|man u|man utd;3
Chelsea;2
Juventus|juve;2
Benfica;2
Porto;2
Nottingham Forest|forest;2
Manchester City|man city;1
Paris Saint-Germain|psg|paris;1
Borussia Dortmund|dortmund;1
Marseille;1
Celtic;1
Aston Villa|villa;1
Hamburg;1
Feyenoord;1
PSV Eindhoven|psv;1
Arsenal (none)|arsenal;0.01
Atletico Madrid (none)|atletico madrid|atletico;0.01
Tottenham (none)|tottenham|spurs;0.01
Roma (none)|roma|as roma;0.01
Napoli (none)|napoli;0.01
Newcastle United (none)|newcastle|newcastle united;0.01
""", SP, ['A general word (name one club)|club|team|soccer team|a club', 'Which Manchester club? (United or City)|manchester', 'Not a European club|inter miami|la galaxy|dc united|boca juniors|flamengo|club america|santos|al nassr', 'A national team, not a club|england|spain|germany|italy|france|brazil|argentina|portugal|netherlands'])
for _t in (2, 5, 1, 7, 14):
    closest(f"Name a European soccer club that has won the Champions League (or the old European Cup) closest to {_t} times (through 2025)", SP, 'k-eurotitles', 'eurotitles', _t, f'{_t} titles', EUR,
            lambda v: 'no titles' if v < 1 else ('1 title' if v == 1 else f'{int(v)} titles'), 'abs', 5)

SHP = _nl('shopborn', """
Brooks Brothers;1818
Tiffany|tiffany & co|tiffany and co;1837
Hermes|hermès;1837
Fruit of the Loom;1851
Levi's|levis|levi strauss;1853
Louis Vuitton|lv|vuitton;1854
Burberry;1856
Macy's|macys;1858
Kroger;1883
Carhartt;1889
Lee (the jeans)|lee|lee jeans;1889
Abercrombie & Fitch|abercrombie|abercrombie and fitch;1892
Walgreens;1901
Nordstrom;1901
Rolex;1905
New Balance;1906
Converse;1908
Chanel;1910
L.L.Bean|ll bean|l l bean;1912
Prada;1913
Champion;1919
Gucci;1921
Publix;1930
Columbia Sportswear|columbia;1938
Coach;1941
IKEA;1943
Dior|christian dior;1946
H&M|h and m|hm;1947
Wrangler;1947
Puma;1948
Adidas;1949
Reebok;1958
Walmart|wal-mart;1962
Target;1962
Kohl's|kohls;1962
CVS;1963
Nike (as Blue Ribbon Sports)|nike;1964
Vans;1966
Best Buy;1966
The North Face|north face;1966
Ralph Lauren|polo|polo ralph lauren;1967
Trader Joe's|trader joes;1967
Calvin Klein;1968
Gap|the gap;1969
Patagonia;1973
Zara;1975
Victoria's Secret|victorias secret;1977
Home Depot|the home depot;1978
Whole Foods;1980
Costco;1983
Tommy Hilfiger|tommy;1985
Old Navy;1994
Under Armour|under armor;1996
Lululemon;1998
Crocs;2002
Yeti;2006
Warby Parker;2010
Skims;2019
""", 'Brands', ['A general word (name one store or brand)|store|brand|a store|shop|mall'])
for _t in (1950, 1900, 1975, 2000, 1850):
    closest(f'Name a store chain, clothing brand or fashion house founded closest to {_t}', 'Brands', 'k-shopborn', 'shopborn', _t, str(_t), SHP, lambda v: str(int(v)), 'abs', 40)
