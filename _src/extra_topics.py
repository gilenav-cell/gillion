GROUP = {'country': 'world', 'capital': 'world', 'state': 'usa', 'statecap': 'usa'}
KGROUP = {}
# Stage 2 content: new one-off topics, new Closest families, and a variety-first scheduler.
NEW_START = len(PROMPTS)

simple('hp', """
Harry Potter|harry
Hermione Granger|hermione|granger
Ron Weasley|ron
Albus Dumbledore|dumbledore|albus
Lord Voldemort|voldemort|tom riddle
Severus Snape|snape
Rubeus Hagrid|hagrid
Draco Malfoy|draco|malfoy
Sirius Black|sirius|black
Dobby
Ginny Weasley|ginny
Neville Longbottom|neville|longbottom
Luna Lovegood|luna|lovegood
Minerva McGonagall|mcgonagall
Fred Weasley|fred
George Weasley|george
Hedwig
Bellatrix Lestrange|bellatrix|lestrange
Remus Lupin|lupin
Dolores Umbridge|umbridge
Cedric Diggory|cedric|diggory
Lucius Malfoy|lucius
Molly Weasley|molly
Mad-Eye Moody|moody|alastor moody|mad eye
Peter Pettigrew|pettigrew|wormtail
Gilderoy Lockhart|lockhart
Dudley Dursley|dudley
Vernon Dursley|vernon
Petunia Dursley|petunia
Cho Chang|cho
Nymphadora Tonks|tonks
Argus Filch|filch
Moaning Myrtle|myrtle
Kreacher
Fleur Delacour|fleur|delacour
Viktor Krum|krum
Seamus Finnigan|seamus
Arthur Weasley
Percy Weasley|percy
Horace Slughorn|slughorn
Sybill Trelawney|trelawney
Quirinus Quirrell|quirrell|professor quirrell
Nearly Headless Nick
Buckbeak
Crookshanks
Fawkes
Lily Potter|lily
James Potter|james
Oliver Wood
Vincent Crabbe|crabbe
Gregory Goyle|goyle
Professor Flitwick|flitwick|filius flitwick
Professor Sprout|sprout|pomona sprout
Madam Pomfrey|pomfrey|poppy pomfrey
Barty Crouch Jr.|barty crouch|crouch
Kingsley Shacklebolt|kingsley
Lee Jordan
Colin Creevey|colin|creevey
Parvati Patil|parvati
Padma Patil|padma
Pansy Parkinson|pansy
Katie Bell
Angelina Johnson|angelina
Peeves
The Fat Lady|fat lady
The Sorting Hat|sorting hat
Scabbers
Fang
Fluffy
Norbert|norberta
Mrs. Norris
Grawp
Firenze
Winky
Ollivander|garrick ollivander
Gellert Grindelwald|grindelwald
Aberforth Dumbledore|aberforth
Xenophilius Lovegood|xenophilius
Madame Maxime|maxime
Igor Karkaroff|karkaroff
Fenrir Greyback|greyback
Madam Hooch|hooch
Aunt Marge|marge
Mundungus Fletcher|mundungus
Rufus Scrimgeour|scrimgeour
Nicolas Flamel|flamel
The Basilisk|basilisk
Dementors|dementor
Errol
Pigwidgeon
Trevor
Teddy Lupin
Albus Severus Potter|albus potter|albus severus
Scorpius Malfoy|scorpius
Newt Scamander|newt
Godric Gryffindor|godric
Salazar Slytherin|salazar
Rowena Ravenclaw|rowena
Helga Hufflepuff|helga
Cornelius Fudge|fudge
Rita Skeeter
Narcissa Malfoy|narcissa
Dean Thomas
Lavender Brown
Bill Weasley
Charlie Weasley
Griphook
Aragog
Nagini
Dennis Creevey
Alicia Spinnet
Ernie Macmillan
Hannah Abbott
Susan Bones|bones
Justin Finch-Fletchley
Zacharias Smith
Cormac McLaggen|mclaggen
Romilda Vane
Marcus Flint
Blaise Zabini|zabini
Millicent Bulstrode
Theodore Nott
Marietta Edgecombe
Roger Davies
Penelope Clearwater
Madam Pince
Professor Binns|binns
Professor Sinistra
Professor Vector
Professor Grubbly-Plank|grubbly plank
Bane
Sir Cadogan
The Bloody Baron|bloody baron
The Grey Lady|helena ravenclaw|grey lady
The Fat Friar|fat friar
Hokey
Bogrod
Barty Crouch Sr.
Ludo Bagman
Gabrielle Delacour
Pius Thicknesse
Amelia Bones
Ariana Dumbledore
Bathilda Bagshot
Madam Rosmerta|rosmerta
Stan Shunpike
Ernie Prang
Dedalus Diggle
Elphias Doge
Arabella Figg|mrs figg
Piers Polkiss
Antonin Dolohov|dolohov
Yaxley
Walden Macnair|macnair
Rodolphus Lestrange
Regulus Black|regulus
Walburga Black
Phineas Nigellus Black|phineas nigellus
Andromeda Tonks
Ted Tonks
James Sirius Potter
Lily Luna Potter
Rose Granger-Weasley
Astoria Greengrass
Merope Gaunt
Marvolo Gaunt
Morfin Gaunt|morfin
Frank Bryce
Bertha Jorkins
Amos Diggory
Frank Longbottom
Alice Longbottom
Augusta Longbottom|nevilles grandmother
Travers
Alecto Carrow
Amycus Carrow
Thorfinn Rowle
Scabior
Mr. Borgin|borgin
Madam Malkin
Florean Fortescue
Griselda Marchbanks
Charity Burbage
Hepzibah Smith
Bob Ogden
Mafalda Hopkirk
Reg Cattermole
Albert Runcorn
Professor Kettleburn
""", ['Name a character from Harry Potter'], POP)
simple('marvel', """
Spider-Man|spiderman|peter parker|spider
Iron Man|ironman|tony stark|stark
Captain America|steve rogers|america
Thor
Hulk|incredible hulk|bruce banner
Black Widow|natasha romanoff
Black Panther|tchalla
Wolverine|logan
Deadpool
Doctor Strange|dr strange|doctor
Hawkeye|clint barton
Ant-Man|antman|scott lang
Captain Marvel|carol danvers
Scarlet Witch|wanda|wanda maximoff
Vision
Star-Lord|starlord|peter quill|star
Groot
Rocket Raccoon|rocket
Gamora
Drax
Falcon|sam wilson
Winter Soldier|bucky|bucky barnes
War Machine|rhodey
Wasp
Storm
Cyclops
Professor X|professor xavier|charles xavier
Jean Grey|phoenix
Daredevil
Venom
Punisher
Shang-Chi|shang chi
Nick Fury|fury
Mantis
Nebula
Rogue
Gambit
Beast
Nightcrawler
Iceman
Silver Surfer
Mr. Fantastic|mister fantastic|reed richards
Invisible Woman|sue storm
Human Torch|johnny storm
The Thing|ben grimm
Moon Knight
She-Hulk|she hulk
Ms. Marvel|kamala khan
Blade
Ghost Rider
Miles Morales
Shuri
Wong
Colossus
Kate Bishop
Yelena Belova|yelena
Spider-Gwen|ghost-spider|ghost spider|gwen stacy|spider gwen
Baymax
Howard the Duck
Elektra
Cable
Jubilee
Kitty Pryde|shadowcat
Namor
Adam Warlock
Yondu
Korg
Heimdall
Agent Coulson|phil coulson|coulson
Peggy Carter|agent carter|captain carter
Monica Rambeau|photon|spectrum
America Chavez
Ironheart|riri williams
Sentry
Red Guardian
Cosmo the Spacedog|cosmo
Kraglin
X-23|laura kinney
Spider-Woman|jessica drew
Black Cat
Squirrel Girl
Angel|archangel
Psylocke
Emma Frost
Domino
Negasonic Teenage Warhead|negasonic
Spider-Man Noir
Luke Cage
Jessica Jones
Iron Fist
Quicksilver
Okoye
Valkyrie
Bishop
Havok
Polaris
Banshee
Dazzler
Magik
Cannonball
Sunspot
Wolfsbane
Mirage|dani moonstar
Yukio
Hercules
Black Bolt
Medusa
Crystal
Lockjaw
Nova
Wonder Man|simon williams
Tigra
Mockingbird
Spider-Man 2099|miguel ohara
Spider-Ham
Human Torch (android)|jim hammond
Silk
Cloak and Dagger
Man-Thing
Echo
Maria Hill
Quake|daisy johnson
Wiccan
Hulkling
Patriot
Cassie Lang|stature
Sersi
Ikaris
Thena
Kingo
Makkari
Druig
Gilgamesh
Phastos
Sprite
Ajak
Miek
Lady Sif|sif
Beta Ray Bill
Jane Foster|mighty thor|thor (jane foster)
The Watcher|uatu
US Agent|john walker
Werewolf by Night
Blue Marvel
Captain Britain
Nighthawk
Quasar
Darkhawk
Sleepwalker
Moon Girl
Devil Dinosaur
Starfox|star fox|eros
Pip the Troll
H.E.R.B.I.E.|herbie
Franklin Richards
Ka-Zar
Longshot
Forge
Sunfire
Thunderbird
Warpath
Shatterstar
Rictor
Multiple Man
Strong Guy
Northstar
Aurora
Sasquatch
Puck
Guardian|vindicator
Karnak
Gorgon
Triton
Moondragon
Phyla-Vell
Peni Parker
Silver Sable
White Tiger
Speed|tommy shepherd
Nakia
M'Baku
Sharon Carter|agent 13
Black Knight|dane whitman
Doctor Voodoo|brother voodoo
Clea
Elsa Bloodstone
Hellcat|patsy walker
Morph
Blink
Pixie
Fantomex
Hope Summers
Rachel Summers
Lockheed
Doop
Hyperion
Union Jack
Spitfire
Speedball
Night Thrasher
Firestar
Justice
Namorita
Penance
Thunderstrike
Battlestar
D-Man|demolition man
Jack of Hearts
Stingray
Living Lightning
Rocket Racer
Prowler|hobie brown
Spider-Punk
Toxin
Anti-Venom
Agent Venom|flash thompson
Scarlet Spider|ben reilly|kaine
Amadeus Cho|brawn|totally awesome hulk
Red Hulk|thunderbolt ross
Skaar
A-Bomb|rick jones
Doc Samson
Shanna|shanna the she-devil
Zabu
Killraven
Deathlok
Machine Man
Jocasta
VIV Vision
Toro
Whizzer
Blazing Skull
3-D Man
Marvel Boy|noh-varr
Gladiator
Corsair
Captain Mar-Vell|mar-vell
Genis-Vell
Throg|frog thor
Power Pack|alex power
Valeria Richards
Nico Minoru
Chase Stein
Karolina Dean
Molly Hayes
Gert Yorkes|gertrude yorkes
Old Lace
X-Man|nate grey
Armor
Rockslide
Hellion
Surge
Boom-Boom|boom boom|tabitha smith
Siryn
Monet|m|monet st. croix
Chamber
Husk
Synch
Marrow
Maggott
Cecilia Reyes
Glob Herman
Quentin Quire|kid omega
""", ['Name a Marvel hero (movies and comics both count)'], POP)
simple('swchar', """
Luke Skywalker|luke
Darth Vader|vader|anakin|anakin skywalker
Yoda
Han Solo|han
Princess Leia|leia|leia organa
Chewbacca|chewie
R2-D2|r2d2|r2 d2|artoo
C-3PO|c3po|threepio
Obi-Wan Kenobi|obi wan|obiwan|ben kenobi|kenobi
Baby Yoda|grogu|the child
Kylo Ren|kylo|ben solo
Rey
Emperor Palpatine|palpatine|the emperor|darth sidious|sidious
Boba Fett|boba
The Mandalorian|mando|din djarin
Jabba the Hutt|jabba
Darth Maul|maul
Padme Amidala|padme
Lando Calrissian|lando
Finn
Poe Dameron|poe
BB-8|bb8
Jar Jar Binks|jar jar
Mace Windu|windu
Qui-Gon Jinn|qui gon|quigon
Ahsoka Tano|ahsoka
Count Dooku|dooku
General Grievous|grievous|general
Jango Fett|jango
Admiral Ackbar|ackbar|admiral
Wicket
Grand Moff Tarkin|tarkin
Greedo
Stormtrooper|stormtroopers
Ewoks|ewok
Jawa|jawas
Tusken Raider|sand people|tusken raiders
Clone trooper|clones|clone troopers
Aunt Beru|beru
Uncle Owen|owen lars
Watto
Sebulba
Shmi Skywalker|shmi
Bo-Katan|bo katan
Moff Gideon
Cara Dune
Greef Karga
IG-11
Kuiil
Fennec Shand|fennec
Cad Bane
Captain Rex
Commander Cody
Grand Admiral Thrawn|thrawn
Rose Tico
General Hux|hux
Porg|porgs
Babu Frik
Bib Fortuna
The Rancor|rancor
Max Rebo
Salacious Crumb
Nien Nunb
Bossk
IG-88
Lobot
Wampa
Tauntaun
Qi'ra|qira
Chirrut Imwe|chirrut
Orson Krennic|krennic|director krennic
Saw Gerrera
Ezra Bridger|ezra
Hera Syndulla
Sabine Wren|sabine
Asajj Ventress|ventress
Cal Kestis
Darth Revan|revan
Darth Plagueis|plagueis
Captain Phasma|phasma|captain
Supreme Leader Snoke|snoke
Cassian Andor|andor|cassian
Jyn Erso|jyn
K-2SO|k2so
Maz Kanata|maz
Mon Mothma
Wedge Antilles|wedge
Bail Organa
Kanan Jarrus|kanan
Zeb
Chopper
Savage Opress
Hondo Ohnaka|hondo
Plo Koon
Kit Fisto
Ki-Adi-Mundi
Aayla Secura
Shaak Ti
Luminara Unduli
Yaddle
Sifo-Dyas
Darth Bane
Darth Malak|malak
Starkiller
BD-1
Kyle Katarn
Mara Jade
Reva (Third Sister)|reva|third sister
The Grand Inquisitor|grand inquisitor
Breha Organa
Admiral Piett|piett
General Veers|veers
Admiral Ozzel
Captain Needa
Moff Jerjerrod
Crix Madine|madine
General Dodonna
General Rieekan
Biggs Darklighter|biggs
Porkins
Dengar
4-LOM
Zuckuss
Sarlacc
Bantha
Sy Snootles
Droopy McCool
Oola
EV-9D9
Malakili
Ponda Baba
Dr. Evazan
Figrin D'an
Wuher
Garindan
Momaw Nadon
R5-D4
2-1B
Chief Chirpa
Logray
Paploo
Teebo
Nute Gunray
Boss Nass
Captain Panaka
Sio Bibble
Ric Olie
Zam Wesell
Dexter Jettster|dex
Jocasta Nu
Lama Su
Taun We
Poggle the Lesser
Wat Tambor
San Hill
Tion Medon
Mas Amedda
Chancellor Valorum|valorum
Vice Admiral Holdo|holdo
DJ
Zorii Bliss
Jannah
L3-37
Tobias Beckett
Dryden Vos
Enfys Nest
Baze Malbus
Bodhi Rook
Galen Erso
Lyra Erso
Luthen Rael|luthen
Dedra Meero
Syril Karn
Bix Caleen
Maarva Andor|maarva
B2EMO
Kino Loy
Kleya Marki
Vel Sartha
Cinta Kaz
Major Partagaz
Brasso
The Armorer|armorer
Peli Motto
Omega
Wrecker
Crosshair
Fives
Snap Wexley
Lor San Tekka
Unkar Plutt
Kaydel Connix
Beaumont Kin
Temiri Blagg
Qimir
Osha Aniseya
Jod Na Nawood
SM-33
Willrow Hood
Elan Sleazebaggano
""", ['Name a Star Wars character'], POP)
simple('sponge', """
SpongeBob|spongebob squarepants
Patrick|patrick star
Squidward|squidward tentacles|squid
Mr. Krabs|krabs|eugene krabs
Sandy|sandy cheeks
Plankton|sheldon plankton
Gary|gary the snail|snail
Mrs. Puff|puff
Pearl|pearl krabs
Karen|karen plankton
Larry the Lobster|larry
Mermaid Man|mermaidman
Barnacle Boy
The Flying Dutchman|flying dutchman
Patchy the Pirate|patchy|pirate
Bubble Buddy
The French Narrator|narrator|french narrator
Painty the Pirate|painty|the painting
Potty the Parrot|potty
Jellyfish|the jellyfish
Fred (the "My leg!" guy)|fred|my leg guy|my leg
Grandma SquarePants|grandma|spongebobs grandma
Flats the Flounder|flats
Harold SquarePants|harold|spongebobs dad
Margaret SquarePants|margaret|spongebobs mom
Betsy Krabs|mama krabs|mr krabs mom
Princess Mindy|mindy
David Hasselhoff|hasselhoff
The Hash-Slinging Slasher|hash slinging slasher
Alaskan Bull Worm|bull worm
Smitty Werbenjagermanjensen|smitty
Squilliam|squilliam fancyson
Bubble Bass|bubble
Man Ray
King Neptune|neptune|king
Old Man Jenkins
DoodleBob
Dirty Bubble
Kevin the Sea Cucumber|kevin c cucumber|kevin
Nat Peterson|nat
Tom (the chocolate guy)|chocolate guy|tom
Perch Perkins
Mystery the seahorse|mystery
Snellie
Wormy
Puffy Fluffy
Spot
Dennis
Goofy Goober
Burger Beard
Bubbles the dolphin|bubbles
King Jellyfish
Queen Jellyfish
The Tattletale Strangler|tattletale strangler|strangler
Triton
Stanley S. SquarePants|stanley
BlackJack SquarePants|blackjack
Grandpa Redbeard|redbeard|grandpa
Atomic Flounder
Sinister Slug
Jumbo Shrimp
Nosferatu
Herb Star
Margie Star
Mrs. Tentacles
Squidina
Lord Royal Highness
Nancy Suzy Fish
King Poseidon|poseidon
Sage
Otto
Clem
Grandma Plankton
Jim
Jack M. Crazyfish
Sergeant Sam Roderick|sergeant roderick
Scooter
Don the Whale|don
Craig Mammalton
Blue Jellyfish|no name
Dr. Gill Gilliam|doctor gill gilliam
Purple Doctorfish|doctor
Norma Rechid
Evelyn
Fish Head|johnny elaine|the realistic fish head
Shelley
Baby Billy
Monroe Timmy Rechid|timmy
Sandals
Angry Jack
Hieronymus Glove|glove
Madame Hagfish
Nobby|nobby and narlene
Narlene
Slappy Laszlo
Yeti Krab|the yeti krab
Cashina
Cyclops|the cyclops
The Sea Bear|sea bear
Sea Rhinoceros|sea rhino
The Gorilla|gorilla
Hans|the hand
Squidly|squidly the jester
Spongetron
Patron
SpongeGar|spongegar
Patar
Squog
Old Man Walker
Tony Fast Jr.|tony fast
The Health Inspector|health inspector
Mr. Doodles|mr doodles
Lou
""", ['Name a character from SpongeBob SquarePants'], POP)
simple('clue', """
Colonel Mustard|mustard
Miss Scarlet|scarlet|scarlett|miss scarlett
Professor Plum|plum
Mrs. Peacock|peacock
Candlestick
Knife|dagger
Rope
Revolver|gun|pistol
Mr. Green|green|reverend green
Mrs. White|white
Lead Pipe|pipe
Wrench
Kitchen
Library
Ballroom
Study
Billiard Room|billiards|billiards room
Dining Room
Lounge
Hall
Conservatory
""", ['Name a suspect, weapon or room from the board game Clue'], POP)
simple('xmasmovie', """
Home Alone
Elf
The Grinch|how the grinch stole christmas|grinch
A Christmas Story|christmas story|story
It's a Wonderful Life|its a wonderful life|wonderful life
The Polar Express|polar express
National Lampoon's Christmas Vacation|christmas vacation
Die Hard
Rudolph the Red-Nosed Reindeer|rudolph|reindeer
The Santa Clause|santa clause
Miracle on 34th Street
Love Actually
A Charlie Brown Christmas|charlie brown christmas|charlie brown
Frosty the Snowman|frosty|snowman
The Nightmare Before Christmas|nightmare before christmas
Home Alone 2|home alone 2 lost in new york
A Christmas Carol|christmas carol
White Christmas
Jingle All the Way
The Holiday|holiday
Four Christmases
Bad Santa
Scrooged
The Muppet Christmas Carol|muppet christmas carol
Fred Claus
Scrooge
Silent Night
The Santa Clause 2
The Santa Clause 3|the santa clause 3: the escape clause
A Christmas Prince
The Princess Switch
A Hallmark Christmas movie (any of them)|hallmark movie|hallmark|hallmark christmas movie
The Holdovers|holdovers
Eight Crazy Nights
Mickey's Christmas Carol|mickeys christmas carol
The Nutcracker|nutcracker
Lethal Weapon
Batman Returns|batman
Edward Scissorhands
While You Were Sleeping
Serendipity
Just Friends
A Madea Christmas|madea christmas
Friday After Next
A Very Harold & Kumar Christmas|harold and kumar christmas
Krampus
I'll Be Home for Christmas|ill be home for christmas
All I Want for Christmas
Santa Buddies
The Knight Before Christmas|knight before christmas
Falling for Christmas
Single All the Way
Jingle Jangle|jingle jangle: a christmas journey
Holidate
Love Hard
Candy Cane Lane
Hot Frosty
The Best Christmas Pageant Ever|best christmas pageant ever
The Star
Babes in Toyland
A Christmas Story Christmas
Home Sweet Home Alone
The Christmas Chronicles 2
8-Bit Christmas|8 bit christmas
Klaus
The Christmas Chronicles|christmas chronicles
Arthur Christmas
Jack Frost
Christmas with the Kranks|kranks
Deck the Halls
The Family Stone|family stone
Gremlins
Santa Claus Is Comin' to Town|santa claus is coming to town
The Year Without a Santa Claus|year without a santa claus
Last Christmas
Spirited
Violent Night
Red One
Office Christmas Party
The Family Man|family man
Holiday Inn
Home Alone 3
Dr. Seuss' The Grinch|grinch 2018
Trading Places
Prancer
Ernest Saves Christmas
Noelle
Happiest Season
This Christmas
Almost Christmas
The Night Before|night before
The Best Man Holiday|best man holiday
A Bad Moms Christmas|bad moms christmas
Daddy's Home 2|daddys home 2
Surviving Christmas
Unaccompanied Minors
Let It Snow
A Castle for Christmas
Best. Christmas. Ever!|best christmas ever
That Christmas
The Merry Gentlemen|merry gentlemen
Meet Me Next Christmas
Our Little Secret
Carry-On|carry on
Dear Santa
Nutcrackers
The Bishop's Wife|bishops wife
The Preacher's Wife|preachers wife
A Christmas Carol 2009|disney's a christmas carol
Christmas in Connecticut
The Shop Around the Corner|shop around the corner
Meet Me in St. Louis
The Man Who Invented Christmas
Joyeux Noel
Scrooge 1970|scrooge (1970)
Scrooge: A Christmas Carol
Scrooge 1951|scrooge (1951)
Kiss Kiss Bang Bang
Iron Man 3
Black Christmas
The Nutcracker Prince|nutcracker prince
The Nutcracker and the Four Realms|nutcracker and the four realms
Silent Night, Deadly Night|silent night deadly night
The Ref
Mixed Nuts
Olive, the Other Reindeer|olive the other reindeer
The Little Drummer Boy|little drummer boy
'Twas the Night Before Christmas|twas the night before christmas
Rudolph's Shiny New Year|rudolphs shiny new year
Frosty Returns
Nestor, the Long-Eared Christmas Donkey|nestor the long eared christmas donkey
Die Hard 2
Bad Santa 2
Remember the Night
The Bells of St. Mary's|bells of st marys
It Happened on Fifth Avenue
The Star Wars Holiday Special|star wars holiday special
The Lemon Drop Kid|lemon drop kid
We're No Angels|were no angels
March of the Wooden Soldiers
Santa Claus Conquers the Martians
A Garfield Christmas
Shrek the Halls
Prep & Landing|prep and landing
The Nativity Story|nativity story
Santa Claus: The Movie|santa claus the movie
Reindeer Games
Nothing Like the Holidays
The Perfect Holiday|perfect holiday
Last Holiday
Love the Coopers
Fatman
Godmothered
Emmet Otter's Jug-Band Christmas|emmet otter
Mickey's Once Upon a Christmas|mickeys once upon a christmas
Beauty and the Beast: The Enchanted Christmas|enchanted christmas
One Magic Christmas
The Christmas Toy
A Muppet Family Christmas|muppet family christmas
A Claymation Christmas Celebration|claymation christmas
A Chipmunk Christmas
Rise of the Guardians
Dashing Through the Snow
Genie
Family Switch
Why Him?|why him
Rare Exports
Anna and the Apocalypse
Better Watch Out
A Christmas Horror Story
Santa's Slay|santas slay
Dolly Parton's Christmas on the Square|christmas on the square
A Boy Called Christmas
The Noel Diary|noel diary
Christmas with You
Your Christmas or Mine?|your christmas or mine
Something from Tiffany's|something from tiffanys
Journey to Bethlehem
Christmas Eve in Miller's Point
Trapped in Paradise
The Ice Harvest|ice harvest
Go
The Long Kiss Goodnight|long kiss goodnight
Eyes Wide Shut
Ghosts of Girlfriends Past
Santa Who?|santa who
Call Me Claus
The Search for Santa Paws|santa paws
The Ultimate Christmas Present|ultimate christmas present
'Twas the Night|twas the night
Santa Paws 2: The Santa Pups|santa paws 2
The Dog Who Saved Christmas|dog who saved christmas
A Dog Named Christmas
Christmas Shoes|the christmas shoes
The Christmas Box|christmas box
The Christmas Card|christmas card
A Season for Miracles
The Christmas Wish|christmas wish
Mrs. Miracle|mrs miracle
A Boyfriend for Christmas|boyfriend for christmas
The Nine Lives of Christmas|nine lives of christmas
Christmas Under Wraps
A Royal Christmas|royal christmas
Crown for Christmas
The Christmas Train|christmas train
Switched for Christmas
Christmas at Graceland
Three Wise Men and a Baby
Holiday in Handcuffs
12 Dates of Christmas
Snowglobe
Santa Baby
Snow
The Mistle-Tones|mistle-tones|mistle tones
Christmas Cupid
Holidaze
Desperately Seeking Santa
A Christmas Kiss|christmas kiss
The Spirit of Christmas|spirit of christmas
A Cinderella Christmas
12 Men of Christmas
Comfort and Joy
Recipe for a Perfect Christmas
Eloise at Christmastime
An American Christmas Carol|american christmas carol
Ebbie
A Diva's Christmas Carol|divas christmas carol
Barbie in a Christmas Carol
Barbie in the Nutcracker
Mickey's Twice Upon a Christmas
Winnie the Pooh: A Very Merry Pooh Year|a very merry pooh year
Olaf's Frozen Adventure|olafs frozen adventure
Frozen
Merry Madagascar
Kung Fu Panda Holiday
Ice Age: a Mammoth Christmas|a mammoth christmas
How Murray Saved Christmas
Robbie the Reindeer
The Flight Before Christmas|flight before christmas
Saving Santa
Elliot the Littlest Reindeer
The Elf on the Shelf: An Elf's Story|an elf's story
Grandma Got Run Over by a Reindeer
Annabelle's Wish|annabelles wish
A Wish for Wings That Work|wish for wings that work
Ziggy's Gift|ziggys gift
A Family Circus Christmas
Yogi's First Christmas|yogis first christmas
Casper's First Christmas
A Flintstone Christmas|flintstone christmas
He-man & She-ra: a Christmas Special|he-man and she-ra christmas special
Pee-wee's Playhouse Christmas Special|pee wees playhouse christmas special
A Very Brady Christmas|very brady christmas
The Homecoming: A Christmas Story|the homecoming
The House Without a Christmas Tree|house without a christmas tree
A Christmas Memory|christmas memory
The Gathering|gathering
It Happened One Christmas
A Smoky Mountain Christmas|smoky mountain christmas
Christmas Comes to Willow Creek
Christmas Eve
Tokyo Godfathers
Carol
Little Women
The Apartment|apartment
3 Godfathers
Holiday Affair
The Holly and the Ivy
Beyond Tomorrow
Susan Slept Here
Bell, Book and Candle|bell book and candle
Desk Set
Pocketful of Miracles
The Lion in Winter|lion in winter
Christmas Evil
Fanny and Alexander
A Christmas Tale|christmas tale
In Bruges
The Ice Storm|ice storm
Metropolitan
Tangerine
A Merry Friggin' Christmas|a merry friggin christmas
Christmas with the Coopers
Boxing Day
Nativity!|nativity
Get Santa
Nativity 2: Danger in the Manger
Christmas Carol: the Movie
Father Christmas
The Snowman and the Snowdog|snowman and the snowdog
The Bear|bear
Stick Man
Shaun the Sheep: the Flight Before Christmas
Robin Robin
Angela's Christmas|angelas christmas
""", ['Name a Christmas movie'], POP)
simple('nick', """
SpongeBob SquarePants|spongebob
Rugrats
Hey Arnold!|hey arnold
Drake & Josh|drake and josh
iCarly
The Fairly OddParents|fairly oddparents|fairly odd parents
Doug
All That
Kenan & Kel|kenan and kel
Jimmy Neutron|the adventures of jimmy neutron|jimmy neutron boy genius
Zoey 101
Dora the Explorer|dora
Blue's Clues|blues clues
Avatar: The Last Airbender|avatar|avatar the last airbender|the last airbender
Rocket Power
The Wild Thornberrys|wild thornberrys|thornberrys
CatDog
Rocko's Modern Life|rockos modern life|rocko
Ren & Stimpy|ren and stimpy|the ren & stimpy show
The Amanda Show|amanda show
Legends of the Hidden Temple|hidden temple
Are You Afraid of the Dark?|are you afraid of the dark
Danny Phantom
Invader Zim
Victorious
Ned's Declassified School Survival Guide|neds declassified
Back at the Barnyard|barnyard
The Penguins of Madagascar|penguins of madagascar
Kids' Choice Awards|kids choice awards|nickelodeon kids' choice awards
Nick Arcade|nickelodeon arcade
Slime Time Live
Wild & Crazy Kids|wild and crazy kids
What Would You Do?|what would you do
Gullah Gullah Island
Little Bear
Franklin
Max & Ruby|max and ruby
LazyTown|lazy town
Little Bill
Oswald
The Mystery Files of Shelby Woo|shelby woo
Animorphs
Romeo!|romeo
Taina
The Brothers Garcia|brothers garcia
Catscratch
The Mighty B!|mighty b
Fanboy & Chum Chum|fanboy and chum chum
El Tigre|el tigre: the adventures of manny rivera
Action League Now!|action league now
Eureeka's Castle|eureekas castle
The Angry Beavers|angry beavers
Aaahh!!! Real Monsters|real monsters|aaahh real monsters
Double Dare
Clarissa Explains It All|clarissa
As Told by Ginger
The Backyardigans|backyardigans
Go, Diego, Go!|go diego go|diego
Figure It Out
GUTS|nickelodeon guts
Salute Your Shorts
The Secret World of Alex Mack|alex mack|secret world of alex mack
The Adventures of Pete & Pete|pete and pete
All Grown Up!|all grown up|rugrats all grown up
My Life as a Teenage Robot|teenage robot
ChalkZone
KaBlam!|kablam
Big Time Rush
The Naked Brothers Band|naked brothers band
Unfabulous
Cousin Skeeter
Hey Dude
Wonder Pets|the wonder pets
Yo Gabba Gabba!|yo gabba gabba
True Jackson, VP|true jackson
Nick News
Roundhouse
Welcome Freshmen
My Brother and Me
Space Cases
The Journey of Allen Strange|allen strange
100 Deeds for Eddie McDowd|eddie mcdowd
Caitlin's Way|caitlins way
Noah Knows Best
Just Jordan
The Troop
Oh Yeah! Cartoons|oh yeah cartoons
Tak and the Power of Juju|tak
Mr. Meaty|mr meaty
The X's|the xs
Kappa Mikey
Wayside
Making Fiends
Random! Cartoons
Fifteen
Pelswick
Butt-Ugly Martians|butt ugly martians
Allegra's Window|allegras window
Ni Hao, Kai-Lan|ni hao kai lan|kai lan
The Fresh Beat Band|fresh beat band
Jack's Big Music Show|jacks big music show
David the Gnome
The Busy World of Richard Scarry|busy world of richard scarry|richard scarry|scarry
You Can't Do That on Television|you cant do that on television
Finders Keepers
Think Fast
Make the Grade
Get the Picture
Weinerville
The Nick Cannon Show|nick cannon show
Family Double Dare
Super Sloppy Double Dare
You're On!|youre on
Brainsurge
U to U
SNICK|snick
Nick in the Afternoon|stick stickly
Bob the Builder
Maggie and the Ferocious Beast
Miss Spider's Sunny Patch Friends|miss spider
Wow! Wow! Wubbzy!|wow wow wubbzy|wubbzy
Renford Rejects
Team Umizoomi
Blue's Room|blues room
Rubbadubbers
Pinky Dinky Doo
Olivia
Rupert
Maisy
Kipper
Papa Beaver's Storytime
Prometheus and Bob
Life with Loopy
The Off-Beats|the off beats
Sniz & Fondue|sniz and fondue
Angela Anaconda
Three Delivery
Edgar & Ellen|edgar and ellen
Ricky Sprocket: Showbiz Boy|ricky sprocket
Yakkity Yak
Martin Mystery
Skyland
Shuriken School
Corneil & Bernie|corneil and bernie|watch my chops
Speed Racer: The Next Generation|speed racer the next generation
Iron Man: Armored Adventures|iron man armored adventures
H2o: Just Add Water|h2o just add water
Genie in the House
Dance on Sunset
Beyond the Break
South of Nowhere
Radio Free Roscoe
Girls v. Boys|girls vs boys
Scaredy Camp
Nickelodeon Robot Wars
Nick Rocks
Don't Just Sit There|dont just sit there
Total Panic
Outta Here!|outta here
Mr. Wizard's World|mr wizards world
Pinwheel
Today's Special|todays special
Sharon, Lois & Bram's Elephant Show|the elephant show|elephant show
Fred Penner's Place|fred penners place
The Mysterious Cities of Gold|mysterious cities of gold
Belle and Sebastian
The Little Prince|adventures of the little prince
Maya the Bee
Noozles
The Littl' Bits|the littl bits
Adventures of the Little Koala|little koala
Grimm's Fairy Tale Classics|grimms fairy tale classics
Count Duckula
Danger Mouse
Bananaman
Inspector Gadget
Heathcliff
Dennis the Menace
Looney Tunes on Nickelodeon|looney tunes
Alvin and the Chipmunks
Garfield and Friends
Beetlejuice
Tiny Toon Adventures|tiny toons
Hi Honey, I'm Home!|hi honey im home
Kids Pick the President
The Big Help|big help
Wild Side Show
Launch Box
""", ['Name a Nickelodeon show from the 1990s or 2000s'], POP)
simple('sins', "Greed\nLust\nEnvy\nPride\nGluttony\nWrath|anger\nSloth", ['Name one of the seven deadly sins'], MIX)
simple('czodiac', "Dragon\nTiger\nRat|mouse\nRabbit|hare\nMonkey\nDog\nSnake\nHorse\nPig|boar\nOx|cow|bull\nRooster|chicken\nGoat|sheep|ram", ['Name an animal of the Chinese zodiac'], MIX)
simple('poker', "Royal flush\nFull house\nFlush\nStraight\nPair|one pair\nStraight flush\nFour of a kind|quads|4 of a kind\nThree of a kind|trips|3 of a kind\nTwo pair|2 pair\nHigh card", ['Name a poker hand'], MIX)
simple('greekletter', "Alpha\nBeta\nOmega\nDelta\nGamma\nPi\nSigma\nTheta\nEpsilon\nLambda\nKappa\nPhi\nZeta\nPsi\nMu\nOmicron\nTau\nChi\nIota\nRho\nEta\nNu\nXi\nUpsilon", ['Name a letter of the Greek alphabet'], MIX)
simple('cereal', """
Cheerios
Frosted Flakes
Lucky Charms
Froot Loops|fruit loops
Cinnamon Toast Crunch
Cap'n Crunch|captain crunch|capn crunch
Honey Nut Cheerios
Rice Krispies
Corn Flakes
Raisin Bran
Fruity Pebbles
Cocoa Puffs
Special K
Frosted Mini-Wheats|mini wheats|frosted mini wheats
Trix
Apple Jacks
Reese's Puffs|reeses puffs
Honey Bunches of Oats
Cap'n Crunch Berries|crunch berries|capn crunch berries
Granola
Oatmeal|quaker oats|oats|instant oatmeal
Bran Flakes|all bran|all-bran
Cocoa Pebbles
Life
Corn Pops
Cookie Crisp
Golden Grahams
Kix
Chex|rice chex|corn chex
Wheaties
Grape-Nuts|grape nuts
Total
Cocoa Krispies
Honeycomb
Count Chocula
Golden Crisp
Nesquik|nesquik cereal
Cracklin' Oat Bran|cracklin oat bran
Smart Start
Basic 4
Great Grains
Oh's|honey graham ohs|ohs|quaker oh's
Shredded Wheat
Crispix
Franken Berry|frankenberry
Boo Berry
Waffle Crisp
Oreo O's|oreo os
Honey Smacks|smacks
Fiber One
Kashi|kashi golean|golean
Alpha-Bits|alpha bits
French Toast Crunch
Krave
Oatmeal Squares
Puffins|barbara's puffins
Magic Spoon
Marshmallow Mateys
Smorz
Muesli
Puffed rice|puffed wheat
Quisp
King Vitaman
Product 19
Raisin Nut Bran
Just Right
Three Wishes
Cream of Wheat
Malt-O-Meal|malt o meal
Oops! All Berries|oops all berries
Peanut Butter Crunch|peanut butter capn crunch
Raisin Bran Crunch
Frosted Cheerios
Special K Red Berries|red berries
Berry Berry Kix
Frosted Krispies
Rice Krispies Treats cereal
Golden Puffs
Tootie Fruities|tootie fruities
Fruity Dyno-Bites|dyno bites|dyno-bites
Cocoa Dyno-Bites
Cinnabon cereal
Chips Ahoy cereal
Nutter Butter cereal
Pop-Tarts cereal|pop tarts cereal|pop tarts crunch
Grape-Nuts Flakes|grape nuts flakes
Eggo cereal
Sour Patch Kids cereal
Reptar Crunch
Sprinkle Spangles
Hidden Treasures
C-3PO's|c3pos
Mr. T cereal|mr t
Nintendo Cereal System|nintendo cereal
Urkel-Os|urkel os
Ghostbusters cereal
Pac-Man cereal|pac man cereal
Smurf-Berry Crunch|smurf berry crunch
Fruit Brute|frute brute
Yummy Mummy
Kaboom
Post Toasties
Blueberry Morning
Banana Nut Crunch
Cranberry Almond Crunch
Oatmeal Crisp
Weetabix
Shreddies|frosted shreddies
Coco Pops
Sugar Puffs
Nature's Path|natures path
Cascadian Farm
Bear Naked
Catalina Crunch
Mueslix
Farina
Alpen
Multi Grain Cheerios|multigrain cheerios
Apple Cinnamon Cheerios
Chocolate Cheerios
Fruity Cheerios
Honey Nut Chex
Chocolate Chex
Cinnamon Chex
Cinnamon Life
Honey Kix
S'mores Crunch|s'mores grahams|smores crunch
Cinnamon Mini Buns|mini buns
Teenage Mutant Ninja Turtles cereal|ninja turtles cereal
Donkey Kong cereal
Gremlins Cereal
Strawberry Shortcake Cereal
Nerds cereal
Ice Cream Cones cereal
OJ's
Quake
Freakies
Crazy Cow
Pink Panther Flakes
Sir Grapefellow
Baron von Redberry
Punch Crunch
Vanilly Crunch
Christmas Crunch
Fruity Marshmallow Krispies
Razzle Dazzle Rice Krispies
Strawberry Rice Krispies|strawberry krispies
Bigg Mixx
Nut & Honey Crunch|nut and honey
Double Dip Crunch
100% Bran
Fruit & Fibre|fruit and fibre
Ricicles
Frosties
Crunchy Nut|crunchy nut cornflakes
Golden Nuggets
Chocapic
Lion cereal
Cini Minis|cini-minis
Curiously Cinnamon
Weetos
Ready Brek
Oatibix
Corn Bran
Kashi Heart to Heart|heart to heart
Ezekiel 4:9 cereal|ezekiel cereal
Vector
Chocolate Lucky Charms
Chocolate Frosted Flakes
Cinnamon Frosted Flakes
Frosted Toast Crunch
Chocolate Toast Crunch
Peanut Butter Toast Crunch
Apple Cinnamon Toast Crunch
Churros Cereal
Honey Maid S'mores|honey maid smores
Wheat Honeys
Rice Honeys
Sugar Jets|jets
Twinkles
Wackies
Puffa Puffa Rice
Concentrate
Pep|pep wheat flakes
Team Flakes|team
Heartland
Halfsies
Country Morning
Buc Wheats|buc-wheats
Clusters
Triples
Fingos
Circus Fun
Dino Pebbles
Ripple Crisp
Wheat Hearts
Wheatena
Maypo
Cocoa Wheats
""", ['Name a breakfast cereal'], FOOD)
simple('candy', """
Snickers
Reese's|reeses|reeses cups|reeses peanut butter cups
M&M's|m and ms|m&ms|mms
Kit Kat|kitkat
Twix
Hershey's|hershey|hersheys|hershey bar
Skittles
Milky Way
Butterfinger
Starburst
Sour Patch Kids|sour patch
Twizzlers
3 Musketeers|three musketeers
Almond Joy
Jolly Rancher|jolly ranchers
Nerds
Crunch|nestle crunch
Swedish Fish
Baby Ruth
Airheads
Tootsie Roll|tootsie rolls
Milk Duds
Whoppers
Junior Mints
Laffy Taffy
Mounds
PayDay
Heath|heath bar
York Peppermint Pattie|york|peppermint patty
Dots
Mike and Ike|mike & ike
Gummy bears|haribo
Smarties
SweeTarts|sweet tarts
Life Savers|lifesavers
Raisinets
100 Grand|hundred grand
Whatchamacallit
Take 5|take five
Mr. Goodbar
Toblerone
Ferrero Rocher
Pop Rocks
Ring Pop
Fun Dip
Warheads
Now and Later
Charleston Chew
Dum Dums|dum dum
Tootsie Pop|tootsie pops
Blow Pop|blow pops
Red Vines
Rolo|rolos
Candy corn
Hot Tamales
Lemonhead|lemonheads
Bit-O-Honey|bit o honey
Krackel
Dove
Peeps
Pez
Hershey's Kisses|kisses|hershey kisses
Gummy worms|trolli|sour gummy worms
Jelly beans|jelly belly|jelly bellies
Candy cane|candy canes
Lollipop|sucker|lollipops
Jawbreaker|gobstopper|everlasting gobstopper
Licorice|black licorice|good and plenty|good & plenty
Cotton candy
Caramels|caramel|werthers|werthers original
Cadbury Creme Egg|cadbury|cadbury egg|creme egg
Kinder|kinder bueno|kinder egg|kinder surprise
Lindor truffles|lindor|lindt|truffles
Ghirardelli
Sour Punch|sour punch straws
Peach rings
Runts
Bottle Caps
Spree|chewy spree
Mentos
Tic Tac|tic tacs
Andes mints|andes
Reese's Sticks|reeses sticks
Sno-Caps|sno caps
Hershey's with Almonds|hershey almond
Hershey's Special Dark|special dark
Goobers
Buncha Crunch
Red Hots
Atomic Fireball|fireballs|fireball
Pixy Stix|pixie sticks|pixy sticks
Nerds Gummy Clusters|nerds clusters
Nerds Rope
Push Pop
Reese's Pieces|reeses pieces
Baby Bottle Pop
Hi-Chew|hi chew
Saltwater taffy|taffy|salt water taffy
Fudge
Toffee
Peanut brittle|brittle
Rock candy
Circus peanuts
Candy necklace
Candy buttons|candy dots
Wax bottles|nik l nip|wax lips
Necco Wafers|necco
Sixlets
Godiva
Russell Stover
Whitman's|whitmans|whitmans sampler
See's Candies|sees candy|sees
Turtles
Skor
Cadbury Dairy Milk|dairy milk
Hershey's Cookies 'n' Creme|cookies and cream|cookies n creme
Sweethearts|conversation hearts
Symphony|hershey's symphony
Caramello|cadbury caramello
5th Avenue|fifth avenue
Oh Henry!|oh henry
Zero bar|zero
Nutrageous
Fast Break|reese's fast break
Clark Bar|clark
Zagnut
Chick-O-Stick|chick o stick
Mary Jane
Sugar Daddy|sugar babies
Goo Goo Cluster|goo goo
Mallo Cup|mallo cups
Peanut Chews|goldenbergs
Big Hunk
Abba-Zaba|abba zaba
Boston Baked Beans
Jujubes|jujyfruits
Chuckles
Zotz
Razzles
Candy cigarettes
Toxic Waste
Cry Baby
Mars bar|mars
Bounty
Maltesers
Aero
Crunchie
Milka
Ritter Sport
Tony's Chocolonely|tonys
Toffifay|toffifee
Raffaello
After Eight
Pocky
White Rabbit
Pulparindo
Mazapán|mazapan|de la rosa
Vero Mango|vero
Pelon Pelo Rico|pelon
Duvalin
Bubulubu
Carlos V
Turkish delight
Halva
Marzipan
Nougat|torrone
Lemon drops
Butter mints
Peppermints|starlight mints|peppermint
Root beer barrels
Butterscotch discs|butterscotch
Altoids
Wonka Bar|wonka
Albanese
Happy Cola|twin snakes
Gummy sharks
Cherry sours
Chunky
Sky Bar
Idaho Spud
Cherry Mash
Valomilk
Rocky Road
U-No|u no
Marathon Bar|marathon
Bar None
PB Max
Reggie! Bar|reggie bar
Nestlé Alpine White|alpine white
Oompas
Tart N Tinys
Bonkers
Botan Rice Candy|botan
Kasugai
Flake
Twirl
Wispa
Double Decker
Curly Wurly
Lion bar|lion
Yorkie
Galaxy
Milky Bar|milkybar
Quality Street
Roses
Celebrations
Terry's Chocolate Orange|chocolate orange
Fruit Pastilles|rowntree's
Wine gums
Jelly Babies
Liquorice Allsorts|licorice allsorts
Sour Belts|airheads xtremes
Sour straws
Pralines|praline
Divinity
Bonbons|bon bons
Chocolate-covered cherries|cordial cherries|chocolate covered cherries
Chocolate coins|gelt
Chocolate bunny|chocolate easter bunny
Malted milk balls|malt balls
Nonpareils
Buckeyes
Bark|peppermint bark
Jordan Almonds
French burnt peanuts
Maple candy|maple sugar candy
Horehound|horehound candy
Cinnamon discs|cinnamon candy
Bubble gum cigars
Astro Pops
Satellite wafers|flying saucers
Mamba
Juicy Drop Pop
Melody Pops|whistle pops
Charms|charms blow pop
Ice Breakers
Certs
Breath Savers
Brach's|brachs
Fannie May
Peanut M&M's|peanut m&ms
Pretzel M&ms
Lucas
Bubu Lubu
Rockaleta
Tamarindo candy|tamarind candy
Salsagheti
""", ['Name a candy or candy bar'], FOOD)
simple('fastfood', """
McDonald's|mcdonalds|micky ds|mickey ds
Burger King
Wendy's|wendys
Taco Bell
Chick-fil-A|chick fil a|chickfila
Subway
KFC|kentucky fried chicken
Chipotle
Domino's|dominos
Pizza Hut
Starbucks
Dunkin'|dunkin donuts
Popeyes
Arby's|arbys
Sonic
Five Guys
In-N-Out|in n out|in and out
Panera|panera bread
Dairy Queen|dq
Jack in the Box
Panda Express
Whataburger
Shake Shack
Papa John's|papa johns
Little Caesars
Jimmy John's|jimmy johns
Zaxby's|zaxbys
Raising Cane's|canes|raising canes
Culver's|culvers
Bojangles
Hardee's|hardees
Carl's Jr.|carls jr
Wingstop
Jersey Mike's|jersey mikes
Firehouse Subs|firehouse
Qdoba
Cook Out|cookout
Wawa
Sheetz
White Castle
Checkers|rallys
Del Taco
Church's Chicken|churchs
Long John Silver's|long john silvers
Captain D's|captain ds
Steak 'n Shake|steak n shake|steak and shake
Freddy's|freddys
Smashburger
Moe's|moes
Auntie Anne's|auntie annes
Cinnabon
Krispy Kreme
Tim Hortons
Baskin-Robbins|baskin robbins
Sbarro
A&W|a and w
Cava
Sweetgreen
Potbelly
Roy Rogers
Marco's Pizza|marcos
Papa Murphy's|papa murphys
Blaze Pizza|blaze
MOD Pizza|mod
Jet's Pizza|jets
Hungry Howie's|hungry howies
Noodles & Company|noodles and company
Dave's Hot Chicken|daves hot chicken
Slim Chickens
El Pollo Loco
Pollo Tropical
Boston Market
Jason's Deli|jasons deli
McAlister's Deli|mcalisters
Schlotzsky's|schlotzskys
Quiznos
Blimpie
Which Wich
Penn Station
Charleys Cheesesteaks|charleys|charleys philly steaks
Tropical Smoothie Cafe|tropical smoothie
Smoothie King
Jamba|jamba juice
Dutch Bros|dutch brothers
Caribou Coffee|caribou
Peet's Coffee|peets|peets coffee
Einstein Bros. Bagels|einstein bagels|einsteins|einstein bros
Duck Donuts
Insomnia Cookies|insomnia
Crumbl|crumbl cookies
Cold Stone Creamery|cold stone
Carvel
Rita's|ritas
Bruster's|brusters
Sweet Frog|sweetfrog
Menchie's|menchies
TCBY|tcby
Wetzel's Pretzels|wetzels
Nathan's Famous|nathans
Wienerschnitzel
Portillo's|portillos
Habit Burger|the habit
Fatburger
Wayback Burgers|wayback
Burgerfi|burgerfi
Fuddruckers
Krystal
Taco John's|taco johns
Taco Bueno
Taco Cabana
Rubio's|rubios
Baja Fresh
Tijuana Flats
Cafe Rio
Fazoli's|fazolis
Sarku Japan|sarku
Pei Wei
Jollibee
Biscuitville
Royal Farms
Buc-ee's|bucees|buc ees
Casey's|caseys
7-Eleven|7 eleven|seven eleven
QuikTrip|qt|quik trip
Newk's|newks
The Halal Guys|halal guys
Pita Pit
Nando's|nandos
Pret a Manger|pret
Golden Chick
PDQ
Guthrie's|guthries
Pollo Campero
Chronic Tacos
Manchu Wok
Yoshinoya
Teriyaki Madness
Hot Dog on a Stick
Orange Julius
L&L Hawaiian Barbecue|l and l|l&l
Round Table|round table pizza
Godfather's|godfathers pizza
Cici's|cicis|cici's pizza
Pieology
Villa Italian Kitchen|villa pizza
Pretzelmaker
Skyline Chili|skyline
Burgerville
Mooyah
Burger Chef
Greggs
Gold Star Chili|gold star
Runza
Braum's|braums
Dick's Drive-In|dicks
Swensons
Kewpee
Milo's|milos
Jack's|jacks
Back Yard Burgers|backyard burgers
Elevation Burger
Farmer Boys
Original Tommy's|tommy's|tommys
Nation's|nations giant hamburgers
Foster's Freeze|fosters freeze
Tastee-Freez|tastee freez
Red Barn
Druther's|druthers
G.D. Ritzy's|ritzy's
Rax
Arthur Treacher's|arthur treachers
Kenny Rogers Roasters
Chicken Express
Bush's Chicken|bushs
Lee's Famous Recipe|lees famous recipe|lee's
Mrs. Winner's|mrs winners
Pioneer Chicken
Brown's Chicken|browns chicken
Harold's Chicken|harolds
Krispy Krunchy Chicken|krispy krunchy
Chester's|chesters chicken
Chowking
Wimpy
Leon
Itsu
Harvey's|harveys
Mary Brown's|mary browns
New York Fries
Pizza Pizza
Mr. Sub|mr sub
Booster Juice
Hungry Jack's|hungry jacks
Red Rooster
Oporto
Guzman y Gomez|gyg
Zambrero
Grill'd
Quick
Hesburger
Max|max burgers
Nordsee
Telepizza
MOS Burger|mos
Lotteria
Mom's Touch|moms touch
Freshness Burger
Sukiya
Matsuya
CoCo Ichibanya|coco curry
Marugame Udon|marugame
Dicos
Café de Coral|cafe de coral
Fairwood
Marrybrown
4fingers
Chicken Cottage
Dixy Chicken
Morley's|morleys
Steers
Chicken Licken
Debonairs|debonairs pizza
Bob's|bobs
Habib's|habibs
Giraffas
El Corral
Bembos
Mostaza
Kokoriko
Frisby
Herfy
Al Baik|albaik
Kudu
Cook Door
Mo'men|momen
Teremok
Vkusno i Tochka|vkusno i tochka
Rostic's|rostics
Chopt
Just Salad
Saladworks
Wow Bao
Bibibop|bibibop asian grill
Waba Grill|waba
Flame Broiler
Pick Up Stix
Leeann Chin
Mr. Hero|mr hero
Lion's Choice|lions choice
Lenny's|lennys sub shop
Capriotti's|capriottis
Cousins Subs|cousins
Erbert & Gerbert's|erbert and gerberts
Jreck Subs
DiBella's|dibellas
Port of Subs
Togo's|togos
Ike's|ikes love and sandwiches
Primo Hoagies|primohoagies
Tudor's Biscuit World|tudors
Maid-Rite|maid rite
Taco Tico
Taco Mayo
Taco Casa
Taco Time|tacotime
King Taco
Pancheros|panchero's
Freebirds|freebirds world burrito
Costa Vida
Barberitos
Salsarita's|salsaritas
Torchy's Tacos|torchys
Velvet Taco
Fuzzy's|fuzzys taco shop
Bubbakoo's|bubbakoos
Zoës Kitchen|zoes kitchen
Garbanzo
Naf Naf|naf naf grill
Daphne's
Great American Cookies|great american cookie
Mrs. Fields
Shipley|shipley do-nuts|shipley donuts
Daylight Donuts
Winchell's|winchells
Yum Yum Donuts
Honey Dew|honey dew donuts
Scooter's|scooters
Biggby
Pinkberry
Yogurtland
Red Mango
Marble Slab|marble slab creamery
Andy's|andys frozen custard
Dippin' Dots|dippin dots
Häagen-Dazs|haagen-dazs|haagen dazs
Ben & Jerry's|ben and jerrys
Kung Fu Tea
Gong Cha
Sharetea
Coco|coco fresh tea
Robeks
Planet Smoothie
Nekter|nekter juice bar
Wingstreet|wing street
Wing Zone
Wings Over
Pizza Inn
Pizza Ranch
Hot 'n Now|hot n now
Good Times|good times burgers
Spangles
Amigos|amigos/kings classic
Zantigo
Sneaky Pete's|sneaky petes
Nedick's|nedicks
Horn & Hardart|automat
Gino's|ginos
Carrols
Wetson's|wetsons
Henry's Hamburgers|henrys
Biff-burger|biff burger
Royal Castle
Lum's|lums
Pup 'n' Taco|pup n taco
Naugles
D'Lites|dlites
Wuv's|wuvs
Swensen's|swensens
""", ['Name a fast food chain'], FOOD)
simple('icecream', """
Vanilla
Chocolate
Strawberry
Mint chocolate chip|mint chip|mint
Cookies and cream|cookies n cream|cookies & cream|oreo
Cookie dough|chocolate chip cookie dough
Rocky road
Butter pecan
Neapolitan
Chocolate chip
Pistachio
Coffee
Moose Tracks
Birthday cake|cake batter
Salted caramel|caramel
Toffee|heath bar|heath|english toffee
Peanut butter|peanut butter cup
Rainbow sherbet|sherbet
Cherry|cherry garcia
Cotton candy
French vanilla
Rum raisin
Butterscotch
Black raspberry
Bubble gum|bubblegum
Peach
Banana
Coconut
Pralines and cream|praline
Chunky Monkey
Phish Food
Half Baked
Blueberry
Raspberry
Orange sherbet|orange|orange cream|creamsicle
Cinnamon
Honey
Dulce de leche
Fudge ripple|fudge swirl
Mango
Lemon
Spumoni
Green tea|matcha
Black cherry
Maple walnut
Eggnog
Pumpkin|pumpkin spice
Peppermint|peppermint stick|candy cane
Hazelnut
Red velvet
Caramel swirl
Banana split
Espresso
Dark chocolate
White chocolate
Chocolate peanut butter
Snickers
M&M
Butterfinger
Watermelon
Grape
Sweet cream
Malt|malted milk|chocolate malt
Almond|chocolate almond
Gingerbread
Mississippi mud
Death by chocolate
Tonight Dough
Thin mint|girl scout cookie|girl scout thin mint
Maple bacon|bacon
Vanilla bean
Strawberry shortcake
S'mores|smores
Brownie|brownie batter|chocolate fudge brownie
Strawberry Swirl
Strawberry banana
Chocolate covered strawberry|chocolate strawberry
Chocolate cherry|cherry chocolate chip|cherry cordial
Chocolate Orange
Chocolate marshmallow|marshmallow
Mocha
Key lime|key lime pie
Cheesecake|strawberry cheesecake
Cookie butter|biscoff
Peanut butter and jelly|pb&j
Peanut Butter Fudge
Banana pudding
Peach cobbler
Butter brickle
Black walnut
Maple
Banana Nut
Coconut Almond Fudge|almond fudge
Tutti frutti
Blackberry|blackberry cobbler
Raspberry ripple
Blueberry Cheesecake
Cinnamon Toast Crunch
Raspberry Truffle
Lavender|lavender honey
Lemon custard|lemon meringue
Tiramisu
Stracciatella
Chubby Hubby
Americone Dream
Peppermint Bark
Tin Roof Sundae|tin roof
Heavenly Hash
Ube
Superman
Blue moon
Grape-Nut|grape nut|grapenut
Teaberry
Huckleberry
Taro
Black sesame
Red bean
Lychee
Horchata
Churro
Mexican chocolate
Amaretto
Fior di latte
Jamoca Almond Fudge|jamoca
Durian
Pandan
Lime sherbet|lime
Earl Grey
Chai
Cereal milk
Bear claw
Gianduja
Amarena
Daiquiri ice
Gold Medal Ribbon
Marionberry
Passion fruit
Guava
Avocado
Sweet corn
Olive oil
Bourbon|whiskey
Guinness|stout
Brown butter
Playdough
Kulfi
Saffron
Cardamom
Thai tea
Vietnamese coffee
Tres leches
Snickerdoodle
Rose|rosewater
Paan
Zabaglione|zabaione
Bacio
Jackfruit
Licorice|black licorice
Cannoli
Cassata
Java chip|coffee chip|espresso chip
Cappuccino
Graham Cracker|graham central station
Bananas Foster
Apple pie
Carrot cake
German chocolate cake|german chocolate
Wedding cake
Yellow Cake
Cookie monster
Monster cookie
Fruity Pebbles|fruity cereal|lucky charms
Animal Cookie
Samoa|caramel delight
Twix
Kit Kat
Milky Way
Pecan Praline
Turtle|caramel turtle
Caramel pecan
Grasshopper
Mint Oreo|mint cookies and cream
Dutch chocolate|belgian chocolate|swiss chocolate
Orange creamsicle|dreamsicle
Pineapple|pineapple coconut|piña colada|pina colada
Sour Apple
Blue raspberry
Tiger tail
Root beer|root beer float
Irish Cream|baileys
Grand Marnier
Goat cheese|goat cheese and cherry
Basil
Garlic
Lobster
Wasabi
Jalapeño
Chili chocolate|spicy chocolate
Charcoal|black
Buttermilk
Brown sugar|brown sugar cinnamon
Custard|frozen custard|egg custard
Butter
Butter almond
Toasted almond
Toasted coconut
Toasted marshmallow
Burnt sugar|burnt caramel|crème brûlée|creme brulee
Rice Pudding|arroz con leche
Baklava
Halva|tahini
Date|date shake
Fig|fig and honey
Pear
Pomegranate
Cranberry
Boysenberry
Violet
Hokey pokey
Goody goody gum drops
Rainbow
Clotted cream
Rhubarb|strawberry rhubarb
""", ['Name an ice cream flavor'], FOOD)
simple('soda', """
Coke|coca cola|coca-cola
Pepsi
Sprite
Dr Pepper|doctor pepper
Mountain Dew|mtn dew
Diet Coke
Fanta
Root beer|barqs|mug
7UP|7 up|seven up
Ginger ale|canada dry
Coke Zero|coca cola zero
A&W|a and w|a and w root beer
Pepsi Zero|pepsi max|pepsi zero sugar
Diet Dr Pepper|dr pepper zero
Sunkist|orange soda
Mello Yello
Cherry Coke
Sierra Mist|starry|mist
Diet Pepsi
Crush|orange crush
Mug Root Beer
Wild Cherry Pepsi|cherry pepsi|pepsi wild cherry
Code Red|mountain dew code red
Schweppes
Sprite Zero
Club soda|seltzer|tonic water|tonic
Mr. Pibb|pibb|pibb xtra
RC Cola|rc
Cream soda
Fresca
Squirt
Big Red
Diet Mountain Dew|diet dew
Cherry Dr Pepper|dr pepper cherry
Mexican Coke
Caffeine Free Coke|caffeine free diet coke
Sprite Cranberry
Pepsi Blue
Cherry 7UP
San Pellegrino|sanpellegrino|limonata|aranciata
Strawberry soda
Pineapple soda
Peach soda|peach fanta|peach nehi
Welch's grape soda|welchs
Mountain Dew Voltage|voltage
Mountain Dew Live Wire|live wire|livewire
Kickstart|mountain dew kickstart
Pitch Black|mountain dew pitch black
Dr Thunder
Sam's Cola|sams cola|sams choice
Big K
Hires
Sprecher
Virgil's|virgils
Fever-Tree|fever tree
Orangina
Mirinda
Manzanita Sol
Sidral Mundet|sidral
Malta
Ting
Cactus Cooler
Green River
Polar
Jarritos
Cheerwine
Surge
Jones Soda|jones
Faygo
Tab
IBC|ibc root beer
Stewart's|stewarts
Crystal Pepsi
Jolt|jolt cola
Slice
Ginger beer|reeds
Izze
Dr. Brown's|dr browns
Zevia
New Coke
Sun Drop|sundrop
Vernors
Shasta
Grape soda
Vanilla Coke
Pepsi Free
Dr Pepper Ten
Mountain Dew White Out|white out
Dr Pepper Cream Soda
Pepsi One
Pepsi Twist
Pepsi Nitro|nitro pepsi
Pepsi Mango
Pepsi Throwback|pepsi real sugar
Baja Blast
Olipop
Poppi
Moxie
Ski
Ale-8-One|ale 8|ale 8 one
Nehi
Inca Kola|kola
Irn-Bru|irn bru
Ramune
Bubble Up
Boylan
Dad's Root Beer|dads
Frostie
NuGrape
Tahitian Treat
Bundaberg
Seagram's|seagrams|seagram's ginger ale
Hansen's|hansens
Lemon-lime|lemon lime soda
Birch beer
Sarsaparilla|sasparilla
Cola
Black cherry|black cherry soda
Kickapoo
Coke Blak|coca-cola blak
Sprite Remix
Josta
OK Soda
Mist Twst
Dr. Perky|dr perky
Mountain Lightning
Chek
Vess
Cott
White Rock
Double Cola
Grapico
Nesbitt's|nesbitts
Canfield's|50/50
Jolly Good
Dang!|dang
Wbc|goose island root beer
Buffalo Rock
Red Rock
Blenheim
Northern Neck Ginger Ale|northern neck
Foxon Park
Manhattan Special
Cel-Ray|cel ray
Henry Weinhard's|henry weinhards
Thomas Kemper
Maine Root
Fitz's|fitzs
Abita Root Beer|abita
Red Cream Soda
Dr. Enuf|dr enuf
Dr. K
Big Shot
Sangria Señorial|sangria senorial
Topo Chico
Sioux City
Culture Pop
United Sodas
Thums Up
Limca
Lilt
Vimto
Mezzo Mix
Almdudler
Club-Mate|club mate
Rivella
Kinnie
Guarana Antarctica|guarana
Penafiel
Colombiana
Postobon
Materva
Ironbeer
Jupina
Kola Champagne|champagne cola
Coco Rico
D&G|d&g kola champagne
Bigga
Pony Malta
Milkis
Chilsung Cider
Melon soda
L&P
Stoney
Sparletta
Appletiser
Julmust
Tarhun|tarkhun
Baikal
Tizer
Dandelion and burdock|dandelion & burdock
R. White's|r whites lemonade
Lucozade
Rubicon
Bitter Lemon
Chinotto
Cedrata|tassoni
Fritz-Kola|fritz kola
Afri-Cola|afri cola
Spezi
Bionade
Trocadero
Faxe Kondi
Solo
Kvass
Mitsuya Cider
Campa Cola
Pakola
F&N|f&n
Sarsi
Royal Tru-Orange|royal
Kirks
Lift
Passiona
Iron Brew
Grapetiser
Krest
Bitter Kas|kas
La Casera
Spindrift
LaCroix|la croix
Bubly
AHA
Waterloo
Humm
Coca-Cola Starlight|starlight
Coca-Cola Spiced|coke spiced
Coca-Cola Life|coke life
Citra
Orbitz
Major Melon
Spark
Game Fuel
Diet Rite
Diet 7UP
dnL|dnl
Like Cola
Aspen|aspen soda
Teem
Upper 10
Kick
Rondo
Quirst
Wink
Delaware Punch
Minute Maid orange soda|minute maid
Orange Cream Soda|orange creamsicle soda
Lime Soda
Blue cream soda|blue raspberry soda|blue soda
Cotton Candy Soda
Egg cream
Phosphate|cherry phosphate
Italian soda
Ice cream soda|ice cream float|root beer float|coke float
Cherry limeade
Dirty soda|dirty dr pepper
""", ['Name a soda'], FOOD)
simple('vacity', """
Richmond
Virginia Beach
Norfolk
Alexandria
Arlington
Charlottesville
Roanoke
Williamsburg
Newport News
Chesapeake
Hampton
Fredericksburg
Lynchburg
Petersburg
Portsmouth
Blacksburg
Harrisonburg
Fairfax
Manassas
Suffolk
Leesburg
Winchester
Danville
Staunton
Reston
Midlothian
Glen Allen
Mechanicsville
Hopewell
Colonial Heights
Chester
Ashland
Yorktown
Jamestown
Salem
Bristol
Waynesboro
Lexington
Radford
Christiansburg
Culpeper
Front Royal
Herndon
Vienna
Falls Church
McLean
Tysons|tysons corner
Woodbridge
Centreville
Chantilly
Sterling
Ashburn
Annandale
Springfield
Stafford
Short Pump
Warrenton
Abingdon
Wytheville
Martinsville
Farmville
Emporia
South Hill
Smithfield
Poquoson
Luray
Middleburg
Bedford
Galax
Covington
Tappahannock
Kilmarnock
Cape Charles
Chincoteague
Gloucester
West Point
Powhatan
Goochland
Sandston
Highland Springs
Doswell
Colonial Beach
Lorton
Vinton
Pulaski
Marion
Strasburg
Woodstock
New Market
Gainesville
Haymarket
Quantico
Dumfries
Occoquan
Purcellville
Berryville
Orange
Louisa
Bowling Green
Blackstone
""", ['Name a city or town in Virginia'], MIX)
simple('olysport', """
Swimming
Gymnastics
Track and field|athletics|track|running
Basketball
Soccer|football
Volleyball
Tennis
Diving
Boxing
Wrestling
Beach volleyball
Cycling|biking
Golf
Rowing
Weightlifting
Fencing
Archery
Judo
Table tennis|ping pong
Badminton
Water polo
Taekwondo
Equestrian|horseback riding|horse riding
Sailing
Shooting
Triathlon
Field hockey|hockey
Rugby|rugby sevens
Skateboarding
Surfing
Baseball
Softball
Karate
Handball
Canoeing|kayaking|canoe|kayak
Sport climbing|climbing|rock climbing
Modern pentathlon|pentathlon
Trampoline
Artistic swimming|synchronized swimming
Breaking|breakdancing
""", ['Name a sport that has been in the Summer Olympics since 2016'], SP)
simple('flower', """
Rose
Tulip
Daisy
Sunflower
Lily
Orchid
Daffodil
Carnation
Lavender
Dandelion
Poppy
Violet
Iris
Hydrangea
Peony
Marigold
Lilac
Hibiscus
Chrysanthemum|mum|mums
Jasmine
Petunia
Pansy
Azalea
Magnolia
Wildflowers|wildflower
Clover
Tiger lily
Calla lily
Daylily|day lily
Water lily
Gerbera daisy|gerbera
Crape myrtle|crepe myrtle
Impatiens
Goldenrod
Queen Anne's lace|queen annes lace
Forsythia
Cosmos
Phlox
Geranium
Lotus
Gardenia
Begonia
Zinnia
Snapdragon
Buttercup
Bluebell
Hyacinth
Morning glory
Honeysuckle
Bluebonnet
Baby's breath|babys breath
Black-eyed Susan|black eyed susan
Forget-me-not|forget me not
Foxglove
Gladiolus
Dahlia
Camellia
Rhododendron
Wisteria
Poinsettia
Amaryllis
Crocus
Primrose
Aster
Freesia
Ranunculus
Anemone
Delphinium
Sweet pea
Lupine
Bird of paradise
Plumeria
Dogwood
Cherry blossom
Lily of the valley
Coneflower|echinacea
Hollyhock
Nasturtium
Bougainvillea
Bleeding heart
Columbine
Larkspur
Yarrow
Thistle
Heather
Edelweiss
Protea
Jonquil
Narcissus
Stargazer lily|stargazer
Lisianthus
Alstroemeria|peruvian lily
Sweet William
Dianthus
Verbena
Lantana
Salvia
Bee balm
Milkweed
Coreopsis
Shasta daisy
Trillium
Lady's slipper|lady slipper|ladys slipper
Virginia bluebells
Mountain laurel
Clematis
Passionflower|passion flower
Moonflower
Cockscomb|celosia
Canna lily|canna
Hellebore|lenten rose
Snowdrop
Apple blossom
Orange blossom
Stock
Easter lily
Tuberose
Oleander
Lobelia
Alyssum
Portulaca|moss rose
Allium
Agapanthus|lily of the nile
African violet
Christmas cactus
Peace lily
Anthurium
Heliconia
Bromeliad
Vinca|periwinkle
Hosta
Trumpet vine
Calendula
Gentian
Fuchsia
Bachelor's button|cornflower|bachelor button
Gaillardia|blanket flower
Oxeye daisy
African daisy|osteospermum
English daisy
Corpse flower
Scabiosa
Heliotrope
Ageratum
Amaranth|love-lies-bleeding
Four o'clock|four o'clocks
Evening primrose
Night-blooming cereus|queen of the night
Stephanotis
Ylang-ylang|ylang ylang
Mandevilla
Ixora
Bottlebrush
Banksia
Waratah
Kangaroo paw
Wattle|golden wattle
Jacaranda
Rose of Sharon
Mock orange
Spirea
Weigela
Viburnum|snowball bush
Butterfly bush|buddleia
Tree Peony
Cyclamen
Kalanchoe
Gloxinia
Phalaenopsis|moth orchid
Cattleya
Dendrobium
Cymbidium
Vanda
Oncidium
Jack-in-the-pulpit|jack in the pulpit
Bloodroot
Mayapple
Dutchman's breeches
Spring beauty
Trout lily
Wood anemone
Hepatica
Indian paintbrush|paintbrush
California poppy
Mariposa lily
Fireweed
Monkshood|aconite|wolfsbane
Cardinal flower
Joe-Pye weed|joe pye weed
Ironweed
Blazing star|liatris|gayfeather
Butterfly weed
Wild rose|dog rose|rugosa
Tea rose|hybrid tea
Cabbage Rose
Climbing Rose
Cape Jasmine
Star jasmine|confederate jasmine
Sweet olive|osmanthus
Daphne
Nicotiana|flowering tobacco
Angel's trumpet|brugmansia|datura
Astilbe
Coral bells|heuchera
Sedum|stonecrop
Ice Plant
Red hot poker|torch lily|kniphofia
Grape hyacinth|muscari
Scilla|squill
Fritillaria|crown imperial|checkered lily
Winter Aconite
Colchicum|autumn crocus
Paperwhite|paperwhites
Ixia
Crocosmia|montbretia
Nerine
Spider lily|lycoris|surprise lily|naked ladies
Rain lily
Clivia
Oxalis|shamrock
Statice
Strawflower
Globe amaranth|gomphrena
Bells of Ireland
Love-in-a-mist|nigella
Sweet rocket|dame's rocket
Wallflower
Candytuft
Rock cress|aubrieta
Creeping phlox|moss phlox
Sea thrift|armeria
Russian Sage
Catmint|nepeta
Speedwell|veronica
Balloon flower|platycodon
Bellflower|campanula|canterbury bells
Harebell
Torenia|wishbone flower
Nemesia
Diascia
Calibrachoa|million bells
Bacopa
Scaevola|fan flower
Gazania
Felicia|blue daisy
Marguerite|marguerite daisy
Feverfew
Chamomile
Tansy
Borage
Lungwort|pulmonaria
Siberian Iris
Bearded iris
Japanese iris
Dutch iris
Louisiana iris
Flag|blue flag|yellow flag
Sego lily
Glacier lily
Bitterroot
Pasqueflower|pasque flower
Prairie smoke
Shooting star
Camas
Flame azalea
Trailing Arbutus|mayflower
Yucca|yucca flower
Saguaro blossom|saguaro cactus blossom
Ocotillo
Desert marigold
Cactus Flower
Pua Aloalo|yellow hibiscus
Lehua|ohia lehua
Pikake
Naupaka
Ilima
Tiare|tahitian gardenia
Kowhai
Pohutukawa
Sturt's desert pea
Flannel flower
Cooktown orchid
King protea
Strelitzia
Flame lily|gloriosa
Sacred Lotus
Rafflesia|titan arum
Alpine Rose
Red Poppy|flanders poppy|corn poppy
Opium poppy
Iceland poppy
Oriental poppy
Himalayan blue poppy|blue poppy
Welsh poppy
Matilija poppy
""", ['Name a flower'], MIX)

