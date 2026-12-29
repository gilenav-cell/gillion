# Batch 38 (26 Dec): Rare round 42. Lists run from the most obvious answer to the rarest.
def _rare_turn(q, cat, ds, ok_text, bad_text):
    """A Rare list with turned-down answers: names in bad_text are known ("Real, but it doesn't fit") but never score."""
    _ents = simple(ds, ok_text + bad_text, [], cat)
    _bad = {norm(_l.split('|')[0]) for _l in bad_text.strip().split('\n')}
    rare(q, cat, ds, ds, [_i for _i, (_d, _k) in enumerate(_ents) if norm(_d) not in _bad])
    _p = PROMPTS[-1]; assert _p['q'] == q
    _n = len(_p['a'])
    for _pos, _a in enumerate(_p['a']):
        _s = 0.5 * ((_pos + 0.5) / _n) + 0.5 * (_pos / max(1, _n - 1))
        _a[1] = next(_pt for _th, _pt in TIERS if _s < _th)
    _p['a'][0][1] = 10; _p['a'][-1][1] = 100

_rare_turn('Name a famous fictional cat (lions, tigers and other big cats count)', POP, 'fictcat', """
Garfield
Tom (Tom and Jerry)|tom|tom cat
Sylvester|sylvester the cat|puddy tat
The Cat in the Hat|cat in the hat
Puss in Boots|puss
The Cheshire Cat|cheshire cat|cheshire
Simba|lion king|the lion king
Tigger
Hello Kitty|kitty|kitten
Felix the Cat|felix
The Pink Panther|pink panther
Salem (Sabrina)|salem|salem saberhagen
Scar
Mufasa
Nala
Tony the Tiger|tony
Hobbes (Calvin and Hobbes)|hobbes
Crookshanks
Chester Cheetah|chester|cheetah
Shere Khan
Bagheera (the black panther)|bagheera|black panther
Aslan
The Cowardly Lion|cowardly lion
Figaro
Lucifer (Cinderella)|lucifer
Marie (The Aristocats)|marie
Duchess (The Aristocats)|duchess|aristocats|the aristocats
Thomas O'Malley|thomas omalley|omalley|o'malley
Mrs. Norris|mrs norris
Meowth
Stimpy|stimpson j cat
Top Cat
Heathcliff
Scratchy (Itchy and Scratchy)|scratchy
Snowball (The Simpsons)|snowball|snowball ii
Mr. Bigglesworth|mr bigglesworth|bigglesworth
Rajah (Aladdin)|rajah
Si and Am (Lady and the Tramp)|si and am|siamese cats
Oliver (Oliver & Company)|oliver
Diego (Ice Age)|diego
Alex the Lion (Madagascar)|alex the lion|alex
Tigress (Kung Fu Panda)|tigress
Binx (Hocus Pocus)|binx|thackery binx
Jonesy (Alien)|jonesy|jones
Church (Pet Sematary)|church
Goose (Captain Marvel)|goose
Azrael (The Smurfs)|azrael
Smelly Cat (Friends)|smelly cat
Snagglepuss
Lion-O (ThunderCats)|lion-o|lion o|liono|thundercats
Doraemon
Pusheen
Nyan Cat
Pete the Cat
Pete (Mickey Mouse's rival)|pete|peg leg pete
Catbus (My Neighbor Totoro)|catbus
Jiji (Kiki's Delivery Service)|jiji
Luna (Sailor Moon)|luna
Sox (Lightyear)|sox
Mittens (Bolt)|mittens
Sassy (Homeward Bound)|sassy
Milo (Milo and Otis)|milo
Chloe (The Secret Life of Pets)|chloe
Snowbell (Stuart Little)|snowbell
Mr. Tinkles (Cats & Dogs)|mr tinkles
Kitty Softpaws
Toulouse
Berlioz
Sergeant Tibbs (101 Dalmatians)|sergeant tibbs|tibbs
Dinah (Alice in Wonderland)|dinah
Mochi (Big Hero 6)|mochi
Gideon (Pinocchio)|gideon
Rufus (The Rescuers)|rufus
Fat Cat (Rescue Rangers)|fat cat
Tai Lung
Kimba the White Lion|kimba
Cringer (Battle Cat)|cringer|battle cat|battlecat
Richard Parker (Life of Pi)|richard parker
Buttercup (The Hunger Games)|buttercup
Ser Pounce (Game of Thrones)|ser pounce
Rum Tum Tugger
Grizabella
Mr. Mistoffelees|mistoffelees|mr mistoffelees
Macavity
Old Deuteronomy
Nermal
Bill the Cat
Bucky Katt|bucky
Krazy Kat
Fritz the Cat|fritz
CatDog|cat dog
Gumball Watterson|gumball
Cake (Adventure Time)|cake
Princess Carolyn (BoJack Horseman)|princess carolyn
Big the Cat (Sonic)|big the cat
Morgana (Persona 5)|morgana
Meowscles (Fortnite)|meowscles
Talking Tom
Skippyjon Jones
Splat the Cat|splat
Tom Kitten
Mr. Jinks|jinks
Penelope Pussycat|penelope
Cat R. Waul|cat r waul
Sagwa
Artemis (Sailor Moon)|artemis
""", """
Toothless
Catwoman
Jerry (Tom and Jerry)|jerry
Tweety|tweety bird
Grumpy Cat
Keyboard Cat
Snoopy
Scooby-Doo|scooby doo|scooby
Odie
Baloo
Stitch
Pikachu
Sonic
Tails
Mickey Mouse|mickey
Curious George
Winnie the Pooh|pooh
""")

