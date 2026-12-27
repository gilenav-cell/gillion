# Batch 70 (27 Dec): Closest round 44, eight brand-new subjects (three of them not "by year"). The number players see is the SECOND target.

def _rows(pairs):
    return '\n' + '\n'.join(f'{n};{v}' for n, v in pairs) + '\n'

_TILE = dict(A=1, B=3, C=3, D=2, E=1, F=4, G=2, H=4, I=1, J=8, K=5, L=1, M=3, N=1, O=1, P=3, Q=10, R=1, S=1, T=1, U=1, V=4, W=4, X=8, Y=4, Z=10)
_ST50 = ['Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California', 'Colorado', 'Connecticut', 'Delaware', 'Florida', 'Georgia', 'Hawaii', 'Idaho', 'Illinois', 'Indiana', 'Iowa', 'Kansas', 'Kentucky', 'Louisiana', 'Maine',
         'Maryland', 'Massachusetts', 'Michigan', 'Minnesota', 'Mississippi', 'Missouri', 'Montana', 'Nebraska', 'Nevada', 'New Hampshire', 'New Jersey', 'New Mexico', 'New York', 'North Carolina', 'North Dakota', 'Ohio',
         'Oklahoma', 'Oregon', 'Pennsylvania', 'Rhode Island', 'South Carolina', 'South Dakota', 'Tennessee', 'Texas', 'Utah', 'Vermont', 'Virginia', 'Washington', 'West Virginia', 'Wisconsin', 'Wyoming']
assert len(_ST50) == 50
SSC = _nl('stscrabble', _rows([(s, sum(_TILE[c] for c in s.upper() if c.isalpha())) for s in _ST50]), 'Words', ['A general word (name one state)|state|a state'])
for _t in (10, 15, 25, 7, 20):
    closest(f'Name a US state whose name would score closest to {_t} points in Scrabble (add up the letter tiles, no bonus squares)', 'Words', 'k-stscrabble', 'stscrabble', _t, f'{_t} points', SSC, lambda v: f'{int(v)} points', 'abs', 10)

RST = _nl('rostersize', """
Doubles team (tennis or pickleball)|doubles team|doubles|tennis doubles|beach volleyball team;2
Formula 1 team (its race drivers)|formula 1 team|f1 team|formula one team;2
Relay team|4x100 relay|relay;4
Four-man bobsled|bobsled|bobsled team|four man bobsled;4
Curling team|curling;4
Olympic gymnastics team|gymnastics team|gymnastics;5
Davis Cup team|davis cup;5
Tug-of-war team|tug of war|tug of war team;8
Tour de France team|cycling team|tour de france;8
Rowing eight (with the coxswain)|rowing eight|crew|rowing team|eight;9
Olympic basketball team|olympic basketball|team usa basketball|dream team;12
Ryder Cup team|ryder cup;12
WNBA roster|wnba|wnba team;12
NBA roster|nba|nba team|basketball team;15
NFL practice squad|practice squad;16
NHL roster|nhl|nhl team|hockey team;23
Rugby match-day squad|rugby|rugby team|rugby squad;23
MLB active roster|mlb|mlb team|baseball team|mlb roster;26
World Cup soccer squad|world cup squad|world cup team|soccer team|national soccer team;26
MLS roster|mls|mls team;30
MLB 40-man roster|40 man roster|forty man roster;40
NFL roster|nfl|nfl team|football team;53
College football roster (top division)|college football|college football team|college football roster;105
""", SP, ['A general word (name one team or roster)|team|roster|squad|a team'])
for _t in (12, 25, 5, 50, 100):
    closest(f'Name a kind of sports team, squad or roster with closest to {_t} athletes on it (count everyone, not just who is in the game)', SP, 'k-rostersize', 'rostersize', _t, f'{_t} athletes', RST, lambda v: f'{int(v)} athletes', 'ratio', 3)