# ── New Closest families ──
def _idx(ds): return {e['d']: i for i, e in enumerate(DS[ds])}
PL = _idx('planet')
P_YEAR = {'Mercury': 0.24, 'Venus': 0.62, 'Earth': 1.0, 'Mars': 1.88, 'Jupiter': 11.9, 'Saturn': 29.5, 'Uranus': 84.0, 'Neptune': 165.0}
P_DIAM = {'Mercury': 4879, 'Venus': 12104, 'Earth': 12742, 'Mars': 6779, 'Jupiter': 139820, 'Saturn': 116460, 'Uranus': 50724, 'Neptune': 49244}
P_DIST = {'Mercury': 0.39, 'Venus': 0.72, 'Earth': 1.0, 'Mars': 1.52, 'Jupiter': 5.2, 'Saturn': 9.58, 'Uranus': 19.2, 'Neptune': 30.1}
for t, s in [(2, '2 Earth years'), (20, '20 Earth years'), (100, '100 Earth years')]:
    closest(f'Name the planet whose trip around the Sun takes closest to {s}', SCI, 'k-planet-year', 'planet', t, s, {PL[k]: [v] for k, v in P_YEAR.items()},
            lambda v: (f'{v:.2f}' if v < 2 else f'{v:g}') + ' Earth years', 'ratio', 6)