simple('holidaytreat', """
Candy canes|candy cane
Eggnog|egg nog|spiked eggnog
Gingerbread (cookies or a house)|gingerbread|gingerbread cookies|gingerbread men|gingerbread man|gingerbread house
Christmas cookies|sugar cookies|sugar cookie|cookies|christmas cookie
Hot chocolate|hot cocoa|cocoa
Ham|christmas ham|honey baked ham|glazed ham|spiral ham
Fruitcake|fruit cake
Turkey|roast turkey
Latkes|latke|potato pancakes|potato latkes
Peppermint bark
Apple cider|hot apple cider|cider|hot cider
Prime rib|standing rib roast|rib roast
Mashed potatoes|potatoes
Stuffing|dressing
Pumpkin pie
Pecan pie
Fudge
Mulled wine|gluhwein|glogg
Roasted chestnuts|chestnuts|chestnuts roasting
Figgy pudding|christmas pudding|plum pudding
Champagne|bubbly|sparkling wine|prosecco
Chocolate (a box or an advent calendar)|chocolate|chocolates|box of chocolates|advent calendar chocolate|advent calendar
Cranberry sauce|cranberries
Sugar plums|sugarplums|sugar plum
Gelt (chocolate coins)|gelt|chocolate coins|chocolate gelt|hanukkah gelt
Sufganiyot (jelly doughnuts)|sufganiyot|jelly donuts|jelly doughnuts|sufganiyah
Brisket
Chinese food (the Christmas Day tradition)|chinese food|chinese takeout
Tamales|tamale
Peppermint mocha
Green bean casserole|casserole
Milk and cookies (for Santa)|milk and cookies|cookies and milk|milk
Wine|red wine
Apple pie
Sweet potato casserole|sweet potatoes|candied yams|yams
Dinner rolls|rolls|bread
Gravy
Roast beef
Mac and cheese|macaroni and cheese
Cinnamon rolls|cinnamon buns
Yule log (buche de Noel)|yule log|buche de noel
Panettone
Popcorn (the big tin)|popcorn tins|popcorn tin|popcorn|caramel corn
Chex Mix (or puppy chow)|chex mix|party mix|puppy chow|muddy buddies
Peanut brittle|brittle
Toffee|english toffee
Snickerdoodles|snickerdoodle
Shortbread|shortbread cookies
Peanut butter blossoms|peanut blossoms|kiss cookies|hershey kiss cookies
Snowball cookies (Russian tea cakes)|snowball cookies|russian tea cakes|mexican wedding cookies|wedding cookies|snowballs
Buckeyes (peanut butter balls)|buckeyes|peanut butter balls
Hershey's Kisses|hersheys kisses|kisses
Christmas tree cakes (Little Debbie)|christmas tree cakes|little debbie christmas tree cakes|little debbie
Reese's trees|reeses trees|reeses christmas trees
Chocolate oranges|chocolate orange|terrys chocolate orange
Clementines (the orange in the stocking)|clementines|oranges|orange|tangerines|cuties
Candied nuts|candied pecans|spiced nuts|mixed nuts|nuts
Peppermints|peppermint|starlight mints
Gumdrops|gum drops
Marshmallows
Hot cocoa bombs|cocoa bombs|hot chocolate bombs
Hot toddy
Hot buttered rum
Baileys|baileys irish cream|irish cream
Peppermint schnapps|schnapps
Holiday punch|cranberry punch|punch
Sparkling cider|martinellis
Eggnog latte
Christmas ale|winter ale|christmas beer
Gingerbread latte
Chestnut praline latte
Cheese ball
Charcuterie board|charcuterie|cheese board|cheese plate
Shrimp cocktail
Deviled eggs
Pigs in a blanket|pigs in blankets
Sausage balls
Cheese straws
Breakfast casserole|egg casserole
Monkey bread
Scalloped potatoes|au gratin potatoes|potatoes au gratin
Brussels sprouts
Glazed carrots|roasted carrots|carrots
Corn pudding|corn casserole
Ambrosia (Jell-O salad)|ambrosia|jello salad|jell-o salad|ambrosia salad
Cheesecake
Bread pudding
Cranberry bread|cranberry orange bread
Roast goose|goose|christmas goose
Roast duck|duck
Beef Wellington|wellington
Yorkshire pudding
Lasagna
Feast of the Seven Fishes|seven fishes|feast of seven fishes
Baccala (salt cod)|baccala|salt cod
Oyster stew|oysters|oyster dressing
Kugel|noodle kugel
Matzo ball soup|matzah ball soup|matzoh ball soup
Applesauce
Rugelach
Challah
Black-eyed peas (New Year's)|black eyed peas|hoppin john
Collard greens|collards
Pork and sauerkraut|sauerkraut
Twelve grapes (New Year's Eve)|grapes|12 grapes
Pozole
Bunuelos
Coquito
Ponche|ponche navideno
Pernil (roast pork)|pernil|roast pork
Rosca de Reyes|rosca|three kings bread
Pierogi|pierogies
Kielbasa
Stollen
Lebkuchen
Pfeffernusse|pfeffernuesse
Mince pies|mincemeat pie|mince pie|mincemeat
Trifle
Wassail
Tom and Jerry (the drink)|tom and jerry
Rum balls|bourbon balls
Divinity
Ribbon candy
Chocolate-covered cherries|chocolate covered cherries|cherry cordials
Thumbprint cookies|thumbprints
Spritz cookies|spritz
Hard candy|christmas hard candy
Marzipan
Turrón|turron
Springerle
Linzer cookies|linzer
Italian rainbow cookies|rainbow cookies
Pizzelles|pizzelle
Biscotti
Struffoli
Cannoli
Coconut macaroons|macaroons
Peppermint ice cream|peppermint stick ice cream
Lefse
Krumkake
Rosettes
Kringle
Kolaczki|kolache
Lutefisk
Pavlova
KFC (the Christmas tradition in Japan)|kfc
Oplatek
Julekake|julekaka
Risalamande|rice pudding
Saffron buns|lussekatter|st. lucia buns
Bibingka
Puto bumbong
Rompope
Pasteles
Hallacas
Pan de jamón|pan de jamon
Bread sauce
Brandy butter|hard sauce
Christmas cake
Tourtière|tourtiere
Butter tarts
Nanaimo bars
White chocolate pretzels|chocolate-covered pretzels|pretzel rods
Popcorn balls
Ferrero Rocher
Lindor truffles|lindt|truffles
Whitman's Sampler|russell stover
Danish butter cookies|royal dansk|butter cookies
Hickory Farms|summer sausage|sausage and cheese
Coffee cake
Red velvet cake
Coconut cake
Sweet Potato Pie
Snow cream|snow ice cream
Oreo Balls|oreo truffles
Haystacks
Cornflake wreaths|christmas wreaths|cornflake wreath cookies
Magic bars|seven-layer bars|hello dolly bars
Rocky Road
Bark|almond bark
Chocolate-covered Oreos
Cinnamon Candy
Old-fashioned candy sticks|peppermint sticks
Chocolate Santa|chocolate santas
Kourabiedes
Melomakarona
Vasilopita
Bolo rei
Rabanadas
Bacalhau|bacalhau da consoada
Oliebollen
Speculaas|speculoos
Banket|kerststol
Pepernoten
Vanillekipferl
Zimtsterne
Bratapfel|baked apples
Carp|christmas carp
Christmas cake Japan|strawberry shortcake
Black cake|rum cake|caribbean black cake
Sorrel|sorrel drink
Malva Pudding
""", ['Name a Christmas or winter-holiday food, treat or drink'], FOOD)

