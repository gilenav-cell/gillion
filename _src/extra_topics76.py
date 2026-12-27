# Batch 76 (28 Dec): Closest round 50, the last Closest round. Eight brand-new subjects (three not "by year"). The number players see is the SECOND target.

def _rows(pairs):
    return '\n' + '\n'.join(f'{n};{v}' for n, v in pairs) + '\n'

_HST = [('Pat Sajak (Wheel of Fortune)|pat sajak|sajak', 41), ('Alex Trebek (Jeopardy!)|alex trebek|trebek', 36), ('Bob Barker (The Price Is Right)|bob barker|barker', 35), ('Dick Clark (American Bandstand)|dick clark', 33),
        ('Mister Rogers|mr rogers|fred rogers', 33), ('Maury Povich|maury', 31), ('Johnny Carson (The Tonight Show)|johnny carson|carson', 30), ('Jerry Springer|springer', 27), ('Oprah Winfrey|oprah', 25), ('Judge Judy|judy sheindlin', 25),
        ('Larry King (Larry King Live)|larry king', 25), ('Jeff Probst (Survivor)|jeff probst|probst', 25), ('Regis Philbin (Live)|regis philbin|regis', 23), ('Ed Sullivan', 23), ('Ryan Seacrest (American Idol)|ryan seacrest|seacrest', 22),
        ('Jimmy Kimmel|kimmel', 22), ('David Letterman (Late Show)|david letterman|letterman', 22), ('Don Cornelius (Soul Train)|don cornelius|soul train', 22), ('Jay Leno (The Tonight Show)|jay leno|leno', 21), ('Dr. Phil|dr phil', 21),
        ('Ellen DeGeneres|ellen', 19), ('Chris Harrison (The Bachelor)|chris harrison', 19), ('Walter Cronkite (CBS Evening News)|walter cronkite|cronkite', 19), ('Drew Carey (The Price Is Right)|drew carey', 18),
        ('Guy Fieri (Diners, Drive-Ins and Dives)|guy fieri|fieri', 18), ('Jon Stewart (The Daily Show)|jon stewart|john stewart', 16), ('RuPaul', 16), ('Steve Harvey (Family Feud)|steve harvey', 15), ('Tom Bergeron (Dancing with the Stars)|tom bergeron|bergeron', 15),
        ('Carson Daly (The Voice)|carson daly', 14), ('Jimmy Fallon (The Tonight Show)|jimmy fallon|fallon', 11), ('Seth Meyers|meyers', 11), ('Bob Ross', 11), ('Stephen Colbert (The Late Show)|stephen colbert|colbert', 10),
        ('Craig Ferguson|ferguson', 10), ('Richard Dawson (Family Feud)|richard dawson|dawson', 10), ('James Corden|corden', 8), ('Trevor Noah (The Daily Show)|trevor noah', 7)]
HST = _nl('hostyears', _rows(_HST), 'TV', ['A general word (name one host)|host|tv host|talk show host|game show host', 'Which Jimmy? (give the last name)|jimmy', 'A letter-turner, not the host|vanna white|vanna'])
for _t in (20, 10, 30, 40, 15):
    closest(f'Name a TV host who hosted the same show for closest to {_t} years (through 2025, the show each host is best known for)', 'TV', 'k-hostyears', 'hostyears', _t, f'{_t} years', HST, lambda v: f'about {int(v)} years', 'ratio', 2.5)

