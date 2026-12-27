# Batch 71 (27 Dec): Closest round 45, eight brand-new subjects (three of them not "by year"). The number players see is the SECOND target.

def _rows(pairs):
    return '\n' + '\n'.join(f'{n};{v}' for n, v in pairs) + '\n'

_MVC = [('Wayne Gretzky|gretzky', 9), ('Barry Bonds|bonds', 7), ('Kareem Abdul-Jabbar|kareem', 6), ('Gordie Howe|howe', 6), ('Michael Jordan|jordan|mj', 5), ('Bill Russell', 5), ('Peyton Manning|peyton|manning', 5),
        ('LeBron James|lebron', 4), ('Wilt Chamberlain|wilt', 4), ('Aaron Rodgers|rodgers', 4), ('Shohei Ohtani|ohtani', 4), ('Larry Bird|bird', 3), ('Magic Johnson|magic', 3), ('Nikola Jokic|jokic', 3), ('Tom Brady|brady', 3),
        ('Brett Favre|favre', 3), ('Jim Brown', 3), ('Mike Trout|trout', 3), ('Albert Pujols|pujols', 3), ('Alex Rodriguez|a-rod|arod', 3), ('Aaron Judge|judge', 3), ('Mickey Mantle|mantle', 3), ('Joe DiMaggio|dimaggio', 3),
        ('Mario Lemieux|lemieux', 3), ('Alex Ovechkin|ovechkin', 3), ('Connor McDavid|mcdavid', 3), ('Bobby Orr|orr', 3), ('Stephen Curry|steph curry|curry', 2), ('Giannis Antetokounmpo|giannis', 2), ('Tim Duncan|duncan', 2),
        ('Steve Nash|nash', 2), ('Karl Malone', 2), ('Joe Montana|montana', 2), ('Steve Young', 2), ('Kurt Warner|warner', 2), ('Patrick Mahomes|mahomes', 2), ('Lamar Jackson|lamar', 2), ('Sidney Crosby|crosby', 2),
        ('Bryce Harper|harper', 2), ('Miguel Cabrera|cabrera', 2), ('Willie Mays|mays', 2), ('Ted Williams', 2), ("Shaquille O'Neal|shaq|shaquille oneal", 1), ('Kobe Bryant|kobe', 1), ('Kevin Durant|durant|kd', 1),
        ('James Harden|harden', 1), ('Dirk Nowitzki|dirk', 1), ('Allen Iverson|iverson', 1), ('Charles Barkley|barkley', 1), ('Joel Embiid|embiid', 1), ('Shai Gilgeous-Alexander|sga|shai', 1), ('Derrick Rose|d rose', 1),
        ('Dan Marino|marino', 1), ('John Elway|elway', 1), ('Barry Sanders', 1), ('Emmitt Smith|emmitt', 1), ('Josh Allen', 1), ('Cam Newton', 1), ('Ken Griffey Jr.|griffey|ken griffey', 1), ('Babe Ruth|ruth', 1),
        ('Hank Aaron|aaron', 1), ('Ichiro Suzuki|ichiro', 1), ('Derek Jeter (never)|derek jeter|jeter', 0.01), ('Dwyane Wade (never)|dwyane wade|wade|dwayne wade', 0.01), ('Drew Brees (never)|drew brees|brees', 0.01),
        ('Jerry Rice (never)|jerry rice|rice', 0.01), ('Luka Doncic (never)|luka doncic|luka', 0.01), ('Kawhi Leonard (never)|kawhi leonard|kawhi', 0.01), ('Eli Manning (never)|eli manning|eli', 0.01),
        ('Tony Gwynn (never)|tony gwynn|gwynn', 0.01), ('David Ortiz (never)|david ortiz|ortiz|big papi', 0.01)]
