# Batch 73 (27 Dec): Closest round 47, eight brand-new subjects (three of them not "by year"). The number players see is the SECOND target.

def _rows(pairs):
    return '\n' + '\n'.join(f'{n};{v}' for n, v in pairs) + '\n'

_WK1 = [('All I Want for Christmas Is You|all i want for christmas', 21), ('Old Town Road', 19), ('A Bar Song (Tipsy)|a bar song|bar song|tipsy', 19), ('One Sweet Day', 16), ('Despacito', 16), ('Last Night', 16), ('As It Was', 15),
        ('I Will Always Love You', 14), ('Macarena', 14), ('Uptown Funk', 14), ('Candle in the Wind 1997|candle in the wind', 14), ('We Belong Together', 14), ('I Gotta Feeling', 14), ("I'll Make Love to You|ill make love to you", 14),
        ('End of the Road', 13), ('The Boy Is Mine|boy is mine', 13), ('Luther', 13), ('Smooth', 12), ('Lose Yourself', 12), ('Yeah!|yeah', 12), ('Boom Boom Pow', 12), ('Blurred Lines', 12), ('See You Again', 12),
        ('Closer', 12), ('Shape of You', 12), ("God's Plan|gods plan", 11), ('Independent Women', 11), ('Hello', 10), ('Happy', 10), ('Physical', 10), ('You Light Up My Life', 10), ('Low', 10), ('Call Me Maybe', 9), ('Hey Jude', 9),
        ('Royals', 9), ('Every Breath You Take', 8), ('Anti-Hero|anti hero|antihero', 8), ('Flowers', 8), ('Rolling in the Deep', 7), ('Billie Jean', 7), ('Blinding Lights', 4), ('Shake It Off', 4), ('Bad Guy', 1)]
WK1 = _nl('weeksatone', _rows(_WK1), 'Music', ['A general word (name one song)|song|hit|a song|number one', "Never reached No. 1 on the Hot 100|bohemian rhapsody|dont stop believin|don't stop believin|thriller|sweet caroline|mr brightside|wonderwall|purple rain|imagine|stairway to heaven|espresso|party in the usa|you belong with me"])
for _t in (10, 14, 4, 19, 7):
    closest(f'Name a song that spent closest to {_t} weeks at No. 1 on the Billboard Hot 100 (through 2025)', 'Music', 'k-weeksatone', 'weeksatone', _t, f'{_t} weeks', WK1, lambda v: '1 week' if v == 1 else f'{int(v)} weeks', 'ratio', 2)

_EMP = [('Walmart', 2100000), ('Amazon', 1550000), ('Foxconn', 900000), ('Accenture', 780000), ('The US Postal Service|postal service|usps|post office', 640000), ('FedEx', 500000), ('UPS', 490000), ('Home Depot|the home depot', 470000),
        ('Target', 440000), ('Kroger', 410000), ('Berkshire Hathaway|berkshire', 390000), ('Starbucks', 360000), ('Costco', 333000), ('PepsiCo|pepsi', 319000), ('JPMorgan Chase|jpmorgan|jp morgan|chase', 317000),
        ('CVS', 300000), ("Lowe's|lowes", 270000), ('IBM', 270000), ('Disney', 230000), ('Microsoft', 228000), ('Bank of America|bofa', 213000), ('Wells Fargo', 215000), ('Dollar General', 195000), ('Google (Alphabet)|google|alphabet', 185000),
        ('Boeing', 172000), ('Ford', 171000), ('Apple', 165000), ('General Motors|gm', 162000), ('Tesla', 125000), ('Intel', 100000), ('Nike', 79000), ('Meta (Facebook)|meta|facebook', 75000), ('Coca-Cola|coke|coca cola', 69000),
        ('ExxonMobil|exxon', 61000), ('Chevron', 45000), ('Nvidia', 36000), ('Uber', 31000), ('Netflix', 14000), ('Spotify', 7500), ('Zoom', 7400), ('Airbnb', 7000), ('Snap (Snapchat)|snap|snapchat', 5000), ('OpenAI|open ai', 4000),
        ('Reddit', 2200)]