for t, s in [(6000, '6,000 km'), (50000, '50,000 km')]:
    closest(f'Name the planet with a diameter closest to {s} (Earth is about 12,700 km)', SCI, 'k-planet-size', 'planet', t, s, {PL[k]: [v] for k, v in P_DIAM.items()},
            lambda v: f'{v:,.0f} km', 'ratio', 6)
for t, s in [(0.5, 'half as far'), (10, '10 times as far')]:
    closest(f'Name the planet that sits closest to {s} from the Sun as Earth does', SCI, 'k-planet-dist', 'planet', t, s + ' as Earth', {PL[k]: [v] for k, v in P_DIST.items()},
            lambda v: f'{v:g}x Earth', 'ratio', 6)

SB = {'Packers': [1967, 1968, 1997, 2011], 'Jets': [1969], 'Chiefs': [1970, 2020, 2023, 2024], 'Colts': [1971, 2007],
      'Cowboys': [1972, 1978, 1993, 1994, 1996], 'Dolphins': [1973, 1974], 'Steelers': [1975, 1976, 1979, 1980, 2006, 2009],
      'Raiders': [1977, 1981, 1984], '49ers': [1982, 1985, 1989, 1990, 1995], 'Commanders': [1983, 1988, 1992], 'Bears': [1986],
      'Giants': [1987, 1991, 2008, 2012], 'Broncos': [1998, 1999, 2016], 'Rams': [2000, 2022], 'Ravens': [2001, 2013],
      'Patriots': [2002, 2004, 2005, 2015, 2017, 2019], 'Buccaneers': [2003, 2021], 'Saints': [2010], 'Seahawks': [2014], 'Eagles': [2018, 2025]}