MVC = _nl('mvpcount', _rows(_MVC), SP, ['A general word (name one athlete)|athlete|player|mvp|an athlete'])
for _t in (3, 5, 1, 7, 2):
    closest(f'Name an athlete who has won closest to {_t} regular-season MVP awards in the NFL, NBA, MLB or NHL (through 2025)', SP, 'k-mvpcount', 'mvpcount', _t, f'{_t} MVPs', MVC,
            lambda v: 'no MVPs' if v < 1 else ('1 MVP' if v == 1 else f'{int(v)} MVPs'), 'abs', 4)

_BBY = [('Liam', 1), ('Olivia', 1), ('Noah', 2), ('Emma', 2), ('Oliver', 3), ('Amelia', 3), ('Theodore|theo', 4), ('Charlotte', 4), ('James', 5), ('Mia', 5), ('Henry', 6), ('Sophia', 6), ('Mateo', 7), ('Isabella', 7),
        ('Elijah', 8), ('Evelyn', 8), ('Lucas', 9), ('Ava', 9), ('William', 10), ('Sofia', 10)]
BBY = _nl('babyname', _rows(_BBY), 'Names',
          ['A general word (name one first name)|name|baby name|boy|girl|a name', 'Outside the top 10 on both 2024 lists|michael|john|david|mary|jennifer|jessica|emily|jacob|ethan|mason|logan|harper|ella|luna|jack|benjamin|levi|daniel|matthew|joseph|andrew|elizabeth|sarah|ashley|madison|abigail|chloe|grace|lily|zoe|jackson|aiden|sebastian|ezra|leo|hudson|asher|eleanor|violet|hazel|aurora|scarlett|emilia|isla|ellie'])
for _t in (5, 3, 8, 1, 10):
    closest(f'Name a baby name that ranked closest to number {_t} in the US in 2024, on either the boys\' list or the girls\' list (Social Security top 10s)', 'Names', 'k-babyname', 'babyname', _t, f'number {_t}', BBY, lambda v: f'number {int(v)}', 'abs', 5)

_PGA = [('Sam Snead|snead', 82), ('Tiger Woods|tiger', 82), ('Jack Nicklaus|nicklaus', 73), ('Ben Hogan|hogan', 64), ('Arnold Palmer|palmer|arnie', 62), ('Byron Nelson', 52), ('Billy Casper|casper', 51), ('Walter Hagen|hagen', 45),
        ('Phil Mickelson|mickelson|phil', 45), ('Tom Watson', 39), ('Vijay Singh|vijay', 34), ('Rory McIlroy|rory|mcilroy', 29), ('Lee Trevino|trevino', 29), ('Johnny Miller', 25), ('Gary Player', 24), ('Dustin Johnson|dj', 24),
        ('Davis Love III|davis love', 21), ('Greg Norman|norman', 20), ('Ernie Els|els', 19), ('Scottie Scheffler|scheffler|scottie', 19), ('Jim Furyk|furyk', 17), ('Justin Thomas|jt', 16), ('Fred Couples|couples', 15),
        ('Adam Scott', 14), ('Jordan Spieth|spieth', 13), ('Jason Day', 13), ('Bubba Watson|bubba', 12), ('Zach Johnson', 12), ('Jon Rahm|rahm', 11), ('Sergio Garcia|sergio', 11), ('Payne Stewart', 11),
        ('Brooks Koepka|koepka', 9), ('Bryson DeChambeau|bryson|dechambeau', 9), ('Patrick Reed', 9), ('Rickie Fowler|fowler|rickie', 6), ('Collin Morikawa|morikawa', 6), ('John Daly|daly', 5)]
PGA = _nl('pgawins', _rows(_PGA), SP, ['A general word (name one golfer)|golfer|a golfer|player|pro', 'Which Watson? Which Johnson? (give a first name)|watson|johnson', 'Not a PGA Tour pro|happy gilmore|shooter mcgavin|charles barkley|michael jordan|annika sorenstam|nelly korda|michelle wie|paige spiranac'])
for _t in (20, 10, 45, 80, 5):
    closest(f'Name a golfer with closest to {_t} career wins on the PGA Tour (through 2025)', SP, 'k-pgawins', 'pgawins', _t, f'{_t} wins', PGA, lambda v: f'{int(v)} wins', 'ratio', 2.5)