_rare_turn('Name a country in Asia (the Middle East counts)', GEO, 'asia', """
China
Japan
India
South Korea|korea|republic of korea
Vietnam
Thailand|siam
North Korea
Russia (most of it is in Asia)|russia
Philippines|the philippines
Indonesia
Pakistan
Iran|persia
Iraq
Saudi Arabia
Israel
Turkey (most of it is in Asia)|turkey|turkiye
Afghanistan
Taiwan
Singapore
Malaysia
Mongolia
Nepal
Bangladesh
Cambodia
Syria
United Arab Emirates|uae|emirates
Sri Lanka|ceylon
Myanmar (Burma)|myanmar|burma
Laos
Kazakhstan
Jordan
Lebanon
Qatar
Kuwait
Yemen
Palestine
Oman
Uzbekistan
Bhutan
Maldives|the maldives
Bahrain
Armenia
Georgia
Azerbaijan
Brunei
Kyrgyzstan
Tajikistan
Turkmenistan
East Timor (Timor-Leste)|east timor|timor leste|timor-leste
Cyprus
""", """
Hong Kong
Tibet
Macau|macao
Kurdistan
Egypt
Australia
New Zealand
Papua New Guinea
Fiji
Greece
Siberia
Guam
Hawaii
Bali
Dubai (a city, not a country)|dubai
""")