_ALB = [('Their Greatest Hits (the Eagles)|eagles greatest hits|their greatest hits|greatest hits eagles', 38), ('Thriller', 34), ('Back in Black', 27), ('Hotel California', 26), ('Led Zeppelin IV|zeppelin iv|led zeppelin 4|zoso', 24),
        ('The White Album (the Beatles)|white album|the white album', 24), ('The Wall|wall', 23), ('Rumours|rumors', 21), ('Come On Over', 20), ('The Bodyguard soundtrack|the bodyguard|bodyguard', 19), ('Appetite for Destruction', 18),
        ('No Fences', 18), ('Legend (Bob Marley)|legend', 18), ('Jagged Little Pill', 17), ('Born in the U.S.A.|born in the usa', 17), ('Boston (the debut album)|boston', 17), ('Saturday Night Fever soundtrack|saturday night fever', 16),
        ('The Dark Side of the Moon|dark side of the moon', 15), ('Supernatural', 15), ('...Baby One More Time|baby one more time', 14), ('21 (Adele)|21|adele 21', 14), ('Tapestry', 14), ('Bat Out of Hell', 14), ('Confessions', 14),
        ('Purple Rain', 13), ('Nevermind', 13), ('Ten (Pearl Jam)|ten|pearl jam ten', 13), ('Millennium', 13), ('Abbey Road', 12), ('Slippery When Wet', 12), ('Hybrid Theory', 12), ('The Eminem Show|eminem show', 12),
        ("Sgt. Pepper's Lonely Hearts Club Band|sgt pepper|sgt peppers", 11), ('Titanic soundtrack|titanic', 11), ('Life After Death', 11), ('The Lion King soundtrack|lion king', 10), ('Country Grammar', 10),
        ('All Eyez on Me', 10), ("Can't Slow Down|cant slow down", 10)]
ALB = _nl('albumsales', _rows(_ALB), 'Music', ['A general word (name one album)|album|record|an album|cd'])
for _t in (15, 25, 10, 35, 20):
    closest(f'Name an album certified for closest to {_t} million copies sold in the US (its RIAA platinum count)', 'Music', 'k-albumsales', 'albumsales', _t, f'{_t} million', ALB, lambda v: f'about {int(v)} million', 'ratio', 2.5)

_BKC = [('Don Quixote', 500), ('A Tale of Two Cities|tale of two cities', 200), ('The Little Prince|little prince', 200), ("Harry Potter and the Sorcerer's Stone|harry potter|sorcerers stone|harry potter and the sorcerers stone", 120),
        ('And Then There Were None', 100), ('The Hobbit|hobbit', 100), ('The Lion, the Witch and the Wardrobe|lion the witch and the wardrobe|narnia', 85), ('The Da Vinci Code|da vinci code', 80), ('The Catcher in the Rye|catcher in the rye', 65),
        ('The Alchemist|alchemist', 65), ('The Very Hungry Caterpillar|very hungry caterpillar|hungry caterpillar', 55), ("Charlotte's Web|charlottes web", 50), ('The Purpose Driven Life|purpose driven life', 50), ('Goodnight Moon', 48),
        ('To Kill a Mockingbird', 40), ('Rich Dad Poor Dad', 40), ('The 7 Habits of Highly Effective People|7 habits|seven habits', 40), ('The Diary of Anne Frank|diary of anne frank|anne frank|diary of a young girl', 35),
        ('Gone with the Wind', 30), ('1984|nineteen eighty four', 30), ('The Great Gatsby|great gatsby|gatsby', 30), ('The Hunger Games|hunger games', 29), ('Atomic Habits', 25), ('Where the Wild Things Are', 20),
        ('Becoming (Michelle Obama)|becoming', 17), ('Where the Crawdads Sing', 18), ('Fifty Shades of Grey|50 shades of grey|fifty shades|50 shades', 15), ('Gone Girl', 20)]
BKC = _nl('bookcopies', _rows(_BKC), 'Books', ['A general word (name one book)|book|novel|a book|bestseller', 'A sacred text with no real sales count (name another book)|the bible|bible|quran|koran|torah', 'A dictionary or reference book has no single count (name another book)|dictionary|guinness book of world records|encyclopedia'])
for _t in (50, 100, 20, 200, 30):
    closest(f'Name a single book that has sold closest to {_t} million copies worldwide (the usual estimates)', 'Books', 'k-bookcopies', 'bookcopies', _t, f'{_t} million', BKC, lambda v: f'about {int(v)} million', 'ratio', 3.5)