assert sorted(y for v in SB.values() for y in v) == list(range(1967, 2026))
NFLI = {t['nick']: i for i, t in enumerate(NFL)}
for t in [1970, 1986, 2001, 2010, 2018]:
    closest(f'Name an NFL team that won a Super Bowl played closest to {t}', SP, 'k-sbyear', 'nfl', t, str(t), {NFLI[k]: v for k, v in SB.items()}, fmt_yr, 'abs', 12)
for t in [3, 5]:
    closest(f'Name an NFL team with closest to {t} Super Bowl wins (through the February 2025 game)', SP, 'k-sbwins', 'nfl', t, f'{t} wins',
            {i: [len(SB.get(tm['nick'], []))] for i, tm in enumerate(NFL)}, lambda v: f'{int(v)} wins', 'abs', 4)
NBAC = {'Lakers': [1980, 1982, 1985, 1987, 1988, 2000, 2001, 2002, 2009, 2010, 2020], 'Celtics': [1981, 1984, 1986, 2008, 2024], '76ers': [1983],
        'Pistons': [1989, 1990, 2004], 'Bulls': [1991, 1992, 1993, 1996, 1997, 1998], 'Rockets': [1994, 1995], 'Spurs': [1999, 2003, 2005, 2007, 2014],
        'Heat': [2006, 2012, 2013], 'Mavericks': [2011], 'Warriors': [2015, 2017, 2018, 2022], 'Cavaliers': [2016], 'Raptors': [2019],
        'Bucks': [2021], 'Nuggets': [2023], 'Thunder': [2025]}
