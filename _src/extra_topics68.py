# Batch 68 (27 Dec): Closest round 42, eight brand-new subjects (five of them not "by year"). The number players see is the SECOND target.

def _rows(pairs):
    return '\n' + '\n'.join(f'{n};{v}' for n, v in pairs) + '\n'

WHL = _nl('wheels', """
Unicycle;1
Wheelbarrow;1
Ferris wheel;1
Pizza cutter;1
Bicycle|bike;2
Motorcycle;2
Kick scooter|scooter|razor scooter;2
Segway;2
Chariot;2
Hand truck (a dolly)|hand truck|dolly;2
Tricycle|trike;3
Tuk-tuk (an auto rickshaw)|tuk tuk|tuktuk|auto rickshaw|rickshaw;3
Big Wheel;3
Motorcycle with a sidecar|sidecar;3
Small plane (like a Cessna)|small plane|cessna|plane|airplane;3
Car;4
Skateboard;4
ATV (a four-wheeler)|atv|four wheeler|quad|4 wheeler;4
Golf cart;4
Shopping cart;4
Wagon;4
Monster truck;4
Pickup truck|truck|pickup;4
Wheelchair;4
Lawn mower|lawnmower;4
Stagecoach;4
Humvee|hummer|jeep;4
Moon buggy (the lunar rover)|moon buggy|lunar rover;4
Bus|school bus|city bus;6
Dually pickup|dually;6
Delivery truck (like a UPS truck)|delivery truck|ups truck|box truck|fedex truck|mail truck;6
Mars rover|curiosity|perseverance;6
The Space Shuttle|space shuttle;6
Roller skates (the pair)|roller skates|skates;8
Rollerblades (the pair)|rollerblades|inline skates;8
Semi truck (an 18-wheeler)|semi truck|semi|18 wheeler|eighteen wheeler|tractor trailer|big rig;18
Boeing 747|747|jumbo jet;18
Airbus A380|a380;22
""", 'Wheels', ['A general word (name one thing with wheels)|vehicle|wheels|thing|wheel', 'No wheels on it|boat|sled|sleigh|helicopter|snowmobile|jet ski|hovercraft|ship|canoe|skis|snowboard|surfboard|horse'])
for _t in (4, 6, 2, 18, 1):
    closest(f'Name a vehicle or other thing that rolls on closest to {_t} wheels', 'Wheels', 'k-wheels', 'wheels', _t, f'{_t} wheels', WHL, lambda v: '1 wheel' if v == 1 else f'{int(v)} wheels', 'ratio', 3)

GP5 = _nl('golfpar5', """
Condor (a hole-in-one on a par 5)|condor;1
Hole-in-one|hole in one|ace;1
Albatross|double eagle;2
Eagle;3
Birdie;4
Par;5
Bogey|bogie;6
Double bogey|double bogie|double;7
Triple bogey|triple bogie|triple;8
Snowman (golf slang for an 8)|snowman;8
Quadruple bogey|quad bogey|quadruple bogie|quad;9
""", SP, ['A general word (name one golf score term)|score|golf|term|stroke', 'Not a score on a hole|mulligan|fore|handicap|caddie|tee|putt|chip|drive|gimme|bunker|fairway|green'])
for _t in (4, 7, 2, 5, 9):
    closest(f'Name the golf term for taking closest to {_t} strokes on a par-5 hole', SP, 'k-golfpar5', 'golfpar5', _t, f'{_t} strokes', GP5, lambda v: '1 stroke' if v == 1 else f'{int(v)} strokes', 'abs', 4)

LTR = _nl('letterrank', _rows([(c, i + 1) for i, c in enumerate('ETAOINSHRDLCUMWFGYPBVKJXQZ')]), 'Words', ['A general word (type one letter)|letter|a letter|vowel|consonant'])
for _t in (5, 10, 20, 1, 26):
    closest(f'Name the letter that ranks closest to number {_t} among the most-used letters in written English (number 1 is the most common, number 26 the rarest)', 'Words', 'k-letterrank', 'letterrank', _t, f'number {_t}', LTR, lambda v: f'number {int(v)}', 'abs', 8)

