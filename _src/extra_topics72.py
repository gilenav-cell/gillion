# Batch 72 (27 Dec): Closest round 46, eight brand-new subjects (three of them not "by year"). The number players see is the SECOND target.

def _rows(pairs):
    return '\n' + '\n'.join(f'{n};{v}' for n, v in pairs) + '\n'

_CLR = [('Checkerboard|checkers|chess board|chessboard|chess', 2), ('Candy cane', 2), ('Zebra', 2), ('Piano keys|piano|piano keyboard', 2), ('Yin-yang symbol|yin yang|yin and yang', 2), ('Oreo|oreos', 2),
        ('Traffic light|stoplight|stop light', 3), ('Neapolitan ice cream|neapolitan', 3), ('American flag|us flag|flag', 3), ('Candy corn', 3), ('Google logo|google', 4), ('Simon (the memory game)|simon|simon says game', 4),
        ('Uno cards|uno|uno deck', 4), ('Twister mat|twister', 4), ('Microsoft logo|microsoft|windows logo', 4), ('Printer ink (CMYK)|printer ink|cmyk|printer', 4), ('Ninja Turtle masks|ninja turtles|teenage mutant ninja turtles|tmnt', 4),
        ('Teletubbies', 4), ('Olympic rings|olympics', 5), ('Original Skittles|skittles', 5), ('Life Savers (the five-flavor roll)|life savers|lifesavers', 5), ("Rubik's Cube|rubiks cube|rubix cube", 6),
        ("Plain M&M's|m&ms|m and ms|mms", 6), ('Rainbow pride flag|pride flag', 6), ('Trivial Pursuit wedges|trivial pursuit', 6), ('Clue suspects|clue', 6), ('Froot Loops|fruit loops', 6), ('Rainbow', 7),
        ('Smallest box of Crayola crayons|crayons|crayola|box of crayons|small box of crayons', 8), ('Monopoly property groups|monopoly', 8), ('Crayola 24-count box|24 crayons|crayola 24', 24),
        ('Crayola 64-count box|64 crayons|crayola 64|big box of crayons', 64), ('Crayola 120-count box|120 crayons|crayola 120', 120)]
CLR = _nl('colorcount', _rows(_CLR), 'Colors', ['A general word (name one thing)|thing|color|colors|something'])
for _t in (4, 6, 2, 8, 60):
    closest(f'Name something that famously comes in closest to {_t} colors (a game, a logo, a candy, a flag, anything)', 'Colors', 'k-colorcount', 'colorcount', _t, f'{_t} colors', CLR, lambda v: f'{int(v)} colors', 'ratio', 2.5)

_RMS = [('The Clue mansion|clue mansion|clue', 9), ('Mount Vernon', 21), ('Graceland', 23), ('The Playboy Mansion|playboy mansion', 29), ('Monticello', 43), ('The Breakers (Newport)|the breakers|breakers', 70),
        ('Mar-a-Lago|mar a lago', 126), ('The White House|white house', 132), ('The Winchester Mystery House|winchester mystery house|winchester house', 160), ('Hearst Castle', 165), ('Blenheim Palace|blenheim', 187),
        ('The Biltmore|biltmore|biltmore estate|biltmore house', 250), ('The Plaza Hotel|plaza hotel|the plaza', 282), ('Highclere Castle (Downton Abbey)|highclere castle|highclere|downton abbey', 300),
        ('Buckingham Palace', 775), ('Windsor Castle', 1000), ('The Palace of Versailles|versailles|palace of versailles', 2300), ('The Bellagio|bellagio', 3950), ('The MGM Grand|mgm grand|mgm', 5044),
        ('The Forbidden City|forbidden city', '8886,9999')]