EMP = _nl('headcount', _rows(_EMP), 'Business', ['A general word (name one employer)|company|employer|business|a company', 'Mostly franchise workers who are not on the company payroll (name another employer)|mcdonalds|subway|chick-fil-a|chick fil a|burger king|wendys|taco bell|dunkin|7-eleven'])
for _t in (100000, 300000, 10000, 1500000, 50000):
    closest(f'Name a company or employer with closest to {_t:,} employees worldwide', 'Business', 'k-headcount', 'headcount', _t, f'{_t:,} employees', EMP, lambda v: f'about {int(v):,} employees', 'ratio', 3)

_IGF = [('Instagram (its own account)|instagram', 695), ('Cristiano Ronaldo|ronaldo|cr7', 665), ('Lionel Messi|messi', 507), ('Selena Gomez|selena', 418), ('Dwayne Johnson (The Rock)|dwayne johnson|the rock|rock', 393), ('Kylie Jenner|kylie', 392),
        ('Ariana Grande|ariana', 374), ('Kim Kardashian|kim', 355), ('Beyonce|beyoncé', 310), ('Khloe Kardashian|khloe|khloé kardashian', 302), ('Nike', 300), ('Justin Bieber|bieber', 294), ('Kendall Jenner|kendall', 286),
        ('Taylor Swift|taylor', 281), ('National Geographic|nat geo|natgeo', 277), ('Virat Kohli|kohli', 274), ('Jennifer Lopez|jlo|j lo', 247), ('Neymar', 230), ('Nicki Minaj|nicki', 225), ('Kourtney Kardashian|kourtney', 218),
        ('Miley Cyrus|miley', 212), ('Katy Perry', 203), ('Zendaya', 177), ('Kevin Hart', 177), ('Cardi B', 163), ('LeBron James|lebron', 159), ('Rihanna', 149), ('Drake', 142), ('Billie Eilish|billie', 124), ('Vin Diesel', 103),
        ('NASA', 97), ('Shakira', 92), ('Dua Lipa', 87), ('Khaby Lame|khaby', 80), ('MrBeast|mr beast', 76), ('Will Smith', 69), ('Tom Holland', 65), ('Stephen Curry|steph curry|curry', 58), ('Lady Gaga|gaga', 58),
        ('Bad Bunny', 49), ('Harry Styles', 46), ("Charli D'Amelio|charli damelio|charli", 41), ('Donald Trump|trump', 38), ('Barack Obama|obama', 36), ('The NFL|nfl', 33), ('Oprah Winfrey|oprah', 23), ('Serena Williams|serena', 18),
        ('Tom Brady|brady', 16), ('Simone Biles', 12), ('Travis Kelce', 8), ('Patrick Mahomes|mahomes', 7), ('Caitlin Clark', 3.5), ('Tiger Woods|tiger', 3.4)]
IGF = _nl('instafollow', _rows(_IGF), POP, ['A general word (name one account)|celebrity|person|account|influencer|a celebrity', 'Not on Instagram in a big way|elon musk|elon|the pope|warren buffett|queen elizabeth', 'Which Kardashian or Jenner? (give a first name)|kardashian|jenner|kardashians'])
for _t in (100, 300, 30, 600, 5):
    closest(f'Name a celebrity, athlete or brand with closest to {_t} million Instagram followers (late 2025)', POP, 'k-instafollow', 'instafollow', _t, f'{_t} million', IGF, lambda v: f'about {v:g} million', 'ratio', 2.5)

