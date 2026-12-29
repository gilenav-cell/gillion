# Batch 56 (27 Dec): Closest round 30, eight brand-new subjects. The number players see is the SECOND target. Every "Name (note)" row has a plain alias.

SBY = _nl('sbyear', """
Green Bay Packers|packers|green bay;1967,1968,1997,2011
New York Jets|jets;1969
Kansas City Chiefs|chiefs|kansas city;1970,2020,2023,2024
Indianapolis Colts (as the Baltimore Colts in 1971)|colts|indianapolis|baltimore colts|indianapolis colts;1971,2007
Dallas Cowboys|cowboys|dallas;1972,1978,1993,1994,1996
Miami Dolphins|dolphins|miami;1973,1974
Pittsburgh Steelers|steelers|pittsburgh;1975,1976,1979,1980,2006,2009
Las Vegas Raiders (as Oakland and Los Angeles)|raiders|oakland raiders|las vegas raiders|oakland;1977,1981,1984
San Francisco 49ers|49ers|niners|san francisco;1982,1985,1989,1990,1995
Washington Commanders (as the Redskins)|commanders|washington|redskins|washington commanders;1983,1988,1992
Chicago Bears|bears|chicago;1986
New York Giants|giants;1987,1991,2008,2012
Denver Broncos|broncos|denver;1998,1999,2016
Los Angeles Rams (as St. Louis in 2000)|rams|la rams|st louis rams|los angeles rams;2000,2022
Baltimore Ravens|ravens|baltimore;2001,2013
New England Patriots|patriots|pats|new england;2002,2004,2005,2015,2017,2019
Tampa Bay Buccaneers|buccaneers|bucs|tampa bay|tampa;2003,2021
New Orleans Saints|saints|new orleans;2010
Seattle Seahawks|seahawks|seattle;2014
Philadelphia Eagles|eagles|philadelphia|philly;2018,2025
""", SP, ['A general word (name one team)|team|nfl|football team', 'Which New York team? (Giants or Jets)|new york|ny',
          'Has never won a Super Bowl|bills|buffalo|buffalo bills|vikings|minnesota|bengals|cincinnati|lions|detroit|browns|cleveland|falcons|atlanta|panthers|carolina|chargers|cardinals|arizona|titans|tennessee|jaguars|jacksonville|texans|houston'])
for _t in (2005, 1990, 1975, 2020, 1968):
    closest(f'Name a team that won the Super Bowl played closest to {_t} (the year of the game)', SP, 'k-sbyear', 'sbyear', _t, str(_t), SBY, lambda v: str(int(v)), 'abs', 16)

CPP = _nl('capitalpop', """
Phoenix;1650000
Austin;980000
Columbus;915000
Indianapolis;880000
Denver;715000
Oklahoma City;700000
Nashville;690000
Boston;650000
Sacramento;525000
Atlanta;510000
Raleigh;480000
Honolulu;345000
St. Paul|saint paul;305000
Lincoln;295000
Madison;280000
Boise;235000
Richmond;230000
Baton Rouge;220000
Des Moines;210000
Salt Lake City|salt lake;210000
Little Rock;203000
Tallahassee;200000
Montgomery;195000
Providence;190000
Salem;180000
Jackson;145000
Columbia;140000
Topeka;125000
Hartford;120000
Springfield;113000
Lansing;112000
Albany;100000
Trenton;90000
Santa Fe;89000
Bismarck;75000
Cheyenne;65000
Carson City;58000
Olympia;55000
Harrisburg;50000
Charleston (West Virginia)|charleston;47000
Concord;44000
Jefferson City;43000
Annapolis;40000
Dover;39000
Helena;33000
Juneau;32000
Frankfort;28000
Augusta (Maine)|augusta;19000
Pierre;14000
Montpelier;8000
""", GEO, ['A general word (name one capital)|capital|city|state capital', 'A big city, but not its state capital|new york|new york city|los angeles|chicago|houston|philadelphia|las vegas|miami|seattle|portland|detroit|new orleans|baltimore|dallas|san francisco|virginia beach|charlotte|louisville|milwaukee|anchorage'])
for _t, _s in ((500000, '500,000'), (200000, '200,000'), (50000, '50,000'), (1000000, '1 million'), (10000, '10,000')):
    closest(f'Name a US state capital with a population closest to {_s} (the city itself)', GEO, 'k-capitalpop', 'capitalpop', _t, _s + ' people', CPP, lambda v: f'about {int(v):,} people', 'ratio', 5)

