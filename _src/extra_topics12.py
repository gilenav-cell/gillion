# Batch 12 (26 Dec): new Closest subjects for round 13 on. Figures are the standard published ones; each answer shows the figure used.
SPD = numlist('sportdist', """
Basketball hoop height|hoop height|rim height|basketball rim|basketball hoop|hoop|rim;10
Free-throw line to the backboard|free throw line|foul line|free throw;15
NBA three-point line|three point line|3 point line|three pointer|nba 3 point line;23.75
Pitcher's mound to home plate|pitchers mound|mound to home plate|pitching distance|mound;60.5
Distance between bases in baseball|bases|baseball bases|base paths|first base|base to base;90
Football field, goal line to goal line|football field|football field length|100 yards;300
First down distance|first down|10 yards;30
Football field width|width of a football field;160
NBA court length|basketball court|basketball court length|court length;94
Basketball court width;50
Tennis court length|tennis court;78
Tennis net height|tennis net;3
Volleyball net height|volleyball net;8
Volleyball court length|volleyball court;59
Bowling lane length|bowling lane|bowling alley;60
Soccer penalty kick distance|penalty kick|penalty spot|pk;36
Soccer goal width|soccer goal;24
NHL rink length|hockey rink|ice rink|rink;200
Hockey goal width|hockey net|hockey goal;6
Olympic swimming pool length|olympic pool|swimming pool|50 meter pool|pool length;164
Olympic diving platform height|high dive|diving platform|10 meter platform;33
Darts throwing distance|darts|dart board distance|oche|dartboard;7.8
Cornhole boards, front to front|cornhole|cornhole distance;27
Horseshoe stakes apart|horseshoes|horseshoe pitching distance;40
Pickleball court length|pickleball court;44
Badminton court length|badminton court;44
Regulation pool table length|pool table;9
Ping pong table length|ping pong table|table tennis table;9
Balance beam length|balance beam;16.4
One lap of a running track|track lap|one lap|lap around the track|400 meters;1312
100-meter dash|100 meters|100m|100 meter dash;328
Kentucky Derby distance|kentucky derby;6600
One lap at the Indy 500|indy 500 lap|indianapolis lap;13200
Goalpost crossbar height|crossbar|goalpost height|goal post|field goal crossbar;10
NFL goalpost width|uprights|goalposts width|goal post width;18.5
NFL extra point kick|extra point|pat|point after;99
Little League base distance|little league bases|little league;60
Softball pitching distance (women's fastpitch)|softball mound|softball pitching|softball pitching distance;43
Home plate to second base|home to second;127.3
Green Monster height at Fenway|green monster;37
College three-point line|college 3 point line|college three point line;22.15
High school three-point line|high school 3 point line;19.75
Men's high hurdle height|high hurdles|hurdle height|hurdle|hurdles;3.5
Olympic barbell length|barbell;7.2
UFC Octagon width|octagon|ufc cage|ufc octagon;30
Beer pong table length|beer pong table|beer pong;8
Drag strip (quarter mile)|quarter mile|drag strip|drag race;1320
Golf hole width|golf hole|golf cup|cup;0.35
""", SP)
def _fmt_ft(v): return ('%.2f' % v).rstrip('0').rstrip('.') + ' ft' if v < 100 else f'{v:,.0f} ft'
for _t in (50, 20, 100, 8):
    closest(f'Name a famous measurement in sports (like the 10-foot basketball hoop) closest to {_t} feet', SP, 'k-sportdist', 'sportdist', _t, f'{_t} feet', SPD, _fmt_ft, 'ratio', 3)
