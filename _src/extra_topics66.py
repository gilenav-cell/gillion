# Batch 66 (27 Dec): Closest round 40, eight brand-new subjects. The number players see is the SECOND target.

SUF = _nl('suffrage', """
New Zealand;1893
Australia;1902
Finland;1906
Norway;1913
Denmark;1915
Iceland;1915
Russia;1917
Canada;1918
Germany;1918
United Kingdom|uk|britain|great britain|england;1918,1928
Poland;1918
Austria;1918
Ireland;1918
Netherlands|holland;1919
United States|usa|us|america;1920
Sweden;1921
Spain;1931
Sri Lanka;1931
Brazil;1932
Thailand;1932
Uruguay;1932
Turkey;1934
Cuba;1934
Philippines;1937
France;1944
Italy;1945
Japan;1945
Argentina;1947
Israel;1948
Belgium;1948
China;1949
Chile;1949
India;1950
Greece;1952
Mexico;1953
Egypt;1956
Iran;1963
Switzerland;1971
Jordan;1974
Portugal;1976
Liechtenstein;1984
South Africa;1930,1994
Kuwait;2005
United Arab Emirates|uae;2006
Saudi Arabia;2015
""", 'History', ['A general word (name one country)|country|a country', 'Not a country (a US state had it earlier, but name a country)|wyoming|utah|colorado'])
for _t in (1920, 1945, 1900, 1975, 2010):
    closest(f'Name a country where women won the right to vote in national elections closest to {_t}', 'History', 'k-suffrage', 'suffrage', _t, str(_t), SUF, lambda v: str(int(v)), 'abs', 30)

LNH = _nl('latenight', """
Steve Allen;1954
Jack Paar|paar;1957
Johnny Carson|carson;1962
Dick Cavett|cavett;1968
Tom Snyder|snyder;1973
David Letterman|letterman|dave letterman;1982,1993
Joan Rivers;1986
Arsenio Hall|arsenio;1989
Jay Leno|leno;1992
Conan O'Brien|conan|conan obrien;1993,2009,2010
Bill Maher|maher;1993,2003
Craig Kilborn|kilborn;1996,1999
Jon Stewart|stewart|john stewart;1999
Carson Daly|daly;2002
Jimmy Kimmel|kimmel;2003
Craig Ferguson|ferguson;2005
Stephen Colbert|colbert|steven colbert;2005,2015
Chelsea Handler|chelsea;2007
Jimmy Fallon|fallon;2009,2014
Andy Cohen;2009
Seth Meyers|meyers|seth myers;2014
John Oliver|oliver;2014
James Corden|corden;2015
Trevor Noah|noah;2015
Samantha Bee;2016
Greg Gutfeld|gutfeld;2021
Taylor Tomlinson|tomlinson;2024
""", POP, ['A general word (name one host)|host|talk show host|comedian', 'Which Jimmy? Which Craig? (give the last name)|jimmy|craig', 'A daytime or prime-time host, not late night|oprah|oprah winfrey|ellen|ellen degeneres|dr phil|larry king|kelly clarkson|ryan seacrest|jerry springer|regis philbin|regis|pat sajak|alex trebek'])
for _t in (2005, 1990, 2015, 1960, 2024):
    closest(f'Name a late-night TV host who launched or took over a late-night show closest to {_t}', POP, 'k-latenight', 'latenight', _t, str(_t), LNH, lambda v: str(int(v)), 'abs', 20)