assert sorted(y for v in NBAC.values() for y in v) == list(range(1980, 2026))
NBAI = {t['nick']: i for i, t in enumerate(NBA)}
for t in [1983, 2011, 2019]:
    closest(f'Name an NBA team that won the championship closest to {t} (1980 or later)', SP, 'k-nbayear', 'nba', t, str(t), {NBAI[k]: v for k, v in NBAC.items()}, fmt_yr, 'abs', 12)

DIS = """Frozen;2013
The Lion King|lion king;1994
Aladdin;1992
Beauty and the Beast;1991
The Little Mermaid|little mermaid;1989
Moana;2016
Cinderella;1950
Snow White and the Seven Dwarfs|snow white;1937
Encanto;2021
Tangled;2010
Mulan;1998
Zootopia;2016
Frozen II|frozen 2;2019
Bambi;1942
Dumbo;1941
Pinocchio;1940
Peter Pan;1953
Sleeping Beauty;1959
The Jungle Book|jungle book;1967
101 Dalmatians|one hundred and one dalmatians|101 dalmations;1961
Lilo & Stitch|lilo and stitch;2002
Hercules;1997
Pocahontas;1995
Tarzan;1999
Alice in Wonderland;1951
Lady and the Tramp;1955
The Princess and the Frog|princess and the frog;2009
Wreck-It Ralph|wreck it ralph;2012
Big Hero 6|big hero six;2014
The Hunchback of Notre Dame|hunchback of notre dame|hunchback;1996
Robin Hood;1973
The Aristocats|aristocats;1970
The Emperor's New Groove|emperors new groove;2000
Fantasia;1940
The Fox and the Hound|fox and the hound;1981
The Sword in the Stone|sword in the stone;1963
The Rescuers|rescuers;1977
Winnie the Pooh (the 1977 Many Adventures film and the 2011 film)|winnie the pooh|the many adventures of winnie the pooh|many adventures of winnie the pooh|pooh;1977,2011
Oliver & Company|oliver and company;1988
Moana 2;2024
Zootopia 2;2025
Wish;2023
Raya and the Last Dragon|raya;2021
Bolt;2008
Treasure Planet;2002
Atlantis: The Lost Empire|atlantis;2001
Brother Bear;2003
Meet the Robinsons;2007
Chicken Little;2005
The Great Mouse Detective|great mouse detective;1986
The Black Cauldron|black cauldron;1985
Ralph Breaks the Internet;2018
Strange World;2022
The Rescuers Down Under|rescuers down under;1990
Fantasia 2000;1999,2000
Dinosaur;2000
Home on the Range;2004
The Adventures of Ichabod and Mr. Toad|ichabod and mr toad|adventures of ichabod and mr toad|ichabod and mr. toad|ichabod|mr toad|mr. toad|ichabod and mister toad;1949
Fun and Fancy Free;1947
Melody Time;1948
Make Mine Music;1946
Saludos Amigos;1942,1943
The Three Caballeros|three caballeros|3 caballeros;1944,1945"""
dis = [(l.split(';')[0], [int(y) for y in l.split(';')[1].split(',')]) for l in DIS.split('\n')]   # a film can carry two years (premiere abroad, then US release)
add_ds('disney', [(n.split('|')[0], n.split('|')[1:]) for n, _ in dis])
rare('Name a Walt Disney Animation movie (Pixar does not count)', POP, 'disney', 'disney', range(len(dis)))
for t in [1945, 1965, 1985, 2005]:
    closest(f'Name a Walt Disney Animation movie released closest to {t}', POP, 'k-disney', 'disney', t, str(t), {i: ys for i, (_, ys) in enumerate(dis)}, fmt_yr, 'abs', 20)