EMC = _nl('emmycomedy', """
Taxi;1981
Barney Miller;1982
Cheers;1983,1984,1989,1991
The Cosby Show|cosby show|cosby;1985
The Golden Girls|golden girls;1986,1987
The Wonder Years|wonder years;1988
Murphy Brown;1990,1992
Seinfeld;1993
Frasier;1994,1995,1996,1997,1998
Ally McBeal;1999
Will & Grace|will and grace;2000
Sex and the City;2001
Friends;2002
Everybody Loves Raymond|raymond;2003,2005
Arrested Development;2004
The Office|office;2006
30 Rock|thirty rock;2007,2008,2009
Modern Family;2010,2011,2012,2013,2014
Veep;2015,2016,2017
The Marvelous Mrs. Maisel|marvelous mrs maisel|mrs maisel|maisel;2018
Fleabag;2019
Schitt's Creek|schitts creek;2020
Ted Lasso;2021,2022
The Bear|bear;2023
Hacks;2024
The Studio|studio;2025
""", 'TV', ['A general word (name one show)|show|sitcom|comedy|tv show|a show', 'No best-comedy Emmy in those years|the big bang theory|big bang theory|parks and recreation|parks and rec|curb your enthusiasm|curb|scrubs|how i met your mother|brooklyn nine nine|community|new girl|two and a half men|its always sunny in philadelphia|always sunny|the simpsons|simpsons|south park|family guy|abbott elementary|only murders in the building|barry|atlanta|silicon valley|blackish|girls|entourage|roseanne|home improvement|fresh prince|full house|that 70s show|king of queens|malcolm in the middle|mash|the good place|what we do in the shadows|saturday night live|snl', 'A drama, not a comedy|breaking bad|game of thrones|the sopranos|sopranos|succession|mad men|lost|the crown|stranger things|greys anatomy'])
for _t in (2005, 2012, 1995, 2022, 1985):
    closest(f'Name a sitcom or comedy that won the Emmy for best comedy series at the ceremony closest to {_t} (1981 through 2025)', 'TV', 'k-emmycomedy', 'emmycomedy', _t, str(_t), EMC, lambda v: str(int(v)), 'abs', 14)

_NF1 = [('Terry Bradshaw|bradshaw', 1970), ('Earl Campbell', 1978), ('John Elway|elway', 1983), ('Irving Fryar|fryar', 1984), ('Bruce Smith', 1985), ('Bo Jackson|bo', 1986), ('Vinny Testaverde|testaverde', 1987),
        ('Aundray Bruce', 1988), ('Troy Aikman|aikman', 1989), ('Jeff George', 1990), ('Russell Maryland', 1991), ('Steve Emtman|emtman', 1992), ('Drew Bledsoe|bledsoe', 1993), ('Dan Wilkinson', 1994), ('Ki-Jana Carter|ki jana carter', 1995),
        ('Keyshawn Johnson|keyshawn', 1996), ('Orlando Pace|pace', 1997), ('Peyton Manning|peyton', 1998), ('Tim Couch|couch', 1999), ('Courtney Brown', 2000), ('Michael Vick|vick|mike vick', 2001), ('David Carr', 2002),
        ('Carson Palmer|palmer', 2003), ('Eli Manning|eli', 2004), ('Alex Smith', 2005), ('Mario Williams', 2006), ('JaMarcus Russell|jamarcus', 2007), ('Jake Long', 2008), ('Matthew Stafford|stafford|matt stafford', 2009),
        ('Sam Bradford|bradford', 2010), ('Cam Newton|newton', 2011), ('Andrew Luck|luck', 2012), ('Eric Fisher', 2013), ('Jadeveon Clowney|clowney', 2014), ('Jameis Winston|jameis|winston', 2015), ('Jared Goff|goff', 2016),
        ('Myles Garrett|garrett', 2017), ('Baker Mayfield|mayfield|baker', 2018), ('Kyler Murray|kyler', 2019), ('Joe Burrow|burrow', 2020), ('Trevor Lawrence|lawrence', 2021), ('Travon Walker', 2022), ('Bryce Young', 2023),
        ('Caleb Williams', 2024), ('Cam Ward', 2025)]