RMS = _nl('roomcount', _rows(_RMS), 'Buildings', ['A general word (name one building)|house|palace|hotel|mansion|castle|building'])
for _t in (100, 250, 1000, 20, 5000):
    closest(f'Name a famous house, palace, castle or hotel with closest to {_t:,} rooms', 'Buildings', 'k-roomcount', 'roomcount', _t, f'{_t:,} rooms', RMS, lambda v: f'about {int(v):,} rooms', 'ratio', 3)

_LAP = [('400 meters (track)|400 meters|400m|400 meter dash|quarter mile', 1), ('800 meters (track)|800 meters|800m', 2), ('1,500 meters (track)|1500 meters|1500m|1500', 3.75), ('The mile (on a track)|mile|the mile|mile run', 4),
        ('3,000-meter steeplechase|steeplechase', 7.5), ('5,000 meters (track)|5000 meters|5000m|5k', 12.5), ('10,000 meters (track)|10000 meters|10000m|10k', 25), ('Belgian Grand Prix|belgian gp|spa', 44),
        ('Las Vegas Grand Prix|las vegas gp|vegas grand prix', 50), ('British Grand Prix|british gp|silverstone', 52), ('Italian Grand Prix|italian gp|monza', 53), ('United States Grand Prix|us grand prix|us gp|austin grand prix|cota', 56),
        ('Miami Grand Prix|miami gp', 57), ('Monaco Grand Prix|monaco gp|monaco', 78), ('A marathon run on a track|marathon', 105), ('Brickyard 400|brickyard', 160), ('Talladega (the 500-miler)|talladega|talladega 500', 188),
        ('Indianapolis 500|indy 500|indy', 200), ('Daytona 500|daytona', 200), ('Southern 500|darlington', 367), ('24 Hours of Le Mans|le mans', 385), ('Coca-Cola 600|coke 600|coca cola 600', 400),
        ('Bristol night race|bristol', 500), ('Martinsville|martinsville 500', 500)]
LAP = _nl('lapcount', _rows(_LAP), SP, ['A general word (name one race)|race|a race|nascar|formula 1|f1|track', 'One trip, no laps|kentucky derby|100 meters|100m|100 meter dash|200 meters|boston marathon|tour de france|iditarod|drag race|ironman'])
for _t in (4, 50, 200, 12, 400):
    closest(f'Name a race that goes closest to {_t} laps (cars or runners)', SP, 'k-lapcount', 'lapcount', _t, f'{_t} laps', LAP, lambda v: '1 lap' if v == 1 else f'{v:g} laps', 'ratio', 3)