PHL = numlist('ph', """
Battery acid|sulfuric acid;1
Stomach acid|gastric acid;1.5
Lemon juice|lemon|lemonade|lime juice;2.2
Vinegar;2.5
Cola|coke|soda|coca cola|pepsi|pop;2.5
Orange juice|oj;3.5
Wine;3.5
Tomato juice|tomato;4.2
Beer;4.2
Black coffee|coffee;5
Rainwater|rain;5.6
Urine|pee;6
Milk;6.5
Saliva|spit;6.8
Pure water|water|distilled water|tap water;7
Blood|human blood;7.4
Egg whites|egg white|eggs;8
Seawater|ocean water|salt water|sea water;8.1
Baking soda|baking soda solution|baking soda and water;8.3
Borax;9.2
Soapy water|hand soap|soap|dish soap;10
Milk of magnesia;10.5
Ammonia|household ammonia;11.5
Bleach;12.5
Oven cleaner;13
Drain cleaner|lye|drano|liquid drano;14
Hydrochloric acid;0
""", SCI)
for _t in (13, 4, 10, 1):
    closest(f'Name a common liquid with a typical pH closest to {_t} (pure water is 7)', SCI, 'k-ph', 'ph', _t, f'pH {_t}', PHL, lambda v: 'pH about ' + ('%.1f' % v).rstrip('0').rstrip('.'), 'abs', 7)
CEL = numlist('celebyear', """
Taylor Swift;1989
Beyoncé|beyonce;1981
Tom Brady;1977
LeBron James|lebron;1984
Barack Obama|obama;1961
Donald Trump|trump;1946
Joe Biden|biden;1942
Oprah Winfrey|oprah;1954
Tom Hanks;1956
Tom Cruise;1962
Brad Pitt;1963
Jennifer Aniston;1969
Leonardo DiCaprio|leo|dicaprio;1974
Kim Kardashian;1980
Justin Bieber|bieber;1994
Rihanna;1988
Michael Jordan;1963
Tiger Woods;1975
Serena Williams;1981
Elon Musk;1971
Jeff Bezos|bezos;1964
Bill Gates;1955
Mark Zuckerberg|zuckerberg;1984
Madonna;1958
Michael Jackson;1958
Prince;1958
Elvis Presley|elvis;1935
Marilyn Monroe;1926
Queen Elizabeth II|queen elizabeth|the queen;1926
Betty White;1922
Dolly Parton;1946
Cher;1946
Paul McCartney;1942
Mick Jagger;1943
Bruce Springsteen;1949
Meryl Streep;1949
Denzel Washington|denzel;1954
Will Smith;1968
Jennifer Lopez|j lo|jlo;1969
Matt Damon;1970
Ben Affleck;1972
Dwayne Johnson|the rock|rock;1972
Eminem;1972
Snoop Dogg|snoop;1971
Jay-Z|jay z;1969
Kanye West|kanye|ye;1977
Shakira;1977
Britney Spears|britney;1981
Justin Timberlake;1981
Lady Gaga|gaga;1986
Drake;1986
Lionel Messi|messi;1987
Cristiano Ronaldo|ronaldo;1985
Adele;1988
Bruno Mars;1985
Ed Sheeran;1991
Ariana Grande;1993
Harry Styles;1994
Zendaya;1996
Billie Eilish;2001
Olivia Rodrigo;2003
Timothée Chalamet|timothee chalamet|chalamet;1995
Simone Biles;1997
Patrick Mahomes|mahomes;1995
Emma Watson;1990
Daniel Radcliffe;1989
Jennifer Lawrence;1990
Margot Robbie;1990
Selena Gomez;1992
Miley Cyrus|miley;1992
Kylie Jenner;1997
Kendall Jenner;1995
Travis Kelce|kelce;1989
Stephen Curry|steph curry|curry;1988
Kevin Durant;1988
Kobe Bryant|kobe;1978
Shaquille O'Neal|shaq;1972
Peyton Manning;1976
Aaron Rodgers;1983
Usain Bolt;1986
Michael Phelps|phelps;1985
Ryan Reynolds;1976
Blake Lively;1987
Scarlett Johansson;1984
Chris Hemsworth;1983
Chris Evans;1981
Chris Pratt;1979
Robert Downey Jr.|rdj|robert downey jr;1965
Keanu Reeves|keanu;1964
Sandra Bullock;1964
Julia Roberts;1967
Nicole Kidman;1967
George Clooney|clooney;1961
Harrison Ford;1942
Morgan Freeman;1937
Clint Eastwood;1930
Jack Nicholson;1937
Robert De Niro|de niro;1943
Al Pacino|pacino;1940
Samuel L. Jackson|samuel l jackson|sam jackson;1948
Arnold Schwarzenegger|arnold|schwarzenegger;1947
Sylvester Stallone|stallone|sly;1946
Bill Murray;1950
Jerry Seinfeld|seinfeld;1954
Ellen DeGeneres|ellen;1958
Jimmy Fallon|fallon;1974
Jimmy Kimmel|kimmel;1967
Stephen Colbert|colbert;1964
Adam Sandler|sandler;1966
Will Ferrell;1967
Jim Carrey;1962
Eddie Murphy;1961
Kevin Hart;1979
Dave Chappelle|chappelle;1973
Tina Fey;1970
Mariah Carey|mariah;1969
Whitney Houston|whitney;1963
Celine Dion|celine;1968
Katy Perry;1984
Nicki Minaj|nicki;1982
Cardi B;1992
Kendrick Lamar|kendrick;1987
Lil Wayne;1982
50 Cent|fifty cent;1975
Tupac Shakur|tupac|2pac;1971
The Notorious B.I.G.|biggie|notorious big|biggie smalls;1972
Kurt Cobain;1967
Elton John;1947
Stevie Wonder;1950
Bob Dylan;1941
John Lennon;1940
Muhammad Ali|ali;1942
Martin Luther King Jr.|mlk|martin luther king;1929
John F. Kennedy|jfk|kennedy;1917
Albert Einstein|einstein;1879
Abraham Lincoln|lincoln;1809
George Washington|washington;1732
Walt Disney;1901
Babe Ruth;1895
Frank Sinatra|sinatra;1915
Lucille Ball|lucy;1911
Princess Diana|diana;1961
Steve Jobs;1955
Stephen King;1947
J.K. Rowling|jk rowling|rowling;1965
Gordon Ramsay;1966
Guy Fieri;1968
Hulk Hogan;1953
John Cena|cena;1977
Conor McGregor|mcgregor;1988
Mike Tyson|tyson;1966
Tom Holland;1996
Zac Efron;1987
Pete Davidson;1993
Post Malone;1995
Bad Bunny;1994
Dua Lipa;1995
Sabrina Carpenter;1999
Caitlin Clark;2002
""", MIX)
for _t in (1975, 1990, 1960, 1945, 2000):
    closest(f'Name a famous person born closest to {_t}', MIX, 'k-celebyear', 'celebyear', _t, str(_t), CEL, lambda v: f'born {int(v)}', 'abs', 30)