NF1 = _nl('nfltop', _rows(_NF1), SP,
          ['A general word (name one player)|player|quarterback|qb|rookie', 'Not the first pick of his draft|tom brady|brady|patrick mahomes|mahomes|josh allen|lamar jackson|aaron rodgers|rodgers|dan marino|marino|joe montana|montana|brett favre|favre|drew brees|brees|barry sanders|jerry rice|lawrence taylor|saquon barkley|saquon|justin herbert|herbert|jalen hurts|cj stroud|stroud|jayden daniels|tua|dak prescott|russell wilson|ben roethlisberger|philip rivers|reggie bush|calvin johnson|von miller|nick bosa|chase young|ryan leaf|travis hunter|drake maye', 'Which Manning? (give a first name)|manning'])
for _t in (2010, 1998, 2020, 1985, 2004):
    closest(f'Name the first player picked in the NFL draft closest to {_t} (the top overall pick that year)', SP, 'k-nfltop', 'nfltop', _t, str(_t), NF1, lambda v: str(int(v)), 'abs', 14)

_WOY = [('podcast', 2005), ('truthiness', 2006), ('carbon neutral', 2006), ('locavore', 2007), ('bailout', 2008), ('hypermiling', 2008), ('unfriend', 2009), ('refudiate', 2010), ('GIF', 2012), ('selfie', 2013), ('science', 2013),
        ('vape', 2014), ('emoji (the face with tears of joy)|emoji|crying laughing emoji|face with tears of joy', 2015), ('binge-watch|binge watch|binge', 2015), ('post-truth|post truth', 2016), ('surreal', 2016),
        ('xenophobia', 2016), ('Brexit', 2016), ('youthquake', 2017), ('feminism', 2017), ('complicit', 2017), ('fake news', 2017), ('toxic', 2018), ('justice', 2018), ('misinformation', 2018), ('climate emergency', 2019),
        ('they', 2019), ('pandemic', 2020), ('lockdown', 2020), ('vax', 2021), ('vaccine', 2021), ('NFT', 2021), ('goblin mode', 2022), ('gaslighting|gaslight', 2022), ('permacrisis', 2022), ('rizz', 2023), ('authentic', 2023),
        ('hallucinate', 2023), ('AI|artificial intelligence', 2023), ('brain rot|brainrot', 2024), ('polarization', 2024), ('demure', 2024), ('brat', 2024), ('rage bait|ragebait', 2025), ('vibe coding', 2025)]
WOY = _nl('wordyear', _rows(_WOY), 'Words', ['A general word (name one word)|word|slang|a word', 'Not a pick I have on record for those dictionaries|skibidi|yeet|woke|karen|simp|cap|sus|bet|slay|ghosting|mansplain|hangry|fomo|yolo|bling|cheugy|delulu|situationship|quiet quitting|doomscrolling|stan|lit|on fleek|bae|tariff'])
for _t in (2015, 2022, 2008, 2025, 2012):
    closest(f'Name a word or phrase that a major dictionary picked as its Word of the Year closest to {_t} (Oxford, Merriam-Webster, Collins or Dictionary.com, 2005 or later)', 'Words', 'k-wordyear', 'wordyear', _t, str(_t), WOY, lambda v: str(int(v)), 'abs', 8)

