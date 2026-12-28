# Batch 67 (27 Dec): Closest round 41, eight brand-new subjects. The number players see is the SECOND target.

def _rows(pairs):
    return '\n' + '\n'.join(f'{n};{v}' for n, v in pairs) + '\n'

_BAC = [('John Wayne', 1970), ('George C. Scott|george scott', 1971), ('Gene Hackman|hackman', 1972), ('Marlon Brando|brando', 1973), ('Jack Lemmon|lemmon', 1974), ('Art Carney', 1975), ('Jack Nicholson|nicholson', '1976,1998'),
        ('Peter Finch', 1977), ('Richard Dreyfuss|dreyfuss', 1978), ('Jon Voight|voight', 1979), ('Dustin Hoffman', '1980,1989'), ('Robert De Niro|de niro|deniro|robert deniro', 1981), ('Henry Fonda', 1982),
        ('Ben Kingsley|kingsley', 1983), ('Robert Duvall|duvall', 1984), ('F. Murray Abraham|f murray abraham|murray abraham', 1985), ('William Hurt', 1986), ('Paul Newman|newman', 1987), ('Michael Douglas', 1988),
        ('Daniel Day-Lewis|daniel day lewis|day lewis|ddl', '1990,2008,2013'), ('Jeremy Irons|irons', 1991), ('Anthony Hopkins|hopkins', '1992,2021'), ('Al Pacino|pacino', 1993), ('Tom Hanks|hanks', '1994,1995'),
        ('Nicolas Cage|nic cage|nicholas cage|cage', 1996), ('Geoffrey Rush', 1997), ('Roberto Benigni|benigni', 1999), ('Kevin Spacey|spacey', 2000), ('Russell Crowe|crowe', 2001), ('Denzel Washington|denzel', 2002),
        ('Adrien Brody|brody|adrian brody', '2003,2025'), ('Sean Penn|penn', '2004,2009'), ('Jamie Foxx|foxx', 2005), ('Philip Seymour Hoffman|phillip seymour hoffman|seymour hoffman', 2006), ('Forest Whitaker|whitaker', 2007),
        ('Jeff Bridges|bridges', 2010), ('Colin Firth|firth', 2011), ('Jean Dujardin|dujardin', 2012), ('Matthew McConaughey|mcconaughey', 2014), ('Eddie Redmayne|redmayne', 2015), ('Leonardo DiCaprio|dicaprio|leo|leo dicaprio', 2016),
        ('Casey Affleck', 2017), ('Gary Oldman|oldman', 2018), ('Rami Malek|malek', 2019), ('Joaquin Phoenix|phoenix', 2020), ('Will Smith', 2022), ('Brendan Fraser|fraser|brendan frasier', 2023), ('Cillian Murphy|cillian', 2024)]
BAC = _nl('bestactor', _rows(_BAC), 'Movies',
          ['A general word (name one actor)|actor|an actor|movie star', 'No Best Actor win in those years|brad pitt|tom cruise|johnny depp|robert downey jr|samuel l jackson|harrison ford|bradley cooper|ryan gosling|timothee chalamet|christian bale|matt damon|george clooney|morgan freeman|robin williams|keanu reeves|hugh jackman|ben affleck|adam sandler|jim carrey|will ferrell|bill murray|tom hardy|ralph fiennes|edward norton|mark wahlberg|dwayne johnson|the rock|clint eastwood|sylvester stallone|arnold schwarzenegger|chris hemsworth|ryan reynolds|paul rudd', 'Which Hoffman? (Dustin or Philip Seymour)|hoffman', 'Which Affleck? Which Douglas? (give the first name)|affleck|douglas'])
for _t in (2000, 1985, 2015, 1972, 2024):
    closest(f'Name an actor who won the Best Actor Oscar at the ceremony closest to {_t} (1970 through 2025)', 'Movies', 'k-bestactor', 'bestactor', _t, str(_t), BAC, lambda v: str(int(v)), 'abs', 14)