_GPZ = [('Chopped', 10000), ('Nailed It!|nailed it', 10000), ('Floor Is Lava', 10000), ('Family Feud (Fast Money)|family feud|fast money', 20000), ('Wipeout', 50000), ('Fear Factor', 50000), ('The $64,000 Question|64000 question|the 64000 question', 64000),
        ('The Voice|voice', 100000), ('Love Island (USA)|love island', 100000), ('Lego Masters', 100000), ('The $100,000 Pyramid|100000 pyramid|pyramid|the 100000 pyramid', 100000), ('Supermarket Sweep', 100000), ('The Circle|circle', '100000,150000'),
        ("RuPaul's Drag Race|drag race|rupauls drag race", '100000,200000'), ('Tough as Nails', 200000), ('Top Chef', 250000), ("Hell's Kitchen|hells kitchen", 250000), ('MasterChef|master chef', 250000), ('The Traitors (US)|traitors|the traitors', 250000),
        ('Holey Moley', 250000), ('The Biggest Loser|biggest loser', 250000), ('Jeopardy! Tournament of Champions|tournament of champions|jeopardy tournament of champions', 250000), ('Alone', 500000), ('Jeopardy! Masters|jeopardy masters', 500000),
        ('Big Brother', 750000), ('Who Wants to Be a Millionaire|millionaire|who wants to be a millionaire', 1000000), ('Survivor', 1000000), ('The Amazing Race|amazing race', 1000000), ('Deal or No Deal', 1000000),
        ('American Ninja Warrior|ninja warrior', 1000000), ("America's Got Talent|agt|americas got talent", 1000000), ('Are You Smarter Than a 5th Grader?|are you smarter than a 5th grader|smarter than a 5th grader|are you smarter than a fifth grader', 1000000),
        ('The Weakest Link|weakest link', 1000000), ('Wheel of Fortune (the million-dollar wedge)|wheel of fortune|wheel', 1000000), ('The Challenge|challenge', 1000000), ('Squid Game: The Challenge|squid game the challenge|squid game', 4560000),
        ('Beast Games', 10000000)]
GPZ = _nl('grandprize', _rows(_GPZ), 'TV',
          ['A general word (name one show)|show|game show|reality show|a show', 'No cash prize for winning|the bachelor|bachelor|the bachelorette|love is blind|dancing with the stars|great british bake off|bake off|american idol|naked and afraid|married at first sight|shark tank',
           'The top prize depends on the game (name a show with a set top prize)|jeopardy|the price is right|price is right|lets make a deal|press your luck|cash cab'])
for _t in (100000, 250000, 1000000, 10000, 5000000):
    closest(f'Name a game show or reality competition whose top prize is closest to ${_t:,}', 'TV', 'k-grandprize', 'grandprize', _t, f'${_t:,}', GPZ, lambda v: f'${int(v):,}', 'ratio', 4)

_WFR = [('London', 1851), ('Vienna', 1873), ('Philadelphia|philly', 1876), ('New Orleans', '1884,1984'), ('Barcelona', '1888,1929'), ('Paris', '1889,1900,1937'), ('Chicago', '1893,1933'), ('Atlanta', 1895), ('Omaha', 1898),
        ('Buffalo', 1901), ('St. Louis|st louis|saint louis', 1904), ('Portland', 1905), ('San Francisco|sf', '1915,1939'), ('San Diego', 1915), ('New York|new york city|nyc|queens', '1939,1964'), ('Brussels', 1958),
        ('Seattle', 1962), ('Montreal', 1967), ('San Antonio', 1968), ('Osaka', '1970,2025'), ('Spokane', 1974), ('Knoxville', 1982), ('Vancouver', 1986), ('Brisbane', 1988), ('Seville', 1992), ('Lisbon', 1998),
        ('Hanover|hannover', 2000), ('Shanghai', 2010), ('Milan', 2015), ('Dubai', '2020,2021')]
WFR = _nl('worldsfair', _rows(_WFR), 'History',
          ['A general word (name one city)|city|a city|fair|expo', 'Never hosted a world\\x27s fair|los angeles|la|boston|miami|las vegas|tokyo|rome|berlin|sydney|toronto|houston|denver|detroit|washington dc|orlando|moscow|beijing|madrid|amsterdam'.replace("\\x27", '')])
for _t in (1900, 1965, 2010, 1935, 1985):
    closest(f"Name a city that hosted a world's fair (or world expo) closest to {_t}", 'History', 'k-worldsfair', 'worldsfair', _t, str(_t), WFR, lambda v: str(int(v)), 'abs', 30)