_DNC = [('The Charleston|charleston', 1923), ('The Lindy Hop|lindy hop', 1928), ('The Twist|twist', 1960), ('The Mashed Potato|mashed potato', 1962), ('The Hustle|hustle', 1975), ('The YMCA|ymca', 1978), ('The Moonwalk|moonwalk', 1983),
        ('The Thriller dance|thriller', 1983), ('The Running Man|running man', 1987), ('The Cabbage Patch|cabbage patch', 1987), ('The Electric Slide|electric slide', 1989), ('The Lambada|lambada', 1989), ('Vogue|voguing', 1990),
        ('The Carlton|carlton', 1991), ('The Achy Breaky (line dance)|achy breaky|achy breaky heart', 1992), ('The Tootsie Roll|tootsie roll', 1994), ('The Macarena|macarena', 1996), ('The Cha Cha Slide|cha cha slide', 2000),
        ('Crank That (Soulja Boy)|crank that|soulja boy|superman', 2007), ('The Cupid Shuffle|cupid shuffle', 2007), ('Single Ladies', 2008), ('The Wobble|wobble', 2008), ('The Stanky Leg|stanky leg', 2009), ('The Jerk|jerk', 2009),
        ('The Dougie|dougie', 2010), ('Gangnam Style', 2012), ('The Harlem Shake|harlem shake', 2013), ('Twerking|twerk', 2013), ('The Whip and Nae Nae|whip|nae nae|whip nae nae|watch me', 2015), ('The Dab|dab|dabbing', 2015),
        ('Hit the Quan', 2015), ('Juju on That Beat|juju on that beat|juju', 2016), ('The Floss|floss|flossing', 2017), ('The In My Feelings challenge|in my feelings|kiki challenge', 2018), ('The Renegade|renegade', 2019),
        ('The Griddy|griddy', 2019), ('The Savage dance|savage', 2020)]
DNC = _nl('dancecraze', _rows(_DNC), 'Music', ['A general word (name one dance)|dance|a dance|tiktok dance|line dance', 'A dance style with no single craze year|ballet|salsa|tango|waltz|hip hop|tap|swing|ballroom|breakdancing|polka|square dancing|line dancing|two step|foxtrot|the robot|robot|the worm|worm|the sprinkler|sprinkler|chicken dance|hokey pokey|conga'])
for _t in (2010, 1990, 2018, 1975, 1960):
    closest(f'Name a dance craze that swept the country closest to {_t}', 'Music', 'k-dancecraze', 'dancecraze', _t, str(_t), DNC, lambda v: str(int(v)), 'abs', 20)

_FST = [('Newport Jazz Festival|newport jazz|newport', 1954), ('Eurovision', 1956), ('Monterey Pop|monterey pop festival|monterey', 1967), ('Summerfest', 1968), ('Woodstock', 1969), ('Glastonbury', 1970),
        ('New Orleans Jazz Fest|jazz fest|new orleans jazz and heritage festival', 1970), ('Live Aid', 1985), ('Farm Aid', 1985), ('Rock in Rio', 1985), ('Burning Man', 1986), ('South by Southwest|sxsw', 1987),
        ('Lollapalooza|lolla', 1991), ('Warped Tour|vans warped tour', 1995), ('Essence Festival|essence fest|essence', 1995), ('Ozzfest', 1996), ('Lilith Fair', 1997), ('Electric Daisy Carnival|edc', 1997), ('Coachella', 1999),
        ('Ultra Music Festival|ultra', 1999), ('Bonnaroo', 2002), ('Austin City Limits|acl|acl fest', 2002), ('Tomorrowland', 2005), ('Pitchfork Music Festival|pitchfork', 2006), ('Stagecoach', 2007), ('Outside Lands', 2008),
        ('Governors Ball|gov ball', 2011), ('Electric Forest', 2011), ('Firefly', 2012), ('Rolling Loud', 2015), ('Fyre Festival|fyre fest|fyre', 2017), ('Astroworld', 2018)]
FST = _nl('festyear', _rows(_FST), 'Music', ['A general word (name one festival)|festival|music festival|concert|a festival', 'Not a music festival|comic con|sundance|oktoberfest|mardi gras|cannes|kentucky derby|super bowl|state fair'])
for _t in (1970, 2000, 2012, 1985, 1955):
    closest(f'Name a music festival or concert event that was first held closest to {_t}', 'Music', 'k-festyear', 'festyear', _t, str(_t), FST, lambda v: str(int(v)), 'abs', 20)
