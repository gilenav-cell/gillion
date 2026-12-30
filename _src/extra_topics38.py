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
India
Japan
Russia (most of it is in Asia)|russia
Israel
Philippines|the philippines
Iran|persia
Pakistan
Turkey (most of it is in Asia)|turkey|turkiye
North Korea
Singapore
Indonesia
Vietnam
Taiwan
South Korea|korea|republic of korea
Bangladesh
Saudi Arabia
Thailand|siam
Malaysia
Afghanistan
Kazakhstan
Myanmar (Burma)|myanmar|burma
Sri Lanka|ceylon
United Arab Emirates|uae|emirates
Nepal
Iraq
Mongolia
Syria
Palestine
Cyprus
Georgia
Uzbekistan
Cambodia
Armenia
Oman
Lebanon
Kyrgyzstan
Maldives|the maldives
Azerbaijan
Jordan
Bhutan
Laos
Yemen
Qatar
Kuwait
Bahrain
Turkmenistan
Brunei
East Timor (Timor-Leste)|east timor|timor leste|timor-leste
Tajikistan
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
Eric Clapton|clapton
Ringo Starr|ringo
Prince
Jimi Hendrix|hendrix
Dave Grohl|grohl
Phil Collins
Travis Barker
George Harrison
Paul McCartney
John Lennon
Elvis Presley|elvis
Kurt Cobain|cobain
Taylor Swift
Jimmy Page
Bob Dylan|dylan
Keith Richards
Slash
Johnny Cash
Eddie Van Halen|van halen
Willie Nelson
Ed Sheeran
Bruce Springsteen|springsteen
Brian May
Paul Simon
Neil Young
Tommy Lee
Tom Petty
John Bonham|bonham|bonzo
Lenny Kravitz
Bob Marley
John Mayer
Carlos Santana|santana
Joe Walsh
Jack White
Chuck Berry
Keith Moon
Keith Urban
Stevie Ray Vaughan|srv|stevie ray vaughn
Buddy Holly
Lindsey Buckingham
Angus Young
Chad Smith
David Gilmour|gilmour
Don Henley
Karen Carpenter
Lars Ulrich
Jeff Beck
James Hetfield|hetfield
Neil Peart|peart
Joan Jett
Tom Morello|morello
Pete Townshend|townshend|pete townsend
Chris Stapleton
Taylor Hawkins
Mick Fleetwood
Billie Joe Armstrong|billie joe
Brad Paisley
Jerry Garcia
Joni Mitchell
Ronnie Wood|ron wood
Mark Knopfler|knopfler
Vince Gill
Richie Sambora|sambora
B.B. King|bb king|b b king
Roger Taylor (Queen)|roger taylor
Meg White
John Fogerty|fogerty
Glen Campbell
Dave Matthews
Kirk Hammett
Charlie Watts
Ace Frehley
Paul Stanley
Anderson .Paak|anderson paak|paak
John Frusciante|frusciante
The Edge|edge
Dimebag Darrell|dimebag
St. Vincent|st vincent|annie clark
Stewart Copeland
Nancy Wilson (Heart)|nancy wilson
Tom DeLonge|delonge
Noel Gallagher
Dave Navarro|navarro
Brian Jones
Peter Frampton|frampton
Duane Allman
Sheila E.|sheila e
Robert Johnson
Tony Iommi|iommi
Pete Best
Glenn Frey|frey
Johnny Marr
Buddy Guy
Levon Helm
Ted Nugent|nugent
Ginger Baker
Bonnie Raitt
Billy Gibbons
Ritchie Blackmore
Joey Jordison
Alex Van Halen
Questlove|quest love
Joe Bonamassa|bonamassa
Peter Green
Peter Criss
Nick Mason
Nile Rodgers
Zakk Wylde
Steve Vai
Randy Rhoads
Robert Smith
Jerry Reed
Josh Homme|homme
Billy Corgan|corgan
Joe Perry
Don Felder|felder
Marc Bolan|bolan
Matt Bellamy|bellamy
Alex Lifeson|lifeson
Robert Fripp|fripp
Buddy Rich
Roy Clark
Steve Lukather|lukather|luke
Muddy Waters
Stephen Stills|stills
George Benson
Steven Adler
Mick Taylor
Les Paul
Yngwie Malmsteen|yngwie
Rory Gallagher|gallagher
Rick Allen (Def Leppard)|rick allen
Dexter Holland|noodles
Robbie Robertson|robertson
Pat Smear|smear
Danny Carey
Joe Strummer|strummer
Hillel Slovak|slovak
Mike Portnoy
Joe Satriani|satriani
Dave Mustaine|mustaine
Tre Cool
Jerry Cantrell|cantrell
Max Weinberg
Ray Davies|davies
Paul Weller|weller
Django Reinhardt|django
Neal Schon|schon
Derek Trucks|trucks
John Williams
Bo Diddley
George Thorogood|thorogood
Johnny Ramone|ramone
Rivers Cuomo|cuomo
Pat Metheny
Sister Rosetta Tharpe|rosetta tharpe
Chet Atkins
Howlin' Wolf|howlin wolf
Mick Ronson|ronson
Andy Summers|summers
James Iha|iha
Allen Collins
Bernard Sumner|sumner
Larry Mullen Jr.|larry mullen jr|larry mullen
Mick Jones
Ry Cooder|cooder
Mick Mars|mars
Gary Rossington|rossington
Wes Borland|borland
Gary Moore
Jonny Greenwood|greenwood
Johnny Winter|winter
Dickey Betts|betts
Bill Ward
Mike Rutherford
Daron Malakian|malakian
John Lee Hooker|hooker
Gene Krupa
Buckethead
Billy Strings|strings
Steve Jones
Roger Mcguinn|mcguinn
Steve Howe|howe
Mike Campbell|campbell
Steve Hackett|hackett
Tom Scholz|scholz
Nuno Bettencourt|bettencourt|nuno
Shawn Mendes
Izzy Stradlin|izzy
Dave Davies
Malcolm Young
John 5|john five
Benji Madden
Eric Johnson
Link Wray
H.E.R.|her
Mike McCready|mccready
Stone Gossard|gossard
Lou Reed|reed
Warren Haynes|haynes
Dick Dale
Scott Ian|ian
Gary Clark Jr.|gary clark jr|gary clark
Thurston Moore
John Denver
Phil Rudd|rudd
Albert King
Kim Thayil|thayil
Frank Zappa|zappa
Ed O'Brien|ed obrien
Tim Henson|henson
Duane Eddy
Cat Stevens|yusuf islam
Chuck Schuldiner|schuldiner
Syd Barrett
Roy Orbison|orbison
Waylon Jennings|waylon
James Taylor
Brad Delson|delson
Jeff Hanneman|hanneman
Tracy Chapman
Graham Coxon|coxon
Animal (the Muppet)|animal
Adam Jones
Josh Klinghoffer|klinghoffer
Marcus King
Peter Buck|buck
Munky|james shaffer
Rick Nielsen|nielsen
Carrie Brownstein|brownstein
Jim Croce|croce
Lita Ford|ford
Allan Holdsworth|holdsworth
Synyster Gates|gates
Kurt Vile|vile
Adrian Smith
Wes Montgomery
Susan Tedeschi|tedeschi
Jesse Johnson
Nick Drake
Dave Murray
Kerry King
Dan Auerbach|auerbach
Michael Schenker|schenker
Orianthi
David Crosby|crosby
Rick Springfield
Dennis Wilson
Alex Turner
Stevie Young
Curtis Mayfield|mayfield
Marty Friedman|friedman
Vivian Campbell
Stephen Carpenter
Marty Stuart|stuart
Bob Weir|weir
Freddie King
Jack Johnson
Zac Brown
Adam Granduciel|granduciel
Janick Gers|gers
Mark Tremonti|tremonti
Hozier
John McLaughlin|mclaughlin
Rudolf Schenker
Steve Clark
J Mascis|mascis
Merle Haggard|haggard
Nick Valensi|valensi
Brad Whitford|whitford
Jose Feliciano|josé feliciano|feliciano
Brent Hinds|hinds
Ike Turner
Steve Smith
Alexi Laiho|laiho
John Sykes|sykes
Wolfgang Van Halen|wolfgang
Deryck Whibley|whibley
Steve Cropper|cropper
Jake E. Lee|jake e lee
Walter Becker
Jeff Porcaro|porcaro
Greg Ginn|ginn
Molly Tuttle|tuttle
Mark Holcomb
T-Bone Walker|t bone walker
Andres Segovia|segovia
Robby Krieger|krieger
Brittany Howard|howard
Melissa Etheridge|etheridge
Carter Beauford
Sturgill Simpson|sturgill
Jason Becker|becker
Ani DiFranco|difranco
Kevin Shields|shields
Micky Dolenz|dolenz
Albert Hammond Jr.|albert hammond jr
Paul Gilbert
Richard Fortus|fortus
C.C. DeVille|cc deville|deville
Rick Derringer|derringer
Adrian Belew|belew
John Petrucci|petrucci
Patrick Stump|stump
Bernie Leadon|leadon
Scotty Moore
Phil Collen|collen
Ben Harper
Uli Jon Roth|roth
Frank Iero|iero
Robin Trower|trower
Dean DeLeo|deleo
Josh Freese|freese
Lightnin' Hopkins|lightnin hopkins
Albert Collins|collins
Glenn Tipton|tipton
Mike Oldfield|oldfield
Elmore James
Jeff Tweedy|tweedy
Jason Mraz|mraz
Jeff "Skunk" Baxter|jeff skunk baxter|skunk baxter|jeff baxter
Al Di Meola|di meola
Zacky Vengeance
K.K. Downing|kk downing|downing
Ray Toro|toro
Charlie Christian|christian
Guthrie Govan|govan
Gary Holt|holt
Francis Rossi|rossi
Courtney Barnett|barnett
Trey Anastasio|anastasio|trey
Jason Isbell|isbell
DJ Ashba|ashba
Johnny Thunders|thunders
Chris Shiflett|shiflett
Steve Marriott|marriott
Albert Lee
Rick Parfitt|parfitt
George Lynch|lynch
Head|brian welch
Steve Stevens
Jorma Kaukonen|kaukonen
Larry Carlton|carlton
Frank Beard|beard
Vinnie Vincent
Ricky Skaggs|skaggs
Tommy Emmanuel|emmanuel
Joey Santiago|santiago
Vinnie Paul
Zak Starkey|starkey
Matthias Jabs|jabs
Ian Paice|paice
Fab Moretti|fabrizio moretti|moretti
Justin Hayward
Paco de Lucia|paco de lucía|de lucia
Billy Martin
Nita Strauss|strauss
Tim Armstrong
Wendy Melvoin|wendy
Doc Watson
Kenny Wayne Shepherd|shepherd
East Bay Ray
Carl Palmer|palmer
John Dolmayan|dolmayan
Chris Slade
Mikael Akerfeldt|åkerfeldt|akerfeldt
Eddie Cochran|cochran
Matt Cameron|cameron
Leslie West|west
Lzzy Hale|lizzy hale
Lee Ranaldo|ranaldo
Jonny Lang|lang
Steve Gaines
John Scofield|scofield
Peter Tosh|tosh
Bill Bruford|bruford
Samantha Fish|fish
Dave Lombardo|lombardo
Cozy Powell
Bob Mould|mould
Nicko McBrain|mcbrain
Jim Root|root
Mike Einziger|einziger
Brian Setzer|setzer
James Burton|burton
Tosin Abasi|abasi
Eloy Casagrande|casagrande
Richard Thompson
Fred "Sonic" Smith|fred sonic smith
Isaac Brock|brock
Jimmy Chamberlin|chamberlin
Alex Skolnick|skolnick
Jennifer Batten|batten
Jay Weinberg
Reb Beach
Carl Perkins
Gilby Clarke
Mitch Mitchell
Brian Robertson
Stephen Malkmus|malkmus
Mick Thomson
Scott Gorham|gorham
Billy Zoom
Carmine Appice|appice
Tommy Ramone
John Fahey|fahey
Marky Ramone
Dave Keuning|keuning
Rodrigo y Gabriela|rodrigo and gabriela
Clem Burke|burke
Tom Verlaine|verlaine
Cory Wong|wong
Joe Pass|pass
Brad Wilk|wilk
Warren DeMartini|demartini
Tommy Bolin|bolin
Robben Ford
Kelley Deal
Gus G
Dan Spitz
Paul Kossoff|kossoff
Lee Ritenour|ritenour
Elliot Easton|easton
Steve Gadd|gadd
Kenny Burrell|burrell
Taj Mahal
Jim Keltner|keltner
John Norum|norum
Alvin Lee
Mike Ness
Misha Mansoor|mansoor
Merle Travis|travis
Vito Bratta|bratta
Matt Skiba|skiba
Steve Morse
Mike Stern|stern
Ernie Isley|isley
Eddie Hazel|hazel
Eric Bell
Sully Erna|erna
Bill Frisell|frisell
Ronnie Montrose|montrose
Hank Marvin
Eric Carr
Adrian Vandenberg
Eric Gales|gales
Shawn Lane|lane
Michael Amott|amott
Paul Westerberg|westerberg
Plini
Ed King
Tom Johnston
Randy California
Matt Sorum|sorum
Simon Kirke|kirke
Sterling Morrison
Tony Rice
Bumblefoot|ron thal
Patrick Carney|carney
Leo Kottke|kottke
Grant Green
Elizabeth Cotten|cotten
Artimus Pyle|pyle
Mike Bloomfield|bloomfield
Christone "Kingfish" Ingram|kingfish
Vernon Reid|reid
Yvette Young
Andy Timmons|timmons
John Squire
Kee Marcello
Brian Bell
Matt Heafy|heafy
Stanley Jordan
Kenney Jones
Alan White
Richie Kotzen|kotzen
Billy Cobham|cobham
Greg Howe
Rich Robinson
Hal Blaine|blaine
Jim Hall
Bill Kelliher|kelliher
Peter Erskine|erskine
Billy Duffy
Bill Kreutzmann|kreutzmann
Tommy Aldridge|aldridge
Vinny Appice
Mikkey Dee|dee
Herman Li
Jim James
Stephen Morris
Ali Farka Toure|ali farka touré|toure
Steve Wariner|wariner
Keith Levene|levene
Michael Hedges|hedges
Daniel Ash
Mateus Asato|asato
Pat Travers|travers
Julian Bream|bream
Budgie
Daniel Kessler|kessler
John McGeoch|mcgeoch
Eric Singer
Butch Trucks
Mdou Moctar|moctar
Keb' Mo'|keb mo
Tom Misch|misch
Gene Hoglan|hoglan
Doug Clifford|cosmo clifford
Jonny Buckland|buckland
Mickey Hart
Vinnie Colaiuta|colaiuta
Kerry Livgren|livgren
Memphis Minnie
Christopher Parkening|parkening
Richard Lloyd
Joe Trohman|trohman
Wayne Kramer|kramer
Andy McKee|mckee
Tony Williams
Bryan Sutton|sutton
Buddy Miles|miles
Bert Jansch|jansch
Mick Box
Charlie Benante|benante
Mick Ralphs|ralphs
Brent Mason|mason
Maybelle Carter|mother maybelle carter|mother maybelle
Bernard Purdie|purdie|pretty purdie
Max Roach|roach
Julian Lage
Al McKay
Topper Headon|headon
Art Blakey|blakey
Robert Cray|cray
Frank Marino|marino
Steve Jordan
Clive Burr
Paul Cook
Ron Asheton|asheton
Ty Segall|segall
Abe Cunningham
Hunter Hayes
Kaki King
Phil "Philthy Animal" Taylor|philthy animal taylor
Jason White
Nels Cline|cline
Dominic Howard
Kenny Aronoff|aronoff
Dave Abbruzzese
Martin Barre
Geordie Walker
John Cipollina|cipollina
King Sunny Ade|adé|ade
Bun E. Carlos|bun e carlos
Jaimoe
Tyler Bryant
Mike Joyce
Andy Gill
Bob Stinson|stinson
Cornell Dupree
Catfish Collins
Matt Helders|helders
Robert Quine|quine
Cesar Rosas|david hidalgo|hidalgo
Nick Zinner|zinner
Jimmy Nolen|nolen
Bombino
Liberty DeVitto|devitto
Will Sergeant
Elvin Jones
Mike Mangini|mangini
Joey Kramer
Doug Martsch|martsch
Rikki Rockett
Dennis Chambers
James Williamson
Omar Hakim|hakim
Phil Selway|selway
Tico Torres|torres
Clint Lowery|lowery
Tom Dumont|dumont
Al Jackson Jr.|al jackson
Dan Donegan|donegan
Jack DeJohnette|dejohnette
Ira Kaplan|kaplan
Scott Travis
Ronnie Vannucci|vannucci
Mick Avory
Will Champion|champion
Tony Rombola
Louie Bellson|bellson
Jerry Horton
Jamie Cook
Rat Scabies
Dave Weckl|weckl
Reni
Mark Morton
Clyde Stubblefield|stubblefield
Earl Palmer
Philly Joe Jones
Benny Benjamin
Stan Lynch
Jabo Starks
Don Rich
Jon Fishman|fishman
Janet Weiss|weiss
Frank Ferrer
Dino Danelli
Barney Kessel|kessel
Earl Klugh|klugh
Otis Rush
Hubert Sumlin|sumlin
Herb Ellis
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
Superbad
Mean Girls
Tropic Thunder
The Hangover|hangover
Napoleon Dynamite
Bridesmaids
Scary Movie
Borat
Legally Blonde
Meet the Parents
The Devil Wears Prada|devil wears prada
White Chicks
Juno
Ted
The Princess Diaries|princess diaries
Zoolander
Old School
The 40-Year-Old Virgin|40 year old virgin|forty year old virgin
21 Jump Street
School of Rock
Night at the Museum
Deadpool
Knocked Up
We're the Millers|were the millers
Scary Movie 2
Step Brothers|stepbrothers
Little Miss Sunshine
Meet the Fockers
Hot Fuzz
Grown Ups
Talladega Nights|talladega nights the ballad of ricky bobby|ricky bobby
Shaun of the Dead
Pitch Perfect
Click
Anchorman|anchorman the legend of ron burgundy
Little Fockers
The Other Guys|other guys
Wedding Crashers|wedding
22 Jump Street
EuroTrip|euro trip
Dodgeball|dodgeball a true underdog story
Elf
Forgetting Sarah Marshall
Easy A
Austin Powers in Goldmember|goldmember|austin powers
Bring It On
Zombieland
Idiocracy
This Is the End
Nacho Libre
Norbit
Booksmart
Game Night
Scott Pilgrim vs. the World|scott pilgrim|scott pilgrim vs the world
Miss Congeniality
Bruce Almighty
Spy
Scary Movie 3
Not Another Teen Movie
Freaky Friday
Horrible Bosses
Super Troopers
Kick-Ass|kick ass|kickass
The Longest Yard|longest yard
The Grand Budapest Hotel|grand budapest hotel
Jojo Rabbit
O Brother, Where Art Thou?|o brother where art thou
The Dictator|dictator
Scary Movie 4
You Don't Mess with the Zohan|you dont mess with the zohan|zohan|dont mess with the zohan
The Nice Guys|nice guys
Road Trip
The Hangover Part II|hangover 2|hangover part 2|the hangover 2
Harold & Kumar Go to White Castle|harold and kumar|harold & kumar|white castle|harold and kumar go to white castle
Pineapple Express
Waiting...|waiting
Burn After Reading
Neighbors
She's the Man|shes the man
Shallow Hal
Get Him to the Greek
Snatch
Rush Hour 2
Yes Man
The Royal Tenenbaums|royal tenenbaums
Due Date
The Heat
Tag
The Interview
Dude, Where's My Car?|dude wheres my car
The Disaster Artist|disaster artist
Central Intelligence
Grown Ups 2
Trainwreck
Cheaper by the Dozen
This Is 40|this is forty
Johnny English
The Girl Next Door|girl next door
Walk Hard: The Dewey Cox Story|walk hard
Anchorman 2|anchorman 2: the legend continues
Evan Almighty
Bad Moms
The House Bunny|house bunny
John Tucker Must Die
Team America: World Police|team america|team america world police
Zombieland: Double Tap|zombieland 2
Daddy Day Care
I Love You, Man|i love you man
Me, Myself & Irene|me myself and irene|me myself & irene
The Hangover Part III|hangover 3
Jackass: The Movie|jackass|jackass the movie
Scary Movie 5
Hot Tub Time Machine
Mr. Deeds|mr deeds
Bruno
American Pie 2|american pie
Van Wilder|national lampoons van wilder
American Reunion
Hot Rod
Kung Pow: Enter the Fist|kung pow
Bad Teacher
Role Models
Blades of Glory
The Whole Nine Yards|whole nine yards
Daddy's Home|daddys home
Rat Race
Hall Pass
The Change-Up|change up|the change up
Keanu
Best in Show
Accepted
The Internship|internship
The Hot Chick|hot chick
Date Night
The Pacifier|pacifier
The Campaign
Blockers
Paul Blart: Mall Cop|paul blart|mall cop|paul blart mall cop
Freddy Got Fingered
In Bruges
Pitch Perfect 2
Bad Santa
Dinner for Schmucks
Joe Dirt
Identity Thief
Wild Hogs
Kiss Kiss Bang Bang
Starsky & Hutch|starsky and hutch
Grandma's Boy|grandmas boy
Big Momma's House|big mommas house
Anger Management
Fun with Dick and Jane
Pitch Perfect 3
Wet Hot American Summer
Girls Trip
MacGruber
Popstar: Never Stop Never Stopping|popstar
Sex Drive
Good Boys
Movie 43
Bedazzled
Along Came Polly
Knives Out
Jumanji: Welcome to the Jungle|jumanji welcome to the jungle
The World's End|worlds end
Nutty Professor II: The Klumps|the klumps
Diary of a Mad Black Woman
Get Smart
Seven Psychopaths
Zoolander 2
RV
Jumanji: The Next Level|jumanji the next level
Super Troopers 2
Funny People
Madea's Family Reunion|madea|madeas family reunion
Moonrise Kingdom
Big Fat Liar
Couples Retreat
Semi-Pro|semi pro
Sisters
Tenacious D in The Pick of Destiny|tenacious d|pick of destiny
Superhero Movie
The Heartbreak Kid|heartbreak kid
Stuck on You
Shanghai Noon
Neighbors 2: Sorority Rising|neighbors 2
The Pink Panther|pink panther
The Ladykillers|ladykillers
Beerfest
Kangaroo Jack
Ride Along
Ted 2
Jay and Silent Bob Strike Back
Dirty Grandpa
Without a Paddle
Horrible Bosses 2
Sausage Party
What We Do in the Shadows
The Death of Stalin|death of stalin
Why Did I Get Married?|why did i get married
The Master of Disguise|master of disguise
Zack and Miri Make a Porno|zack and miri
Soul Plane
Epic Movie
Saving Silverman
Friday After Next
Employee of the Month
Land of the Lost
Baby Mama
Are We There Yet?|are we there yet
The Watch
American Wedding
Baywatch
Adventureland
The Benchwarmers|benchwarmers
Be Cool
Next Friday
The Ringer|ringer
Sorry to Bother You
Thank You for Smoking
Barbershop
Orange County
3 Idiots|three idiots
Cheaper by the Dozen 2
Four Lions
Balls of Fury
Pootie Tang
Little Man
Good Luck Chuck
Kung Fu Hustle
A Million Ways to Die in the West|million ways to die in the west
Mr. Bean's Holiday|mr beans holiday
St Trinian's|st. trinian's
How High
Death at a Funeral
Clerks II|clerks 2
Tower Heist
Like Mike
Hail, Caesar!|hail caesar
Logan Lucky
Tucker & Dale vs. Evil|tucker and dale vs evil
Why Did I Get Married Too?
Jackass Number Two|jackass 2
Instant Family
Hunt for the Wilderpeople
Disaster Movie
Holmes & Watson|holmes and watson
PK
Your Highness
Mike and Dave Need Wedding Dates|mike and dave
Ali G Indahouse
The Three Stooges|three stooges
A Mighty Wind|mighty wind
30 Minutes or Less
Jackass 3D
Fat Albert
Bewitched
Dumb and Dumber To
Sex Tape
Let's Be Cops|lets be cops
Jumping the Broom
Entourage
Black Dynamite
The Invention of Lying|invention of lying
You, Me and Dupree|you me and dupree
Four Christmases
Harold & Kumar Escape from Guantanamo Bay|harold and kumar 2
Guess Who
The New Guy|new guy
Project X
Rough Night
Year One
Why Him?|why him
Yours, Mine & Ours|yours mine and ours
Zookeeper
Meet the Spartans
Grimsby|the brothers grimsby
Vacation
Dumb and Dumberer: When Harry Met Lloyd|dumb and dumberer
Keeping the Faith
Fred Claus
Malibu's Most Wanted|malibus most wanted
Miss March
Undercover Brother
I Now Pronounce You Chuck & Larry|chuck and larry
Office Christmas Party
Shaolin Soccer
The Ridiculous 6|ridiculous 6
About a Boy
The Animal|animal
The to Do List|the to-do list
Bad Grandpa|jackass presents: bad grandpa
Our Idiot Brother
Bringing Down the House
Daddy's Home 2
Get Hard
Christmas with the Kranks
The Hustle|hustle
Beauty Shop
The Sitter|sitter
Let's Go to Prison|lets go to prison
Kicking & Screaming|kicking and screaming
National Security
Date Movie
Paul Blart: Mall Cop 2
Club Dread
Deuce Bigalow: European Gigolo
The Love Guru|love guru
Drillbit Taylor
Dickie Roberts: Former Child Star|dickie roberts
Juwanna Mann
Wanderlust
Dolemite Is My Name
21 and Over|21 & over
Old Dogs
Vampires Suck
Head of State
Munna Bhai M.B.B.S.|munna bhai mbbs
Pixels
Johnny English Strikes Again
Envy
Hera Pheri
Out Cold
Tomcats
Barbershop 2: Back in Business|barbershop 2
The Incredible Burt Wonderstone|incredible burt wonderstone
Madea Goes to Jail
Johnny English Reborn
The Dilemma|dilemma
Duplex
Slackers
What Men Want
School for Scoundrels
Observe and Report
Sorority Boys
Jack and Jill
Madea's Big Happy Family
World's Greatest Dad|worlds greatest dad
Extract
The Spy Who Dumped Me|spy who dumped me
Meet Dave
The Happytime Murders|happytime murders
Big Momma's House 2
Just Married
Johnson Family Vacation
Good Bye, Lenin!|good bye lenin
Dope
A Guy Thing
The Boat That Rocked|pirate radio
Rebound
Hot Tub Time Machine 2
Who's Your Caddy?|whos your caddy
Be Kind Rewind
A Haunted House|haunted house
Delivery Man
Are We Done Yet?|are we done yet
In the Loop
The Wedding Ringer|wedding ringer
The Little Hours|little hours
Surviving Christmas
The Inbetweeners Movie|inbetweeners movie
The Honeymooners|honeymooners
Jay and Silent Bob Reboot
Dance Flick
Here Comes the Boom
The Do-Over|the do over
Daddy Day Camp
A Very Harold & Kumar 3D Christmas|a very harold and kumar christmas
Soul Men
Tammy
My Baby's Daddy
Welcome Home Roscoe Jenkins
Boo! A Madea Halloween|boo a madea halloween
Grudge Match
Walk of Shame
The Man|man
Fist Fight
Fired Up!|fired up
Strange Wilderness
A Bad Moms Christmas|bad moms christmas
Last Vegas
First Sunday
King's Ransom
License to Wed
Ride Along 2
Away We Go
Reno 911!: Miami|reno 911 miami
CHiPs|chips
Kinky Boots
The Comebacks|comebacks
They Came Together
Big Mommas: Like Father, Like Son
Extreme Job
A Haunted House 2
The Goods: Live Hard, Sell Hard|the goods
Hamlet 2
The Guilt Trip|guilt trip
College
Lottery Ticket
Barbershop: The Next Cut
Cedar Rapids
Bad Words
Paul
Parental Guidance
Our Family Wedding
Cyrus
Little
Top Five
Casa de Mi Padre
Cop Out
Between Two Ferns: the Movie|between two ferns
Stuber
50/50
Calendar Girls
Run Fatboy Run
That's My Boy|thats my boy
Uncle Drew
Tyler Perry's A Madea Family Funeral|a madea family funeral
Instructions Not Included
Toni Erdmann
Hot Pursuit
Kevin & Perry Go Large|kevin and perry go large
The Boss|boss
The Night Before|night before
Masterminds
Unfinished Business
Ghostbusters 2016|ghostbusters: answer the call
War Dogs
Night School
Welcome to the Sticks
The House|house
Life of the Party
Alan Partridge: Alpha Papa|alpha papa
Snatched
In a World...|in a world
OSS 117: Cairo, Nest of Spies|oss 117
The Trip|trip
Cuban Fury
Nosotros los Nobles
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