_FIN = [('I Love Lucy', 1957), ('Star Trek (the original series)|star trek|star trek the original series', 1969), ('M*A*S*H|mash', 1983), ('Happy Days', 1984), ('Dallas', 1991), ('The Cosby Show|cosby show|cosby', 1992),
        ('Cheers', 1993), ('Saved by the Bell', 1993), ('Full House', 1995), ('The Fresh Prince of Bel-Air|fresh prince|fresh prince of bel air', 1996), ('Roseanne', 1997), ('Seinfeld', 1998), ('Home Improvement', 1999),
        ('Boy Meets World', 2000), ('The X-Files|x files|x-files', 2002), ('Buffy the Vampire Slayer|buffy', 2003), ("Dawson's Creek|dawsons creek", 2003), ('Friends', 2004), ('Frasier', 2004), ('Sex and the City', 2004),
        ('Everybody Loves Raymond|raymond', 2005), ('The West Wing|west wing', 2006), ("That '70s Show|that 70s show", 2006), ('The Sopranos|sopranos', 2007), ('Gilmore Girls', 2007), ('The O.C.|the oc|oc', 2007), ('The Wire|wire', 2008),
        ('ER', 2009), ('Lost', 2010), ('Scrubs', 2010), ('Entourage', 2011), ('The Oprah Winfrey Show|oprah|oprah show', 2011), ('House', 2012), ('Gossip Girl', 2012), ('One Tree Hill', 2012), ('Breaking Bad', 2013),
        ('The Office|office', 2013), ('30 Rock|thirty rock', 2013), ('Dexter', 2013), ('How I Met Your Mother|himym', 2014), ('Sons of Anarchy', 2014), ('Mad Men', 2015), ('Parks and Recreation|parks and rec', 2015), ('Glee', 2015),
        ('Two and a Half Men', 2015), ('Late Show with David Letterman|letterman|late show with david letterman', 2015), ('New Girl', 2018), ('Game of Thrones|got', 2019), ('The Big Bang Theory|big bang theory|big bang', 2019), ('Veep', 2019),
        ('Modern Family', 2020), ("Schitt's Creek|schitts creek", 2020), ('Brooklyn Nine-Nine|brooklyn nine nine|brooklyn 99', 2021), ('This Is Us', 2022), ('Better Call Saul', 2022), ('Ozark', 2022), ('The Walking Dead|walking dead', 2022),
        ('Succession', 2023), ('Ted Lasso', 2023), ('Curb Your Enthusiasm|curb', 2024), ('Young Sheldon', 2024), ('Yellowstone', 2024), ('Stranger Things', 2025), ('Squid Game', 2025)]
FIN = _nl('tvfinale', _rows(_FIN), 'TV',
          ['A general word (name one show)|show|sitcom|tv show|a show|drama', "Still making new episodes|greys anatomy|the simpsons|simpsons|south park|family guy|law and order svu|svu|ncis|survivor|snl|saturday night live|jeopardy|wheel of fortune|the bachelor|sesame street|abbott elementary|the bear"])
for _t in (2005, 2015, 1995, 2023, 1985):
    closest(f'Name a hit TV show that aired its final episode closest to {_t}', 'TV', 'k-tvfinale', 'tvfinale', _t, str(_t), FIN, lambda v: str(int(v)), 'abs', 14)