_IPO = [('Coca-Cola|coke|coca cola', 1919), ('Ford', 1956), ('Disney', 1957), ("McDonald's|mcdonalds", 1965), ('Walmart', 1970), ('Intel', 1971), ('Southwest Airlines|southwest', 1971), ('FedEx', 1978),
        ('Apple', 1980), ('Nike', 1980), ('Home Depot|the home depot', 1981), ('Costco', 1985), ('Microsoft', 1986), ('Oracle', 1986), ('Adobe', 1986), ('Dell', 1988), ('Cisco', 1990), ('Starbucks', 1992),
        ('Netscape', 1995), ('Pixar', 1995), ('Yahoo', 1996), ('Amazon', 1997), ('eBay', 1998), ('Nvidia', 1999), ('UPS', 1999), ('Krispy Kreme', 2000), ('Netflix', 2002), ('PayPal', '2002,2015'),
        ('Google|alphabet', 2004), ('Salesforce', 2004), ("Domino's|dominos", 2004), ('Under Armour|under armor', 2005), ('Mastercard', 2006), ('Chipotle', 2006), ('Lululemon', 2007), ('Visa', 2008),
        ('Tesla', 2010), ('General Motors (its return to the market)|gm|general motors', 2010), ('LinkedIn', 2011), ('Groupon', 2011), ('Facebook|meta', 2012), ('Twitter|x', 2013), ('Alibaba', 2014), ('GoPro', 2014),
        ('Shake Shack', 2015), ('Ferrari', 2015), ('Etsy', 2015), ('Fitbit', 2015), ('Snap|snapchat', 2017), ('Spotify', 2018), ('Dropbox', 2018), ('Uber', 2019), ('Lyft', 2019), ('Zoom', 2019), ('Pinterest', 2019),
        ('Peloton', 2019), ('Beyond Meat', 2019), ('Airbnb', 2020), ('DoorDash', 2020), ('Palantir', 2020), ('Snowflake', 2020), ('Rivian', 2021), ('Robinhood', 2021), ('Roblox', 2021), ('Coinbase', 2021),
        ('Instacart', 2023), ('Birkenstock', 2023), ('Reddit', 2024)]
IPO = _nl('ipoyear', '\n' + '\n'.join(f'{n};{v}' for n, v in _IPO) + '\n', 'Business',
          ['A general word (name one company)|company|stock|a company|ipo', 'Privately held (no shares on the stock market)|publix|chick-fil-a|chick fil a|mars|spacex|openai|ikea|lego|cargill|in-n-out|in n out|trader joes|aldi|rolex|stripe|koch'])
for _t in (2000, 1985, 2015, 1960, 2022):
    closest(f'Name a company that went public (first sold shares on the stock market) closest to {_t}', 'Business', 'k-ipoyear', 'ipoyear', _t, str(_t), IPO, lambda v: str(int(v)), 'abs', 20)

SHY = _nl('shipyear', """
The Santa Maria|santa maria|nina|pinta;1492
The Mary Rose|mary rose;1511
The Golden Hind|golden hind;1577
The Half Moon|half moon;1609
The Mayflower|mayflower;1620
The Vasa|vasa;1628
Queen Anne's Revenge|queen annes revenge;1717
HMS Victory|victory;1765
HMS Endeavour|endeavour;1768
HMS Bounty|bounty;1787
USS Constitution (Old Ironsides)|uss constitution|constitution|old ironsides;1797
The Clermont (Fulton's steamboat)|clermont|fultons steamboat;1807
HMS Beagle|beagle;1820
The Amistad|amistad;1839
The Great Eastern|great eastern;1858
USS Monitor|monitor;1862
The Cutty Sark|cutty sark;1869
The Carpathia|carpathia;1902
The Lusitania|lusitania;1906
The Olympic|olympic;1910
The Titanic|titanic;1912
The Endurance|endurance;1912,1914
USS Arizona|arizona;1915
USS Indianapolis|indianapolis;1931
The Queen Mary|queen mary;1934,1936
The Bismarck|bismarck;1939
The Yamato|yamato;1940
PT-109|pt 109|pt109;1942
USS Missouri|missouri|mighty mo;1944
The Kon-Tiki|kon tiki|kontiki;1947
The Andrea Doria|andrea doria;1951
USS Nautilus|nautilus;1954
The Edmund Fitzgerald|edmund fitzgerald;1958
USS Enterprise (the aircraft carrier)|uss enterprise|enterprise;1960
Queen Elizabeth 2|qe2|queen elizabeth 2|queen elizabeth ii;1967,1969
The Exxon Valdez|exxon valdez;1986
Queen Mary 2|qm2;2003,2004
The Costa Concordia|costa concordia;2005
The Ever Given|ever given;2018
Wonder of the Seas;2022
Icon of the Seas;2023,2024
""", 'History', ['A general word (name one ship)|ship|boat|a ship|cruise ship|battleship|submarine', 'A fictional ship (name a real one)|black pearl|pequod|ss minnow|minnow|orca|jolly roger|flying dutchman|millennium falcon|love boat|nautilus from jules verne'])
for _t in (1900, 1800, 1950, 1600, 2010):
    closest(f'Name a famous real ship or boat that first set sail closest to {_t} (its launch or its famous first voyage)', 'History', 'k-shipyear', 'shipyear', _t, str(_t), SHY, lambda v: str(int(v)), 'abs', 150)