_SPM = [("Babe Ruth's called shot|called shot|babe ruth called shot", 1932), ('Jesse Owens at the Berlin Olympics|jesse owens', 1936), ("Joe DiMaggio's 56-game hitting streak|dimaggio hitting streak|56 game hitting streak|dimaggio", 1941),
        ("The Shot Heard 'Round the World|shot heard round the world|bobby thomson", 1951), ('The first four-minute mile|four minute mile|4 minute mile|roger bannister|bannister', 1954), ("Roger Maris hits 61|maris 61|roger maris", 1961),
        ("Wilt Chamberlain's 100-point game|wilt 100|100 point game|wilts 100 point game", 1962), ("Bob Beamon's long jump|bob beamon|beamon", 1968), ('The Miracle Mets|miracle mets', 1969), ('The Immaculate Reception|immaculate reception', 1972),
        ("The Dolphins' perfect season|perfect season|dolphins perfect season|undefeated dolphins", 1972), ("Secretariat's Triple Crown|secretariat", 1973), ('The Battle of the Sexes|battle of the sexes', 1973),
        ("Hank Aaron's 715th home run|hank aaron 715|aaron 715|715", 1974), ('The Rumble in the Jungle|rumble in the jungle', 1974), ('The Thrilla in Manila|thrilla in manila', 1975), ("Nadia Comaneci's perfect 10|nadia comaneci|perfect 10|nadia", 1976),
        ('The Miracle on Ice|miracle on ice', 1980), ('The Catch (Montana to Clark)|the catch|dwight clark catch', 1982), ("Doug Flutie's Hail Mary|flutie hail mary|doug flutie|hail flutie", 1984), ('The Hand of God goal|hand of god|maradona hand of god', 1986),
        ("Bill Buckner's error|buckner|buckner error", 1986), ('Buster Douglas beats Mike Tyson|buster douglas|douglas beats tyson|tyson douglas', 1990), ('The Dream Team|dream team', 1992), ("Cal Ripken breaks the streak|ripken streak|cal ripken|2131", 1995),
        ("Kerri Strug's vault|kerri strug|strug", 1996), ("Michael Jordan's flu game|flu game|jordan flu game", 1997), ('Mike Tyson bites the ear|tyson ear bite|tyson bites holyfield|ear bite', 1997), ('The McGwire and Sosa home run chase|mcgwire sosa|home run chase|mcgwire 70', 1998),
        ("Brandi Chastain's World Cup penalty|brandi chastain|chastain", 1999), ('The Music City Miracle|music city miracle', 2000), ('The Tuck Rule game|tuck rule', 2002), ('The Bartman game|bartman|steve bartman', 2003),
        ('The Red Sox break the curse|red sox break the curse|red sox 2004|curse of the bambino', 2004), ('The Malice at the Palace|malice at the palace', 2004), ("Kobe Bryant's 81-point game|kobe 81|81 point game", 2006),
        ("Zidane's headbutt|zidane headbutt|zidane", 2006), ('The Helmet Catch|helmet catch|david tyree', 2008), ("Michael Phelps wins 8 golds|phelps 8 golds|phelps eight golds|phelps", 2008), ("Usain Bolt's 9.58|bolt 958|usain bolt world record|bolt world record", 2009),
        ('The Decision (LeBron to Miami)|the decision|lebron decision', 2010), ('The Kick Six|kick six', 2013), ('The Cubs break the curse|cubs break the curse|cubs world series|cubs win', 2016), ('Leicester City wins the Premier League|leicester city|leicester', 2016),
        ('The 28-3 comeback|28-3|28 3|patriots comeback', 2017), ('The Philly Special|philly special', 2018), ('The Minneapolis Miracle|minneapolis miracle', 2018), ("Aaron Judge's 62nd home run|judge 62|aaron judge 62", 2022),
        ("Shohei Ohtani's 50-50 season|ohtani 50 50|50 50|50-50", 2024)]
SPM = _nl('sportsmoment', _rows(_SPM), SP, ['A general word (name one moment)|moment|game|play|record|a moment'])
for _t in (1990, 2005, 1975, 2018, 1950):
    closest(f'Name a famous sports moment, upset or record-setting day that happened closest to {_t}', SP, 'k-sportsmoment', 'sportsmoment', _t, str(_t), SPM, lambda v: str(int(v)), 'abs', 20)

