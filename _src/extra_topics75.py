# Batch 75 (28 Dec): Closest round 49, eight brand-new subjects (three of them not "by year"). The number players see is the SECOND target.

def _rows(pairs):
    return '\n' + '\n'.join(f'{n};{v}' for n, v in pairs) + '\n'

_ACC = [('Caltech', 3), ('Harvard', 3.6), ('Stanford', 3.6), ('Columbia', 3.9), ('MIT', 4.5), ('Yale', 4.6), ('Princeton', 4.6), ('Duke', 5), ('Vanderbilt|vandy', 5), ('Brown', 5.2), ('Penn (University of Pennsylvania)|penn|upenn|university of pennsylvania', 5.4),
        ('Dartmouth', 6), ('Johns Hopkins|hopkins', 6), ('Juilliard', 7), ('Northwestern', 7), ('Cornell', 8), ('Rice', 8), ('NYU|new york university', 8), ('UCLA', 9), ('The Naval Academy|naval academy|navy|annapolis', 9), ('USC|southern cal', 10),
        ('Notre Dame', 11), ('UC Berkeley|berkeley|cal', 11), ('West Point|army', 12), ('Georgetown', 13), ('Georgia Tech', 14), ('Tulane', 14), ('North Carolina (UNC)|unc|north carolina|chapel hill', 15), ('Boston College|bc', 15),
        ('Virginia (UVA)|uva|virginia|university of virginia', 16), ('Michigan', 16), ('Florida', 24), ('Texas|ut austin|university of texas', 29), ('William & Mary|william and mary', 33), ('Howard', 35), ('Georgia|uga', 37),
        ('Clemson', 38), ('Wisconsin', 43), ('Illinois', 44), ('Tennessee', 46), ('Purdue', 50), ('Ohio State|osu', 51), ('Baylor', 51), ('Penn State', 54), ('Virginia Tech|vt', 55), ('Texas A&M|texas am|a&m', 57),
        ('South Carolina', 61), ('BYU|brigham young', 67), ('LSU', 74), ('Alabama|bama', 76), ('James Madison (JMU)|jmu|james madison', 76), ('Indiana', 80), ('Colorado', 83), ('Iowa', 85), ('Oregon', 85), ('Michigan State', 84),
        ('Kansas', 88), ('Arizona State|asu', 90), ('VCU|virginia commonwealth', 93), ('Ole Miss|mississippi', 97), ('Liberty', 99)]
ACC = _nl('acceptrate', _rows(_ACC), 'College', ['A general word (name one school)|college|school|university|ivy league|ivy', 'No admissions office to speak of (anyone can enroll)|community college|trump university|hogwarts|university of phoenix'])
for _t in (10, 50, 5, 90, 25):
    closest(f'Name a US college that accepts closest to {_t} percent of the students who apply', 'College', 'k-acceptrate', 'acceptrate', _t, f'{_t} percent', ACC, lambda v: f'about {v:g} percent', 'ratio', 3)

_SGR = [('A diet soda|diet soda|diet coke|coke zero|diet pepsi', 0.5), ('A glass of wine|wine|glass of wine', 1), ('A packet of sugar|sugar packet|packet of sugar|teaspoon of sugar', 4), ('A tablespoon of ketchup|ketchup', 4), ('A Capri Sun pouch|capri sun', 8),
        ('A Krispy Kreme glazed doughnut|krispy kreme|glazed donut|donut|doughnut|krispy kreme donut', 10), ('A Tootsie Pop|tootsie pop|lollipop', 10), ('A glass of milk|milk|glass of milk', 12), ('A bowl of Froot Loops|froot loops|fruit loops', 12),
        ('A bowl of Honey Nut Cheerios|honey nut cheerios|cheerios', 12), ('A bowl of Frosted Flakes|frosted flakes', 12), ('A banana|banana', 14), ('Three Oreos|oreos|oreo|three oreos', 14), ('A Twinkie|twinkie', 16), ('A tablespoon of honey|honey', 17),
        ('A Clif Bar|clif bar', 17), ('An apple|apple', 19), ('A Kit Kat|kit kat|kitkat', 21), ('A glass of orange juice|orange juice|oj', 21), ('Two tablespoons of Nutella|nutella', 21), ("A pack of Reese's cups|reeses|reeses cups|peanut butter cups", 22),
        ('A glass of chocolate milk|chocolate milk', 24), ('A Hershey bar|hershey bar|hersheys|chocolate bar', 24), ('A can of Red Bull|red bull', 27), ('A Snickers bar|snickers', 27), ("A pack of M&M's|m&ms|mms|m and ms", 30),
        ('Two Pop-Tarts|pop tarts|pop-tarts|poptarts', 30), ('A bottle of Gatorade|gatorade', 34), ('A can of Sprite|sprite', 38), ('A can of Coke|coke|coca cola|coca-cola|can of coke|soda', 39), ('A can of Dr Pepper|dr pepper', 39),
        ('A bottle of Snapple peach tea|snapple', 40), ('A can of Pepsi|pepsi', 41), ('A can of Fanta|fanta', 44), ('A pack of Skittles|skittles', 45), ('A can of root beer|root beer|a&w', 45), ('A can of Mountain Dew|mountain dew|mtn dew', 46),
        ('A big can of AriZona iced tea|arizona iced tea|arizona tea|arizona', 51), ('A can of Monster|monster|monster energy', 54), ('A Starbucks caramel Frappuccino|frappuccino|frappucino|starbucks frappuccino', 54), ('A Cinnabon roll|cinnabon|cinnamon roll', 58)]
