# Batch 74 (27 Dec): Closest round 48, eight brand-new subjects (three of them not "by year"). The number players see is the SECOND target.

def _rows(pairs):
    return '\n' + '\n'.join(f'{n};{v}' for n, v in pairs) + '\n'

_PRC = [('A Forever stamp|forever stamp|stamp|postage stamp', 0.78), ('A can of AriZona iced tea|arizona iced tea|arizona tea', 0.99), ('Anything at Dollar Tree|dollar tree|dollar store item', 1.25), ('The Costco hot dog combo|costco hot dog|hot dog', 1.5),
        ('A Powerball ticket|powerball ticket|powerball|lottery ticket', 2), ('A New York subway ride|subway ride|nyc subway ride|subway fare', 2.9), ('A gallon of gas|gallon of gas|gas', 3.1), ('A Costco rotisserie chicken|costco rotisserie chicken|rotisserie chicken|costco chicken', 4.99),
        ('A Starbucks latte|starbucks latte|latte|starbucks coffee|coffee', 5.5), ('A Big Mac|big mac', 5.8), ('A box of Girl Scout cookies|girl scout cookies', 6), ('A Chipotle burrito|chipotle burrito|burrito|chipotle', 10),
        ('A movie ticket|movie ticket', 11.5), ('A month of Spotify Premium|spotify|spotify premium', 12), ('A month of Netflix (standard)|netflix|netflix subscription', 18), ('A month of ChatGPT Plus|chatgpt plus|chatgpt', 20),
        ('A Stanley tumbler|stanley cup|stanley tumbler|stanley', 45), ('Classic Crocs|crocs', 50), ('A Costco membership (one year)|costco membership', 65), ('TSA PreCheck (five years)|tsa precheck|precheck', 78),
        ('A month of YouTube TV|youtube tv', 83), ('Nike Air Force 1s|air force 1|air force ones|air force 1s', 115), ('Apple AirPods|airpods', 129), ('A US passport|passport', 130), ('Amazon Prime (one year)|amazon prime|prime', 139),
        ('A one-day Disney World ticket|disney world ticket|disney ticket|disney world', 150), ('Air Jordan 1s|air jordan 1|jordans|air jordans|jordan 1s', 180), ('A Nintendo Switch 2|switch 2|nintendo switch 2|nintendo switch|switch', 450),
        ('A PlayStation 5|ps5|playstation 5|playstation', 550), ('A new iPhone|iphone|iphone 17', 800), ('A MacBook Air|macbook air|macbook', 1000), ('A Peloton bike|peloton', 1445), ('An Apple Vision Pro|apple vision pro|vision pro', 3500),
        ('A Rolex Submariner|rolex submariner|rolex', 10000), ('A Hermes Birkin bag|birkin bag|birkin', 12000), ('A Toyota Camry|toyota camry|camry', 29000), ('A Ford F-150|ford f-150|f150|f-150', 39000),
        ('A Tesla Model 3|tesla model 3|model 3|tesla', 42000), ('A year of Harvard tuition|harvard tuition|harvard', 59000), ('A Tesla Cybertruck|cybertruck', 80000), ('The typical US house|house|a house|home|median home', 420000),
        ('A 30-second Super Bowl ad|super bowl ad|super bowl commercial', 8000000)]
PRC = _nl('shelfprice', _rows(_PRC), 'Shopping', ['A general word (name one thing you can buy)|thing|item|something|product'])
def _pf(v):
    return f'about ${v:,.2f}' if v < 20 else f'about ${int(v):,}'
for _t in (5, 100, 1000, 1, 50000):
    closest(f'Name something you can buy in the US that costs closest to ${_t:,} right now (its usual list price)', 'Shopping', 'k-shelfprice', 'shelfprice', _t, f'${_t:,}', PRC, _pf, 'ratio', 6)