DGW = _nl('dogweight', """
English Mastiff|mastiff;190
Saint Bernard|st bernard;150
Great Dane;140
Newfoundland;130
Irish Wolfhound;130
Rottweiler;100
Akita;100
Great Pyrenees;100
Cane Corso;100
Bernese Mountain Dog|bernese;95
Bloodhound;95
Alaskan Malamute|malamute;80
Doberman|doberman pinscher;80
German Shepherd;75
Labrador Retriever|lab|labrador;70
Weimaraner;70
Golden Retriever|golden;65
Boxer;65
Greyhound;65
Standard Poodle|poodle;55
Australian Shepherd|aussie;55
Dalmatian;55
Basset Hound;55
Chow Chow|chow;55
Vizsla;55
Bulldog|english bulldog;50
Siberian Husky|husky;50
Pit Bull|pitbull|pit bull terrier;50
Border Collie;40
Whippet;30
Corgi|pembroke welsh corgi;27
Cocker Spaniel;27
Beagle;25
French Bulldog|frenchie;24
Dachshund|wiener dog|weiner dog;22
Shiba Inu|shiba;20
Shetland Sheepdog|sheltie;20
Boston Terrier;18
West Highland Terrier|westie;17
Pug;16
Jack Russell Terrier|jack russell;15
Cavalier King Charles Spaniel|cavalier;15
Miniature Schnauzer|schnauzer;15
Bichon Frise|bichon;14
Shih Tzu;12
Havanese;10
Yorkshire Terrier|yorkie;7
Papillon;7
Maltese;6
Chihuahua;5
Pomeranian;5
Toy Poodle;5
""", SCI, ['A general word (name one breed)|dog|a dog|puppy|mutt|breed|terrier|retriever|hound|spaniel', 'A mix, so no standard weight|goldendoodle|labradoodle|cockapoo|puggle|doodle|mutt'])
for _t in (20, 50, 100, 8, 150):
    closest(f'Name a dog breed whose typical adult weight is closest to {_t} pounds', SCI, 'k-dogweight', 'dogweight', _t, f'{_t} pounds', DGW, lambda v: f'about {int(v)} pounds', 'ratio', 3)

_BND = ['Dr. No', 'From Russia with Love', 'Goldfinger', 'Thunderball', 'You Only Live Twice', "On Her Majesty's Secret Service", 'Diamonds Are Forever', 'Live and Let Die', 'The Man with the Golden Gun', 'The Spy Who Loved Me',
        'Moonraker', 'For Your Eyes Only', 'Octopussy', 'A View to a Kill', 'The Living Daylights', 'Licence to Kill', 'GoldenEye', 'Tomorrow Never Dies', 'The World Is Not Enough', 'Die Another Day', 'Casino Royale',
        'Quantum of Solace', 'Skyfall', 'Spectre', 'No Time to Die']
_BAL = {'Dr. No': 'dr no|doctor no', "On Her Majesty's Secret Service": 'on her majestys secret service|ohmss', 'The Man with the Golden Gun': 'man with the golden gun', 'The Spy Who Loved Me': 'spy who loved me',
        'A View to a Kill': 'view to a kill', 'The Living Daylights': 'living daylights', 'Licence to Kill': 'license to kill', 'GoldenEye': 'golden eye', 'The World Is Not Enough': 'world is not enough', 'Spectre': 'specter'}
BND = _nl('bondorder', '\n' + '\n'.join((n + ('|' + _BAL[n] if n in _BAL else '') + ';' + str(i + 1)) for i, n in enumerate(_BND)) + '\n', POP,
          ['A general word (name one movie)|bond|james bond|007|movie', 'Not one of the 25 official Bond films|never say never again|austin powers|mission impossible|kingsman|johnny english|bourne identity'])
for _t in (5, 10, 20, 1, 25):
    closest(f'Name a James Bond movie that was closest to number {_t} in the official series (Dr. No was 1)', POP, 'k-bondorder', 'bondorder', _t, f'number {_t}', BND, lambda v: f'number {int(v)}', 'abs', 8)