_MEM = [('The Dancing Baby|dancing baby', 1996), ('All Your Base Are Belong to Us|all your base', 2001), ('Star Wars Kid', 2003), ('Numa Numa', 2004), ('Leeroy Jenkins', 2005), ('Rickrolling|rickroll|rick roll|rick rolling', 2007),
        ('Charlie Bit My Finger|charlie bit me', 2007), ('Chocolate Rain', 2007), ('Leave Britney Alone', 2007), ('David After Dentist', 2009), ('Double Rainbow', 2010), ('Nyan Cat', 2011), ('Friday (Rebecca Black)|friday|rebecca black', 2011),
        ('Planking', 2011), ('Grumpy Cat', 2012), ('Kony 2012|kony', 2012), ('Gangnam Style', 2012), ('Doge', 2013), ('What Does the Fox Say|the fox', 2013), ('The Ice Bucket Challenge|ice bucket challenge', 2014), ('Flappy Bird', 2014), ('Alex from Target', 2014),
        ('The Dress (blue and black or white and gold)|the dress|blue and black dress|white and gold dress', 2015), ('Left Shark', 2015), ('Pizza Rat', 2015), ('Damn Daniel', 2016), ('Harambe', 2016), ('The Mannequin Challenge|mannequin challenge', 2016),
        ('Bottle flipping|bottle flip|water bottle flip', 2016), ('Pokemon Go|pokémon go', 2016), ('Fidget spinners|fidget spinner', 2017), ('Salt Bae', 2017), ('Distracted Boyfriend', 2017), ('The Tide Pod challenge|tide pod challenge|tide pods', 2018),
        ('Yanny or Laurel|yanny laurel|laurel or yanny', 2018), ('Baby Yoda', 2019), ('Storm Area 51|area 51 raid|area 51', 2019), ('OK Boomer', 2019), ('Tiger King', 2020), ("Bernie's mittens|bernie mittens|bernie sanders mittens", 2021),
        ('Sea shanties on TikTok|sea shanty|sea shanties|wellerman', 2021), ('Wordle', 2022), ('Corn Kid|its corn', 2022), ('The Grimace Shake|grimace shake', 2023), ('Barbenheimer', 2023), ('Skibidi Toilet|skibidi', 2023),
        ('Hawk Tuah', 2024), ('Moo Deng', 2024), ('Brat summer', 2024), ('Labubu', 2025), ('6-7 (six seven)|6 7|67|six seven', 2025)]
MEM = _nl('memeyear', _rows(_MEM), 'Internet', ['A general word (name one meme)|meme|viral video|tiktok|a meme|video|trend'])
for _t in (2010, 2016, 2005, 2022, 1998):
    closest(f'Name a meme, viral video or internet craze that blew up closest to {_t}', 'Internet', 'k-memeyear', 'memeyear', _t, str(_t), MEM, lambda v: str(int(v)), 'abs', 8)

_WED = [('Lucille Ball and Desi Arnaz|lucy and desi|lucille ball', 1940), ('Queen Elizabeth and Prince Philip|elizabeth and philip|queen elizabeth', 1947), ('John and Jackie Kennedy|jfk and jackie|the kennedys|jackie kennedy|jfk', 1953),
        ('Marilyn Monroe and Joe DiMaggio|marilyn and dimaggio|marilyn monroe', 1954), ('Grace Kelly and Prince Rainier|grace kelly', 1956), ('Sonny and Cher', 1964), ('Elvis and Priscilla Presley|elvis and priscilla|elvis', 1967),
        ('Johnny Cash and June Carter|johnny and june|johnny cash', 1968), ('John Lennon and Yoko Ono|john and yoko', 1969), ('Bill and Hillary Clinton|the clintons|bill and hillary', 1975), ('Charles and Diana|prince charles and diana|charles and di|princess diana', 1981),
        ('Ozzy and Sharon Osbourne|ozzy and sharon', 1982), ('Tom Hanks and Rita Wilson|tom hanks', 1988), ('Tom Cruise and Nicole Kidman|tom and nicole', 1990), ('Barack and Michelle Obama|the obamas|obamas|barack and michelle', 1992),
        ('Kurt Cobain and Courtney Love|kurt and courtney', 1992), ('Will Smith and Jada Pinkett|will and jada', 1997), ('David and Victoria Beckham|the beckhams|posh and becks|beckhams', 1999), ('Brad Pitt and Jennifer Aniston|brad and jen|brad and jennifer', 2000),
        ('Nick Lachey and Jessica Simpson|nick and jessica', 2002), ('Chip and Joanna Gaines|chip and joanna', 2003), ('Britney Spears and Kevin Federline|britney and kevin|britney and k-fed|britney and kfed', 2004),
        ('Donald and Melania Trump|the trumps|trump and melania|donald and melania', 2005), ('Ben Affleck and Jennifer Garner|ben and jen garner', 2005), ('Tom Cruise and Katie Holmes|tomkat|tom and katie', 2006),
        ('Beyonce and Jay-Z|beyoncé and jay-z|beyonce and jay z|jay z and beyonce', 2008), ('Ellen DeGeneres and Portia de Rossi|ellen and portia', 2008), ('Tom Brady and Gisele Bundchen|tom and gisele|brady and gisele', 2009),
        ('Prince William and Kate Middleton|william and kate|will and kate', 2011), ('Stephen and Ayesha Curry|steph and ayesha|the currys', 2011), ('Ryan Reynolds and Blake Lively|ryan and blake|blake and ryan', 2012),
        ('LeBron and Savannah James|lebron and savannah', 2013), ('Kim Kardashian and Kanye West|kim and kanye|kimye', 2014), ('Brad Pitt and Angelina Jolie|brangelina|brad and angelina', 2014),
        ('George and Amal Clooney|george clooney|george and amal', 2014), ('Russell Wilson and Ciara|ciara and russell', 2016), ('Prince Harry and Meghan Markle|harry and meghan', 2018), ('Justin and Hailey Bieber|justin and hailey|the biebers', 2018),
        ('Nick Jonas and Priyanka Chopra|nick and priyanka', 2018), ('Patrick and Brittany Mahomes|the mahomes|patrick mahomes', 2022), ('Ben Affleck and Jennifer Lopez|bennifer|ben and jlo|ben and j lo', 2022),
        ('Kourtney Kardashian and Travis Barker|kourtney and travis|kravis', 2022), ('Selena Gomez and Benny Blanco|selena and benny|selena gomez', 2025)]