_HVY = [('John L. Sullivan|john sullivan|sullivan', 1885), ('Jack Johnson', 1908), ('Jack Dempsey|dempsey', 1919), ('Gene Tunney|tunney', 1926), ('Max Schmeling|schmeling', 1930), ('James J. Braddock (Cinderella Man)|braddock|james braddock|cinderella man', 1935),
        ('Joe Louis|louis', 1937), ('Rocky Marciano|marciano', 1952), ('Floyd Patterson|patterson', 1956), ('Sonny Liston|liston', 1962), ('Muhammad Ali|ali|cassius clay', '1964,1974,1978'), ('Joe Frazier|frazier', 1970),
        ('George Foreman|foreman', '1973,1994'), ('Leon Spinks', 1978), ('Larry Holmes|holmes', 1978), ('Michael Spinks', 1985), ('Mike Tyson|tyson', '1986,1996'), ('Buster Douglas|douglas', 1990), ('Evander Holyfield|holyfield', '1990,1993,1996'),
        ('Riddick Bowe|bowe', 1992), ('Lennox Lewis|lewis', '1993,1997'), ('Michael Moorer|moorer', 1994), ('Vitali Klitschko|vitali', '1999,2004'), ('Wladimir Klitschko|wladimir', '2000,2006'), ('Tyson Fury|fury', '2015,2020'),
        ('Deontay Wilder|wilder', 2015), ('Anthony Joshua|joshua|aj', '2016,2019'), ('Andy Ruiz Jr.|andy ruiz|ruiz', 2019), ('Oleksandr Usyk|usyk', 2021)]
HVY = _nl('heavychamp', _rows(_HVY), SP, ['A general word (name one boxer)|boxer|fighter|champion|a boxer', 'Never a heavyweight champion (or a movie boxer)|floyd mayweather|mayweather|manny pacquiao|pacquiao|sugar ray leonard|sugar ray robinson|oscar de la hoya|canelo|canelo alvarez|roy jones jr|rocky balboa|rocky|apollo creed|creed|ivan drago|jake paul|logan paul|jake lamotta|roberto duran|marvin hagler|thomas hearns', 'Which Klitschko? Which Spinks? (give the first name)|klitschko|spinks'])
for _t in (1970, 1990, 2015, 1950, 1920):
    closest(f'Name a boxer who won the world heavyweight title closest to {_t} (any of his title wins counts)', SP, 'k-heavychamp', 'heavychamp', _t, str(_t), HVY, lambda v: str(int(v)), 'abs', 20)

_RTE = [('The London Underground|london underground|the tube|tube', 1863), ('The Transcontinental Railroad|transcontinental railroad', 1869), ('The Orient Express|orient express', 1883), ("The Chicago 'L'|chicago l|the l|chicago el", 1892),
        ('The Boston subway (the T)|boston subway|the t|boston t|mbta', 1897), ('The Paris Metro|paris metro', 1900), ('The New York City subway|nyc subway|new york subway|new york city subway', 1904), ('The Trans-Siberian Railway|trans siberian railway|trans-siberian', 1904),
        ('The Lincoln Highway|lincoln highway', 1913), ('Route 66', 1926), ('The Autobahn|autobahn', 1932), ('The Blue Ridge Parkway|blue ridge parkway', 1935), ('The Pennsylvania Turnpike|pennsylvania turnpike|pa turnpike', 1940),
        ('The Alaska Highway|alaska highway|alcan', 1942), ('The New Jersey Turnpike|new jersey turnpike|nj turnpike', 1951), ('The Interstate Highway System|interstate highway system|interstates|interstate system', 1956),
        ('The Shinkansen (bullet train)|shinkansen|bullet train|japanese bullet train', 1964), ('Amtrak', 1971), ('BART', 1972), ('The DC Metro|dc metro|washington metro|metro', 1976), ('The TGV|tgv', 1981),
        ('The Eurostar (through the Channel Tunnel)|eurostar|chunnel|channel tunnel', 1994), ('Acela', 2000), ('The Shanghai maglev|shanghai maglev|maglev', 2004), ('Brightline', 2018)]
RTE = _nl('routeyear', _rows(_RTE), 'Travel', ['A general word (name one railway, subway or highway)|train|subway|highway|railroad|road', 'A storybook train|hogwarts express|polar express|thomas the tank engine|thomas|soul train|hyperloop'])
for _t in (1900, 1950, 1870, 2000, 1975):
    closest(f'Name a famous railway, subway, train service or highway that opened closest to {_t}', 'Travel', 'k-routeyear', 'routeyear', _t, str(_t), RTE, lambda v: str(int(v)), 'abs', 40)