_SNH = [('Alec Baldwin|baldwin', 17), ('Steve Martin', 16), ('John Goodman|goodman', 13), ('Tom Hanks|hanks', 10), ('Buck Henry', 10), ('Chevy Chase', 8), ('Christopher Walken|walken', 7), ('Scarlett Johansson|scarjo', 7),
        ('Tina Fey', 6), ('Drew Barrymore', 6), ('Danny DeVito|devito', 6), ('John Mulaney|mulaney', 6), ('Elliott Gould', 6), ('Justin Timberlake|timberlake', 5), ('Bill Murray', 5), ('Will Ferrell|ferrell', 5),
        ('Dwayne Johnson (The Rock)|dwayne johnson|the rock|rock', 5), ('Melissa McCarthy', 5), ('Jonah Hill', 5), ('Paul Rudd|rudd', 5), ('Emma Stone', 5), ('Ben Affleck|affleck', 5), ('Kristen Wiig|wiig', 5), ('Martin Short', 5), ('Candice Bergen|bergen', 5),
        ('Woody Harrelson|harrelson', 5), ('Dave Chappelle|chappelle', 4), ('Adam Driver', 4), ('Ryan Gosling|gosling', 3), ('Jim Carrey', 3), ('Timothee Chalamet|chalamet|timothée chalamet', 3), ('Eddie Murphy', 3),
        ('Donald Trump|trump', 2), ('Bad Bunny', 2), ('Kim Kardashian', 1), ('Elon Musk|elon', 1), ('Taylor Swift', 1), ('Betty White', 1), ('Michael Jordan', 1), ('Tom Brady|brady', 1), ('Travis Kelce|kelce', 1),
        ('Adam Sandler|sandler', 1), ('Peyton Manning|peyton', 1), ('LeBron James|lebron', 1)]
SNH = _nl('snlhosts', _rows(_SNH), 'TV', ['A general word (name one host)|host|actor|comedian|celebrity', 'Has never hosted (through 2025)|tom cruise|leonardo dicaprio|leo|brad pitt|denzel washington|denzel|oprah|oprah winfrey|beyonce|barack obama|obama|joe biden|meryl streep|keanu reeves|morgan freeman|patrick mahomes|stephen curry|rihanna'])
for _t in (5, 10, 1, 16, 3):
    closest(f'Name someone who has hosted "Saturday Night Live" closest to {_t} times (through 2025)', 'TV', 'k-snlhosts', 'snlhosts', _t, f'{_t} times', SNH, lambda v: 'once' if v == 1 else f'{int(v)} times', 'ratio', 2)

_WRO = [('A kitchen sponge|kitchen sponge|sponge', 0.04), ('A toothbrush|toothbrush', 0.25), ('An HVAC air filter|air filter|furnace filter|hvac filter', 0.25), ('Mascara', 0.25), ('Running shoes|sneakers|shoes', 0.5),
        ('Windshield wipers|wipers|wiper blades', 1), ('A pillow|pillow|pillows', 2), ('A smartphone|phone|smartphone|cell phone|iphone', 3), ('A car battery|car battery|battery', 4), ('A laptop|laptop|computer', 4),
        ('Tires|car tires|tire', 6), ('A mattress|mattress|bed', 8), ('A dishwasher|dishwasher', 9), ('A microwave|microwave', 9), ('A washing machine|washer|washing machine|dryer', 10), ('A water heater|water heater|hot water heater', 10),
        ('A smoke detector|smoke detector|smoke alarm', 10), ('A US passport (before it expires)|passport', 10), ('Carpet|carpeting', 10), ('A refrigerator|refrigerator|fridge', 13), ('A central air conditioner|air conditioner|ac|hvac|ac unit', 15),
        ('A wood deck|deck', 15), ('A furnace|furnace', 18), ('An asphalt shingle roof|roof|shingle roof|shingles', 20), ('Vinyl siding|siding', 40), ('A metal roof|metal roof', 50), ('Hardwood floors|hardwood floor|hardwood', 100)]