_rare_turn('Name a famous guitarist or drummer', MIX, 'guitarist', """
Jimi Hendrix|hendrix
Eric Clapton|clapton
Dave Grohl|grohl
Ringo Starr|ringo
Keith Richards
Slash
Eddie Van Halen|van halen
Jimmy Page
Prince
Carlos Santana|santana
John Mayer
Travis Barker
Kurt Cobain|cobain
B.B. King|bb king|b b king
George Harrison
Phil Collins
Chuck Berry
John Lennon
Paul McCartney
Stevie Ray Vaughan|srv|stevie ray vaughn
Brian May
Angus Young
The Edge|edge
Elvis Presley|elvis
Keith Moon
John Bonham|bonham|bonzo
Tommy Lee
Lars Ulrich
Ed Sheeran
Taylor Swift
Bruce Springsteen|springsteen
Bob Dylan|dylan
Tom Petty
Paul Simon
Neil Young
Willie Nelson
Johnny Cash
Keith Urban
Brad Paisley
Jack White
Joan Jett
Jerry Garcia
David Gilmour|gilmour
Pete Townshend|townshend|pete townsend
Neil Peart|peart
Tom Morello|morello
Joe Walsh
Questlove|quest love
Sheila E.|sheila e
Animal (the Muppet)|animal
Bob Marley
Dave Matthews
Chris Stapleton
Lenny Kravitz
Buddy Holly
Les Paul
Jeff Beck
Buddy Guy
Duane Allman
Billie Joe Armstrong|billie joe
Tom DeLonge|delonge
James Hetfield|hetfield
Kirk Hammett
Joe Perry
Richie Sambora|sambora
Ace Frehley
Paul Stanley
Peter Criss
Charlie Watts
Ronnie Wood|ron wood
Mick Fleetwood
Lindsey Buckingham
Don Henley
Roger Taylor (Queen)|roger taylor
Meg White
Chad Smith
Taylor Hawkins
Alex Van Halen
Tre Cool
Larry Mullen Jr.|larry mullen jr|larry mullen
Stewart Copeland
Max Weinberg
Karen Carpenter
Levon Helm
Nick Mason
Ginger Baker
Buddy Rich
Gene Krupa
Pete Best
Rick Allen (Def Leppard)|rick allen
Steven Adler
Anderson .Paak|anderson paak|paak
Bonnie Raitt
Nancy Wilson (Heart)|nancy wilson
St. Vincent|st vincent|annie clark
Joni Mitchell
Sister Rosetta Tharpe|rosetta tharpe
Vince Gill
Glen Campbell
Chet Atkins
Roy Clark
Jerry Reed
John Fogerty|fogerty
Mark Knopfler|knopfler
Billy Gibbons
Peter Frampton|frampton
Ted Nugent|nugent
Tony Iommi|iommi
Randy Rhoads
Dimebag Darrell|dimebag
Zakk Wylde
Ritchie Blackmore
Dave Navarro|navarro
John Frusciante|frusciante
Noel Gallagher
Johnny Marr
Gary Clark Jr.|gary clark jr|gary clark
Joe Bonamassa|bonamassa
Steve Vai
Joe Satriani|satriani
Yngwie Malmsteen|yngwie
Robert Johnson
Muddy Waters
Bo Diddley
Dick Dale
Link Wray
Duane Eddy
Scotty Moore
Nile Rodgers
George Benson
Wes Montgomery
Pat Metheny
Django Reinhardt|django
Charlie Christian|christian
Howlin' Wolf|howlin wolf
Andres Segovia|segovia
Carter Beauford
Danny Carey
Mike Portnoy
Joey Jordison
Bill Ward
John Lee Hooker|hooker
Albert King
Freddie King
T-Bone Walker|t bone walker
Elmore James
Lightnin' Hopkins|lightnin hopkins
Albert Collins|collins
Johnny Winter|winter
Rory Gallagher|gallagher
Peter Green
Mick Taylor
Brian Jones
Robert Fripp|fripp
Steve Howe|howe
Steve Hackett|hackett
Mike Rutherford
Alex Lifeson|lifeson
Mick Ronson|ronson
Marc Bolan|bolan
Ray Davies|davies
Dave Davies
Don Felder|felder
Glenn Frey|frey
Stephen Stills|stills
Roger Mcguinn|mcguinn
Robbie Robertson|robertson
Mike Campbell|campbell
George Thorogood|thorogood
Ry Cooder|cooder
Dickey Betts|betts
Derek Trucks|trucks
Warren Haynes|haynes
Gary Rossington|rossington
Allen Collins
Brad Whitford|whitford
Rick Nielsen|nielsen
Neal Schon|schon
Steve Lukather|lukather|luke
Tom Scholz|scholz
Andy Summers|summers
Robert Smith
Bernard Sumner|sumner
Peter Buck|buck
Johnny Ramone|ramone
Steve Jones
Mick Jones
Joe Strummer|strummer
Paul Weller|weller
Billy Zoom
Greg Ginn|ginn
East Bay Ray
J Mascis|mascis
Thurston Moore
Lee Ranaldo|ranaldo
Kevin Shields|shields
Joey Santiago|santiago
Kim Thayil|thayil
Jerry Cantrell|cantrell
Mike McCready|mccready
Stone Gossard|gossard
Billy Corgan|corgan
James Iha|iha
Dean DeLeo|deleo
Hillel Slovak|slovak
Josh Klinghoffer|klinghoffer
Graham Coxon|coxon
Jonny Greenwood|greenwood
Ed O'Brien|ed obrien
Matt Bellamy|bellamy
Dan Auerbach|auerbach
Josh Homme|homme
Pat Smear|smear
Dexter Holland|noodles
Rivers Cuomo|cuomo
Brad Delson|delson
Daron Malakian|malakian
Wes Borland|borland
Munky|james shaffer
Head|brian welch
Mike Einziger|einziger
Synyster Gates|gates
Zacky Vengeance
Mark Tremonti|tremonti
Adam Jones
Stephen Carpenter
Jake E. Lee|jake e lee
Gus G
Dave Mustaine|mustaine
Marty Friedman|friedman
Kerry King
Jeff Hanneman|hanneman
Scott Ian|ian
Dan Spitz
Alex Skolnick|skolnick
Gary Holt|holt
Chuck Schuldiner|schuldiner
Adrian Smith
Dave Murray
Janick Gers|gers
K.K. Downing|kk downing|downing
Glenn Tipton|tipton
Michael Schenker|schenker
Rudolf Schenker
Matthias Jabs|jabs
Uli Jon Roth|roth
Eric Johnson
John Petrucci|petrucci
Paul Gilbert
Nuno Bettencourt|bettencourt|nuno
George Lynch|lynch
Warren DeMartini|demartini
Vito Bratta|bratta
Reb Beach
C.C. DeVille|cc deville|deville
Mick Mars|mars
Vivian Campbell
Phil Collen|collen
Steve Clark
John Sykes|sykes
Adrian Vandenberg
Izzy Stradlin|izzy
Gilby Clarke
Richard Fortus|fortus
Bumblefoot|ron thal
Buckethead
DJ Ashba|ashba
Malcolm Young
Stevie Young
Phil Rudd|rudd
Chris Slade
Rick Parfitt|parfitt
Francis Rossi|rossi
Gary Moore
Scott Gorham|gorham
Brian Robertson
Eric Bell
John Norum|norum
Kee Marcello
Mikael Akerfeldt|åkerfeldt|akerfeldt
Alexi Laiho|laiho
Michael Amott|amott
Tosin Abasi|abasi
Misha Mansoor|mansoor
Mark Holcomb
Plini
Tim Henson|henson
Yvette Young
Guthrie Govan|govan
Andy Timmons|timmons
Greg Howe
Jason Becker|becker
Shawn Lane|lane
Allan Holdsworth|holdsworth
John McLaughlin|mclaughlin
Al Di Meola|di meola
Paco de Lucia|paco de lucía|de lucia
John Scofield|scofield
Bill Frisell|frisell
Joe Pass|pass
Jim Hall
Kenny Burrell|burrell
Grant Green
Larry Carlton|carlton
Lee Ritenour|ritenour
Robben Ford
Mike Stern|stern
Stanley Jordan
John Williams
Julian Bream|bream
Christopher Parkening|parkening
Rodrigo y Gabriela|rodrigo and gabriela
Tommy Emmanuel|emmanuel
Leo Kottke|kottke
Michael Hedges|hedges
Andy McKee|mckee
John Fahey|fahey
Doc Watson
Tony Rice
Billy Strings|strings
Molly Tuttle|tuttle
Bryan Sutton|sutton
Merle Travis|travis
James Burton|burton
Albert Lee
Brent Mason|mason
Marty Stuart|stuart
Ricky Skaggs|skaggs
Steve Wariner|wariner
Brent Hinds|hinds
Bill Kelliher|kelliher
Kurt Vile|vile
Nita Strauss|strauss
Orianthi
Lita Ford|ford
Memphis Minnie
Elizabeth Cotten|cotten
Ani DiFranco|difranco
Susan Tedeschi|tedeschi
Samantha Fish|fish
H.E.R.|her
Kaki King
Carrie Brownstein|brownstein
Kelley Deal
Courtney Barnett|barnett
Brittany Howard|howard
Kenny Wayne Shepherd|shepherd
Jonny Lang|lang
Eric Gales|gales
Christone "Kingfish" Ingram|kingfish
Marcus King
Tyler Bryant
John 5|john five
Vernon Reid|reid
Eddie Hazel|hazel
Ernie Isley|isley
Wendy Melvoin|wendy
Jesse Johnson
Al McKay
Curtis Mayfield|mayfield
Steve Cropper|cropper
Cornell Dupree
Jimmy Nolen|nolen
Catfish Collins
Shawn Mendes
Tom Misch|misch
Cory Wong|wong
Mateus Asato|asato
Mdou Moctar|moctar
Ali Farka Toure|ali farka touré|toure
Bombino
King Sunny Ade|adé|ade
Jose Feliciano|josé feliciano|feliciano
Cesar Rosas|david hidalgo|hidalgo
Trey Anastasio|anastasio|trey
Bob Weir|weir
John Cipollina|cipollina
Jorma Kaukonen|kaukonen
Robby Krieger|krieger
Randy California
Leslie West|west
Mick Box
Ronnie Montrose|montrose
Pat Travers|travers
Frank Marino|marino
Robin Trower|trower
Rick Derringer|derringer
Elliot Easton|easton
Rick Springfield
Adrian Belew|belew
Daniel Ash
Will Sergeant
John McGeoch|mcgeoch
Geordie Walker
Andy Gill
Keith Levene|levene
Johnny Thunders|thunders
Wayne Kramer|kramer
Fred "Sonic" Smith|fred sonic smith
Ron Asheton|asheton
James Williamson
Lou Reed|reed
Sterling Morrison
Tom Verlaine|verlaine
Richard Lloyd
Robert Quine|quine
Bob Mould|mould
Bob Stinson|stinson
Ira Kaplan|kaplan
Stephen Malkmus|malkmus
Doug Martsch|martsch
Isaac Brock|brock
Nels Cline|cline
Jeff Tweedy|tweedy
Jim James
Adam Granduciel|granduciel
Albert Hammond Jr.|albert hammond jr
Nick Valensi|valensi
Nick Zinner|zinner
Daniel Kessler|kessler
Alex Turner
Jamie Cook
Dave Keuning|keuning
Brian Bell
Chris Shiflett|shiflett
Tom Dumont|dumont
Jason White
Frank Iero|iero
Ray Toro|toro
Joe Trohman|trohman
Patrick Stump|stump
Benji Madden
Billy Martin
Deryck Whibley|whibley
Matt Skiba|skiba
Jim Root|root
Mick Thomson
Dan Donegan|donegan
Jerry Horton
Tony Rombola
Sully Erna|erna
Clint Lowery|lowery
Mitch Mitchell
Buddy Miles|miles
Carmine Appice|appice
Vinny Appice
Cozy Powell
Ian Paice|paice
Bill Bruford|bruford
Carl Palmer|palmer
Alan White
Jim Keltner|keltner
Hal Blaine|blaine
Earl Palmer
Bernard Purdie|purdie|pretty purdie
Clyde Stubblefield|stubblefield
Jabo Starks
Al Jackson Jr.|al jackson
Benny Benjamin
Steve Gadd|gadd
Jeff Porcaro|porcaro
Steve Smith
Vinnie Colaiuta|colaiuta
Dave Weckl|weckl
Dennis Chambers
Billy Cobham|cobham
Tony Williams
Elvin Jones
Max Roach|roach
Art Blakey|blakey
Louie Bellson|bellson
Philly Joe Jones
Jack DeJohnette|dejohnette
Peter Erskine|erskine
Omar Hakim|hakim
Josh Freese|freese
Matt Cameron|cameron
Jimmy Chamberlin|chamberlin
Dave Abbruzzese
Brad Wilk|wilk
Abe Cunningham
John Dolmayan|dolmayan
Jay Weinberg
Eloy Casagrande|casagrande
Vinnie Paul
Dave Lombardo|lombardo
Charlie Benante|benante
Gene Hoglan|hoglan
Mike Mangini|mangini
Tommy Aldridge|aldridge
Rikki Rockett
Matt Sorum|sorum
Frank Ferrer
Eric Carr
Eric Singer
Joey Kramer
Tico Torres|torres
Nicko McBrain|mcbrain
Clive Burr
Scott Travis
Phil "Philthy Animal" Taylor|philthy animal taylor
Mikkey Dee|dee
Topper Headon|headon
Paul Cook
Rat Scabies
Marky Ramone
Tommy Ramone
Clem Burke|burke
Budgie
Stephen Morris
Mike Joyce
Reni
Zak Starkey|starkey
Kenney Jones
Simon Kirke|kirke
Mick Avory
Dino Danelli
Dennis Wilson
Micky Dolenz|dolenz
Patrick Carney|carney
Janet Weiss|weiss
Fab Moretti|fabrizio moretti|moretti
Matt Helders|helders
Ronnie Vannucci|vannucci
Dominic Howard
Phil Selway|selway
Will Champion|champion
Jon Fishman|fishman
Bill Kreutzmann|kreutzmann
Mickey Hart
Butch Trucks
Jaimoe
Artimus Pyle|pyle
Frank Beard|beard
Doug Clifford|cosmo clifford
Bun E. Carlos|bun e carlos
Liberty DeVitto|devitto
Kenny Aronoff|aronoff
Stan Lynch
Steve Jordan
""", """
Billy Joel
Elton John
Freddie Mercury
Mick Jagger
Bono
Flea
Ozzy Osbourne|ozzy
Michael Jackson
Stevie Wonder
Sting
Gene Simmons
Geddy Lee
Axl Rose
Steven Tyler
Robert Plant
Jim Morrison
Beyonce
Drake
Adele
Ray Charles
Jerry Lee Lewis
Louis Armstrong
""")