_MLB = [('Atlanta Braves|braves', 1876), ('Chicago Cubs|cubs', 1876), ('Cincinnati Reds|reds', 1882), ('St. Louis Cardinals|cardinals|st louis cardinals|cards', 1882), ('Pittsburgh Pirates|pirates', 1882), ('Philadelphia Phillies|phillies', 1883),
        ('San Francisco Giants|giants', 1883), ('Los Angeles Dodgers|dodgers', 1884), ('Detroit Tigers|tigers', 1901), ('Chicago White Sox|white sox', 1901), ('Boston Red Sox|red sox', 1901), ('Cleveland Guardians|guardians|indians', 1901),
        ('Minnesota Twins|twins', 1901), ('The Athletics|athletics|oakland athletics|oakland as|the as', 1901), ('Baltimore Orioles|orioles', 1901), ('New York Yankees|yankees', '1901,1903'), ('Los Angeles Angels|angels', 1961),
        ('Texas Rangers|rangers', 1961), ('Houston Astros|astros', 1962), ('New York Mets|mets', 1962), ('Kansas City Royals|royals', 1969), ('San Diego Padres|padres', 1969), ('Milwaukee Brewers|brewers', 1969),
        ('Washington Nationals|nationals|nats|expos', 1969), ('Seattle Mariners|mariners', 1977), ('Toronto Blue Jays|blue jays|jays', 1977), ('Colorado Rockies|rockies', 1993), ('Miami Marlins|marlins', 1993),
        ('Tampa Bay Rays|rays|devil rays', 1998), ('Arizona Diamondbacks|diamondbacks|dbacks', 1998)]
MLB = _nl('mlbborn', _rows(_MLB), SP, ['A general word (name one team)|team|mlb|baseball team', 'Which New York team? Which Chicago team? Which Los Angeles team?|new york|chicago|los angeles|la'])
for _t in (1960, 1900, 1995, 1975, 1880):
    closest(f'Name a big-league baseball team whose franchise played its first major league season closest to {_t} (wherever it played back then)', SP, 'k-mlbborn', 'mlbborn', _t, str(_t), MLB, lambda v: str(int(v)), 'abs', 30)

_SBM = [('Bart Starr|starr', '1967,1968'), ('Joe Namath|namath', 1969), ('Len Dawson|dawson', 1970), ('Roger Staubach|staubach', 1972), ('Larry Csonka|csonka', 1974), ('Franco Harris', 1975), ('Lynn Swann|swann', 1976),
        ('Fred Biletnikoff|biletnikoff', 1977), ('Terry Bradshaw|bradshaw', '1979,1980'), ('Jim Plunkett|plunkett', 1981), ('Joe Montana|montana', '1982,1985,1990'), ('John Riggins|riggins', 1983), ('Marcus Allen', 1984),
        ('Richard Dent|dent', 1986), ('Phil Simms|simms', 1987), ('Doug Williams', 1988), ('Jerry Rice|rice', 1989), ('Ottis Anderson', 1991), ('Mark Rypien|rypien', 1992), ('Troy Aikman|aikman', 1993), ('Emmitt Smith|emmitt', 1994),
        ('Steve Young', 1995), ('Larry Brown', 1996), ('Desmond Howard', 1997), ('Terrell Davis', 1998), ('John Elway|elway', 1999), ('Kurt Warner|warner', 2000), ('Ray Lewis', 2001), ('Tom Brady|brady', '2002,2004,2015,2017,2021'),
        ('Dexter Jackson', 2003), ('Deion Branch|branch', 2005), ('Hines Ward|ward', 2006), ('Peyton Manning|peyton', 2007), ('Eli Manning|eli', '2008,2012'), ('Santonio Holmes', 2009), ('Drew Brees|brees', 2010),
        ('Aaron Rodgers|rodgers', 2011), ('Joe Flacco|flacco', 2013), ('Malcolm Smith', 2014), ('Von Miller', 2016), ('Nick Foles|foles', 2018), ('Julian Edelman|edelman', 2019), ('Patrick Mahomes|mahomes', '2020,2023,2024'),
        ('Cooper Kupp|kupp', 2022), ('Jalen Hurts|hurts', 2025)]