SGR = _nl('sugargrams', _rows(_SGR), 'Food', ['A general word (name one food or drink)|food|drink|candy|snack|something sweet', 'No sugar in it at all|water|black coffee|coffee|steak|egg|eggs|chicken|butter|salt|unsweetened tea|seltzer|la croix'])
for _t in (40, 12, 25, 4, 55):
    closest(f'Name a snack, sweet or drink with closest to {_t} grams of sugar in one serving (one can, one bar, one bowl)', 'Food', 'k-sugargrams', 'sugargrams', _t, f'{_t} grams', SGR, lambda v: 'almost none' if v < 1 else f'about {int(v)} grams', 'ratio', 2.5)

_CHG = [('Wilt Chamberlain|wilt', 100), ('Kobe Bryant|kobe', 81), ('Luka Doncic|luka', 73), ('David Thompson', 73), ('Damian Lillard|lillard|dame', 71), ('Donovan Mitchell', 71), ('David Robinson', 71), ('Elgin Baylor|baylor', 71),
        ('Joel Embiid|embiid', 70), ('Devin Booker|booker', 70), ('Michael Jordan|jordan|mj', 69), ('Pete Maravich|maravich|pistol pete', 68), ('Giannis Antetokounmpo|giannis', 64), ('Rick Barry', 64), ('Jerry West', 63),
        ('George Gervin|gervin|iceman', 63), ('Stephen Curry|steph curry|curry', 62), ('Carmelo Anthony|carmelo|melo', 62), ('Tracy McGrady|t-mac|tmac|mcgrady', 62), ('James Harden|harden', 61), ('LeBron James|lebron', 61),
        ("Shaquille O'Neal|shaq|shaquille oneal", 61), ('Karl Malone', 61), ('Nikola Jokic|jokic', 61), ('Jalen Brunson|brunson', 61), ('Paul George', 61), ('Larry Bird|bird', 60), ('Allen Iverson|iverson', 60), ('Klay Thompson|klay', 60),
        ('Kyrie Irving|kyrie', 60), ('Jayson Tatum|tatum', 60), ('Kemba Walker|kemba', 60), ('Gilbert Arenas|arenas', 60), ('Bernard King', 60), ('Anthony Davis', 59), ('Russell Westbrook|westbrook', 58), ('Reggie Miller', 57),
        ('Dominique Wilkins|dominique', 57), ('Charles Barkley|barkley', 56), ('Trae Young|trae', 56), ('Oscar Robertson|big o', 56), ('Dwyane Wade|wade|dwayne wade', 55), ('Kevin Durant|durant|kd', 55), ('Kareem Abdul-Jabbar|kareem', 55),
        ('Ray Allen', 54), ('Tim Duncan|duncan', 53), ('Dirk Nowitzki|dirk', 53), ('Anthony Edwards|ant', 53), ('Isiah Thomas', 53), ('Ja Morant|ja', 52), ('Hakeem Olajuwon|hakeem', 51), ('Patrick Ewing|ewing', 51),
        ('Vince Carter', 51), ('Paul Pierce|pierce', 50), ('Derrick Rose|d rose', 50), ('Victor Wembanyama|wemby|wembanyama', 50), ('Zion Williamson|zion', 48), ('Kevin Garnett|garnett|kg', 47), ('Scottie Pippen|pippen', 47),
        ('Magic Johnson|magic', 46), ('Chris Paul|cp3', 43), ('Steve Nash|nash', 42), ('Bill Russell', 37), ('John Stockton|stockton', 34), ('Dennis Rodman|rodman', 34), ('Ben Wallace', 23)]