_PB = {'Virginia': 8, 'Ohio': 7, 'New York': 5, 'Massachusetts': 4, 'North Carolina': 2, 'Texas': 2, 'Vermont': 2, 'Pennsylvania': 2, 'Arkansas': 1, 'California': 1, 'Connecticut': 1, 'Georgia': 1, 'Hawaii': 1,
       'Illinois': 1, 'Iowa': 1, 'Kentucky': 1, 'Missouri': 1, 'Nebraska': 1, 'New Hampshire': 1, 'New Jersey': 1, 'South Carolina': 1}
_ALLST = ['Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California', 'Colorado', 'Connecticut', 'Delaware', 'Florida', 'Georgia', 'Hawaii', 'Idaho', 'Illinois', 'Indiana', 'Iowa', 'Kansas', 'Kentucky', 'Louisiana', 'Maine',
          'Maryland', 'Massachusetts', 'Michigan', 'Minnesota', 'Mississippi', 'Missouri', 'Montana', 'Nebraska', 'Nevada', 'New Hampshire', 'New Jersey', 'New Mexico', 'New York', 'North Carolina', 'North Dakota', 'Ohio',
          'Oklahoma', 'Oregon', 'Pennsylvania', 'Rhode Island', 'South Carolina', 'South Dakota', 'Tennessee', 'Texas', 'Utah', 'Vermont', 'Virginia', 'Washington', 'West Virginia', 'Wisconsin', 'Wyoming']
assert all(k in _ALLST for k in _PB) and len(_ALLST) == 50 and sum(_PB.values()) == 45
PBS = _nl('presbirth', '\n' + '\n'.join(f'{s};{_PB.get(s, 0.01)}' for s in _ALLST) + '\n', 'Presidents', ['A general word (name one state)|state|a state'])
for _t in (2, 5, 1, 8, 4):
    closest(f'Name a US state where closest to {_t} US presidents were born (45 men have held the job)', 'Presidents', 'k-presbirth', 'presbirth', _t, f'{_t} presidents', PBS,
            lambda v: 'no presidents' if v < 1 else ('1 president' if v == 1 else f'{int(v)} presidents'), 'abs', 4)

_SUR = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez', 'Hernandez', 'Lopez', 'Gonzalez', 'Wilson', 'Anderson', 'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin',
        'Lee', 'Perez', 'Thompson', 'White', 'Harris', 'Sanchez', 'Clark', 'Ramirez', 'Lewis', 'Robinson', 'Walker', 'Young', 'Allen', 'King', 'Wright', 'Scott', 'Torres', 'Nguyen', 'Hill', 'Flores',
        'Green', 'Adams', 'Nelson', 'Baker', 'Hall', 'Rivera', 'Campbell', 'Mitchell', 'Carter', 'Roberts']
SUR = _nl('surnamerank', '\n' + '\n'.join(f'{n};{i + 1}' for i, n in enumerate(_SUR)) + '\n', 'Names',
          ['A general word (name one last name)|name|last name|surname', 'Outside the top 50 in the 2010 census|murphy|kelly|cohen|kim|patel|sullivan|oconnor|schmidt|wang|chen|singh|khan|turner|phillips|evans|edwards|collins|stewart|morris|cook|rogers|morgan|cooper|peterson|bailey|reed|bell|gomez|diaz|cruz|reyes|morales|ortiz|gutierrez|ramos|kennedy|washington|jefferson|lincoln|trump|biden|obama|bush|clinton'])
for _t in (5, 10, 25, 1, 40):
    closest(f'Name a last name that ranks closest to number {_t} among the most common last names in the US (2010 census)', 'Names', 'k-surnamerank', 'surnamerank', _t, f'number {_t}', SUR, lambda v: f'number {int(v)}', 'ratio', 3)