WRO = _nl('wearout', _rows(_WRO), 'Home', ['A general word (name one thing)|thing|item|appliance|something'])
def _wf(v):
    return 'about 2 weeks' if v < 0.1 else ('about 3 months' if v == 0.25 else ('about 6 months' if v == 0.5 else ('about 1 year' if v == 1 else f'about {int(v)} years')))
for _t in (5, 10, 1, 20, 50):
    closest(f'Name a household item, appliance or car part that is usually replaced after closest to {_t} years', 'Home', 'k-wearout', 'wearout', _t, f'{_t} years', WRO, _wf, 'ratio', 3)

_ADS = [('Good to the last drop (Maxwell House)|good to the last drop|maxwell house', 1915), ('Breakfast of Champions (Wheaties)|breakfast of champions|wheaties', 1927), ('Snap, Crackle and Pop|snap crackle pop|snap crackle and pop|rice krispies', 1933),
        ('A Diamond Is Forever (De Beers)|a diamond is forever|diamonds are forever|de beers', 1947), ("Finger lickin' good (KFC)|finger lickin good|finger licking good|kfc", 1956), ("Betcha can't eat just one (Lay's)|betcha cant eat just one|lays", 1963),
        ("I'd like to buy the world a Coke|id like to buy the world a coke|buy the world a coke", 1971), ('Mikey likes it (Life cereal)|mikey likes it|life cereal|mikey', 1972), ('Tastes great, less filling (Miller Lite)|tastes great less filling|miller lite', 1973),
        ('Have it your way (Burger King)|have it your way|burger king', 1974), ('Mean Joe Greene Coke ad|mean joe greene', 1979), ('Time to make the donuts (Dunkin)|time to make the donuts|dunkin', 1981), ("Where's the beef? (Wendy's)|wheres the beef|wendys", 1984),
        ("Apple's 1984 Super Bowl ad|apple 1984|1984 ad|apple super bowl ad", 1984), ('The California Raisins|california raisins', 1986), ('Just Do It (Nike)|just do it|nike', 1988), ('The Energizer Bunny|energizer bunny', 1989),
        ("I've fallen and I can't get up (Life Alert)|ive fallen and i cant get up|life alert", 1989), ('Got Milk?|got milk', 1993), ('The Budweiser frogs|budweiser frogs|bud frogs', 1995), ('Think Different (Apple)|think different', 1997),
        ('The Taco Bell chihuahua|taco bell chihuahua|yo quiero taco bell|taco bell dog', 1997), ('Priceless (Mastercard)|priceless|mastercard', 1997), ('Whassup? (Budweiser)|whassup|wassup', 1999), ('The Geico gecko|geico gecko|gecko|geico', 1999),
        ('Eat Fresh (Subway)|eat fresh|subway', 2000), ('Can you hear me now? (Verizon)|can you hear me now|verizon', 2002), ("I'm lovin' it (McDonald's)|im lovin it|im loving it|mcdonalds", 2003),
        ('What happens in Vegas stays in Vegas|what happens in vegas', 2003), ('The Most Interesting Man in the World (Dos Equis)|most interesting man in the world|most interesting man|dos equis', 2006), ('Flo from Progressive|flo|progressive', 2008),
        ('The Old Spice guy|old spice guy|old spice|the man your man could smell like', 2010), ('Mayhem (Allstate)|mayhem|allstate', 2010), ('Jake from State Farm|jake from state farm|state farm', 2011), ('Puppy Monkey Baby|puppymonkeybaby', 2016),
        ('Dilly Dilly (Bud Light)|dilly dilly|bud light', 2017)]
ADS = _nl('adyear', _rows(_ADS), 'Ads', ['A general word (name one slogan, mascot or ad)|slogan|ad|commercial|mascot|jingle'])
for _t in (1990, 2005, 1970, 2015, 1940):
    closest(f'Name an ad slogan, ad mascot or famous commercial that first aired closest to {_t}', 'Ads', 'k-adyear', 'adyear', _t, str(_t), ADS, lambda v: str(int(v)), 'abs', 25)