PAR = _nl('paris2024', """
The United States|usa|us|america|united states;40
China;40
Georgia (the country)|georgia;3
Bulgaria;3
Serbia;3
The Czech Republic|czech republic|czechia;3
Austria;2
Azerbaijan;2
Algeria;2
Bahrain;2
Slovenia;2
Taiwan (Chinese Taipei)|taiwan|chinese taipei;2
Hong Kong;2
Indonesia;2
Japan;20
Australia;18
France;16
The Netherlands|netherlands|holland;15
Great Britain|uk|united kingdom|britain|england;14
South Korea|korea;13
Italy;12
Germany;12
New Zealand;10
Canada;9
Uzbekistan;8
Hungary;6
Spain;5
Sweden;4
Kenya;4
Norway;4
Ireland;4
Brazil;3
Iran;3
Ukraine;3
Romania;3
Belgium;3
Denmark;2
Cuba;2
Croatia;2
The Philippines|philippines;2
Jamaica;1
Poland;1
South Africa;1
Switzerland;1
Greece;1
Argentina;1
Egypt;1
Portugal;1
Israel;1
Ethiopia;1
India (no golds)|india;0.4
Mexico (no golds)|mexico;0.4
Turkey (no golds)|turkey|turkiye;0.4
Colombia (no golds)|colombia;0.4
""", SP, ['A general word (name one country)|country|a country', 'Did not compete under its own flag in Paris|russia|belarus'])
for _t in (20, 12, 4, 40, 1):
    closest(f'Name a country that won closest to {_t} gold medals at the 2024 Paris Olympics', SP, 'k-paris2024', 'paris2024', _t, f'{_t} golds', PAR,
            lambda v: 'no golds' if v < 1 else ('1 gold' if v == 1 else f'{int(v)} golds'), 'ratio', 3)

DIG = _nl('digits', """
A tweet (X post, characters)|tweet|twitter|x post;280
A text message (characters)|text message|sms|text;160
An original tweet (characters)|old tweet|original tweet;140
A UPS tracking number|ups tracking number|tracking number;18
A VIN (vehicle identification number)|vin|vin number;17
A haiku (syllables)|haiku;17
A Visa or Mastercard number|credit card|credit card number|visa|mastercard|debit card;16
An American Express card number|amex|american express;15
An ISBN|isbn;13
A UPC barcode|upc|barcode|bar code;12
A US phone number (with area code)|phone number|telephone number|cell number;10
A Social Security number|social security number|ssn|social security|social;9
A ZIP+4 code|zip+4|zip plus 4|zip plus four;9
A bank routing number|routing number;9
A US passport number|passport number|passport;9
An EIN (employer ID number)|ein|tax id;9
A date written MMDDYYYY|date|birthday|birthdate;8
A byte (bits)|byte;8
A license plate (most states)|license plate|plate;7
A hex color code|hex color|hex code|color code;6
A Powerball ticket (numbers picked)|powerball|lottery ticket|lottery;6
A ZIP code|zip code|zip;5
A Wordle word (letters)|wordle;5
A PIN|pin|pin number|atm pin;4
Military time|military time;4
An area code|area code;3
A card's security code (CVV)|cvv|security code|cvc;3
911|nine one one;3
""", 'Digits', ['A general word (name one kind of number or code)|number|code|digits|password'])
for _t in (5, 9, 16, 3, 150):
    closest(f'Name a number or code people use (like a ZIP code) that is closest to {_t} digits or characters long', 'Digits', 'k-digits', 'digits', _t, f'{_t} digits', DIG, lambda v: f'{int(v)} long', 'ratio', 2.5)