CHG = _nl('careerhigh', _rows(_CHG), SP, ['A general word (name one player)|player|basketball player|nba player', 'Which Thompson? Which Anthony? (give the full name)|thompson|anthony'])
for _t in (60, 50, 70, 100, 40):
    closest(f'Name an NBA player whose highest-scoring game ever was closest to {_t} points (regular season, through the 2024-25 season)', SP, 'k-careerhigh', 'careerhigh', _t, f'{_t} points', CHG, lambda v: f'{int(v)} points', 'abs', 20)

_CST = [('Leap-the-Dips|leap the dips', 1902), ('The Coney Island Cyclone|coney island cyclone|cyclone', 1927), ('Blue Streak', 1964), ('Racer 75 (the old Rebel Yell)|racer 75|rebel yell', 1975), ('Gemini', 1978),
        ('Loch Ness Monster', 1978), ('The Beast|beast', 1979), ('Magnum XL-200|magnum|magnum xl 200', 1989), ('Texas Giant', 1990), ('Anaconda', 1991), ('Kumba', 1993), ('Raptor', 1994), ('Montu', 1996), ('Alpengeist', 1997),
        ('Volcano: The Blast Coaster|volcano|volcano the blast coaster', 1998), ("Apollo's Chariot|apollos chariot", 1999), ('The Incredible Hulk Coaster|hulk|incredible hulk|the hulk', 1999), ('Millennium Force', 2000), ('Kraken', 2000),
        ('Nitro', 2001), ('X2', 2002), ('Top Thrill Dragster|top thrill', 2003), ('Revenge of the Mummy|the mummy', 2004), ('Thunderhead', 2004), ('Kingda Ka', 2005), ('SheiKra|sheikra', 2005), ('El Toro', 2006), ('Griffon', 2007),
        ('Maverick', 2007), ('Dominator', 2008), ('Intimidator 305|intimidator|i305|pantherian', 2010), ('Formula Rossa', 2010), ('Verbolten', 2012), ('Fury 325|fury', 2015), ('Lightning Rod', 2016), ('Mako', 2016),
        ('Twisted Timbers', 2018), ('Steel Vengeance', 2018), ("Hagrid's Magical Creatures Motorbike Adventure|hagrids|hagrid|hagrids motorbike adventure", 2019), ('Jurassic World VelociCoaster|velocicoaster', 2021), ('Pantheon', 2022),
        ('Iron Gwazi', 2022), ('Top Thrill 2', 2024), ('Rapterra', 2025), ('Stardust Racers', 2025)]
CST = _nl('coasteryear', _rows(_CST), POP, ['A general word (name one coaster)|roller coaster|coaster|ride|a coaster', 'A Disney ride (those had their own question, so name a coaster from another park)|space mountain|big thunder mountain|expedition everest|rock n roller coaster|matterhorn|tron|guardians of the galaxy|seven dwarfs mine train|slinky dog dash',
                                           'A park, not a coaster|kings dominion|busch gardens|cedar point|six flags|carowinds|hersheypark|dollywood|universal'])
for _t in (2000, 2010, 1980, 2022, 1930):
    closest(f'Name a roller coaster outside the Disney parks that opened closest to {_t}', POP, 'k-coasteryear', 'coasteryear', _t, str(_t), CST, lambda v: str(int(v)), 'abs', 16)