SWF = """The Empire Strikes Back|empire strikes back|empire|episode 5|episode v;1980
A New Hope|star wars|episode 4|episode iv;1977
Return of the Jedi|episode 6|episode vi;1983
The Force Awakens|force awakens|episode 7|episode vii;2015
The Phantom Menace|phantom menace|episode 1|episode i;1999
Revenge of the Sith|episode 3|episode iii;2005
Rogue One;2016
The Last Jedi|last jedi|episode 8|episode viii;2017
Attack of the Clones|episode 2|episode ii;2002
The Rise of Skywalker|rise of skywalker|episode 9|episode ix;2019
Solo;2018"""
swf = [(l.split(';')[0], int(l.split(';')[1])) for l in SWF.split('\n')]
add_ds('swfilm', [(n.split('|')[0], n.split('|')[1:]) for n, _ in swf])
for t in [1990, 2010]:
    closest(f'Name a live-action Star Wars movie released closest to {t}', POP, 'k-swfilm', 'swfilm', t, str(t), {i: [y] for i, (_, y) in enumerate(swf)}, fmt_yr, 'abs', 25)
BP = """Titanic;1997
Forrest Gump;1994
The Godfather|godfather;1972
Oppenheimer;2023
Gladiator;2000
The Lord of the Rings: The Return of the King|return of the king|lord of the rings;2003
Parasite;2019
Schindler's List|schindlers list;1993
Rocky;1976
The Silence of the Lambs|silence of the lambs;1991
Braveheart;1995
Everything Everywhere All at Once|everything everywhere;2022
The Departed|departed;2006
Slumdog Millionaire;2008
Casablanca;1943
Gone with the Wind;1939
The Sound of Music|sound of music;1965
No Country for Old Men;2007
American Beauty;1999
Moonlight;2016
Green Book;2018
Argo;2012
The King's Speech|kings speech;2010
12 Years a Slave|twelve years a slave;2013
The Shape of Water|shape of water;2017
Spotlight;2015
Birdman;2014
A Beautiful Mind|beautiful mind;2001
Chicago;2002
Million Dollar Baby;2004
Crash;2005
The Hurt Locker|hurt locker;2009
The Artist|artist;2011
Shakespeare in Love;1998
The English Patient|english patient;1996
Dances with Wolves;1990
Unforgiven;1992
Rain Man;1988
Nomadland;2020
CODA;2021
Anora;2024
The Godfather Part II|godfather part 2|godfather 2|godfather part ii;1974
Driving Miss Daisy;1989
Platoon;1986
Amadeus;1984
One Flew Over the Cuckoo's Nest|one flew over the cuckoos nest|cuckoos nest;1975
Annie Hall;1977
The Sting|sting;1973
Kramer vs. Kramer|kramer vs kramer;1979
Gandhi;1982
The Deer Hunter|deer hunter;1978
Out of Africa;1985
The Last Emperor|last emperor;1987
Terms of Endearment;1983
Ordinary People;1980
Chariots of Fire;1981"""
bp = [(l.split(';')[0], int(l.split(';')[1])) for l in BP.split('\n')]
add_ds('bestpic', [(n.split('|')[0], n.split('|')[1:]) for n, _ in bp])
rare('Name a movie that won Best Picture at the Oscars (1972 or later, plus a few classics)', POP, 'bestpic', 'bestpic', range(len(bp)))
for t in [1980, 1996, 2012]:
    closest(f'Name a Best Picture winner from closest to {t}', POP, 'k-bestpic', 'bestpic', t, str(t), {i: [y] for i, (_, y) in enumerate(bp)}, fmt_yr, 'abs', 15)