_BNM = [('One Direction|1d', 1), ('U2', 2), ('2Pac|tupac', 2), ('Boyz II Men|boys ii men|boyz 2 men|boys 2 men', 2), ('2 Chainz|two chainz', 2), ('3 Doors Down|three doors down', 3), ('Third Eye Blind', 3),
        ('Three Dog Night', 3), ('Three Days Grace', 3), ('4 Non Blondes|four non blondes', 4), ('The Four Tops|four tops', 4), ('The Four Seasons|four seasons', 4), ('Maroon 5|maroon five', 5),
        ('The Jackson 5|jackson 5|jackson five', 5), ('5 Seconds of Summer|5sos|five seconds of summer', 5), ('Five for Fighting', 5), ('Fifth Harmony', 5), ('Ben Folds Five', 5), ('Eve 6|eve six', 6),
        ('Sixpence None the Richer|sixpence', 6), ('Avenged Sevenfold', 7), ('S Club 7|s club seven', 7), ('Nine Inch Nails|nin', 9), ('10cc', 10), ('Finger Eleven', 11), ('Matchbox Twenty|matchbox 20', 20),
        ('Twenty One Pilots|21 pilots', 21), ('21 Savage|twenty one savage', 21), ('30 Seconds to Mars|thirty seconds to mars', 30), ('38 Special|thirty eight special', 38), ('UB40', 40), ('Sum 41', 41),
        ('Level 42', 42), ('Plus-44|plus 44', 44), ('50 Cent|fifty cent', 50), ("The B-52's|b-52s|b52s|the b52s", 52), ('Eiffel 65', 65), ('98 Degrees', 98), ('Haircut 100|haircut one hundred', 100), ('112', 112),
        ('Blink-182|blink 182|blink', 182), ('311', 311), ('702', 702), ('The 1975|1975', 1975), ('Andre 3000|andré 3000', 3000), ('Powerman 5000', 5000), ('10,000 Maniacs|10000 maniacs|ten thousand maniacs', 10000)]
BNM = _nl('bandnum', _rows(_BNM), 'Music', ['A general word (name one band or act)|band|singer|rapper|group|a band'])
for _t in (5, 40, 3, 300, 2000):
    closest(f'Name a band, singer or rapper with a number in the name, closest to {_t:,}', 'Music', 'k-bandnum', 'bandnum', _t, f'{_t:,}', BNM, lambda v: f'{int(v):,}', 'ratio', 3)

RDR = _nl('sleighorder', """
Dasher;1
Dancer;2
Prancer;3
Vixen;4
Comet;5
Cupid;6
Donner|donder|dunder;7
Blitzen|blixem|blitzer;8
Rudolph|rudolf;9
""", 'Christmas', ['A general word (name one reindeer)|reindeer|a reindeer|santa', 'Not one of Santa\\u2019s reindeer|olive|bambi|sven|olaf|frosty|max|grinch|buddy|comet the dog|clarice|donkey'.replace('\\u2019', '')])
for _t in (3, 6, 1, 8, 4):
    closest(f'Name one of Santa\'s reindeer closest to number {_t} in the order the famous poem calls their names (the red-nosed latecomer counts as number 9)', 'Christmas', 'k-sleighorder', 'sleighorder', _t, f'number {_t}', RDR, lambda v: f'number {int(v)}', 'abs', 5)

_ALS = [('Henry Clay|clay', 1844), ('John C. Fremont|fremont|john fremont', 1856), ('Stephen Douglas|stephen a douglas', 1860), ('George McClellan|mcclellan', 1864), ('Horace Greeley|greeley', 1872),
        ('Samuel Tilden|tilden', 1876), ('Grover Cleveland|cleveland', 1888), ('Benjamin Harrison|harrison', 1892), ('William Jennings Bryan|bryan|william bryan', '1896,1900,1908'), ('William Howard Taft|taft', 1912),
        ('Charles Evans Hughes|hughes', 1916), ('James Cox|cox', 1920), ('Al Smith', 1928), ('Herbert Hoover|hoover', 1932), ('Alf Landon|landon', 1936), ('Wendell Willkie|willkie|wilkie', 1940),
        ('Thomas Dewey|dewey', '1944,1948'), ('Adlai Stevenson|stevenson', '1952,1956'), ('Richard Nixon|nixon', 1960), ('Barry Goldwater|goldwater', 1964), ('Hubert Humphrey|humphrey', 1968), ('George McGovern|mcgovern', 1972),
        ('Gerald Ford|ford', 1976), ('Jimmy Carter|carter', 1980), ('Walter Mondale|mondale', 1984), ('Michael Dukakis|dukakis', 1988), ('George H. W. Bush|george hw bush|bush sr|bush senior|george bush|bush|hw bush', 1992),
        ('Bob Dole|dole', 1996), ('Al Gore|gore', 2000), ('John Kerry|kerry', 2004), ('John McCain|mccain', 2008), ('Mitt Romney|romney', 2012), ('Hillary Clinton|hillary|clinton', 2016), ('Donald Trump|trump', 2020),
        ('Kamala Harris|kamala|harris', 2024)]