_rare_turn('Name a school in the SEC or the Big Ten', SP, 'secbig10', """
Alabama|bama|crimson tide|roll tide|university of alabama
Ohio State|osu|buckeyes|the ohio state university|ohio state university
Michigan|wolverines|university of michigan
Georgia|uga|bulldogs|georgia bulldogs|university of georgia|dawgs
LSU|louisiana state|louisiana state university
Florida|gators|florida gators|university of florida|uf
Penn State|nittany lions|psu|penn state university
Texas|longhorns|ut|university of texas|texas longhorns
Tennessee|vols|volunteers|university of tennessee
Auburn|war eagle|auburn tigers
USC|southern cal|trojans|university of southern california|southern california
Oregon|ducks|oregon ducks|university of oregon
Oklahoma|sooners|ou|university of oklahoma
Wisconsin|badgers|university of wisconsin
Michigan State|msu|spartans|michigan st
Texas A&M|texas a and m|aggies|tamu|a&m|texas am
Ole Miss|mississippi|university of mississippi|rebels
Nebraska|cornhuskers|huskers|university of nebraska
Iowa|hawkeyes|university of iowa
Kentucky|uk|university of kentucky|kentucky wildcats
UCLA|bruins
South Carolina|gamecocks|university of south carolina
Arkansas|razorbacks|hogs|university of arkansas
Washington|huskies|uw|university of washington
Minnesota|gophers|golden gophers|university of minnesota
Illinois|illini|fighting illini|university of illinois
Indiana|hoosiers|iu|indiana university
Missouri|mizzou|university of missouri
Purdue|boilermakers
Maryland|terps|terrapins|university of maryland|umd
Mississippi State|mississippi st|miss state
Vanderbilt|vandy|commodores
Northwestern
Rutgers|scarlet knights
""", """
Clemson
Notre Dame
Florida State|fsu|seminoles
Miami|the u|hurricanes
Virginia|uva|cavaliers|university of virginia
Virginia Tech|vt|hokies
North Carolina|unc|tar heels
NC State|north carolina state
Duke
Louisville
Georgia Tech
Pittsburgh|pitt
Syracuse
Boston College
Wake Forest
Stanford
Cal|california|berkeley
Colorado
Utah
Arizona
Arizona State
Kansas
Kansas State
Baylor
TCU
Texas Tech
Oklahoma State
Iowa State
West Virginia|wvu
Cincinnati
BYU
Boise State
Oregon State
Washington State
UConn|connecticut
Villanova
Gonzaga
Harvard
Yale
JMU|james madison
VCU
Liberty
Old Dominion|odu
William & Mary|william and mary
Richmond|university of richmond
Navy
Army
Houston
UCF
SMU
Memphis
""")