CITY_POP = {'New York': 8.80, 'Los Angeles': 3.90, 'Chicago': 2.75, 'Houston': 2.30, 'Phoenix': 1.61, 'Philadelphia': 1.60, 'San Antonio': 1.43,
            'San Diego': 1.39, 'Dallas': 1.30, 'San Jose': 1.01, 'Austin': 0.96, 'Jacksonville': 0.95, 'Fort Worth': 0.92, 'Columbus': 0.91,
            'Indianapolis': 0.89, 'Charlotte': 0.87, 'San Francisco': 0.87, 'Seattle': 0.74, 'Denver': 0.72, 'Washington, D.C.': 0.69,
            'Nashville': 0.69, 'Oklahoma City': 0.68, 'El Paso': 0.68, 'Boston': 0.68, 'Portland': 0.65, 'Las Vegas': 0.64, 'Detroit': 0.64,
            'Memphis': 0.63, 'Louisville': 0.63, 'Baltimore': 0.59}
CT = _idx('city30'); assert sorted(CITY_POP) == sorted(CT)
for t, s in [(0.7, '700,000'), (1.0, '1 million'), (2.5, '2.5 million')]:
    closest(f'Name one of the 30 biggest US cities with a population closest to {s} (city limits, 2020 Census)', MIX, 'k-citypop', 'city30', t, s,
            {CT[k]: [v] for k, v in CITY_POP.items()}, lambda v: f'{v:.2f}M', 'ratio', 3)