CAL = numlist('calories', """
Big Mac;590
McDonald's cheeseburger|cheeseburger|mcdonalds cheeseburger;300
McDonald's medium fries|medium fries|french fries|fries|mcdonalds fries;320
10-piece Chicken McNuggets|chicken mcnuggets|mcnuggets|10 piece nuggets|chicken nuggets|nuggets;410
Egg McMuffin;310
Whopper;670
Chick-fil-A chicken sandwich|chick fil a sandwich|chick fil a|chicken sandwich;420
Popeyes chicken sandwich|popeyes sandwich|popeyes;700
Taco Bell Crunchy Taco|crunchy taco|taco;170
Slice of pepperoni pizza|pizza|slice of pizza|pepperoni pizza;300
Cinnabon Classic Roll|cinnabon|cinnamon roll;880
Slice of Cheesecake Factory Original cheesecake|cheesecake|slice of cheesecake;830
Pint of Ben & Jerry's Half Baked|pint of ice cream|ben and jerrys|ice cream|half baked;1100
Can of Coke (12 oz)|coke|can of coke|coca cola|soda|can of soda|pepsi;140
Can of Bud Light|bud light|light beer;110
Bottle of Budweiser|budweiser|beer|regular beer|can of beer;145
Glass of wine (5 oz)|wine|glass of wine|red wine|white wine;125
Shot of vodka (1.5 oz)|vodka|shot of vodka|shot|shot of liquor|whiskey|shot of whiskey|tequila;97
White Claw|hard seltzer|seltzer;100
Red Bull (8.4 oz)|red bull;110
Gatorade (20 oz)|gatorade;140
Glass of orange juice (8 oz)|orange juice|oj;110
Cup of whole milk|whole milk|glass of milk|milk;150
Cup of black coffee|coffee|black coffee;2
Starbucks grande latte|latte|grande latte;190
Starbucks grande Caramel Frappuccino|frappuccino|caramel frappuccino;380
Starbucks grande Pumpkin Spice Latte|pumpkin spice latte|psl;390
Large egg|egg|hard boiled egg|boiled egg;72
Medium banana|banana;105
Medium apple|apple;95
Orange;62
Medium carrot|carrot;25
Stalk of celery|celery;6
One grape|grape;3
One strawberry|strawberry;4
One almond|almond;7
Slice of bread|bread|slice of white bread|toast;80
Plain bagel|bagel;280
Cup of cooked white rice|rice|white rice|cup of rice;205
Chicken breast (6 oz, cooked)|chicken breast|grilled chicken;280
Tablespoon of butter|butter|pat of butter;102
Tablespoon of olive oil|olive oil;119
Tablespoon of peanut butter|peanut butter|spoonful of peanut butter;95
Tablespoon of mayonnaise|mayonnaise|mayo;94
Tablespoon of ketchup|ketchup;20
Teaspoon of sugar|sugar|spoonful of sugar;16
Kraft Single|american cheese|slice of cheese|slice of american cheese;60
String cheese|cheese stick;80
One Oreo|oreo|oreo cookie;53
Snickers bar|snickers;250
Reese's Peanut Butter Cups (two)|reeses|reeses cups|peanut butter cups|reeses peanut butter cups;210
Kit Kat|kit kat bar;210
Bag of M&M's|m&ms|m and ms|mms;240
Bag of Skittles|skittles;250
Krispy Kreme glazed doughnut|krispy kreme|glazed donut|donut|doughnut;190
Pop-Tart (one pastry)|pop tart|pop tarts;200
Clif Bar|cliff bar;250
Tic Tac|tic tacs;2
A pound of body fat|pound of fat|pound of body fat;3500
""", FOOD)
for _t, _s in ((300, '300'), (100, '100'), (500, '500'), (50, '50'), (1000, '1,000')):
    closest(f'Name a food or drink serving with closest to {_s} calories', FOOD, 'k-calories', 'calories', _t, f'{_s} calories', CAL, lambda v: f'about {v:,.0f} calories', 'ratio', 3)
TMU = numlist('timeunit', """
Second;0.000278
Minute;0.0167
Quarter hour|15 minutes;0.25
Half hour|30 minutes;0.5
Hour;1
Workday|work day|shift|business day;8
Day;24
Workweek|work week;40
Weekend;48
Week;168
Hanukkah|chanukah;192
Fortnight|two weeks;336
Lunar month|moon cycle|lunar cycle;708
Month;730
Lent;960
Quarter (3 months)|quarter|season;2190
Semester;2700
Pregnancy|nine months;6720
Year;8760
Leap year;8784
Presidential term|term|olympiad;35064
Decade;87600
Score (20 years)|score;175200
Half century|50 years;438000
Century;876000
Millennium;8760000
""", MIX)
def _fmt_hr(v):
    if v < 0.01: return 'a second'
    if v < 1: return f'{v * 60:.0f} minutes'
    return f'{v:,.0f} hours'
for _t, _s in ((100, '100'), (1000, '1,000'), (10000, '10,000'), (500, '500'), (5000, '5,000')):
    closest(f'Name a unit or span of time closest to {_s} hours long (like a day or a decade)', MIX, 'k-timeunit', 'timeunit', _t, f'{_s} hours', TMU, _fmt_hr, 'ratio', 10)