_rare_turn("Name a comedy movie from the 2000s or 2010s (rom-coms and cartoons don't count)", POP, 'comedy', """
The Hangover|hangover
Superbad
Step Brothers|stepbrothers
Anchorman|anchorman the legend of ron burgundy
Bridesmaids
Elf
Mean Girls
Wedding Crashers|wedding
Napoleon Dynamite
Dodgeball|dodgeball a true underdog story
Zoolander
Talladega Nights|talladega nights the ballad of ricky bobby|ricky bobby
21 Jump Street
Borat
Pineapple Express
Tropic Thunder
Old School
Meet the Parents
The 40-Year-Old Virgin|40 year old virgin|forty year old virgin
Knocked Up
Ted
Pitch Perfect
Legally Blonde
School of Rock
White Chicks
Scary Movie
Austin Powers in Goldmember|goldmember|austin powers
Harold & Kumar Go to White Castle|harold and kumar|harold & kumar|white castle|harold and kumar go to white castle
Grown Ups
Click
We're the Millers|were the millers
Horrible Bosses
The Other Guys|other guys
This Is the End
Neighbors
22 Jump Street
Role Models
I Love You, Man|i love you man
Forgetting Sarah Marshall
Get Him to the Greek
Hot Rod
Blades of Glory
Semi-Pro|semi pro
Nacho Libre
Zombieland
Shaun of the Dead
Hot Fuzz
Deadpool
Juno
Little Miss Sunshine
Easy A
Bring It On
Miss Congeniality
The Devil Wears Prada|devil wears prada
Freaky Friday
The Princess Diaries|princess diaries
Night at the Museum
Meet the Fockers
Little Fockers
Scary Movie 2
Scary Movie 3
Scary Movie 4
Bruce Almighty
Yes Man
Mr. Deeds|mr deeds
The Longest Yard|longest yard
You Don't Mess with the Zohan|you dont mess with the zohan|zohan|dont mess with the zohan
Bad Santa
Super Troopers
Beerfest
American Pie 2|american pie
Road Trip
EuroTrip|euro trip
Dude, Where's My Car?|dude wheres my car
Van Wilder|national lampoons van wilder
Not Another Teen Movie
Accepted
Waiting...|waiting
Grandma's Boy|grandmas boy
Jackass: The Movie|jackass|jackass the movie
The Hangover Part II|hangover 2|hangover part 2|the hangover 2
Anchorman 2|anchorman 2: the legend continues
Due Date
Project X
Game Night
Blockers
Booksmart
Good Boys
Tag
The Heat
Spy
Girls Trip
Bad Moms
Identity Thief
Trainwreck
Sisters
Baby Mama
Date Night
Central Intelligence
Ride Along
Barbershop
Big Momma's House|big mommas house
Nutty Professor II: The Klumps|the klumps
Norbit
Daddy Day Care
Madea's Family Reunion|madea|madeas family reunion
Soul Plane
How High
Starsky & Hutch|starsky and hutch
The Campaign
Daddy's Home|daddys home
Vacation
Paul Blart: Mall Cop|paul blart|mall cop|paul blart mall cop
Hot Tub Time Machine
She's the Man|shes the man
John Tucker Must Die
The House Bunny|house bunny
Scott Pilgrim vs. the World|scott pilgrim|scott pilgrim vs the world
Kick-Ass|kick ass|kickass
Rush Hour 2
Shanghai Noon
Johnny English
Idiocracy
Team America: World Police|team america|team america world police
Walk Hard: The Dewey Cox Story|walk hard
MacGruber
Popstar: Never Stop Never Stopping|popstar
The Interview
The Dictator|dictator
Bruno
Tenacious D in The Pick of Destiny|tenacious d|pick of destiny
Kung Pow: Enter the Fist|kung pow
Joe Dirt
Orange County
Saving Silverman
Shallow Hal
Me, Myself & Irene|me myself and irene|me myself & irene
Without a Paddle
Wild Hogs
RV
Are We There Yet?|are we there yet
Cheaper by the Dozen
The Pacifier|pacifier
Let's Be Cops|lets be cops
The Hangover Part III|hangover 3
Balls of Fury
The Benchwarmers|benchwarmers
The Ringer|ringer
Stuck on You
Employee of the Month
Fun with Dick and Jane
Evan Almighty
Couples Retreat
Four Christmases
Fred Claus
The Internship|internship
The Watch
Dinner for Schmucks
Pitch Perfect 3
Pitch Perfect 2
The Change-Up|change up|the change up
Scary Movie 5
Hall Pass
Grown Ups 2
Our Idiot Brother
Horrible Bosses 2
Wanderlust
Neighbors 2: Sorority Rising|neighbors 2
This Is 40|this is forty
Funny People
Bad Teacher
The Sitter|sitter
30 Minutes or Less
Your Highness
Zombieland: Double Tap|zombieland 2
Land of the Lost
Keanu
The Disaster Artist|disaster artist
The Nice Guys|nice guys
The Grand Budapest Hotel|grand budapest hotel
The Royal Tenenbaums|royal tenenbaums
O Brother, Where Art Thou?|o brother where art thou
Burn After Reading
Jojo Rabbit
Best in Show
A Mighty Wind|mighty wind
Bedazzled
The Whole Nine Yards|whole nine yards
Keeping the Faith
Snatch
Zoolander 2
Death at a Funeral
Wet Hot American Summer
Clerks II|clerks 2
Jay and Silent Bob Strike Back
Adventureland
Office Christmas Party
Dirty Grandpa
Mike and Dave Need Wedding Dates|mike and dave
Undercover Brother
Pootie Tang
Super Troopers 2
Rat Race
The Animal|animal
Tomcats
Freddy Got Fingered
Out Cold
American Wedding
American Reunion
The Master of Disguise|master of disguise
The Hot Chick|hot chick
Sorority Boys
Barbershop 2: Back in Business|barbershop 2
Friday After Next
Next Friday
Like Mike
Juwanna Mann
Big Fat Liar
The New Guy|new guy
Slackers
Anger Management
Bringing Down the House
Head of State
Malibu's Most Wanted|malibus most wanted
National Security
Kangaroo Jack
Dumb and Dumberer: When Harry Met Lloyd|dumb and dumberer
Dickie Roberts: Former Child Star|dickie roberts
Duplex
A Guy Thing
Just Married
Harold & Kumar Escape from Guantanamo Bay|harold and kumar 2
Along Came Polly
Envy
The Girl Next Door|girl next door
The Ladykillers|ladykillers
Club Dread
Johnson Family Vacation
My Baby's Daddy
Fat Albert
Christmas with the Kranks
Surviving Christmas
Kicking & Screaming|kicking and screaming
Guess Who
Be Cool
Deuce Bigalow: European Gigolo
Bewitched
Yours, Mine & Ours|yours mine and ours
Cheaper by the Dozen 2
Rebound
The Honeymooners|honeymooners
Beauty Shop
King's Ransom
The Man|man
Kiss Kiss Bang Bang
Thank You for Smoking
You, Me and Dupree|you me and dupree
Jackass Number Two|jackass 2
Jackass 3D
Bad Grandpa|jackass presents: bad grandpa
Date Movie
Epic Movie
Meet the Spartans
Disaster Movie
Superhero Movie
Vampires Suck
Dance Flick
Little Man
School for Scoundrels
Let's Go to Prison|lets go to prison
The Pink Panther|pink panther
Big Momma's House 2
Diary of a Mad Black Woman
Why Did I Get Married?|why did i get married
Madea Goes to Jail
Boo! A Madea Halloween|boo a madea halloween
I Now Pronounce You Chuck & Larry|chuck and larry
The Heartbreak Kid|heartbreak kid
Reno 911!: Miami|reno 911 miami
Mr. Bean's Holiday|mr beans holiday
Are We Done Yet?|are we done yet
Daddy Day Camp
License to Wed
Good Luck Chuck
The Comebacks|comebacks
Who's Your Caddy?|whos your caddy
Zack and Miri Make a Porno|zack and miri
Get Smart
The Love Guru|love guru
Drillbit Taylor
Sex Drive
College
Meet Dave
Be Kind Rewind
In Bruges
Hamlet 2
Strange Wilderness
First Sunday
Welcome Home Roscoe Jenkins
Soul Men
Paul Blart: Mall Cop 2
Observe and Report
Year One
The Invention of Lying|invention of lying
Old Dogs
The Goods: Live Hard, Sell Hard|the goods
Extract
Fired Up!|fired up
Miss March
Black Dynamite
Away We Go
World's Greatest Dad|worlds greatest dad
Hot Tub Time Machine 2
Cop Out
Lottery Ticket
Our Family Wedding
Why Did I Get Married Too?
Four Lions
Tucker & Dale vs. Evil|tucker and dale vs evil
Cyrus
Paul
Cedar Rapids
Jack and Jill
Zookeeper
The Dilemma|dilemma
Tower Heist
A Very Harold & Kumar 3D Christmas|a very harold and kumar christmas
50/50
Big Mommas: Like Father, Like Son
Madea's Big Happy Family
Jumping the Broom
Ted 2
That's My Boy|thats my boy
The Three Stooges|three stooges
Casa de Mi Padre
21 and Over|21 & over
Parental Guidance
Here Comes the Boom
The Guilt Trip|guilt trip
Seven Psychopaths
Moonrise Kingdom
The World's End|worlds end
Delivery Man
Movie 43
A Haunted House|haunted house
A Haunted House 2
Ride Along 2
Grudge Match
Last Vegas
The Incredible Burt Wonderstone|incredible burt wonderstone
Bad Words
Tammy
Sex Tape
Dumb and Dumber To
Top Five
A Million Ways to Die in the West|million ways to die in the west
The Wedding Ringer|wedding ringer
Get Hard
Daddy's Home 2
The Night Before|night before
Hot Pursuit
Unfinished Business
Entourage
Pixels
The Ridiculous 6|ridiculous 6
Dope
Ghostbusters 2016|ghostbusters: answer the call
A Bad Moms Christmas|bad moms christmas
Sausage Party
Why Him?|why him
Masterminds
The Boss|boss
Barbershop: The Next Cut
The Do-Over|the do over
Grimsby|the brothers grimsby
War Dogs
Hail, Caesar!|hail caesar
Baywatch
Rough Night
The House|house
Snatched
Fist Fight
CHiPs|chips
Jumanji: Welcome to the Jungle|jumanji welcome to the jungle
Logan Lucky
Life of the Party
Night School
The Spy Who Dumped Me|spy who dumped me
Uncle Drew
The Happytime Murders|happytime murders
Holmes & Watson|holmes and watson
Instant Family
Sorry to Bother You
Stuber
The Hustle|hustle
Little
What Men Want
Knives Out
Dolemite Is My Name
Jumanji: The Next Level|jumanji the next level
Between Two Ferns: the Movie|between two ferns
Jay and Silent Bob Reboot
Tyler Perry's A Madea Family Funeral|a madea family funeral
Walk of Shame
The to Do List|the to-do list
They Came Together
The Little Hours|little hours
In a World...|in a world
What We Do in the Shadows
Hunt for the Wilderpeople
The Death of Stalin|death of stalin
In the Loop
The Trip|trip
Alan Partridge: Alpha Papa|alpha papa
The Inbetweeners Movie|inbetweeners movie
Johnny English Reborn
Johnny English Strikes Again
Run Fatboy Run
Kinky Boots
Calendar Girls
About a Boy
St Trinian's|st. trinian's
Kevin & Perry Go Large|kevin and perry go large
Ali G Indahouse
The Boat That Rocked|pirate radio
Cuban Fury
Kung Fu Hustle
Shaolin Soccer
OSS 117: Cairo, Nest of Spies|oss 117
Welcome to the Sticks
Good Bye, Lenin!|good bye lenin
Toni Erdmann
Instructions Not Included
Nosotros los Nobles
3 Idiots|three idiots
Munna Bhai M.B.B.S.|munna bhai mbbs
PK
Hera Pheri
Extreme Job
""", """
Dumb and Dumber
Ace Ventura|ace ventura pet detective
Happy Gilmore
Billy Madison
Tommy Boy
The Big Lebowski|big lebowski
There's Something About Mary|theres something about mary|something about mary
Office Space
Home Alone
Mrs. Doubtfire|mrs doubtfire
Groundhog Day
Wayne's World|waynes world
Clueless
Caddyshack
Airplane!|airplane
Ghostbusters
Ferris Bueller's Day Off|ferris bueller|ferris buellers day off
Coming to America
Animal House
Blazing Saddles
Monty Python and the Holy Grail|monty python|holy grail
The Waterboy|waterboy
Rush Hour
Friday
Half Baked
Big Daddy
Christmas Vacation|national lampoons christmas vacation
Spaceballs
The Naked Gun|naked gun
Beverly Hills Cop
Trading Places
Planes, Trains and Automobiles|planes trains and automobiles
Kingpin
Liar Liar
The Mask|mask
The Cable Guy|cable guy
Men in Black
Shrek
Barbie
Free Guy
The Wedding Singer|wedding singer
Austin Powers: International Man of Mystery
The Sandlot|sandlot
Space Jam
Major League
Stripes
The Jerk|jerk
Fletch
Beetlejuice
The Lego Movie|lego movie
Hitch
50 First Dates
How to Lose a Guy in 10 Days
Crazy Rich Asians
The Proposal|proposal
""")