ALS = _nl('alsoran', _rows(_ALS), 'History',
          ['A general word (name one candidate)|candidate|loser|politician|a candidate', 'Ran outside the two big parties (name a major-party nominee)|ross perot|perot|ralph nader|nader|teddy roosevelt|theodore roosevelt|george wallace|jill stein|gary johnson|rfk jr|strom thurmond', 'Never lost a general election as the nominee|barack obama|obama|joe biden|biden|ronald reagan|reagan|bill clinton|george w bush|john f kennedy|jfk|kennedy|abraham lincoln|lincoln|franklin roosevelt|fdr|dwight eisenhower|eisenhower|bernie sanders|bernie|ted cruz|ron desantis|nikki haley|pete buttigieg|elizabeth warren|sarah palin|palin|tim walz|mike pence'])
for _t in (2000, 1980, 1960, 2016, 1900):
    closest(f'Name the major-party nominee who lost the US presidential election closest to {_t} (1844 or later)', 'History', 'k-alsoran', 'alsoran', _t, str(_t), ALS, lambda v: str(int(v)), 'abs', 24)

_MOV = [('Detroit Lions|lions', 1934), ('Washington Commanders|commanders|redskins', 1937), ('Baltimore Orioles|orioles', 1954), ('Detroit Pistons|pistons', 1957), ('Los Angeles Dodgers|dodgers|la dodgers', 1958),
        ('San Francisco Giants|sf giants', 1958), ('Los Angeles Lakers|lakers|la lakers', 1960), ('Minnesota Twins|twins', 1961), ('Golden State Warriors|warriors', 1962), ('Kansas City Chiefs|chiefs', 1963),
        ('Philadelphia 76ers|76ers|sixers', 1963), ('Atlanta Braves|braves', 1966), ('Atlanta Hawks|hawks', 1968), ('Milwaukee Brewers|brewers', 1970), ('Houston Rockets|rockets', 1971), ('Texas Rangers', 1972),
        ('Washington Wizards|wizards|bullets', 1973), ('San Antonio Spurs|spurs', 1973), ('Utah Jazz|jazz', 1979), ('Calgary Flames|flames', 1980), ('New Jersey Devils|devils', 1982), ('Indianapolis Colts|colts', 1984),
        ('Los Angeles Clippers|clippers|la clippers', 1984), ('Sacramento Kings', 1985), ('Arizona Cardinals', 1988), ('Dallas Stars', 1993), ('Colorado Avalanche|avalanche|avs', 1995), ('Baltimore Ravens|ravens', 1996),
        ('Tennessee Titans|titans', 1997), ('Carolina Hurricanes|hurricanes|canes', 1997), ('Memphis Grizzlies|grizzlies', 2001), ('New Orleans Pelicans|pelicans', 2002), ('Washington Nationals|nationals|nats', 2005),
        ('Oklahoma City Thunder|thunder|okc', 2008), ('Winnipeg Jets', 2011), ('Brooklyn Nets|nets', 2012), ('Los Angeles Rams|rams|la rams', 2016), ('Los Angeles Chargers|chargers|la chargers', 2017),
        ('Las Vegas Raiders|raiders', 2020), ('Utah Mammoth (the old Arizona Coyotes)|utah mammoth|mammoth|utah hockey club', 2024), ('The Athletics (now in Sacramento)|athletics|oakland as|oakland athletics|the as', 2025)]
MOV = _nl('teammoved', _rows(_MOV), SP,
          ['A general word (name one team)|team|a team|franchise', 'Has stayed in the city where it started|packers|cowboys|celtics|knicks|red sox|cubs|steelers|eagles|bills|dolphins|broncos|bulls|heat|mets|phillies|bruins|red wings|maple leafs|canadiens|seahawks|49ers|patriots|texans|jaguars|panthers|saints|buccaneers|falcons|vikings|bengals|magic|raptors|timberwolves|mavericks|suns|trail blazers|bucks|cavaliers|pacers|nuggets|padres|mariners|royals|astros|blue jays|rockies|marlins|rays|diamondbacks|tigers|white sox|reds|pirates|guardians|golden knights|kraken|lightning|capitals|penguins|flyers|blackhawks',
           'Give the city too (more than one team uses that name)|giants|cardinals|kings|jets|rangers|stars|panthers team'])