_LGB = [('The National League (baseball)|national league|mlb|major league baseball', 1876), ('The Big Ten|big ten|big 10', 1896), ('The American League|american league', 1901), ('The NCAA|ncaa', 1906), ('The NHL|nhl', 1917),
        ('The NFL|nfl', 1920), ('The Harlem Globetrotters|harlem globetrotters|globetrotters', 1926), ('La Liga|laliga', 1929), ('The PGA Tour|pga tour|pga', 1929), ('The SEC|sec', 1932), ('Little League Baseball|little league', 1939),
        ('The NBA|nba', 1946), ('NASCAR', 1948), ('Formula 1|f1|formula one', 1950), ('The LPGA|lpga', 1950), ('The ACC|acc', 1953), ('The Champions League (as the European Cup)|champions league|european cup', 1955),
        ('The AFL (American Football League)|afl|american football league', 1960), ('The Bundesliga|bundesliga', 1963), ('The ABA|aba', 1967), ('The Special Olympics|special olympics', 1968), ('The ATP Tour|atp|atp tour', 1972),
        ('The WTA|wta', 1973), ('The USFL|usfl', 1983), ('The Premier League|premier league|epl', 1992), ('The UFC|ufc', 1993), ('The X Games|x games', 1995), ('MLS|major league soccer', 1996), ('The Big 12|big 12|big twelve', 1996),
        ('The WNBA|wnba', 1997), ('The XFL|xfl', 2001), ('The Indian Premier League|ipl|indian premier league', 2008), ('The NWSL|nwsl', 2013), ('LIV Golf|liv', 2022), ('The PWHL|pwhl', 2024)]
LGB = _nl('leagueborn', _rows(_LGB), SP, ['A general word (name one league)|league|sport|a league|conference|tour'])
for _t in (1950, 1920, 1995, 1970, 2020):
    closest(f'Name a sports league, tour or college conference that played its first season closest to {_t}', SP, 'k-leagueborn', 'leagueborn', _t, str(_t), LGB, lambda v: str(int(v)), 'abs', 30)

_FIT = [('Weight Watchers', 1963), ("Gold's Gym|golds gym", 1965), ('Jazzercise', 1969), ('The Atkins diet|atkins|atkins diet', 1972), ('NordicTrack|nordic track', 1975), ('Soloflex', 1978), ("Jane Fonda's Workout|jane fonda|jane fonda workout", 1982),
        ('Jenny Craig', 1983), ('Bowflex', 1986), ('Buns of Steel', 1987), ("Sweatin' to the Oldies (Richard Simmons)|sweatin to the oldies|richard simmons", 1988), ('The ThighMaster|thighmaster|thigh master', 1990),
        ('Planet Fitness', 1992), ('Curves', 1992), ('8 Minute Abs|eight minute abs', 1995), ('Tae Bo', 1998), ('CrossFit|cross fit', 2000), ('Zumba', 2001), ('Pure Barre|barre', 2001), ('The South Beach Diet|south beach diet|south beach', 2003),
        ('P90X', 2004), ('SoulCycle|soul cycle', 2006), ('Wii Fit', 2008), ('The Shake Weight|shake weight', 2009), ('Insanity', 2009), ('Fitbit', 2009), ('Whole30|whole 30', 2009), ('Orangetheory|orange theory', 2010),
        ('Tough Mudder', 2010), ('Peloton', 2014), ('The Apple Watch|apple watch', 2015), ('Ozempic', 2017), ('The keto craze|keto|keto diet', 2018)]
FIT = _nl('fitfad', _rows(_FIT), 'Fitness', ['A general word (name one workout, diet or gadget)|workout|diet|gym|exercise|fad', 'Too old or too general to pin to a year|yoga|pilates|running|jogging|weightlifting|swimming|walking|push ups|aerobics|spinning|kickboxing|intermittent fasting|treadmill|vegan'])
for _t in (1990, 2005, 1975, 2015, 1960):
    closest(f'Name a workout craze, diet plan, gym chain or fitness gadget that launched closest to {_t}', 'Fitness', 'k-fitfad', 'fitfad', _t, str(_t), FIT, lambda v: str(int(v)), 'abs', 20)