simple('travelbrand', """
Expedia
Carnival|carnival cruise line|carnival cruises|carnival cruise
Royal Caribbean|royal carribean|royal caribbean cruises
Airbnb|air bnb
Disney Cruise Line|disney cruise|disney cruises|disney
Booking.com|booking|booking com
Norwegian Cruise Line|norwegian|ncl|norwegian cruises
Tripadvisor|trip advisor
Priceline
Kayak
Travelocity
Samsonite
Hotels.com|hotels|hotels com
Vrbo
Orbitz
Princess Cruises|princess|princess cruise
Celebrity Cruises|celebrity|celebrity cruise
Hotwire
Google Flights
Trivago
Tumi
Away
Viking|viking cruises|viking river cruises
American Tourister
Holland America
Costco Travel
AAA|triple a|aaa travel
MSC Cruises|msc
Virgin Voyages|virgin
Skyscanner
CheapOair|cheap o air|cheapoair
Hopper
Capital One Travel|capital one
Chase Travel|chase
Amex Travel|american express travel|amex
Going (Scott's Cheap Flights)|going|scotts cheap flights
Swiss Gear|swissgear|swiss army|victorinox
Vera Bradley
Travelpro
Delsey
Rimowa
Briggs & Riley|briggs and riley
Monos
Beis
Calpak
Osprey
Eagle Creek
Cheapflights
Rick Steves
Expedia Cruises
Kenneth Cole Reaction|kenneth cole
Ricardo|ricardo beverly hills
Rockland
Coolife
Amazon Basics
Turo
Herschel
Kipling
Louis Vuitton
Hartmann
Pelican
Zero Halliburton|halliburton
Globe-Trotter|globe trotter
Cunard
Margaritaville at Sea|margaritaville
Silversea
Seabourn
Regent Seven Seas|regent
Oceania Cruises|oceania
Windstar
Azamara
Costa Cruises|costa
P&O Cruises|p and o|p&o
Hurtigruten
Lindblad Expeditions|lindblad|national geographic expeditions
AmaWaterways|ama waterways
American Cruise Lines
HomeAway
Hotel Tonight|hoteltonight
Couchsurfing
Hostelworld
Agoda
Trip.com|trip com
Momondo
Travelzoo
Viator
GetYourGuide|get your guide
Lonely Planet
Liberty Travel
Thomas Cook
Hipmunk
Uniworld
Avalon Waterways
Tauck
Ponant
Crystal Cruises
Celestyal
Marella
AIDA
TUI
Star Clippers
American Queen
Pullmantur
Explora Journeys
Quark Expeditions|quark
Atlas Ocean Voyages
Fred. Olsen|fred olsen
Kiwi.com|kiwi
eDreams
Lastminute.com|lastminute
Rome2Rio
FlightAware
SeatGuru
The Points Guy
Fodor's|fodors
Frommer's|frommers
Atlas Obscura
Roadtrippers
Hipcamp
Sonder
Vacasa
Rocketmiles
Secret Flying
Apple Vacations
Funjet
CheapTickets
OneTravel
StudentUniverse
STA Travel
Flight Centre
Webjet
MakeMyTrip
Ctrip
Despegar
Omio
Trainline
Wanderu
Rentalcars.com|rentalcars
Bric's|brics
Antler
Skyway
Heys
Lojel
Nomatic
Peak Design
Cotopaxi
Bellroy
Arlo Skye
Carl Friedrik
Horizn Studios
Level8
Lipault
Mandarina Duck
Timbuk2
Thule
Solgaard
Traveler's Choice|travelers choice
Olympia
""", ['Name a cruise line, travel website or luggage brand'], MIX)