_OLD = [('Tennis', '1896,1988'), ('Golf', '1900,2016'), ('Archery', 1900), ('Basketball', 1936), ('Handball', '1936,1972'), ('Volleyball', 1964), ('Judo', 1964), ('Luge', 1964), ("The women's marathon|womens marathon|marathon", 1984),
        ('Synchronized swimming (artistic swimming)|synchronized swimming|artistic swimming', 1984), ('Table tennis|ping pong', 1988), ('Baseball', 1992), ('Badminton', 1992), ('Short-track speed skating|short track|short track speed skating', 1992),
        ('Freestyle skiing (moguls)|freestyle skiing|moguls', 1992), ('Beach volleyball', 1996), ('Softball', 1996), ('Mountain biking', 1996), ("Women's soccer|womens soccer", 1996), ('Snowboarding', 1998), ('Curling', 1998),
        ("Women's ice hockey|womens hockey|womens ice hockey", 1998), ('Taekwondo', 2000), ('Triathlon', 2000), ('Trampoline', 2000), ('BMX racing|bmx', 2008), ("Women's boxing|womens boxing", 2012), ('Rugby sevens|rugby', 2016),
        ('Skateboarding', 2020), ('Surfing', 2020), ('Sport climbing|climbing|rock climbing', 2020), ('Karate', 2020), ('3x3 basketball|3 on 3 basketball|3x3', 2020), ('Breaking (breakdancing)|breaking|breakdancing', 2024),
        ('Flag football', 2028), ('Squash', 2028)]
OLD = _nl('olydebut', _rows(_OLD), SP, ['A general word (name one sport)|sport|a sport|event', 'There from the very first modern Games in 1896 (name a later arrival)|track and field|track|swimming|gymnastics|wrestling|fencing|cycling|weightlifting|shooting', 'Never an Olympic medal sport|bowling|chess|darts|pickleball|cheerleading|american football|football', 'Soccer for men goes back to 1900 (name another sport)|soccer'])
for _t in (2000, 1990, 2020, 1964, 1930):
    closest(f'Name a sport or event that joined the Olympic program closest to {_t} (a return after a long absence counts too)', SP, 'k-olydebut', 'olydebut', _t, str(_t), OLD, lambda v: str(int(v)), 'abs', 20)

_ANN = [('Oktoberfest', 1810), ('The Westminster dog show|westminster dog show|westminster', 1877), ('The Rose Parade|rose parade|tournament of roses', 1890), ('The Nobel Prizes|nobel prize|nobel prizes|nobels', 1901),
        ('The Times Square ball drop|times square ball drop|ball drop|new years eve ball drop', 1907), ('The Pulitzer Prizes|pulitzer prize|pulitzers|pulitzer', 1917), ('Miss America', 1921), ("The Macy's Thanksgiving Day Parade|macys parade|macys thanksgiving day parade|thanksgiving parade", 1924),
        ('The National Spelling Bee|spelling bee|scripps spelling bee', 1925), ('The Oscars|oscars|academy awards', 1929), ('The Rockefeller Center Christmas tree|rockefeller tree|rockefeller center tree|rockefeller christmas tree', 1933),
        ('The Golden Globes|golden globes', 1944), ('The Cannes Film Festival|cannes', 1946), ('The Tony Awards|tonys|tony awards', 1947), ('The Met Gala|met gala', 1948), ('The Emmys|emmys|emmy awards', 1949),
        ('Miss Universe', 1952), ('The Grammys|grammys|grammy awards', 1959), ('CES (the Consumer Electronics Show)|ces|consumer electronics show', 1967), ('The CMA Awards|cmas|cma awards', 1967), ('San Diego Comic-Con|comic con|comic-con', 1970),
        ('The American Music Awards|amas|american music awards', 1974), ("The People's Choice Awards|peoples choice awards|peoples choice", 1975), ('The Sundance Film Festival|sundance', 1978), ('The Razzies|razzies', 1981),
        ('The MTV Video Music Awards|vmas|mtv vmas|mtv video music awards', 1984), ('TED|ted talks|ted conference', 1984), ("The Kids' Choice Awards|kids choice awards", 1988), ('The ESPYs|espys', 1993), ('The SAG Awards|sag awards', 1995),
        ('E3', 1995), ('The BET Awards|bet awards', 2001)]