_VEN = [('Churchill Downs', 1875), ('Indianapolis Motor Speedway|indy|indianapolis speedway', 1909), ('Old Trafford', 1910), ('Fenway Park|fenway', 1912), ('Wrigley Field|wrigley', 1914), ('The Rose Bowl|rose bowl', 1922),
        ('The LA Coliseum|la coliseum|los angeles coliseum|coliseum', 1923), ('Soldier Field', 1924), ('Michigan Stadium (the Big House)|michigan stadium|the big house|big house', 1927), ('Augusta National|augusta', 1933),
        ('Cameron Indoor Stadium|cameron indoor', 1940), ('The Maracana|maracana|maracanã', 1950), ('Lambeau Field|lambeau', 1957), ('Daytona International Speedway|daytona', 1959), ('Dodger Stadium', 1962), ('The Astrodome|astrodome', 1965),
        ('Madison Square Garden|msg', 1968), ('Arrowhead Stadium|arrowhead', 1972), ('Kauffman Stadium|kauffman', 1973), ('The Superdome|superdome|caesars superdome', 1975), ('Camden Yards|oriole park', 1992), ('United Center', 1994),
        ('Coors Field', 1995), ('TD Garden|boston garden new', 1995), ('Crypto.com Arena (Staples Center)|staples center|crypto arena|cryptocom arena', 1999), ('Oracle Park|att park|pac bell park', 2000), ('PNC Park', 2001),
        ('Gillette Stadium|gillette', 2002), ('Lincoln Financial Field|the linc|lincoln financial', 2003), ('Wembley Stadium (the new one)|wembley|wembley stadium', 2007), ('Lucas Oil Stadium|lucas oil', 2008), ('Yankee Stadium (the current one)|yankee stadium', 2009),
        ('AT&T Stadium (Jerry World)|att stadium|at&t stadium|jerry world|cowboys stadium', 2009), ('Citi Field', 2009), ('MetLife Stadium|metlife', 2010), ('Barclays Center|barclays', 2012), ("Levi's Stadium|levis stadium", 2014),
        ('U.S. Bank Stadium|us bank stadium', 2016), ('Mercedes-Benz Stadium|mercedes benz stadium', 2017), ('Truist Park|suntrust park', 2017), ('Chase Center', 2019), ('SoFi Stadium|sofi', 2020), ('Allegiant Stadium|allegiant', 2020),
        ('Globe Life Field', 2020), ('Intuit Dome', 2024)]
VEN = _nl('venueyear', _rows(_VEN), SP, ['A general word (name one venue)|stadium|arena|ballpark|venue|field'])
for _t in (1920, 2000, 1965, 2015, 1880):
    closest(f'Name a sports venue that opened closest to {_t} (a stadium, arena, ballpark, track or course)', SP, 'k-venueyear', 'venueyear', _t, str(_t), VEN, lambda v: str(int(v)), 'abs', 30)