BFM = _nl('bandformed', """
The Bee Gees|bee gees;1958
The Supremes|supremes;1959
The Beatles|beatles;1960
The Temptations|temptations;1960
The Beach Boys|beach boys;1961
The Rolling Stones|rolling stones|stones;1962
The Who|who;1964
The Jackson 5|jackson 5|jackson five;1964
Lynyrd Skynyrd|skynyrd;1964
Pink Floyd;1965
The Grateful Dead|grateful dead;1965
The Doors|doors;1965
Fleetwood Mac;1967
Creedence Clearwater Revival|ccr|creedence;1967
Led Zeppelin|zeppelin;1968
Black Sabbath;1968
Rush;1968
Queen;1970
Aerosmith;1970
The Eagles|eagles;1971
ABBA;1972
Van Halen;1972
AC/DC|acdc|ac dc;1973
Kiss;1973
Journey;1973
The Ramones|ramones;1974
Blondie;1974
Talking Heads;1975
The Sex Pistols|sex pistols;1975
U2;1976
The Clash|clash;1976
The Police|police;1977
Def Leppard;1977
Duran Duran;1978
The Cure|cure;1978
R.E.M.|rem;1980
Depeche Mode;1980
Metallica;1981
Motley Crue|mötley crüe;1981
The Beastie Boys|beastie boys;1981
Bon Jovi;1983
Red Hot Chili Peppers|chili peppers|rhcp;1983
Run-DMC|run dmc;1983
Phish;1983
Soundgarden;1984
Guns N' Roses|guns n roses|gnr;1985
Radiohead;1985
No Doubt;1986
Nirvana;1987
Green Day;1987
The Smashing Pumpkins|smashing pumpkins;1988
Pearl Jam;1990
TLC;1990
Oasis;1991
Dave Matthews Band|dmb;1991
Blink-182|blink 182;1992
Weezer;1992
Outkast;1992
Wu-Tang Clan|wu tang clan|wu tang;1992
Backstreet Boys;1993
Foo Fighters;1994
Spice Girls;1994
NSYNC|*nsync|n sync;1995
Linkin Park;1996
Coldplay;1997
Destiny's Child|destinys child;1997
The Strokes|strokes;1998
The Killers|killers;2001
Fall Out Boy;2001
Arctic Monkeys;2002
Paramore;2004
Jonas Brothers;2005
Imagine Dragons;2008
Twenty One Pilots|21 pilots;2009
One Direction|1d;2010
Fifth Harmony;2012
BTS;2013
Blackpink;2016
ZZ Top;1969
Earth, Wind & Fire|earth wind and fire|earth wind & fire;1969
The Allman Brothers Band|allman brothers;1969
Judas Priest;1969
Thin Lizzy;1969
Electric Light Orchestra|elo;1970
The Doobie Brothers|doobie brothers;1970
Kraftwerk;1970
Roxy Music;1970
America;1970
Steely Dan;1971
Styx;1972
Bad Company;1973
Cheap Trick;1973
Devo;1973
Deep Purple;1968
Yes;1968
King Crimson;1968
Crosby, Stills & Nash|crosby stills and nash|csn|csny|crosby stills nash and young;1968
Chicago;1967
Genesis;1967
Jethro Tull;1967
The Stooges|stooges;1967
Santana;1966
Boston;1975
Iron Maiden;1975
Motorhead;1975
Foreigner;1976
Tom Petty and the Heartbreakers|tom petty|heartbreakers;1976
The Cars|cars;1976
The B-52's|b-52s|b52s;1976
Joy Division;1976
Dire Straits;1977
Toto;1977
""", POP, ['A general word (name one band)|band|group|rock band|boy band', 'A solo artist, not a band|taylor swift|beyonce|drake|elvis|michael jackson|madonna|prince|adele|eminem|bruno mars|ed sheeran|kanye'])
for _t in (1970, 1985, 2000, 1960, 2012):
    closest(f'Name a band or group that got together closest to {_t}', POP, 'k-bandformed', 'bandformed', _t, str(_t), BFM, lambda v: str(int(v)), 'abs', 16)

CFD = _nl('carfounded', """
Peugeot;1810
Studebaker;1852
Opel;1862
Skoda|škoda;1895
Oldsmobile;1897
Fiat;1899
Renault;1899
Buick;1899
Dodge;1900
Cadillac;1902
Ford;1903
Harley-Davidson|harley|harley davidson;1903
Rolls-Royce|rolls royce;1906
General Motors|gm;1908
Audi;1909
Bugatti;1909
Alfa Romeo;1910
Chevrolet|chevy;1911
Aston Martin;1913
Maserati;1914
BMW;1916
Lincoln;1917
Bentley;1919
Indian Motorcycle|indian|indian motorcycles;1901
Mazda;1920
Jaguar;1922
Chrysler;1925
Mercedes-Benz|mercedes|mercedes benz;1926
Pontiac;1926
Volvo;1927
Porsche;1931
Nissan;1933
Toyota;1937
Volkswagen|vw;1937
Ferrari;1939
Jeep;1941
Kia;1944
Honda;1948
Land Rover;1948
Subaru;1953
Mini;1959
Lamborghini;1963
McLaren;1963
Hyundai;1967
DeLorean;1975
Saturn;1985
Acura;1986
Lexus;1989
Infiniti;1989
Tesla;2003
Lucid;2007
Rivian;2009
Ram (as its own brand)|ram;2010
Genesis;2015
""", 'Cars', ['A general word (name one company)|car|car company|automaker|brand'])
for _t in (1950, 1925, 1900, 2005, 1980):
    closest(f'Name a car or motorcycle company founded closest to {_t}', 'Cars', 'k-carfounded', 'carfounded', _t, str(_t), CFD, lambda v: str(int(v)), 'abs', 30)