_RET = [('Babe Ruth|ruth', 1935), ('Lou Gehrig|gehrig', 1939), ('Jackie Robinson', 1956), ('Jim Brown', 1965), ('Sandy Koufax|koufax', 1966), ('Mickey Mantle|mantle', 1968), ('Bill Russell', 1969), ('Willie Mays|mays', 1973),
        ('Wilt Chamberlain|wilt', 1973), ('Hank Aaron|aaron', 1976), ('Pele|pelé', 1977), ('Bobby Orr|orr', 1978), ('Gordie Howe|howe', 1980), ('Muhammad Ali|ali', 1981), ('Bjorn Borg|borg', 1983), ('Julius Erving (Dr. J)|julius erving|dr j', 1987),
        ('Kareem Abdul-Jabbar|kareem', 1989), ('Larry Bird|bird', 1992), ('Magic Johnson|magic', '1991,1996'), ('Nolan Ryan', 1993), ('Joe Montana|montana', '1994,1995'), ('Michael Jordan|jordan|mj', '1993,1999,2003'),
        ('John Elway|elway', '1998,1999'), ('Barry Sanders', '1998,1999'), ('Wayne Gretzky|gretzky', 1999), ('Steffi Graf|graf', 1999), ('Dan Marino|marino', '1999,2000'), ('Charles Barkley|barkley', 2000), ('Troy Aikman|aikman', '2000,2001'),
        ('Cal Ripken Jr.|cal ripken|ripken', 2001), ('Pete Sampras|sampras', '2002,2003'), ('John Stockton|stockton', 2003), ('Karl Malone', 2004), ('Mia Hamm', 2004), ('Jerry Rice', '2004,2005'), ('Emmitt Smith|emmitt', '2004,2005'),
        ('Jack Nicklaus|nicklaus', 2005), ('Andre Agassi|agassi', 2006), ('Zinedine Zidane|zidane', 2006), ('Mario Lemieux|lemieux', '1997,2006'), ('Annika Sorenstam|annika', 2008), ('Ken Griffey Jr.|griffey|ken griffey', 2010),
        ('Allen Iverson|iverson', 2010), ('Brett Favre|favre', '2010,2011'), ("Shaquille O'Neal|shaq|shaquille oneal", 2011), ('Chipper Jones|chipper', 2012), ('Ray Lewis', '2012,2013'), ('David Beckham|beckham', 2013),
        ('Mariano Rivera|rivera', 2013), ('Derek Jeter|jeter', 2014), ('Peyton Manning|peyton', '2015,2016'), ('Calvin Johnson|megatron', '2015,2016'), ('Jeff Gordon', 2015), ('Kobe Bryant|kobe', 2016), ('Tim Duncan|duncan', 2016),
        ('Kevin Garnett|garnett|kg', 2016), ('David Ortiz|ortiz|big papi', 2016), ('Michael Phelps|phelps', 2016), ('Usain Bolt|bolt', 2017), ('Floyd Mayweather|mayweather', 2017), ('Dale Earnhardt Jr.|dale jr|dale earnhardt jr', 2017),
        ('Paul Pierce|pierce', 2017), ('Dirk Nowitzki|dirk', 2019), ('Dwyane Wade|wade|dwayne wade', 2019), ('Andrew Luck|luck', 2019), ('Eli Manning|eli', '2019,2020'), ('Maria Sharapova|sharapova', 2020), ('Philip Rivers', '2020,2021'),
        ('Drew Brees|brees', '2020,2021'), ('Ben Roethlisberger|roethlisberger|big ben', '2021,2022'), ('Roger Federer|federer', 2022), ('Serena Williams|serena', 2022), ('Albert Pujols|pujols', 2022), ('Sue Bird', 2022),
        ('Rob Gronkowski|gronk|gronkowski', '2019,2022'), ('Tom Brady|brady', '2022,2023'), ('Carmelo Anthony|carmelo|melo', '2022,2023'), ('Megan Rapinoe|rapinoe', 2023), ('Aaron Donald', '2023,2024'), ('Jason Kelce', '2023,2024'),
        ('Rafael Nadal|nadal|rafa', 2024), ('Alex Morgan', 2024), ('Candace Parker', 2024)]
RET = _nl('retiredyear', _rows(_RET), SP,
          ['A general word (name one athlete)|athlete|player|an athlete', 'Still playing (as of the end of 2025)|lebron james|lebron|lionel messi|messi|cristiano ronaldo|ronaldo|stephen curry|steph curry|curry|kevin durant|durant|patrick mahomes|mahomes|aaron rodgers|rodgers|novak djokovic|djokovic|tiger woods|tiger|alex ovechkin|ovechkin|sidney crosby|crosby|simone biles|shohei ohtani|ohtani|mike trout|travis kelce|lamar jackson|josh allen|venus williams|venus',
           'Which Manning? Which Kelce? (give a first name)|manning|kelce'])
for _t in (2000, 2016, 1990, 2022, 1975):
    closest(f'Name a famous athlete who played a final pro game, match or race closest to {_t} (comebacks count: any of the athlete\'s retirements)', SP, 'k-retiredyear', 'retiredyear', _t, str(_t), RET, lambda v: str(int(v)), 'abs', 16)

_RDE = [('Jungle Cruise', 1955), ('Dumbo the Flying Elephant|dumbo', 1955), ("Peter Pan's Flight|peter pan|peter pans flight", 1955), ('Mad Tea Party (the teacups)|mad tea party|teacups|tea cups', 1955), ('Autopia', 1955),
        ('Matterhorn Bobsleds|matterhorn', 1959), ('The Monorail|monorail', 1959), ('Enchanted Tiki Room|tiki room', 1963), ("It's a Small World|its a small world|small world", '1964,1966'), ('Carousel of Progress', 1964),
        ('Pirates of the Caribbean|pirates', 1967), ('Haunted Mansion|the haunted mansion', 1969), ('Country Bear Jamboree|country bears', 1971), ('Hall of Presidents', 1971), ('Space Mountain', '1975,1977'),
        ('Big Thunder Mountain Railroad|big thunder mountain|big thunder|thunder mountain', '1979,1980'), ('Spaceship Earth (the Epcot ball)|spaceship earth|epcot ball', 1982), ('Star Tours', 1987), ('Splash Mountain', 1989),
        ('Tower of Terror|twilight zone tower of terror', 1994), ('Indiana Jones Adventure|indiana jones', 1995), ('Kilimanjaro Safaris|safari', 1998), ("Buzz Lightyear's Space Ranger Spin|buzz lightyear|buzz lightyears space ranger spin", 1998),
        ('Test Track', 1999), ("Rock 'n' Roller Coaster|rock n roller coaster|rockin roller coaster|rock and roller coaster", 1999), ("Soarin'|soarin|soaring", 2001), ('Mission: Space|mission space', 2003), ('Expedition Everest|everest', 2006),
        ('Toy Story Mania|toy story midway mania', 2008), ('Radiator Springs Racers|cars ride|radiator springs', 2012), ('Seven Dwarfs Mine Train|mine train|seven dwarfs', 2014), ('Frozen Ever After|frozen ride', 2016),
        ('Avatar Flight of Passage|flight of passage|avatar', 2017), ('Slinky Dog Dash|slinky dog', 2018), ('Rise of the Resistance|star wars rise of the resistance', 2019), ("Millennium Falcon: Smugglers Run|smugglers run|millennium falcon", 2019),
        ('Guardians of the Galaxy: Cosmic Rewind|cosmic rewind|guardians of the galaxy', 2022), ('Tron Lightcycle Run|tron', '2016,2023'), ("Tiana's Bayou Adventure|tianas bayou adventure|tiana", 2024)]