CRW = _nl('crownyear', """
Alfred the Great|alfred;871
William the Conqueror|william i|william 1|william the first;1066
Henry II|henry 2|henry the second;1154
Richard the Lionheart|richard i|richard 1|lionheart|richard the lionhearted;1189
King John|john;1199
Edward I (Longshanks)|edward i|edward 1|longshanks;1272
Edward III|edward 3;1327
Henry V|henry 5|henry the fifth;1413
Richard III|richard 3|richard the third;1483
Henry VII|henry 7|henry the seventh;1485
Henry VIII|henry 8|henry the eighth|henry the 8th;1509
Edward VI|edward 6;1547
Mary I (Bloody Mary)|mary i|mary 1|bloody mary|mary tudor;1553
Elizabeth I|elizabeth 1|elizabeth the first|queen elizabeth i;1558
James I|james 1|king james;1603
Charles I|charles 1|charles the first;1625
Charles II|charles 2|charles the second;1660
James II|james 2;1685
William III (William of Orange)|william iii|william 3|william of orange|william and mary;1689
Queen Anne|anne;1702
George I|george 1;1714
George II|george 2;1727
George III|george 3|george the third|mad king george;1760
George IV|george 4;1820
William IV|william 4;1830
Queen Victoria|victoria;1837
Edward VII|edward 7;1901
George V|george 5;1910
Edward VIII|edward 8;1936
George VI|george 6|george the sixth;1936
Elizabeth II|elizabeth 2|elizabeth the second|queen elizabeth ii|queen elizabeth 2;1952
Charles III|charles 3|king charles|king charles iii;2022
""", 'History', ['A general word (name one king or queen)|king|queen|monarch', 'Which one? Add the number (like "George III")|henry|elizabeth|queen elizabeth|charles|george|edward|william|richard|mary|james|king george|king henry', 'Never on the throne|diana|princess diana|prince william|prince harry|prince philip|philip|kate middleton|camilla|king arthur|macbeth|mary queen of scots|oliver cromwell|cromwell|louis xiv|napoleon'])
for _t in (1550, 1800, 1100, 1950, 1650):
    closest(f'Name a king or queen of England (or Britain) who took the throne closest to {_t}', 'History', 'k-crownyear', 'crownyear', _t, str(_t), CRW, lambda v: str(int(v)), 'abs', 200)

_MAD = [('Eddie George', 2001), ('Daunte Culpepper|culpepper', 2002), ('Marshall Faulk|faulk', 2003), ('Michael Vick|vick|mike vick', 2004), ('Ray Lewis', 2005), ('Donovan McNabb|mcnabb', 2006), ('Shaun Alexander', 2007),
        ('Vince Young', 2008), ('Brett Favre|favre', 2009), ('Troy Polamalu|polamalu', 2010), ('Larry Fitzgerald|fitzgerald|larry fitz', 2010), ('Drew Brees|brees', 2011), ('Peyton Hillis|hillis', 2012),
        ('Calvin Johnson|megatron', 2013), ('Barry Sanders', 2014), ('Adrian Peterson', 2014), ('Richard Sherman|sherman', 2015), ('Odell Beckham Jr.|odell beckham|obj|odell|beckham', 2016), ('Rob Gronkowski|gronk|gronkowski', 2017),
        ('Tom Brady|brady', '2018,2022'), ('Antonio Brown', 2019), ('Patrick Mahomes|mahomes', '2020,2022'), ('Lamar Jackson|lamar', 2021), ('John Madden|madden', 2023), ('Josh Allen', 2024),
        ('Christian McCaffrey|mccaffrey|cmc', 2025), ('Saquon Barkley|saquon|barkley', 2026)]
MAD = _nl('maddencover', _rows(_MAD), 'Gaming',
          ['A general word (name one player)|player|quarterback|qb|football player', 'Never on the standard cover in those years|peyton manning|eli manning|aaron rodgers|rodgers|joe burrow|burrow|travis kelce|kelce|jalen hurts|ladainian tomlinson|tomlinson|randy moss|terrell owens|ray rice|jj watt|russell wilson|ben roethlisberger|cam newton|dak prescott|tony romo|emmitt smith|jerry rice|deion sanders|justin jefferson|tyreek hill'])