WED = _nl('weddingyear', _rows(_WED), POP, ['A general word (name one couple)|couple|wedding|celebrity couple|a couple', 'Not married (as of the end of 2025)|taylor swift and travis kelce|taylor and travis|kylie jenner and timothee chalamet|oprah and stedman|goldie hawn and kurt russell|kurt and goldie|zendaya and tom holland|rihanna and asap rocky', 'Which Jen? (Garner in 2005, Lopez in 2022)|ben and jen|ben affleck'])
for _t in (2000, 2012, 1985, 2022, 1960):
    closest(f'Name a famous couple who got married closest to {_t}', POP, 'k-weddingyear', 'weddingyear', _t, str(_t), WED, lambda v: str(int(v)), 'abs', 20)

_BDR = [('William Friedkin|friedkin', 1972), ('Bob Fosse|fosse', 1973), ('George Roy Hill', 1974), ('Francis Ford Coppola|coppola', 1975), ('Milos Forman|forman', '1976,1985'), ('John Avildsen|avildsen', 1977), ('Michael Cimino|cimino', 1979),
        ('Robert Benton', 1980), ('Robert Redford|redford', 1981), ('Warren Beatty|beatty', 1982), ('Richard Attenborough|attenborough', 1983), ('James L. Brooks|james brooks', 1984), ('Sydney Pollack|pollack', 1986),
        ('Oliver Stone|stone', '1987,1990'), ('Bernardo Bertolucci|bertolucci', 1988), ('Barry Levinson|levinson', 1989), ('Kevin Costner|costner', 1991), ('Jonathan Demme|demme', 1992), ('Clint Eastwood|eastwood', '1993,2005'),
        ('Steven Spielberg|spielberg', '1994,1999'), ('Robert Zemeckis|zemeckis', 1995), ('Mel Gibson', 1996), ('Anthony Minghella|minghella', 1997), ('James Cameron|cameron', 1998), ('Sam Mendes|mendes', 2000),
        ('Steven Soderbergh|soderbergh', 2001), ('Ron Howard', 2002), ('Peter Jackson', 2004), ('Ang Lee', '2006,2013'), ('Martin Scorsese|scorsese', 2007), ('The Coen brothers|coen brothers|coens|joel coen|ethan coen', 2008),
        ('Danny Boyle|boyle', 2009), ('Kathryn Bigelow|bigelow', 2010), ('Tom Hooper|hooper', 2011), ('Michel Hazanavicius|hazanavicius', 2012), ('Alfonso Cuaron|cuaron|cuarón', '2014,2019'),
        ('Alejandro Gonzalez Inarritu|inarritu|iñárritu|alejandro inarritu', '2015,2016'), ('Damien Chazelle|chazelle', 2017), ('Guillermo del Toro|del toro', 2018), ('Bong Joon-ho|bong joon ho|bong', 2020), ('Chloe Zhao|zhao|chloé zhao', 2021),
        ('Jane Campion|campion', 2022), ('The Daniels (Kwan and Scheinert)|the daniels|daniels|daniel kwan', 2023), ('Christopher Nolan|nolan', 2024), ('Sean Baker', 2025)]