# ── Variety-first scheduler ──
def build_rounds_v2(mode, seen, frozen, per_round=8):
    q_index = {p['q']: i for i, p in enumerate(PROMPTS)}
    rounds = [[q_index[q] for q in r] for r in frozen]
    used = {i for r in rounds for i in r}
    rng = random.Random(2026 if mode == 'r' else 2027)
    pool = [i for i, p in enumerate(PROMPTS) if p['m'] == mode and p['q'] not in seen and i not in used]
    grp = lambda i: KGROUP.get(PROMPTS[i]['kind']) or GROUP.get(PROMPTS[i]['ds'], PROMPTS[i]['ds'])
    is_letter = lambda i: PROMPTS[i]['kind'].endswith(('-start', '-has', '-end'))
    last_used, kind_uses = {}, {}
    for rn, r in enumerate(rounds):
        for i in r:
            last_used[grp(i)] = rn; kind_uses[PROMPTS[i]['kind']] = kind_uses.get(PROMPTS[i]['kind'], 0) + 1
    while True:
        rn = len(rounds)
        by_group = {}
        for i in pool:
            by_group.setdefault(grp(i), []).append(i)
        # least recently used groups first; brand-new topics win ties
        order = sorted(by_group, key=lambda g: (last_used.get(g, -99), rng.random()))
        repeats_left = 0 if mode == 'r' else 2      # topics allowed to return from the round just before
        picked, letters, cats = [], 0, {}
        for g in order:
            if len(picked) >= per_round: break
            cands = sorted((i for i in by_group[g] if kind_uses.get(PROMPTS[i]['kind'], 0) < 3), key=lambda i: (kind_uses.get(PROMPTS[i]['kind'], 0), is_letter(i), rng.random()))
            choice = next((i for i in cands if not (is_letter(i) and letters >= (1 if rn < 8 else 2)) and cats.get(PROMPTS[i]['c'], 0) < (3 if (mode == 'r' and rn < 8) else 4)), None)
            if choice is None: continue
            if last_used.get(g, -99) >= rn - 1:
                if repeats_left <= 0: continue
                repeats_left -= 1
            picked.append(choice); letters += is_letter(choice); cats[PROMPTS[choice]['c']] = cats.get(PROMPTS[choice]['c'], 0) + 1
        if len(picked) < per_round: break
        # a round is only worth keeping if most of it comes from topics that did not appear last round
        for i in picked:
            pool.remove(i); last_used[grp(i)] = rn; kind_uses[PROMPTS[i]['kind']] = kind_uses.get(PROMPTS[i]['kind'], 0) + 1
        rng.shuffle(picked); rounds.append(picked)
    return rounds