ANN = _nl('annualevent', _rows(_ANN), POP, ['A general word (name one event)|event|award show|awards|parade|festival', 'A sports event or music festival (those had their own questions)|super bowl|world series|kentucky derby|coachella|woodstock|olympics|masters|wimbledon|lollapalooza|burning man'])
for _t in (1950, 1980, 1925, 2000, 1900):
    closest(f'Name a yearly awards show, pageant, parade or convention (not sports, not a music festival) that was first held closest to {_t}', POP, 'k-annualevent', 'annualevent', _t, str(_t), ANN, lambda v: str(int(v)), 'abs', 30)

_FGD = [('Jim Thorpe|thorpe', 1912), ('Jesse Owens|owens', 1936), ('Wilma Rudolph|rudolph', 1960), ('Muhammad Ali (as Cassius Clay)|muhammad ali|ali|cassius clay', 1960), ('Joe Frazier|frazier', 1964), ('Peggy Fleming|fleming', 1968),
        ('George Foreman|foreman', 1968), ('Bob Beamon|beamon', 1968), ('Mark Spitz|spitz', 1968), ('Nadia Comaneci|nadia', 1976), ('Dorothy Hamill|hamill', 1976), ('Sugar Ray Leonard', 1976), ('Caitlyn Jenner (as Bruce Jenner)|caitlyn jenner|bruce jenner|jenner', 1976),
        ('Eric Heiden|heiden', 1980), ('Carl Lewis', 1984), ('Mary Lou Retton|retton', 1984), ('Michael Jordan|jordan|mj', 1984), ('Greg Louganis|louganis', 1984), ('Florence Griffith Joyner (Flo-Jo)|flo jo|flo-jo|florence griffith joyner', 1988),
        ('Jackie Joyner-Kersee|jackie joyner kersee', 1988), ('Magic Johnson|magic', 1992), ('Larry Bird|bird', 1992), ('Kristi Yamaguchi|yamaguchi', 1992), ('Oscar De La Hoya|de la hoya', 1992), ('Kerri Strug|strug', 1996),
        ('Mia Hamm', 1996), ('Kurt Angle|angle', 1996), ('Tara Lipinski|lipinski', 1998), ('Venus Williams|venus', 2000), ('Serena Williams|serena', 2000), ('Apolo Ohno|ohno|apolo anton ohno', 2002), ('Michael Phelps|phelps', 2004),
        ('Kerri Walsh Jennings|kerri walsh|misty may|misty may-treanor', 2004), ('Shaun White', 2006), ('Usain Bolt|bolt', 2008), ('LeBron James|lebron', 2008), ('Kobe Bryant|kobe', 2008), ('Allyson Felix|felix', 2008),
        ('Lindsey Vonn|vonn', 2010), ('Gabby Douglas', 2012), ('Katie Ledecky|ledecky', 2012), ('Kevin Durant|durant|kd', 2012), ('Mikaela Shiffrin|shiffrin', 2014), ('Simone Biles|biles', 2016), ('Chloe Kim', 2018),
        ('Suni Lee|sunisa lee', 2021), ('Nathan Chen', 2022), ('Noah Lyles|lyles', 2024), ('Stephen Curry|steph curry|curry', 2024)]
FGD = _nl('firstgold', _rows(_FGD), SP, ['A general word (name one Olympian)|olympian|athlete|gold medalist|an athlete', 'No Olympic gold medal|michelle kwan|kwan|nancy kerrigan|tonya harding|tiger woods|tom brady|cristiano ronaldo|ronaldo|pele|eddie the eagle|lolo jones'])
for _t in (2000, 1984, 2012, 1968, 2022):
    closest(f'Name a famous Olympian who won a first Olympic gold medal closest to {_t}', SP, 'k-firstgold', 'firstgold', _t, str(_t), FGD, lambda v: str(int(v)), 'abs', 16)