for _t in (2000, 1960, 2015, 1985, 1975):
    closest(f'Name a pro team (NFL, NBA, MLB or NHL) that moved to its current home city or state closest to {_t}', SP, 'k-teammoved', 'teammoved', _t, str(_t), MOV, lambda v: str(int(v)), 'abs', 20)

_RHF = [('Elvis Presley|elvis', 1986), ('Chuck Berry', 1986), ('Aretha Franklin|aretha', 1987), ('The Beatles|beatles', 1988), ('Bob Dylan|dylan', 1988), ('The Beach Boys|beach boys', 1988), ('The Rolling Stones|rolling stones|stones', 1989),
        ('Stevie Wonder', 1989), ('The Who|who', 1990), ('Jimi Hendrix|hendrix', 1992), ('Johnny Cash|cash', 1992), ('The Doors|doors', 1993), ('Elton John|elton', 1994), ('Bob Marley|marley', 1994),
        ('Led Zeppelin|zeppelin|led zepplin', 1995), ('Pink Floyd', 1996), ('David Bowie|bowie', 1996), ('Fleetwood Mac', 1998), ('The Eagles|eagles', 1998), ('Bruce Springsteen|springsteen', 1999), ('Billy Joel', 1999),
        ('Eric Clapton|clapton', 2000), ('Queen', 2001), ('Michael Jackson', 2001), ('Aerosmith', 2001), ('The Ramones|ramones', 2002), ('Tom Petty|tom petty and the heartbreakers', 2002), ('AC/DC|acdc|ac dc', 2003),
        ('The Police|police', 2003), ('Prince', 2004), ('U2', 2005), ('Black Sabbath|sabbath', 2006), ('Lynyrd Skynyrd|skynyrd|lynard skynard', 2006), ('Van Halen', 2007), ('Madonna', 2008), ('Metallica', 2009),
        ('Run-DMC|run dmc', 2009), ('ABBA', 2010), ("Guns N' Roses|guns n roses|guns and roses|gnr", 2012), ('Red Hot Chili Peppers|chili peppers|rhcp', 2012), ('Beastie Boys', 2012), ('Rush', 2013), ('Nirvana', 2014),
        ('KISS', 2014), ('Green Day', 2015), ('N.W.A|nwa', 2016), ('Pearl Jam', 2017), ('Journey', 2017), ('Tupac Shakur|tupac|2pac', 2017), ('Bon Jovi', 2018), ('Def Leppard|def lepard', 2019), ('Janet Jackson|janet', 2019),
        ('Radiohead', 2019), ('Whitney Houston|whitney', 2020), ('The Notorious B.I.G.|notorious big|biggie|biggie smalls', 2020), ('Nine Inch Nails|nin', 2020), ('Foo Fighters', 2021), ('Jay-Z|jay z', 2021),
        ('Dolly Parton|dolly', 2022), ('Eminem', 2022), ('Lionel Richie', 2022), ('Missy Elliott|missy', 2023), ('Willie Nelson|willie', 2023), ('Sheryl Crow', 2023), ('Cher', 2024), ('Ozzy Osbourne|ozzy', 2024),
        ('Dave Matthews Band|dave matthews|dmb', 2024), ('Mary J. Blige|mary j blige', 2024), ('OutKast', 2025), ('The White Stripes|white stripes', 2025), ('Cyndi Lauper', 2025), ('Soundgarden', 2025)]
RHF = _nl('rockhall', _rows(_RHF), 'Music',
          ['A general word (name one act)|band|singer|artist|musician|a band', 'Not inducted (through the 2025 class)|taylor swift|beyonce|oasis|iron maiden|phish|coldplay|blink 182|limp bizkit|nickelback|creed|backstreet boys|britney spears|katy perry|maroon 5|justin timberlake|drake|kanye west|snoop dogg|motley crue|smashing pumpkins|weezer|lady gaga|rihanna|adele|bruno mars|ed sheeran|nsync|one direction|imagine dragons|the killers|linkin park'])
for _t in (2000, 2015, 1990, 2024, 2008):
    closest(f'Name an act inducted into the Rock and Roll Hall of Fame closest to {_t} (the hall opened its doors to members in 1986)', 'Music', 'k-rockhall', 'rockhall', _t, str(_t), RHF, lambda v: str(int(v)), 'abs', 14)