SBM = _nl('sbmvp', _rows(_SBM), SP, ['A general word (name one player)|player|quarterback|qb|mvp', 'Never a Super Bowl MVP (through the 2025 game)|dan marino|marino|brett favre|favre|josh allen|lamar jackson|joe burrow|burrow|travis kelce|kelce|rob gronkowski|gronk|barry sanders|walter payton|lawrence taylor|randy moss|russell wilson|ben roethlisberger|matthew stafford|stafford|jim kelly|saquon barkley|saquon|aaron donald|deion sanders|michael strahan', 'Which Manning? (give a first name)|manning'])
for _t in (2000, 2012, 1985, 2024, 1970):
    closest(f'Name a Super Bowl MVP from the game played closest to {_t} (through the 2025 game)', SP, 'k-sbmvp', 'sbmvp', _t, str(_t), SBM, lambda v: str(int(v)), 'abs', 14)

_POD = [('Hardcore History|dan carlin', 2006), ('Stuff You Should Know|sysk', 2008), ('Planet Money', 2008), ('The Joe Rogan Experience|joe rogan|rogan|joe rogan experience', 2009), ('WTF with Marc Maron|wtf|marc maron', 2009),
        ('99% Invisible|99 percent invisible', 2010), ('Freakonomics Radio|freakonomics', 2010), ('Last Podcast on the Left', 2011), ('Welcome to Night Vale|night vale', 2012), ('Serial', 2014), ('The Tim Ferriss Show|tim ferriss', 2014),
        ('The Bill Simmons Podcast|bill simmons', 2015), ('My Favorite Murder', 2016), ('Pardon My Take|pmt', 2016), ('How I Built This', 2016), ('This Past Weekend (Theo Von)|this past weekend|theo von', 2016), ('The Daily|daily', 2017),
        ('Pod Save America', 2017), ('Crime Junkie', 2017), ('The Rewatchables|rewatchables', 2017), ('The Diary of a CEO|diary of a ceo', 2017), ('Call Her Daddy', 2018), ("Conan O'Brien Needs a Friend|conan needs a friend|conan obrien needs a friend|conan", 2018),
        ('Armchair Expert', 2018), ('Lex Fridman Podcast|lex fridman', 2018), ('Morbid', 2018), ('Impaulsive', 2018), ('Office Ladies', 2019), ('SmartLess|smartless', 2020), ('Club Shay Shay', 2020), ('Huberman Lab|huberman', 2021),
        ('New Heights', 2022)]
POD = _nl('podyear', _rows(_POD), 'Podcasts', ['A general word (name one podcast)|podcast|a podcast|show', 'A radio show first (name a show that began as a podcast)|this american life|fresh air|radiolab|howard stern|car talk|wait wait dont tell me|the moth'])
for _t in (2015, 2018, 2009, 2021, 2005):
    closest(f'Name a popular podcast that put out its first episode closest to {_t}', 'Podcasts', 'k-podyear', 'podyear', _t, str(_t), POD, lambda v: str(int(v)), 'abs', 6)

_SPL = [('Cream', 1968), ('The Beatles|beatles', 1970), ('Simon & Garfunkel|simon and garfunkel', 1970), ('Creedence Clearwater Revival|creedence|ccr', 1972), ('The Doors|doors', 1973), ('The Velvet Underground|velvet underground', 1973),
        ('The Supremes|supremes', 1977), ('Lynyrd Skynyrd (after the plane crash)|lynyrd skynyrd|skynyrd', 1977), ('The Sex Pistols|sex pistols', 1978), ('Led Zeppelin|zeppelin', 1980), ('The Eagles|eagles', 1980), ('ABBA', 1982),
        ('The Police|police', 1986), ('Wham!|wham', 1986), ('The Clash|clash', 1986), ('The Smiths|smiths', 1987), ('N.W.A|nwa', 1991), ('Talking Heads', 1991), ('Nirvana', 1994), ('The Grateful Dead|grateful dead', 1995),
        ('The Fugees|fugees', 1997), ('Soundgarden', 1997), ('Spice Girls', 2000), ('Rage Against the Machine|rage', 2000), ('NSYNC|*nsync|n sync', 2002), ('Blink-182|blink 182|blink', 2005), ("Destiny's Child|destinys child", 2006),
        ('Oasis', 2009), ('R.E.M.|rem', 2011), ('The White Stripes|white stripes', 2011), ('Sonic Youth', 2011), ('Beastie Boys', 2012), ('My Chemical Romance|mcr', 2013), ('Jonas Brothers', 2013), ('Motley Crue|mötley crüe', 2015),
        ('One Direction|1d', 2016), ('Linkin Park', 2017), ('Fifth Harmony', 2018), ('Slayer', 2019), ('Daft Punk', 2021), ('Little Mix', 2022), ('KISS', 2023)]