for _t in (2010, 2005, 2020, 2001, 2026):
    closest(f'Name the player on the cover of the Madden NFL video game closest to Madden {_t} (Madden 2001 through Madden 26)', 'Gaming', 'k-maddencover', 'maddencover', _t, f'Madden {_t}', MAD, lambda v: f'Madden {int(v)}', 'abs', 10)

_TPY = [('Charles Lindbergh|lindbergh', 1927), ('Mahatma Gandhi|gandhi', 1930), ('Franklin D. Roosevelt|fdr|franklin roosevelt', '1932,1934,1941'), ('Winston Churchill|churchill', '1940,1949'), ('Dwight Eisenhower|eisenhower|ike', '1944,1959'),
        ('Harry Truman|truman', '1945,1948'), ('Queen Elizabeth II|queen elizabeth|elizabeth ii', 1952), ('John F. Kennedy|jfk|kennedy', 1961), ('Martin Luther King Jr.|mlk|martin luther king', 1963), ('Lyndon B. Johnson|lbj|lyndon johnson', '1964,1967'),
        ('Richard Nixon|nixon', '1971,1972'), ('Henry Kissinger|kissinger', 1972), ('Jimmy Carter|carter', 1976), ('Anwar Sadat|sadat', 1977), ('Deng Xiaoping|deng', '1978,1985'), ('Ronald Reagan|reagan', '1980,1983'),
        ('Lech Walesa|walesa', 1981), ('The Computer|computer|the personal computer', 1982), ('Mikhail Gorbachev|gorbachev', '1987,1989'), ('George H. W. Bush|george hw bush|bush sr|bush senior|hw bush', 1990), ('Ted Turner', 1991),
        ('Bill Clinton|clinton', '1992,1998'), ('Nelson Mandela|mandela', 1993), ('Pope John Paul II|john paul ii|john paul 2|pope john paul', 1994), ('Newt Gingrich|gingrich|newt', 1995), ('Jeff Bezos|bezos', 1999),
        ('George W. Bush|george w bush|w|bush jr|dubya', '2000,2004'), ('Rudy Giuliani|giuliani', 2001), ('Bono', 2005), ('Bill Gates|gates', 2005), ('You|you (everyone online)|me|us|everyone', 2006), ('Vladimir Putin|putin', 2007),
        ('Barack Obama|obama', '2008,2012'), ('Ben Bernanke|bernanke', 2009), ('Mark Zuckerberg|zuckerberg|zuck', 2010), ('Pope Francis|francis', 2013), ('Angela Merkel|merkel', 2015), ('Donald Trump|trump', '2016,2024'),
        ('Greta Thunberg|greta', 2019), ('Joe Biden|biden', 2020), ('Kamala Harris|kamala|harris', 2020), ('Elon Musk|musk|elon', 2021), ('Volodymyr Zelensky|zelensky|zelenskyy', 2022), ('Taylor Swift|taylor', 2023)]
TPY = _nl('timeperson', _rows(_TPY), 'People',
          ['A general word (name one person)|person|president|a person', 'Never Time magazine Person of the Year (through 2024)|oprah|oprah winfrey|steve jobs|michael jordan|beyonce|lebron james|lebron|mother teresa|princess diana|diana|walt disney|hillary clinton|bernie sanders|tom brady|muhammad ali|elvis|elvis presley|neil armstrong|jackie robinson|tiger woods|kim kardashian|mr beast|albert einstein|einstein', 'Which Bush? (give the first name and initial)|bush|george bush', 'Which pope? (give the name)|pope|the pope'])
for _t in (2000, 1980, 2015, 1940, 2023):
    closest(f'Name someone picked as Time magazine Person of the Year closest to {_t} (through 2024)', 'People', 'k-timeperson', 'timeperson', _t, str(_t), TPY, lambda v: str(int(v)), 'abs', 25)