_DEB = [('Elvis Presley|elvis', 1956), ('Bob Dylan|dylan', 1962), ('The Beach Boys|beach boys', 1962), ('The Beatles|beatles', 1963), ('The Rolling Stones|rolling stones|stones', 1964), ('Jimi Hendrix|hendrix', 1967), ('The Doors|doors', 1967),
        ('Pink Floyd', 1967), ('David Bowie|bowie', 1967), ('Led Zeppelin|zeppelin', 1969), ('Elton John|elton', 1969), ('Queen', 1973), ('Bruce Springsteen|springsteen', 1973), ('AC/DC|acdc', 1975), ('The Ramones|ramones', 1976),
        ('Van Halen', 1978), ('Prince', 1978), ('U2', 1980), ('Madonna', 1983), ('Metallica', 1983), ('Red Hot Chili Peppers|rhcp|chili peppers', 1984), ('Whitney Houston|whitney', 1985), ("Guns N' Roses|guns n roses|gnr|guns and roses", 1987),
        ('Nirvana', 1989), ('Mariah Carey|mariah', 1990), ('Green Day', 1990), ('Pearl Jam', 1991), ('Tupac|2pac|tupac shakur', 1991), ('Dr. Dre|dr dre|dre', 1992), ('Snoop Dogg|snoop', 1993), ('Radiohead', 1993),
        ('The Notorious B.I.G.|notorious big|biggie', 1994), ('Oasis', 1994), ('Foo Fighters', 1995), ('Jay-Z|jay z', 1996), ('Spice Girls', 1996), ('Backstreet Boys', 1996), ("Destiny's Child|destinys child", 1998),
        ('Britney Spears|britney', 1999), ('Eminem', 1999), ('Coldplay', 2000), ('Linkin Park', 2000), ('Alicia Keys', 2001), ('Beyonce (solo)|beyonce|beyoncé', 2003), ('Kanye West|kanye', 2004), ('The Killers|killers', 2004),
        ('Rihanna', 2005), ('Taylor Swift|taylor', 2006), ('Lady Gaga|gaga', 2008), ('Adele', 2008), ('Drake', 2010), ('Nicki Minaj|nicki', 2010), ('Bruno Mars', 2010), ('Justin Bieber|bieber', 2010), ('Ed Sheeran', 2011),
        ('One Direction|1d', 2011), ('Kendrick Lamar|kendrick', 2011), ('Lorde', 2013), ('Ariana Grande|ariana', 2013), ('Sam Smith', 2014), ('Post Malone', 2016), ('Dua Lipa', 2017), ('Harry Styles (solo)|harry styles', 2017),
        ('Luke Combs', 2017), ('Cardi B', 2018), ('Bad Bunny', 2018), ('Morgan Wallen', 2018), ('Billie Eilish|billie', 2019), ('Zach Bryan', 2019), ('Olivia Rodrigo', 2021), ('Chappell Roan|chappel roan', 2023)]
DEB = _nl('debutyear', _rows(_DEB), 'Music', ['A general word (name one act)|singer|band|rapper|artist|musician'])
for _t in (1990, 2008, 1970, 2018, 1960):
    closest(f'Name a singer, rapper or band whose first studio album came out closest to {_t}', 'Music', 'k-debutyear', 'debutyear', _t, str(_t), DEB, lambda v: str(int(v)), 'abs', 16)

_UFC = [('Royce Gracie|gracie', 1993), ('Ken Shamrock', 1995), ('Randy Couture|couture', 1997), ('Frank Shamrock', 1997), ('Tito Ortiz|tito', 2000), ('Matt Hughes', 2001), ('BJ Penn|b.j. penn', 2004), ('Chuck Liddell|liddell', 2005),
        ('Georges St-Pierre|gsp|georges st pierre|st pierre', 2006), ('Anderson Silva', 2006), ('Quinton "Rampage" Jackson|rampage jackson|rampage|quinton jackson', 2007), ('Brock Lesnar|lesnar', 2008), ('Forrest Griffin', 2008),
        ('Lyoto Machida|machida', 2009), ('Cain Velasquez|velasquez', 2010), ('Jose Aldo|aldo', 2010), ('Jon Jones|jones|bones jones', 2011), ('Ronda Rousey|rousey|ronda', 2012), ('Demetrious Johnson|mighty mouse', 2012),
        ('Chris Weidman|weidman', 2013), ('TJ Dillashaw|dillashaw', 2014), ('Conor McGregor|mcgregor|conor', 2015), ('Holly Holm|holm', 2015), ('Daniel Cormier|cormier|dc', 2015), ('Amanda Nunes|nunes', 2016),
        ('Stipe Miocic|stipe|miocic', 2016), ('Michael Bisping|bisping', 2016), ('Max Holloway|holloway', 2017), ('Khabib Nurmagomedov|khabib', 2018), ('Israel Adesanya|adesanya|izzy', 2019), ('Kamaru Usman|usman', 2019),
        ('Alexander Volkanovski|volkanovski|volk', 2019), ('Francis Ngannou|ngannou', 2021), ('Charles Oliveira|oliveira', 2021), ('Islam Makhachev|makhachev|islam', 2022), ('Alex Pereira|pereira|poatan', 2022),
        ('Leon Edwards', 2022), ("Sean O'Malley|omalley|sean omalley|suga sean", 2023), ('Ilia Topuria|topuria', 2024), ('Merab Dvalishvili|merab', 2024), ('Dricus du Plessis|du plessis|dricus', 2024), ('Khamzat Chimaev|chimaev|khamzat', 2025)]