SPL = _nl('bandsplit', _rows(_SPL), 'Music', ['A general word (name one band)|band|group|a band|boy band', 'Never split up or took a long break|rolling stones|the rolling stones|u2|coldplay|metallica|foo fighters|green day|red hot chili peppers|pearl jam|acdc|backstreet boys|imagine dragons|maroon 5|radiohead|weezer|aerosmith|bon jovi|zz top'])
for _t in (1990, 2010, 1975, 2020, 2000):
    closest(f'Name a famous band or group that broke up, or began a long hiatus, closest to {_t} (the first split counts, even if they later reunited)', 'Music', 'k-bandsplit', 'bandsplit', _t, str(_t), SPL, lambda v: str(int(v)), 'abs', 16)

_DAY = [('Richard Petty|petty|the king', '1964,1966,1971,1973,1974,1979,1981'), ('Mario Andretti|andretti', 1967), ('Cale Yarborough|yarborough', '1968,1977,1983,1984'), ('A.J. Foyt|aj foyt|foyt', 1972), ('David Pearson|pearson', 1976),
        ('Bobby Allison', '1978,1982,1988'), ('Buddy Baker', 1980), ('Bill Elliott', '1985,1987'), ('Geoff Bodine|bodine', 1986), ('Darrell Waltrip', 1989), ('Derrike Cope|cope', 1990), ('Ernie Irvan|irvan', 1991),
        ('Davey Allison', 1992), ('Dale Jarrett|jarrett', '1993,1996,2000'), ('Sterling Marlin|marlin', '1994,1995'), ('Jeff Gordon|gordon', '1997,1999,2005'), ('Dale Earnhardt (Sr.)|dale earnhardt|dale earnhardt sr|dale sr|the intimidator', 1998),
        ('Michael Waltrip', '2001,2003'), ('Ward Burton', 2002), ('Dale Earnhardt Jr.|dale jr|dale earnhardt jr|junior', '2004,2014'), ('Jimmie Johnson|jimmy johnson', '2006,2013'), ('Kevin Harvick|harvick', 2007),
        ('Ryan Newman|newman', 2008), ('Matt Kenseth|kenseth', '2009,2012'), ('Jamie McMurray|mcmurray', 2010), ('Trevor Bayne|bayne', 2011), ('Joey Logano|logano', 2015), ('Denny Hamlin|hamlin|denny', '2016,2019,2020'),
        ('Kurt Busch', 2017), ('Austin Dillon|dillon', 2018), ('Michael McDowell|mcdowell', 2021), ('Austin Cindric|cindric', 2022), ('Ricky Stenhouse Jr.|stenhouse|ricky stenhouse', 2023), ('William Byron|byron', '2024,2025')]
DAY = _nl('daytona', _rows(_DAY), SP, ['A general word (name one driver)|driver|nascar driver|racer|a driver', 'Never won the Daytona 500 (through 2025)|kyle busch|tony stewart|rusty wallace|mark martin|kyle larson|chase elliott|martin truex jr|truex|brad keselowski|carl edwards|bubba wallace|danica patrick|ricky bobby|lightning mcqueen|ryan blaney|christopher bell|ross chastain', 'Which one? (give the full name)|earnhardt|waltrip|allison|busch|elliott'])
for _t in (2000, 2015, 1985, 2024, 1970):
    closest(f'Name a driver who won the Daytona 500 closest to {_t} (1964 through 2025)', SP, 'k-daytona', 'daytona', _t, str(_t), DAY, lambda v: str(int(v)), 'abs', 14)