_SMA = [('Mel Gibson', 1985), ('Mark Harmon', 1986), ('Harry Hamlin', 1987), ('John F. Kennedy Jr.|jfk jr|john kennedy jr|john f kennedy jr', 1988), ('Sean Connery|connery', 1989), ('Tom Cruise|cruise', 1990),
        ('Patrick Swayze|swayze', 1991), ('Nick Nolte|nolte', 1992), ('Richard Gere|gere', '1993,1999'), ('Brad Pitt|pitt', '1995,2000'), ('Denzel Washington|denzel', 1996), ('George Clooney|clooney', '1997,2006'),
        ('Harrison Ford', 1998), ('Pierce Brosnan|brosnan', 2001), ('Ben Affleck|affleck', 2002), ('Johnny Depp|depp', '2003,2009'), ('Jude Law', 2004), ('Matthew McConaughey|mcconaughey', 2005), ('Matt Damon|damon', 2007),
        ('Hugh Jackman|jackman', 2008), ('Ryan Reynolds', 2010), ('Bradley Cooper', 2011), ('Channing Tatum|tatum', 2012), ('Adam Levine|levine', 2013), ('Chris Hemsworth|hemsworth', 2014), ('David Beckham|beckham', 2015),
        ('Dwayne Johnson (The Rock)|dwayne johnson|the rock|rock', 2016), ('Blake Shelton|shelton', 2017), ('Idris Elba|elba', 2018), ('John Legend', 2019), ('Michael B. Jordan|michael b jordan', 2020), ('Paul Rudd|rudd', 2021),
        ('Chris Evans', 2022), ('Patrick Dempsey|dempsey|mcdreamy', 2023), ('John Krasinski|krasinski', 2024), ('Jonathan Bailey', 2025)]
SMA = _nl('sexiestman', _rows(_SMA), POP,
          ['A general word (name one man)|actor|man|a man|celebrity', 'Never had the title (through 2025)|leonardo dicaprio|leo|ryan gosling|chris pratt|chris pine|tom hanks|will smith|keanu reeves|zac efron|harry styles|timothee chalamet|justin timberlake|jason momoa|henry cavill|tom brady|travis kelce|pedro pascal|michael jordan|glen powell|jake gyllenhaal|robert pattinson|tom holland|justin bieber|ryan seacrest|jon hamm|tom hardy', 'Which Chris? (give the last name)|chris'])
for _t in (2010, 1995, 2020, 1987, 2003):
    closest(f"Name a man People magazine named its Sexiest Man Alive closest to {_t} (1985 through 2025)", POP, 'k-sexiestman', 'sexiestman', _t, str(_t), SMA, lambda v: str(int(v)), 'abs', 14)

_TOP = [('Magic Johnson|magic', 1979), ('Joe Barry Carroll', 1980), ('Mark Aguirre|aguirre', 1981), ('James Worthy|worthy', 1982), ('Ralph Sampson|sampson', 1983), ('Hakeem Olajuwon|hakeem|olajuwon|akeem olajuwon', 1984),
        ('Patrick Ewing|ewing', 1985), ('Brad Daugherty|daugherty', 1986), ('David Robinson', 1987), ('Danny Manning', 1988), ('Pervis Ellison', 1989), ('Derrick Coleman', 1990), ('Larry Johnson', 1991),
        ("Shaquille O'Neal|shaq|shaquille oneal|oneal", 1992), ('Chris Webber|webber', 1993), ('Glenn Robinson', 1994), ('Joe Smith', 1995), ('Allen Iverson|iverson|ai', 1996), ('Tim Duncan|duncan', 1997),
        ('Michael Olowokandi|olowokandi', 1998), ('Elton Brand', 1999), ('Kenyon Martin', 2000), ('Kwame Brown', 2001), ('Yao Ming|yao', 2002), ('LeBron James|lebron', 2003), ('Dwight Howard', 2004), ('Andrew Bogut|bogut', 2005),
        ('Andrea Bargnani|bargnani', 2006), ('Greg Oden|oden', 2007), ('Derrick Rose|d rose', 2008), ('Blake Griffin', 2009), ('John Wall', 2010), ('Kyrie Irving|kyrie', 2011), ('Anthony Davis', 2012), ('Anthony Bennett', 2013),
        ('Andrew Wiggins|wiggins', 2014), ('Karl-Anthony Towns|karl anthony towns|kat|towns', 2015), ('Ben Simmons|simmons', 2016), ('Markelle Fultz|fultz', 2017), ('Deandre Ayton|ayton', 2018), ('Zion Williamson|zion', 2019),
        ('Anthony Edwards|ant|ant edwards', 2020), ('Cade Cunningham|cade', 2021), ('Paolo Banchero|banchero|paolo', 2022), ('Victor Wembanyama|wemby|wembanyama', 2023), ('Zaccharie Risacher|risacher', 2024), ('Cooper Flagg|flagg', 2025)]