BTO = _nl('beatlesorder', """
Please Please Me;1
With the Beatles;2
A Hard Day's Night|hard days night|a hard days night;3
Beatles for Sale;4
Help!|help;5
Rubber Soul;6
Revolver;7
Sgt. Pepper's Lonely Hearts Club Band|sgt pepper|sgt peppers|sergeant pepper|sergeant peppers|sgt peppers lonely hearts club band;8
Magical Mystery Tour;9
The Beatles (the White Album)|white album|the white album|the beatles;10
Yellow Submarine;11
Abbey Road|abby road;12
Let It Be;13
""", 'Music', ['A general word (name one album)|album|record|beatles|an album', 'A song, not an album|yesterday|hey jude|come together|here comes the sun|twist and shout|i want to hold your hand|strawberry fields forever|strawberry fields|penny lane|eleanor rigby|blackbird|love me do|all you need is love|something|get back', 'A collection of hits, not a studio album|past masters|anthology|red album|blue album|greatest hits'])
for _t in (5, 8, 12, 1, 10):
    closest(f'Name a Beatles studio album that was closest to number {_t} in the order they came out (13 in all, counting Magical Mystery Tour)', 'Music', 'k-beatlesorder', 'beatlesorder', _t, f'album {_t}', BTO, lambda v: f'album {int(v)}', 'abs', 6)

_BNA = [('Rickie Lee Jones', 1980), ('Christopher Cross', 1981), ('Sheena Easton', 1982), ('Men at Work', 1983), ('Culture Club|boy george', 1984), ('Cyndi Lauper|lauper', 1985), ('Sade', 1986), ('Bruce Hornsby|bruce hornsby and the range', 1987),
        ('Jody Watley', 1988), ('Tracy Chapman', 1989), ('Mariah Carey|mariah', 1991), ('Marc Cohn', 1992), ('Arrested Development', 1993), ('Toni Braxton', 1994), ('Sheryl Crow', 1995), ('Hootie & the Blowfish|hootie|hootie and the blowfish', 1996),
        ('LeAnn Rimes', 1997), ('Paula Cole', 1998), ('Lauryn Hill', 1999), ('Christina Aguilera|christina|aguilera', 2000), ('Shelby Lynne', 2001), ('Alicia Keys', 2002), ('Norah Jones', 2003), ('Evanescence', 2004),
        ('Maroon 5|maroon five', 2005), ('John Legend', 2006), ('Carrie Underwood', 2007), ('Amy Winehouse|winehouse', 2008), ('Adele', 2009), ('Zac Brown Band|zac brown', 2010), ('Esperanza Spalding', 2011), ('Bon Iver', 2012),
        ('fun.|fun', 2013), ('Macklemore & Ryan Lewis|macklemore|macklemore and ryan lewis', 2014), ('Sam Smith', 2015), ('Meghan Trainor', 2016), ('Chance the Rapper|chance', 2017), ('Alessia Cara', 2018), ('Dua Lipa', 2019),
        ('Billie Eilish|billie|eilish', 2020), ('Megan Thee Stallion|megan the stallion', 2021), ('Olivia Rodrigo', 2022), ('Samara Joy', 2023), ('Victoria Monet|victoria monét', 2024), ('Chappell Roan|chappel roan|chapell roan', 2025)]
BNA = _nl('newartist', '\n' + '\n'.join(f'{n};{v}' for n, v in _BNA) + '\n', 'Music',
          ['A general word (name one act)|singer|band|artist|musician', 'Never won Best New Artist|taylor swift|beyonce|britney spears|justin bieber|drake|ed sheeran|lady gaga|kanye west|kanye|nicki minaj|katy perry|ariana grande|harry styles|post malone|sza|lizzo|kendrick lamar|jonas brothers|backstreet boys|rihanna|bruno mars|madonna|whitney houston|nirvana|eminem|sabrina carpenter|doja cat|cardi b|shawn mendes|the weeknd|bad bunny|justin timberlake|nsync|destinys child|pink|usher|green day|coldplay|luke combs|morgan wallen', 'Won it in 1990, then had it taken back|milli vanilli'])
for _t in (2010, 1995, 2020, 1983, 2003):
    closest(f'Name the act that won the Best New Artist Grammy at the ceremony closest to {_t} (1980 through 2025)', 'Music', 'k-newartist', 'newartist', _t, str(_t), BNA, lambda v: str(int(v)), 'abs', 14)