RDE = _nl('rideyear', _rows(_RDE), POP,
          ['A general word (name one ride)|ride|roller coaster|attraction|a ride|disney', 'Not a Disney park ride|kingda ka|millennium force|top thrill dragster|velocicoaster|hagrids|harry potter and the forbidden journey|forbidden journey|jurassic park|revenge of the mummy|the hulk|hulk|et adventure|jaws|steel vengeance|fury 325|intimidator',
           'A whole park or land, not a ride|magic kingdom|epcot|animal kingdom|hollywood studios|disneyland|galaxys edge|fantasyland|tomorrowland|toy story land'])
for _t in (1970, 2000, 2015, 1955, 1985):
    closest(f'Name a Disney theme park ride or attraction that first opened closest to {_t} (at any Disney park)', POP, 'k-rideyear', 'rideyear', _t, str(_t), RDE, lambda v: str(int(v)), 'abs', 25)

_WMW = [('Billie Jean King|king|billie jean', '1968,1972,1973,1975'), ('Ann Jones', 1969), ('Margaret Court|court', 1970), ('Evonne Goolagong|goolagong', '1971,1980'), ('Chris Evert|evert|chrissie evert', '1974,1976,1981'),
        ('Virginia Wade|wade', 1977), ('Martina Navratilova|navratilova', '1978,1979,1982,1983,1984,1985,1986,1987,1990'), ('Steffi Graf|graf', '1988,1989,1991,1992,1993,1995,1996'), ('Conchita Martinez', 1994),
        ('Martina Hingis|hingis', 1997), ('Jana Novotna|novotna', 1998), ('Lindsay Davenport|davenport', 1999), ('Venus Williams|venus', '2000,2001,2005,2007,2008'), ('Serena Williams|serena', '2002,2003,2009,2010,2012,2015,2016'),
        ('Maria Sharapova|sharapova', 2004), ('Amelie Mauresmo|mauresmo', 2006), ('Petra Kvitova|kvitova', '2011,2014'), ('Marion Bartoli|bartoli', 2013), ('Garbine Muguruza|muguruza', 2017), ('Angelique Kerber|kerber', 2018),
        ('Simona Halep|halep', 2019), ('Ashleigh Barty|ash barty|barty', 2021), ('Elena Rybakina|rybakina', 2022), ('Marketa Vondrousova|vondrousova', 2023), ('Barbora Krejcikova|krejcikova', 2024), ('Iga Swiatek|swiatek|iga', 2025)]
WMW = _nl('wimbledonw', _rows(_WMW), SP,
          ['A general word (name one player)|tennis player|player|champion', 'Never won the Wimbledon singles title (through 2025)|naomi osaka|osaka|coco gauff|gauff|aryna sabalenka|sabalenka|monica seles|seles|kim clijsters|clijsters|justine henin|henin|caroline wozniacki|wozniacki|jennifer capriati|capriati|victoria azarenka|anna kournikova|kournikova|sloane stephens|jessica pegula|madison keys|emma raducanu',
           'Which Williams? Which Martina? (give the full name)|williams|martina'])
for _t in (2000, 1985, 2015, 1970, 2024):
    closest(f'Name a woman who won the Wimbledon singles title closest to {_t} (1968 or later)', SP, 'k-wimbledonw', 'wimbledonw', _t, str(_t), WMW, lambda v: str(int(v)), 'abs', 16)