TOP = _nl('nbatop', _rows(_TOP), SP,
          ['A general word (name one player)|player|basketball player|rookie', 'Not a No. 1 overall pick|michael jordan|jordan|kobe bryant|kobe|stephen curry|steph curry|curry|kevin durant|durant|kd|giannis|nikola jokic|jokic|luka doncic|luka|larry bird|bird|james harden|harden|russell westbrook|carmelo anthony|melo|dwyane wade|wade|dirk nowitzki|dirk|charles barkley|jayson tatum|tatum|ja morant|kawhi leonard|kawhi|kevin garnett|scottie pippen|steve nash|chris paul|damian lillard|trae young|jalen brunson|devin booker|bronny james', 'Which Anthony? (give the last name)|anthony'])
for _t in (2005, 1990, 2020, 1980, 2012):
    closest(f'Name the player taken with the No. 1 pick in the NBA draft closest to {_t} (1979 through 2025)', SP, 'k-nbatop', 'nbatop', _t, str(_t), TOP, lambda v: str(int(v)), 'abs', 14)

EMD = _nl('emmydrama', """
Hill Street Blues;1981,1982,1983,1984
Cagney & Lacey|cagney and lacey;1985,1986
L.A. Law|la law;1987,1989,1990,1991
thirtysomething|thirty something;1988
Northern Exposure;1992
Picket Fences;1993,1994
NYPD Blue;1995
ER;1996
Law & Order|law and order;1997
The Practice|practice;1998,1999
The West Wing|west wing;2000,2001,2002,2003
The Sopranos|sopranos;2004,2007
Lost;2005
24|twenty four;2006
Mad Men;2008,2009,2010,2011
Homeland;2012
Breaking Bad;2013,2014
Game of Thrones|got;2015,2016,2018,2019
The Handmaid's Tale|handmaids tale;2017
Succession;2020,2022,2023
The Crown|crown;2021
Shogun|shōgun;2024
The Pitt|pitt;2025
""", 'TV', ['A general word (name one show)|show|drama|tv show|a show', 'Never won the top drama Emmy|the wire|wire|better call saul|stranger things|the x-files|x files|greys anatomy|house|dexter|this is us|ozark|yellowstone|friday night lights|severance|the last of us|house of cards|downton abbey|westworld|true detective|six feet under|boardwalk empire|the walking dead|walking dead|squid game|euphoria|the white lotus|white lotus|suits|ncis|csi', 'A comedy, not a drama|friends|seinfeld|the office|office|ted lasso|modern family|the bear|veep|cheers|frasier|30 rock|schitts creek|abbott elementary|hacks'])
for _t in (2005, 2015, 1990, 1982, 2024):
    closest(f'Name a show that won the Emmy for best drama series at the ceremony closest to {_t} (1981 through 2025)', 'TV', 'k-emmydrama', 'emmydrama', _t, str(_t), EMD, lambda v: str(int(v)), 'abs', 14)

PLB = _nl('poolball', """
White (the cue ball)|white|cue ball|cue;0.01
Yellow;1,9
Blue;2,10
Red;3,11
Purple|violet;4,12
Orange;5,13
Green;6,14
Maroon|brown|burgundy|dark red;7,15
Black;8
""", 'Games', ['A general word (name one color)|color|a color|solid|stripe|stripes|solids', 'Not a color in a standard set of pool balls|pink|gold|silver|gray|grey|teal|tan|navy'])
for _t in (8, 3, 13, 6, 1):
    closest(f'Name the color of the pool ball whose number is closest to {_t} (the striped balls, 9 through 15, repeat the colors of 1 through 7)', 'Games', 'k-poolball', 'poolball', _t, f'the {_t} ball', PLB,
            lambda v: 'the cue ball' if v < 1 else f'the {int(v)} ball', 'abs', 4)