BDR = _nl('bestdirector', _rows(_BDR), 'Movies', ['A general word (name one director)|director|filmmaker|a director', 'No Best Director win (through 2025)|alfred hitchcock|hitchcock|stanley kubrick|kubrick|quentin tarantino|tarantino|david fincher|fincher|george lucas|lucas|ridley scott|wes anderson|spike lee|greta gerwig|gerwig|denis villeneuve|villeneuve|paul thomas anderson|david lynch|tim burton|michael bay|jordan peele|m night shyamalan|orson welles|tyler perry|zack snyder|judd apatow|sofia coppola'])
for _t in (2000, 2015, 1985, 2024, 1975):
    closest(f'Name a director who won the Best Director Oscar at the ceremony closest to {_t} (1972 through 2025)', 'Movies', 'k-bestdirector', 'bestdirector', _t, str(_t), BDR, lambda v: str(int(v)), 'abs', 14)

_HOL = [('Independence Day (the Fourth of July)|independence day|fourth of july|4th of july|july 4th', '1776,1870'), ('Thanksgiving (as a national holiday)|thanksgiving', 1863), ('Memorial Day', '1868,1971'), ('Arbor Day', 1872),
        ("Presidents' Day (Washington's Birthday)|presidents day|washingtons birthday", 1879), ('Groundhog Day', 1887), ('Labor Day', 1894), ("Mother's Day|mothers day", 1914), ('Flag Day', '1916,1949'),
        ('Daylight saving time|daylight savings|daylight savings time', 1918), ('Veterans Day|armistice day', '1919,1938,1954'), ('Columbus Day', 1937), ('National Donut Day|donut day|national doughnut day', 1938),
        ('Kwanzaa', 1966), ('Super Bowl Sunday|super bowl', 1967), ('Earth Day', 1970), ('Pride Month|pride|gay pride', 1970), ("Father's Day|fathers day", 1972), ('Black History Month', 1976), ('Grandparents Day', 1978),
        ('Martin Luther King Jr. Day|mlk day|martin luther king day|mlk', 1983), ('Pi Day', 1988), ('Take Your Child to Work Day|take your daughter to work day|take your kid to work day', 1993), ('Festivus', 1997),
        ('Patriot Day', 2002), ('Cyber Monday', 2005), ('Small Business Saturday', 2010), ('Giving Tuesday', 2012), ('Amazon Prime Day|prime day', 2015), ('Juneteenth (as a federal holiday)|juneteenth', 2021)]
HOL = _nl('holidayborn', _rows(_HOL), 'Holidays', ['A general word (name one holiday)|holiday|a holiday|day off', 'Too old to pin to a year in the US|christmas|easter|halloween|valentines day|st patricks day|new years|new years day|new years eve|hanukkah|passover|april fools|april fools day|mardi gras|ramadan|diwali|chinese new year|lunar new year|cinco de mayo|black friday'])
for _t in (1900, 1970, 2010, 1940, 1870):
    closest(f'Name a US holiday or observance that was first celebrated, or first made official, closest to {_t}', 'Holidays', 'k-holidayborn', 'holidayborn', _t, str(_t), HOL, lambda v: str(int(v)), 'abs', 30)