_KIX = [('Keds', 1916), ('Converse Chuck Taylor All Star|chuck taylors|chucks|converse|chuck taylor|converse all star', 1917), ('PF Flyers', 1937), ('Adidas Samba|samba|sambas', 1949), ('Dr. Martens boots|dr martens|doc martens|docs', 1960),
        ('Adidas Stan Smith|stan smith|stan smiths', '1965,1971'), ('Vans Authentic|vans', 1966), ('Adidas Gazelle|gazelle', 1966), ('Puma Suede|puma suede|pumas', 1968), ('Adidas Superstar|superstar|shell toes|adidas superstars', 1969),
        ('Nike Cortez|cortez', 1972), ('Timberland boots|timberlands|timbs|timberland', 1973), ('Birkenstock Arizona|birkenstocks|birkenstock', 1973), ('Nike Blazer|blazer|blazers', 1973), ('Vans Old Skool|old skool', 1977),
        ('UGG boots|uggs|ugg', 1978), ('Nike Air Force 1|air force 1|air force ones|af1', 1982), ('New Balance 990|new balance 990|990', 1982), ('Reebok Classic|reebok classic|reeboks', 1983), ('Air Jordan 1|jordan 1|jordans|air jordans|air jordan', 1985),
        ('Nike Dunk|dunks|dunk', 1985), ('Nike Air Max 1|air max|air max 1', 1987), ('Reebok Pump|pump|the pump', 1989), ('Nike Air Max 90|air max 90', 1990), ('LA Lights (the light-up shoes)|la lights|light up shoes|la gear', 1992),
        ('Air Jordan 11|jordan 11|concords', 1995), ('Heelys', 2000), ('Nike Shox|shox', 2000), ('Crocs', 2002), ('Vibram FiveFingers (toe shoes)|vibram fivefingers|toe shoes|five fingers|vibrams', 2005), ('Hoka', 2009),
        ('Skechers Shape-ups|shape ups|shape-ups', 2009), ('On Cloud running shoes|on cloud|on running|on clouds', 2010), ('Nike Roshe|roshe|roshes', 2012), ('Adidas Yeezy Boost|yeezys|yeezy|yeezy boost', 2015), ('Adidas Ultraboost|ultraboost|ultra boost', 2015),
        ('Allbirds', 2016), ('Nike Vaporfly|vaporfly', 2017)]
KIX = _nl('kicksyear', _rows(_KIX), 'Fashion', ['A general word (name one shoe)|shoe|sneaker|shoes|sneakers|boot', 'A whole brand (name one of its shoes)|nike|adidas|reebok|puma|new balance|skechers|under armour|asics|brooks'])
for _t in (1985, 1970, 2000, 2015, 1920):
    closest(f'Name a famous sneaker, shoe or boot that first went on sale closest to {_t}', 'Fashion', 'k-kicksyear', 'kicksyear', _t, str(_t), KIX, lambda v: str(int(v)), 'abs', 20)

_VGS = [('The Golden Nugget|golden nugget', 1946), ('The Flamingo|flamingo', 1946), ('The Sahara|sahara', 1952), ('The Sands|sands', 1952), ('The Riviera|riviera', 1955), ('The Dunes|dunes', 1955), ('The Tropicana|tropicana', 1957),
        ('The Stardust|stardust', 1958), ('Caesars Palace|caesars', 1966), ('Circus Circus', 1968), ('The Mirage|mirage', 1989), ('Excalibur', 1990), ('The MGM Grand|mgm grand|mgm', 1993), ('The Luxor|luxor', 1993),
        ('Treasure Island|ti', 1993), ('The Stratosphere (the Strat)|stratosphere|the strat|strat', 1996), ('New York-New York|new york new york', 1997), ('The Bellagio|bellagio', 1998), ('Mandalay Bay', 1999), ('The Venetian|venetian', 1999),
        ('Paris Las Vegas|paris', 1999), ('The Palms|palms', 2001), ('The Wynn|wynn', 2005), ('Planet Hollywood', 2007), ('Encore', 2008), ('Aria', 2009), ('The Cosmopolitan|cosmopolitan|cosmo', 2010), ('The Linq|linq|high roller', 2014),
        ('T-Mobile Arena|t mobile arena', 2016), ('Allegiant Stadium|allegiant', 2020), ('Resorts World', 2021), ('The Sphere|sphere', 2023), ('Fontainebleau Las Vegas|fontainebleau', 2023)]
VGS = _nl('vegasyear', _rows(_VGS), 'Las Vegas', ['A general word (name one place)|casino|hotel|resort|a casino|the strip', 'Not in Las Vegas|atlantis|foxwoods|borgata|mohegan sun|monte carlo casino|casino royale|taj mahal|trump taj mahal'])
for _t in (1960, 1995, 2010, 2022, 1945):
    closest(f'Name a Las Vegas resort, casino or big venue that opened its doors closest to {_t}', 'Las Vegas', 'k-vegasyear', 'vegasyear', _t, str(_t), VGS, lambda v: str(int(v)), 'abs', 20)