simple('atairport', """
Security (TSA)|security|tsa|security line|security check|security checkpoint|go through security|tsa agents|tsa agent
Planes|airplanes|plane|airplane|aircraft|jets
Fly (take off and land)|fly|flying|take off|takeoff|land|landing|catch a flight|flight|travel|board a flight
Baggage claim|baggage carousel|luggage carousel|bag claim|carousel
Luggage|bags|suitcases|suitcase|baggage|carry-on|carry on|bag
Check in|check-in|check in counter|ticket counter|check bags|check a bag|check your bag
Gate|gates|departure gate
Pilots|pilot|flight crew
Flight attendants|flight attendant|stewardess
Boarding pass|ticket|tickets|boarding passes
Wait|waiting|waiting around|sit and wait
Delays|delay|delayed flight|flight delay|delayed
Passport|passport control|passports
Metal detector (body scanner)|metal detector|body scanner|scanner|x-ray|x ray machine
Take off your shoes|shoes|shoes off|take shoes off|belt|take off your belt
Food court|restaurants|food|eat|restaurant|mcdonalds|fast food|chick fil a
Bar|airport bar|drink|have a drink|beer
Starbucks (coffee)|starbucks|coffee|get coffee
Lines|line|long lines|stand in line|queue
Runway|runways|tarmac
Terminal|terminals|concourse
Departure board|flight board|arrivals board|departures board|screens|flight screens|arrivals and departures
Control tower|air traffic control|tower
Boarding|board the plane|board|boarding the plane
Customs|immigration
Gift shop (newsstand)|gift shop|souvenir shop|souvenirs|hudson news|newsstand|magazines|shopping|shop|shops|stores|store
Duty-free shop|duty free|duty-free
Moving walkway|moving sidewalk|people mover|walk|walking
Escalator|escalators|elevator|elevators
Seats at the gate|seats|chairs|seat|chair|gate seats|sit|sit down
Signs|sign|signage|gate signs
Bathrooms|restroom|bathroom|restrooms
Charging station|charge your phone|outlets|phone charger|charging stations
Neck pillow|neck pillows|travel pillow
Taxi (or an Uber)|taxi|taxis|cab|uber|lyft|rideshare
Parking garage|parking|parking lot|long term parking|park
Rental cars|rental car|car rental|rent a car
Shuttle bus|shuttle|shuttles|rental car shuttle|bus
Lounge|airport lounge|sky club|admirals club
Jet bridge|jetway
Curbside drop-off and pickup|drop off|curbside|pick up|pickup|arrivals
Sleep|nap|sleeping|people sleeping
Run to your gate|running|sprint to the gate|run|rush|rushing|panic|stress
Layover|connection|connecting flight
Cancellations|cancelled flight|canceled flight|cancellation
Lost luggage|lost baggage|lost bags
Overhead announcements|announcements|pa announcements|paging
TSA PreCheck|precheck|pre check|clear
Security bins|bins|gray bins|take out your laptop|laptop out
Pat-down|pat down|frisk
Liquids bag|liquids|3-1-1|toss your water bottle|water bottle
Drug-sniffing dogs|k9|police dog|dogs|sniffer dogs|bomb dog|drug dogs|dog
Police|airport police|cops
Gate agent|gate agents|ticket agent
Kiosk|self check-in kiosk|kiosks|check in kiosk
Luggage cart|baggage cart|smarte carte|cart
Wheelchairs|wheelchair
Golf cart (the beeping one)|golf cart|airport cart
Tram|train|airport train|plane train
Crying babies|babies|baby|crying baby
Hugs and goodbyes|reunions|hugs|hugging|goodbyes|say goodbye|people hugging|kiss goodbye|cry|crying|tears
People watching|people watch|people|crowds|travelers
Overpriced food|overpriced|expensive food|expensive water
Cinnabon or Auntie Anne's|cinnabon|auntie annes|pretzel|pretzels
Vending machines|vending machine
Water fountain|water bottle filler|fill water bottle|water
Wi-Fi|wifi
Read a book|read|book
Work on a laptop|work|laptop|laptops
Windows (watch the planes)|windows|watch planes|plane watching|plane spotting|watching planes
Baggage handlers|ground crew|baggage handler
Luggage tags|bag tag|baggage tag
Baggage scale|scale|weigh your bag|overweight bag
Baggage fees|bag fees|baggage fee
Upgrade (or standby)|upgrade|standby|standby list
Overbooked flight|overbooking|bumped|overbooked
Missed flight|miss your flight|miss flight
Priority boarding|first class|boarding groups|zones
Skycap|porter|skycaps
Drivers holding name signs|name signs|chauffeur sign|limo driver|name sign
Soldiers coming home|soldiers|military
Currency exchange|money exchange
ATM
Massage chairs|massage chair
Shoe shine|shoeshine
Global Entry
Chapel|airport chapel
Pet relief area|pet relief
Smoking area|smoking lounge
Kids' play area|play area
Art installations|art
Deicing|de-icing|deicing trucks
Fuel trucks|fuel truck
Hangar|hangars
Windsock
""", ['Name something you see or do at an airport'], MIX)