UFC = _nl('ufcchamp', _rows(_UFC), SP, ['A general word (name one fighter)|fighter|champion|a fighter|mma fighter', 'Never held a UFC title (through 2025)|nate diaz|nick diaz|jorge masvidal|masvidal|dustin poirier|poirier|colby covington|donald cerrone|cowboy cerrone|kimbo slice|chael sonnen|paddy pimblett|jake paul|logan paul|mike tyson|floyd mayweather|joe rogan|dana white|justin gaethje|gaethje|tony ferguson', 'Which Shamrock? (Ken or Frank)|shamrock'])
for _t in (2005, 2015, 1995, 2022, 2010):
    closest(f'Name a fighter who first won a UFC title closest to {_t} (1993 through 2025)', SP, 'k-ufcchamp', 'ufcchamp', _t, str(_t), UFC, lambda v: str(int(v)), 'abs', 10)

_YUL = [('Holiday Inn', 1942), ('Christmas in Connecticut', 1945), ("It's a Wonderful Life|its a wonderful life", 1946), ('Miracle on 34th Street', 1947), ('White Christmas', 1954), ('Rudolph the Red-Nosed Reindeer|rudolph', 1964),
        ('A Charlie Brown Christmas|charlie brown christmas|charlie brown', 1965), ('How the Grinch Stole Christmas (the cartoon)|how the grinch stole christmas|the grinch|grinch', '1966,2000,2018'), ('Frosty the Snowman|frosty', 1969),
        ("Santa Claus Is Comin' to Town|santa claus is coming to town", 1970), ('The Year Without a Santa Claus|year without a santa claus', 1974), ('A Christmas Story|christmas story', 1983), ("Mickey's Christmas Carol|mickeys christmas carol", 1983),
        ('Gremlins', 1984), ('Die Hard', 1988), ('Scrooged', 1988), ('Ernest Saves Christmas', 1988), ("National Lampoon's Christmas Vacation|christmas vacation|national lampoons christmas vacation", 1989), ('Home Alone', 1990),
        ('Home Alone 2|home alone 2 lost in new york', 1992), ('The Muppet Christmas Carol|muppet christmas carol', 1992), ('The Nightmare Before Christmas|nightmare before christmas', 1993), ('The Santa Clause|santa clause', 1994),
        ('Jingle All the Way', 1996), ('Jack Frost', 1998), ('Elf', 2003), ('Love Actually', 2003), ('Bad Santa', 2003), ('The Polar Express|polar express', 2004), ('Christmas with the Kranks', 2004), ('The Holiday|holiday', 2006),
        ('Fred Claus', 2007), ('Four Christmases', 2008), ('Arthur Christmas', 2011), ('The Christmas Chronicles|christmas chronicles', 2018), ('Klaus', 2019), ('Last Christmas', 2019), ('Happiest Season', 2020),
        ('Spirited', 2022), ('Violent Night', 2022), ('Red One', 2024)]
YUL = _nl('yulefilm', _rows(_YUL), 'Christmas', ['A general word (name one movie or special)|movie|christmas movie|special|film|hallmark movie'])
for _t in (1990, 2003, 1965, 2020, 1945):
    closest(f'Name a Christmas movie or TV special that first came out closest to {_t}', 'Christmas', 'k-yulefilm', 'yulefilm', _t, str(_t), YUL, lambda v: str(int(v)), 'abs', 20)
