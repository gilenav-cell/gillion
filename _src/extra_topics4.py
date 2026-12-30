# Batch 5: strictly one-of-a-kind questions. Every topic below is used exactly once.
TV_, MUS = 'TV & Movies', 'Music'

DEX = """Bulbasaur Ivysaur Venusaur Charmander Charmeleon Charizard Squirtle Wartortle Blastoise Caterpie Metapod Butterfree Weedle Kakuna Beedrill
Pidgey Pidgeotto Pidgeot Rattata Raticate Spearow Fearow Ekans Arbok Pikachu Raichu Sandshrew Sandslash Nidoran-F Nidorina Nidoqueen Nidoran-M Nidorino
Nidoking Clefairy Clefable Vulpix Ninetales Jigglypuff Wigglytuff Zubat Golbat Oddish Gloom Vileplume Paras Parasect Venonat Venomoth Diglett Dugtrio
Meowth Persian Psyduck Golduck Mankey Primeape Growlithe Arcanine Poliwag Poliwhirl Poliwrath Abra Kadabra Alakazam Machop Machoke Machamp Bellsprout
Weepinbell Victreebel Tentacool Tentacruel Geodude Graveler Golem Ponyta Rapidash Slowpoke Slowbro Magnemite Magneton Farfetch'd Doduo Dodrio Seel
Dewgong Grimer Muk Shellder Cloyster Gastly Haunter Gengar Onix Drowzee Hypno Krabby Kingler Voltorb Electrode Exeggcute Exeggutor Cubone Marowak
Hitmonlee Hitmonchan Lickitung Koffing Weezing Rhyhorn Rhydon Chansey Tangela Kangaskhan Horsea Seadra Goldeen Seaking Staryu Starmie Mr.Mime Scyther
Jynx Electabuzz Magmar Pinsir Tauros Magikarp Gyarados Lapras Ditto Eevee Vaporeon Jolteon Flareon Porygon Omanyte Omastar Kabuto Kabutops Aerodactyl
Snorlax Articuno Zapdos Moltres Dratini Dragonair Dragonite Mewtwo Mew""".split()
assert len(DEX) == 151 and DEX[24] == 'Pikachu' and DEX[99] == 'Voltorb' and DEX[149] == 'Mewtwo'
DEXNAME = {'Nidoran-F': ('Nidoran (female)', ['nidoran', 'nidoran f', 'nidoran girl']), 'Nidoran-M': ('Nidoran (male)', ['nidoran m', 'nidoran boy']),
           'Mr.Mime': ('Mr. Mime', ['mr mime', 'mister mime']), "Farfetch'd": ("Farfetch'd", ['farfetchd', 'farfetched'])}
POKE_TOP = """Pikachu Charizard Bulbasaur Squirtle Charmander Mewtwo Eevee Jigglypuff Snorlax Meowth Mew Gengar Psyduck Magikarp Gyarados Dragonite
Blastoise Venusaur Raichu Ditto Onix Lapras Geodude Pidgey Rattata Zubat Butterfree Caterpie Vulpix Arcanine Machamp Alakazam Slowpoke Cubone
Articuno Zapdos Moltres Togepi""".split()
order = [p for p in POKE_TOP if p in DEX] + [p for p in DEX if p not in POKE_TOP]
add_ds('pokemon', [DEXNAME.get(p, (p, []))[0:1] + (DEXNAME.get(p, (p, []))[1],) if p in DEXNAME else (p, []) for p in order])
rare('Name one of the original 151 Pokemon', POP, 'pokemon', 'pokemon', range(151))
closest('Name the original Pokemon whose Pokedex number is closest to 100', POP, 'k-pokedex', 'pokemon', 100, 'No. 100',
        {i: [DEX.index(p) + 1] for i, p in enumerate(order)}, lambda v: f'No. {int(v)}', 'abs', 40)

simple('grocery', """
Walmart
Kroger
Costco
Target
Publix
Whole Foods
Trader Joe's|trader joes
Aldi
Food Lion
Safeway
Wegmans
Harris Teeter
Sam's Club|sams club
Lidl
Giant
Meijer
H-E-B|heb
Albertsons
Winn-Dixie|winn dixie
Piggly Wiggly
Stop & Shop|stop and shop
ShopRite
Sprouts
The Fresh Market|fresh market
Hy-Vee|hyvee
Vons
Ralphs
Jewel-Osco|jewel
Save A Lot
WinCo
Ingles
BJ's|bjs
Giant Eagle
Acme
Fred Meyer
King Soopers
Market Basket
Hannaford
Ukrop's|ukrops
Martin's|martins|giant martin's
Farm Fresh
Ellwood Thompson's|ellwood thompsons|ellwoods
Tom Leonard's|tom leonards
Earth Fare
Lowes Foods
Amazon Fresh
Shoppers|shoppers food warehouse
Bloom
Tom Thumb
Shaw's|shaws
Price Chopper
Weis
Bi-Lo|bilo
Food City
IGA
Stater Bros.|stater brothers|stater bros
Smith's|smiths
Fry's|frys
QFC|qfc
Dillons
City Market
Food 4 Less|food for less
Pick 'n Save|pick n save
Mariano's|marianos
Star Market
Schnucks
Dierbergs
Brookshire's|brookshires
Randalls
Central Market
Fiesta Mart|fiesta
El Super
Northgate Market|northgate
Cardenas
Sedano's|sedanos
99 Ranch Market|99 ranch|ranch 99
H Mart|hmart
Patel Brothers
Erewhon
Gelson's|gelsons
Bristol Farms
Raley's|raleys
Lucky
Smart & Final|smart and final
Grocery Outlet
New Seasons
Natural Grocers
Fareway
Festival Foods
Woodman's|woodmans
Cub Foods|cub
Lunds & Byerlys|lunds|byerlys
Dominick's|dominicks
Tops
Big Y
Stew Leonard's|stew leonards
Fairway
Gristedes
Key Food
C-Town|c town|ctown
Foodtown
King Kullen
Pathmark
A&P|a and p
Waldbaum's|waldbaums
Grand Union
Redner's|redners
D'Agostino|dagostino
Associated
Food Emporium
Nob Hill
Save Mart
FoodMaxx|food maxx
Andronico's
Bottom Dollar
Harveys
Rouses
Brookshire Brothers
United Supermarkets|united
Haggen
Tesco
Sainsbury's|sainsburys
Asda
Waitrose
Loblaws
Sobeys
Carrefour
Woolworths
Coles
Berkeley Bowl
Mother's Market
Pavilions
Market of Choice
Rosauers
Super 1 Foods|super one foods
Market Street
Wild Oats
Shop 'n Save|shop n save
County Market
Kowalski's|kowalskis
Sendik's|sendiks
D&w Fresh Market
Family Fare
Busch's|buschs
Marsh
Biggs
Buehler's|buehlers
Heinen's|heinens
Dave's|daves
Marc's|marcs
Food Bazaar
Price Rite
Price Cutter
Reasor's|reasors
Homeland
Crest|crest foods
Harps
Schwegmann's|schwegmanns
Bravo
Presidente|presidente supermarket
Kash N' Karry|kash n karry
Genuardi's|genuardis
Super Fresh|superfresh
Karns
Nugget Markets|nugget
Vallarta
Superior Grocers|superior
Mitsuwa
Marukai
Nijiya
Uwajimaya
Lotte Plaza|lotte
Great Wall|great wall supermarket
Seafood City
Times Supermarket|times
Foodland
KTA
Carrs
Metro
No Frills
Real Canadian Superstore|superstore
Food Basics
FreshCo|freshco
Farm Boy
Longo's|longos
Zehrs
Fortinos
Provigo
Maxi
Super C
Save-On-Foods|save on foods
Thrifty Foods|thrifty
Co-op|coop
T&T|t&t supermarket
Choices
Morrisons
Marks & Spencer|m&s|marks and spencer
Iceland
Spar
Budgens
Booths
Dunnes|dunnes stores
SuperValu|supervalu
Auchan
Leclerc|e.leclerc
Intermarché|intermarche
Casino
Monoprix
Picard
Edeka
Rewe
Kaufland
Penny
Netto
Albert Heijn
Jumbo
Delhaize
Colruyt
Migros
Denner
Billa
Mercadona
Dia
Eroski
Pingo Doce
Continente
Esselunga
Conad
Ica
Kiwi
Rema 1000
Bilka
Biedronka
Żabka|zabka
Foodworks
Countdown
New World
Pak'nSave|pak n save
Aeon
Ito-Yokado
Seiyu
Maruetsu
E-mart|emart
Lotte Mart
Homeplus
Wellcome
ParknShop|parknshop
FairPrice|ntuc fairprice|ntuc
Cold Storage
Big C
Lotus's|tesco lotus
SM Supermarket|sm
Puregold
Soriana
Chedraui
La Comer
Bodega Aurrera
Superama
Disco
Coto
Éxito|exito
Pão de Açúcar|pao de acucar
Pick n Pay
Checkers
Lulu|lulu hypermarket
Panda
Bim
Shufersal
Rami Levy
Reliance Fresh|reliance
Big Bazaar
DMart|d-mart|dmart
Bread & Circus|bread and circus
Fresh Fields
Jitney Jungle|jitney-jungle
Delchamps
Bruno's|brunos
Food World
Big Star
Colonial Stores|colonial
Pantry Pride
Food Fair
First National|finast
Purity Supreme
Alpha Beta
Hughes|hughes markets
Furr's|furrs
Skaggs|skaggs alpha beta
Eagle|eagle food centers
National Tea|national
Red Owl
Sentry
Farmer Jack
Great Scott
Bohack
Sloan's|sloans
""", ['Name a grocery store chain'], MIX)
simple('fbpos', """
Quarterback|qb
Running back|rb|halfback|tailback|back
Wide receiver|receiver|wr|wideout
Linebacker|lb|middle linebacker|outside linebacker
Kicker|placekicker
Tight end|te
Cornerback|corner|cb
Safety|free safety|strong safety
Center
Defensive end|de|edge|edge rusher
Punter
Offensive tackle|tackle|left tackle|right tackle
Guard|offensive guard|left guard|right guard
Defensive tackle|dt|nose tackle|nose guard
Fullback|fb
Slot receiver|slot
Long snapper
Kick returner|returner|punt returner
Holder
Nickelback|nickel
Gunner
H-back
Split end
Flanker
Wingback
Dimeback|dime back
Upback|personal protector
Jammer
Kickoff specialist
""", ['Name a position on a football team'], SP)
simple('mythical', """
Dragon
Unicorn
Mermaid
Vampire
Werewolf
Zombie
Ghost
Fairy
Bigfoot|sasquatch
Loch Ness Monster|nessie|loch ness
Giant
Troll
Ogre
Goblin
Elf
Centaur
Minotaur
Phoenix
Pegasus
Cyclops
Medusa|gorgon
Leprechaun
Yeti|abominable snowman
Griffin|gryphon
Kraken
Hydra
Sphinx
Gnome
Genie|djinn
Witch
Tooth Fairy
Easter Bunny
Boogeyman|bogeyman
Frankenstein's monster|frankenstein
Grim Reaper
Demon|devil
Angel
Sea monster|sea serpent
Gremlin
Chupacabra
Pixie
Banshee
Siren
Cerberus
Chimera
Basilisk
Dwarf
Mummy
Wizard
Orc
Gargoyle
Golem
Harpy
Satyr|faun
Nymph
Imp
Ghoul
Wendigo
Jackalope
Mothman
Jersey Devil
Hippogriff
Thunderbird
Selkie
Kelpie
Manticore
Leviathan
Titan
Valkyrie
Frost giant|jotun
Fenrir
Jormungandr|midgard serpent|world serpent
Kitsune
Oni
Tengu
Kappa
Yokai
Ifrit
Roc
Qilin|kirin
Naga
Garuda
Baba Yaga
Firebird
Dybbuk
Behemoth
Nephilim
Seraph|seraphim|cherub
Succubus|incubus
Poltergeist
Wraith
Specter|phantom
Lich
Will-o'-the-wisp|will o the wisp
Hobgoblin
Boggart
Changeling
Sprite
Dryad
Naiad
Merman|merfolk
Hippocampus
Scylla
Charybdis
Typhon
Cockatrice
Brownie
Wyvern
Ouroboros
Quetzalcoatl|feathered serpent
Skinwalker
Wampus cat
Hodag
Snallygaster
Squonk
Bunyip
Yowie
Drop bear
Aswang
Nian
Jiangshi|hopping vampire
Tokoloshe
Mokele-mbembe|mokele mbembe
Ogopogo
Champ (the Lake Champlain monster)|champ|champy
Chessie (the Chesapeake Bay monster)|chessie
Slender Man|slenderman
Krampus
Yule Cat
Kobold
Halfling|hobbit
Ent|treant
Balrog
Wyrm
Skeleton
Norn
Sleipnir
Draugr
Huldra|hulder
Nisse|tomte
Nøkken|nokken|nix|nixie
Redcap
Pooka|púca|puca
Dullahan|headless horseman
Clurichaun
Merrow
Each-uisge|each uisge
Cait sith|cat sith
Cu sith|cù sìth
Black dog|black shuck|barghest|grim
Hellhound
Grendel
Jabberwock|jabberwocky
Bandersnatch
Jubjub bird
Snark
Questing Beast
Green Man
Wild Man|woodwose
Rakshasa
Asura
Yaksha
Apsara
Siren Head
Gandharva
Makara
Vetala
Pishacha
Tanuki
Yuki-onna|yuki onna
Jorogumo|jorōgumo
Nue
Baku
Raiju
Nekomata|bakeneko
Kodama
Rokurokubi
Noppera-bo|noppera-bō
Gashadokuro
Umibozu|umibōzu
Ryu|ryū|japanese dragon
Chinese dragon|long|lung
Fenghuang|chinese phoenix
Pixiu
Foo dog|fu dog|shishi|guardian lion
Taotie
Huli Jing|nine-tailed fox|gumiho|kumiho
Dokkaebi
Haetae|xiezhi
Imugi
Bulgae
Manananggal
Tikbalang
Kapre
Duwende
Tiyanak
Sigbin
Bakunawa
Diwata
Pontianak|kuntilanak
Penanggalan
Orang Pendek
Rainbow Serpent
Taniwha
Menehune
Nightmarchers|night marchers
Mo'o|moo
Piasa|piasa bird
Flatwoods Monster
Dover Demon
Fresno Nightcrawler
Kongamato
Grootslang
Impundulu|lightning bird
Anansi
Mami Wata
Adze
Asanbosam
El Cuco|coco|cucuy|el cucuy
La Llorona|llorona
Cadejo|el cadejo
Duende
Alux|aluxes
Nahual|nagual
Ahuizotl
Cipactli
Camazotz
Curupira
Saci|saci-pererê
Boitatá|boitata
Mapinguari
Boto|encantado
Iara
Luison|luisón
Pombero
Yacumama
Amaru
Pishtaco
Tunda
Patasola|la patasola
Domovoi|domovoy
Leshy|leshii
Rusalka
Vodyanoy
Koschei|koschei the deathless
Zmey|zmey gorynych
Kikimora
Strigoi
Moroi
Vukodlak
Vila|vily|veela
Samodiva
Ala
Karakoncolos|kallikantzaros|kallikantzaroi
Lamia
Empusa
Mormo
Stryx|strix|striga|strzyga
Perchta
Belsnickel
Knecht Ruprecht
Yule Lads
Grýla|gryla
Sandman
Jack Frost
Flying Dutchman
Davy Jones
Sea monk|sea bishop
Aspidochelone|island turtle
Nemean Lion
Erymanthian boar|calydonian boar
Stymphalian birds
Ceryneian hind|golden hind
Cretan bull
Mares of Diomedes
Geryon
Ladon
Python
Echidna
Orthrus
Talos
Argus|argus panoptes
Antaeus
Hecatoncheires|hundred-handed ones
Gigantes
Laestrygonians
Lotus-eaters|lotus eaters
Amazons
Myrmidons
Nereid
Oceanid
Oread
Maenad|bacchante
Fury|erinyes
Ichthyocentaur
Catoblepas
Amphisbaena
Bonnacon
Leucrotta|leucrocotta
Monoceros
Yale
Peryton
Salamander|fire salamander
Sylph
Undine|ondine
Caladrius
Alicorn|winged unicorn
Karkadann
Simurgh|simorgh
Huma|homa bird
Anqa
Bahamut
Kujata|kuyutha
Falak
Buraq
Shedu|lamassu
Anzu
Humbaba
Tiamat
Mushussu|mušḫuššu|sirrush
Apkallu
Lilith|lilitu
Shedim
Ziz
Tannin
Ammit|ammut
Apep|apophis
Bennu
Serpopard
Sha|set animal
Uraeus
Ophanim
Abaddon
Familiar
Homunculus
Tulpa
Doppelgänger|doppelganger
Shadow person|shadow people|hat man
Black-eyed children|black eyed kids
Rake|the rake
Bloody Mary
Grey Alien|greys|gray aliens|little green men
Reptilian|reptilians|lizard people
Indrid Cold
Loveland Frog|frogman
Lizard Man|lizard man of scape ore swamp
Skunk ape
Fouke Monster|boggy creek monster
Momo|missouri monster
Grassman
Honey Island Swamp Monster
Beast of Bray Road|dogman|michigan dogman
Rougarou|loup-garou|loup garou
Hidebehind
Splintercat
Axehandle hound
Fur-bearing Trout|fur bearing trout
Wolpertinger
Skvader
Rasselbock
Tatzelwurm
Lindworm|lindwurm
Nidhogg|níðhöggr
Ratatoskr
Fafnir
Huginn and Muninn|huginn|muninn
Gullinbursti
Dark Elf|svartalf|dökkálfar
Light elf|ljósálfar
Sirena
Melusine
Lorelei
Ceasg
Blue men of the Minch|storm kelpies
Nuckelavee
Finfolk
Trow
Wulver
Bean nighe|washerwoman
Cailleach
Glaistig
Baobhan sith
Sluagh
Fomorians|fomorian
Tuatha Dé Danann|tuatha de danann|aos sí|sidhe
Fear gorta
Far darrig|fear dearg
Leanan sídhe|leanan sidhe
Abhartach
Oilliphéist|oillipheist
Afanc
Gwyllgi
Cŵn Annwn|cwn annwn
Tylwyth Teg
Coblynau|knocker|knockers|tommyknockers
Bucca
Spriggan
Piskie|pisky
Hob
Puck|robin goodfellow
Bugbear
Erlking|erlkönig
Lutin
Tarasque
Beast of Gévaudan|beast of gevaudan
Dahu
Matagot
Vouivre
Befana|la befana
""", ['Name a mythical creature'], MIX)
simple('cookie', """
Chocolate chip
Oreo
Sugar cookie|sugar
Oatmeal raisin|oatmeal
Peanut butter
Snickerdoodle
Thin Mints|thin mint
Gingerbread|gingerbread man
Chips Ahoy
Shortbread
Peanut butter blossom|blossoms|hershey kiss cookie|kiss cookies
Butter cookie|butter cookies|danish butter cookies
Graham cracker|graham crackers
Wafer|wafers|sugar wafers
Fortune cookie
Samoas|samoa|caramel delites
Nutter Butter
Macaron
Macaroon
Biscotti
Milano
Fig Newton|fig newtons
Animal crackers
Nilla Wafers|vanilla wafers
Tagalongs|tagalong
White chocolate macadamia|macadamia
Oatmeal chocolate chip
Oatmeal Creme Pie|oatmeal cream pie|little debbie
Crumbl|crumbl cookie
Keebler Fudge Stripes|fudge stripes|keebler|el fudge|e l fudge
Pepperidge Farm|chessmen|sausalito|brussels
Toll House|nestle toll house|tollhouse
Mrs. Fields|mrs fields
Monster cookie
Chocolate crinkle|crinkle cookies|crinkles|crinkle cookie
Pecan Sandies|sandies|butter pecan cookie|pecan sandie
Vienna Fingers
Hamantaschen|hamentashen|hamantashen
Rugelach
Girl Scout cookies
Funfetti|birthday cake cookie|confetti cookie
S'mores cookie|smores
Cookie cake|cookie pizza|pizookie
Cookie dough
Pumpkin cookie|pumpkin spice
Toffee cookie|heath
Oatmeal scotchies|butterscotch
Coconut cookie|coconut
Almond cookie|chinese almond cookie
Christmas cookies|cutout cookies|cut-out cookies
Iced oatmeal
Golden Oreo
Brown butter|brown butter cookie
Sandwich cookie
Rainbow cookie|italian rainbow cookie|seven layer cookie|seven layer cookies
Gingersnap|ginger snap
Double chocolate
Black and white|black and white cookie|half moon
Thumbprint
Molasses|molasses cookie
Biscoff
Famous Amos
Do-si-dos|do si dos
Trefoils|trefoil
Lemon-ups
Lorna Doone
Linzer
Peanut Butter Cup Cookie
Snowball|wedding cookie|mexican wedding cookie|italian wedding cookies|russian tea cakes|wedding cookies|mexican wedding cookies
Pizzelle
Madeleine
No-bake|no bake|no bake cookie
Lofthouse|frosted sugar cookie
Teddy Grahams
Circus Animal cookies|frosted animal crackers|circus animals
Whoopie pie
Mallomars|mallomar
Hydrox
Insomnia Cookies|insomnia
Stroopwafel
Ladyfinger|ladyfingers
Spritz
Florentine|lace cookie
Amaretti
Mandel bread|mandelbrot
Cowboy cookie
Brookie|brownie cookie
Kitchen sink cookie|compost cookie|kitchen|kitchen sink
Pinwheel|icebox cookie|pinwheel cookies
Red velvet cookie
Lemon cookie|lemon cooler|lemonades
Tim Tam
Digestive|digestive biscuit|mcvities
Alfajor|alfajores
Pfeffernüsse|pfeffernusse
Springerle
Anzac biscuit|anzac
Jammie Dodger
Adventurefuls
M&M cookie|m and m
Levain
Hobnobs|hobnob
Custard creams
Bourbon biscuit
Jaffa Cakes|jaffa cake
Tuile
Pignoli
Palmier|elephant ear
Langue de chat|cat's tongue
Sablé|sable
Speculoos|speculaas
Cuccidati
Polvorones
Kourabiedes
Kichel
Lebkuchen
Zimtsterne
Vanillekipferl
Krumkake
Pepparkakor
Rosettes|rosette
Fattigmann
Sandbakkels
Kolaczki|kolacky
Chrusciki|angel wings
Biscochitos|bizcochitos
Galletas Marías|maria cookies|marie biscuit
Grandma's cookies|grandmas
Moon Pie|moonpie
Pinwheels
Double Stuf Oreo|double stuf|double stuffed oreo
SnackWell's|snackwells|devil's food cookie cakes
Tate's|tates
Benne wafers
Moravian cookies|moravian spice
Hermits|hermit
Haystacks
Cranberry orange|cranberry white chocolate
Grasshopper
Orange Cookie
Pumpkin chocolate chip
Carrot Cake Cookie
Oatmeal scotchie|oatmeal butterscotch|scotchies
Butterscotch cookie
Salted Caramel
Sesame cookie
Chocolate cookie|chocolate
Mint chocolate chip
Peppermint cookie|peppermint
Candy cane cookie
Cut-out cookie|christmas cookie
Iced sugar cookie|royal icing cookie|decorated cookie
Stained glass cookie
Drop cookie
Bar cookie|cookie bar|blondie
Magic bar|seven layer bar|hello dolly
Pirouette|pirouline|rolled wafer
Tea biscuit|rich tea
Custard cream
Ginger nut
Garibaldi
Viennese Whirl
Empire biscuit
Iced Vovo
Melting moments|yo-yo biscuit
Afghan biscuit|afghan
Melomakarona
Koulourakia
Ma'amoul|maamoul
Ghraybeh|ghorayeba
Nan khatai|nankhatai
Parle-G|parle g
Kahk
Chocolate-covered Oreo
Potato chip cookie
Cornflake cookie
Ranger cookie
Joe Frogger
Jumble|jumbles
Cinnamon Sugar
Maple Cookie|maple leaf cookie|maple creme
Date cookie|date pinwheel
Fig cookie
Anise cookie|anisette cookie|italian anise cookie
Italian Knot Cookie|taralli dolci
Ricotta cookie
Sprinkle Cookie|italian sprinkle cookie
Walnut Cookie
Hazelnut cookie|baci di dama
Pistachio cookie|pistachio
Raisin cookie|raisin filled cookie
Trail mix cookie
Breakfast cookie
Protein cookie|lenny & larry's
Pillsbury|pillsbury sugar cookies
Otis Spunkmeyer
""", ['Name a kind of cookie'], FOOD)
simple('rapper', """
Eminem
Kanye West|kanye|ye
Drake
Tupac|2pac|tupac shakur
Jay-Z|jay z|jayz
Snoop Dogg|snoop
Travis Scott
Nicki Minaj|nicki
The Notorious B.I.G.|biggie|notorious big|biggie smalls
Cardi B
50 Cent|fifty cent
Kendrick Lamar|kendrick
A$AP Rocky|asap rocky
Will Smith|fresh prince
Lil Wayne
Ice Cube
Dr. Dre|dre
Mac Miller
Queen Latifah
Megan Thee Stallion|megan
Diddy|puff daddy|p diddy
XXXTentacion
Post Malone
Pitbull
Nas
DMX
LL Cool J
Tyler, the Creator|tyler the creator
Bad Bunny
Ludacris
Doja Cat
Juice WRLD|juice world
J. Cole|j cole
Nelly
Kid Cudi
Wiz Khalifa
Eazy-E|eazy e
Future
Busta Rhymes
Playboi Carti|carti
Coolio
Lauryn Hill
Rick Ross
Ice-T|ice t
Childish Gambino|donald glover
Lil Durk
Lil Nas X
21 Savage
Iggy Azalea
Nipsey Hussle|nipsey
Missy Elliott|missy
NBA YoungBoy|youngboy
Lil Yachty
Jim Jones
Tyga
Fetty Wap
Ice Spice
Pop Smoke
Common
Chief Keef
The Game|game
Lil Uzi Vert
Kodak Black
T.I.|ti
Scarface
Method Man
Andre 3000
Jack Harlow
Macklemore
Big Sean
Lil Peep
Bow Wow|lil bow wow
Master P
Flavor Flav
Sexyy Red
Chance the Rapper|chance
Fat Joe
Young Thug
Doechii
6ix9ine|tekashi
Vanilla Ice
GloRilla
Lil Baby
MC Hammer|hammer
Offset
Lil Jon
French Montana
2 Chainz|two chainz
Ja Rule
MF DOOM|doom
Gucci Mane
Lil Kim
King Von
Machine Gun Kelly|mgk
Flo Rida
Birdman
Quavo
Logic
DaBaby|da baby
Soulja Boy
RZA
Don Toliver
Young Jeezy|jeezy
G-Eazy|g eazy
Mos Def
Beastie Boys|ad-rock|mca|mike d
Lupe Fiasco
Eve
Xzibit
Takeoff
Latto
Nate Dogg
Ol' Dirty Bastard|odb|ol dirty bastard
Wu-Tang Clan|wu tang clan|wu-tang
Big Pun
Waka Flocka Flame|waka flocka
Meek Mill
Run-DMC|run dmc
B.o.B|bob
Rakim
Central Cee
Pusha T
Gunna
Heavy D
Azealia Banks
Paul Wall
Warren G
Q-Tip|q tip
Blueface
Kid Rock
Boosie|lil boosie|boosie badazz
Swae Lee
Earl Sweatshirt
Lil Dicky
KRS-One|krs one
Daddy Yankee
Vince Staples
Rev Run
Ghostface Killah|ghostface
Skepta
Trippie Redd
Denzel Curry
Salt-N-Pepa|salt n pepa
GZA
Foxy Brown
Biz Markie
A Tribe Called Quest|tribe called quest
Tone Loc
Saweetie
Tech N9ne|tech nine
NF
Public Enemy
Wale
Cam'ron|camron
Fabolous
Chamillionaire
Insane Clown Posse|icp
Joey Badass|joey bada$$
YG
Afrika Bambaataa|bambaataa
Raekwon
Mystikal
Yeat
Stormzy
E-40|e 40
Jadakiss
Remy Ma
Slick Rick
Sir Mix-a-Lot|sir mix a lot
Kevin Gates
Yelawolf
Lil Pump
Pimp C
Inspectah Deck
Bone Thugs-N-Harmony|bone thugs n harmony|bone thugs|krayzie bone|bizzy bone|layzie bone
Chuck D
De La Soul
Lil Romeo|romeo
OutKast|outkast
Mike Jones
Roddy Ricch
Da Brat
Mobb Deep|prodigy|havoc
The Sugarhill Gang|sugarhill gang
Kali
Redman
D12|proof
Juicy J
Too Short
Grandmaster Flash
Killer Mike
Lloyd Banks
Juvenile
Three 6 Mafia|three six mafia|dj paul
Young Dolph|dolph
DJ Khaled|khaled
Russ
Big L
Big Daddy Kane
Trina
ScHoolboy Q|schoolboy q
BigXthaPlug|bigxthaplug|big x tha plug
Migos
Pooh Shiesty|shiesty
Jermaine Dupri|jd
Baby Keem
The D.o.c.|doc
Rico Nasty
Polo G
Kris Kross
Project Pat
Jelly Roll
Eric B. & Rakim|eric b and rakim
JID
Black Thought
A$AP Ferg|asap ferg
MC Lyte
Freeway
Lil Tecca
MC Ren
Mac Dre
Shyne
Twista
Anderson .Paak|anderson paak
Juelz Santana
Rapsody
Phife Dawg
Doug E. Fresh|doug e fresh
Kid 'n Play|kid n play
Mase|ma$e
NLE Choppa|choppa
Talib Kweli
Rich Homie Quan|quan
Big Boi
Cypress Hill|b-real|b real
G-Unit|g unit
Bun B
Melle Mel
Chingy
Pharrell|pharrell williams
Kool G Rap
El-P|el p
C-Murder|c murder
Gang Starr|guru
A Boogie wit da Hoodie|a boogie
Masta Killa
Yella Beezy
Geto Boys|willie d|bushwick bill
Jay Electronica
Danny Brown
Desiigner
Kurtis Blow
DJ Premier|premier
Yung Joc
Rae Sremmurd|slim jxmmi
Moneybagg Yo
Cappadonna
G Herbo
Gangsta Boo
Timbaland
U-God
House of Pain|everlast
Tony Yayo|yayo
Fat Boys
Coi Leray|coi
Roxanne Shante|roxanne shanté
Kool Moe Dee
Lil Tjay
Yo Gotti
Plies
Odd Future|ofwgkta
DJ Screw|screw
Sheck Wes
Craig Mack
M.I.A.|mia
bbno$|bbno$|baby no money
Tory Lanez|tory
Vic Mensa
Ty Dolla $ign|ty dolla sign
Del the Funky Homosapien|del
Run the Jewels
Charli Baltimore
Young Buck
Cupcakke|cupcakke
DJ Jazzy Jeff & the Fresh Prince
Ken Carson
Richie Rich
Pete Rock
Black Sheep
Styles P
Hopsin
Beanie Sigel|beans
The Kid Laroi|kid laroi
UGK
RM|rap monster
Suga|agust d
Royce da 5'9"|royce da 59|royce
Key Glock|glock
Young MC
Ying Yang Twins
Cordae|ybn cordae
EPMD|erick sermon
Isaiah Rashad
Kash Doll
The Roots|roots|questlove
The LOX|lox
Kurupt
J-Hope|j hope
Junior M.A.F.I.A.|junior mafia
City Girls|jt|yung miami
Monie Love
Obie Trice|obie
Fivio Foreign
Die Antwoord
Digital Underground|shock g|humpty hump
Dave|santan dave
Tee Grizzley|grizzley
Luther Campbell|uncle luke|2 live crew
The Pharcyde|pharcyde
Skee-Lo|skee lo
Ski Mask the Slump God|ski mask
B.G.|bg
Saba
Divine
Silkk the Shocker|silkk
Cash Out|ca$h out
Freddie Gibbs|gibbs
Tierra Whack
G-Dragon|gd
Trick Daddy
Action Bronson|bronson
Mannie Fresh
Daz Dillinger|daz
A$AP Mob|asap mob
Bobby Shmurda|shmurda
St. Lunatics|murphy lee
Aesop Rock
Yo-Yo|yo yo
Young M.A|young ma
Whodini
iLoveMakonnen|ilovemakonnen
Atmosphere|slug
Nudy|young nudy
Lil B|the based god|based god
42 Dugg|dugg
Bhad Bhabie|danielle bregoli
Memphis Bleek|bleek
Clipse
DJ Quik|quik
Above the Law
Slim Thug
Bia
Fat Pat
Psy
N.E.R.D.|nerd
Smiley
Slowthai|slowthai
Joe Budden|budden
Angie Martinez
Hot Boys
That Mexican OT|ot
Madlib
Kid Ink
Brand Nubian
Aitch
MC Eiht|eiht
Goodie Mob|ceelo green|cee lo
Curren$y|currensy
Kano
Destroy Lonely
Jungle Brothers
8Ball & MJG|8ball and mjg|eightball
Jay Park
Leaders of the New School
Westside Gunn
Black Rob
Reason
Yo Yo Honey Singh|honey singh
Khia
Max B
Larry June
Tinie Tempah|tinie
6lack
Lil Mama
Sauce Walka
Quando Rondo|quando
PnB Rock|pnb rock
Badshah
Bubba Sparxxx|bubba
Sheek Louch
Big Scarr
Bones
Lady of Rage|the lady of rage
Little Simz|simz
Shawty Lo
Tha Dogg Pound|dogg pound
Nicki Nicole
Griselda
J-Kwon|j kwon
Drakeo the Ruler|drakeo
Lil Keed
Grand Puba
Zico
Mack 10
Conway the Machine|conway
Flo Milli
Lil' Flip|lil flip
Foolio
Slaughterhouse|crooked i|kxng crooked
Fredo Santana
Benny the Butcher|benny
Anuel AA|anuel
Rbx
Lil Reese
OG Maco
Peewee Longway
Hodgy Beats|hodgy
Do or Die
Z-Ro|z ro
Dizzee Rascal|dizzee
Hieroglyphics
Noname
Kids See Ghosts
Big Tymers
Asian Doll
Bankroll Fresh
Trouble
Dave East
Struggle Jennings
Jurassic 5|chali 2na
Mo3
Belly
Souls of Mischief
The Streets|mike skinner
Webbie
Mia X
Trae tha Truth|trae
Professor Green
Smokepurpp
Devin the Dude|devin
Rod Wave
Loyle Carner
Raftaar
Sada Baby
Shoreline Mafia|ohgeesy
Rah Digga
Brother Ali
Youngbloodz
Pastor Troy
Blac Youngsta
Death Grips|mc ride
Lil Mosey|mosey
Jay Rock
Papoose
UTFO
Trinidad James
Turk
Big Moe
Kreayshawn
CL Smooth
JME|jme
billy woods
Ka
Propaganda
Trick Trick
Rocko
Shawnna
Ab-Soul|ab soul
Bone Crusher
Lil Xan
Nav
WC|dub c
Capital Steez|steez
Ace Hood
Lil Loaded
Travis Thompson
The Lonely Island|lonely island|andy samberg
Stefflon Don
Tom MacDonald|tom macdonald
Rob49
Icewear Vezzo
Babyface Ray
Lil Bibby|bibby
No Malice|malice
Mellow Man Ace
Lil Keke
Fredo Bang
Armand Hammer
Dax
C. Tangana|c tangana
CL
La Chat
Dem Franchize Boyz
Westside Connection
Spice 1
EarthGang|earthgang
Bugzy Malone
Baby Tate
Asher Roth
Young Dro|dro
Young Gunz
Crucial Conflict
Maxo Kream
Maino
Amil
IDK|idk
Ras Kass
Lute
BlocBoy JB|blocboy
K Camp
Fam-Lay
Yungeen Ace
Luniz|yukmouth
Jpegmafia|peggy
Rich Boy
Dilated Peoples|evidence
D4L|fabo
Mozzy
Famous Dex
Wiley
Unk|dj unk
Brockhampton|kevin abstract
Compton's Most Wanted|comptons most wanted
Mach-Hommy
Ghetts
Cochise
Smino
Jean Grae
Digga D
Nappy Roots
Cassidy
Andre Nickatina|nickatina
OJ da Juiceman|oj da juiceman
Epik High|tablo
Jessi
Roscoe Dash
Upchurch
Giggs
Schoolly D
Saigon
Dorrough
YBN Nahmir|nahmir
Rich Brian|rich chigga
Kid Frost|frost
Domo Genesis
Travis Porter
Residente|calle 13
AJ Tracey
Keak da Sneak
Casey Veggies
Kardinal Offishall|kardinal
Kur
Calboy
Lil Gotit
Roc Marciano
JayDaYoungan|jaydayoungan
Murs
People Under the Stairs
Tha Alkaholiks|alkaholiks|tash
Shad
Tink
Bahamadia
Eladio Carrion|eladio carrión
Sage the Gemini
Zack Fox
03 Greedo
Lil Poppa
Classified
Trillville
Flatbush Zombies|meechy darko
Lucki
Blu
JT Money
Duke Deuce
Chip|chipmunk
Aminé|amine
Al Kapone
Sheff G
Goldlink
Tinchy Stryder
DRAM|d.r.a.m.
The Jacka
Booba
Lil Tracy
Lecrae
Ralo
Lighter Shade of Brown
Kilo Ali
Chinx
P-Lo|p lo
Armani White
Hilltop Hoods
Shop Boyz
Colt Ford
Wifisfuneral
ArrDee|arrdee
Haystak
Sleepy Hallow
Joyner Lucas|joyner
24kGoldn|24kgoldn
King Tee
Hoodrich Pablo Juan
Uncle Murda
AKA
Shy Glizzy|glizzy
Yung Bans
Lady Leshurr
Guapdad 4000
Dom Kennedy
Olamide
Bossman Dlow|bossman dlow|dlow
Leikeli47
Kamaiyah
Myke Towers
Dreezy
Flame
Sage Francis
Headie One
Monaleo
Skilla Baby
Mistah F.A.B.|mistah fab
k-os|k os
Finesse2tymes|finesse 2 tymes
Ghostemane
Rylo Rodriguez|rylo
Messy Marv
clipping.|daveed diggs
Emiway Bantai|emiway
Awich
Mac Mall
Omen
BabyTron|babytron
Roots Manuva
MC Jin|jin
Lil Skies|skies
Rhymefest
Mick Jenkins
Wax
Swollen Members
Cowboy Troy
Hunxho
SpotemGottem|spotemgottem
Navy Blue
KOHH|kohh
San Quinn
Ugly God
Bizarrap|bzrp
Dumbfoundead
Tion Wayne
EST Gee|est gee
Iamsu!|iamsu
Rowdy Rebel
Boldy James|boldy
SoFaygo|sofaygo
Dreamville
Iann Dior|iann dior
Nardo Wick
Toosii
MC Solaar|mc solaar
Chris Webby|webby
Nasty C
Problem
Big Smo
Mike
Big Boogie
Joell Ortiz
PNL
Jackboy
RJ
Skillz|mad skillz
State Property
Kyle
Token
Troy Ave
Your Old Droog
NoCap|no cap
Big30|big 30
Wretch 32
Onefour
Maestro Fresh Wes
Rio da Yung OG|rio da yung og
Stunna 4 Vegas
Trapboy Freddy
Trueno
The Underachievers
Comethazine
Traphik|timothy delaghetto
Peezy
Payroll Giovanni
Doughboyz Cashout
Pressa
Peedi Crakk
Red Cafe
Nickelus F
Lethal Bizzle|bizzle
Smoke DZA
Russ Millions
Magoo
Scar Lip
Vado
Cassper Nyovest
Hoodie Allen
Sarkodie
Skyzoo
Cash Cobain
Matt Ox
Rome Streetz
Phyno
Stove God Cooks
Dess Dior
MC Chris|mc chris
Orelsan
Real Boston Richey
Unknown T
Molly Brazy
Queen Key
Pouya
Luh Tyler
Chella H
Rocky Badd
Mello Buckzz
KenTheMan|kentheman
Injury Reserve
Big Yavo
Ms Banks
Keith Ape
Duki
Higher Brothers
Bas
Killy
IAM
Jay Worthy
Bliss n Eso
Mike Stud
Veeze
Renni Rucci
Karrahbooo|karrahbooo
Lola Brooke
M.I Abaga
Sho Madjozi
Falz
Dok2
Watsky
YTB Fatt
Hotboii
Nekfeu
Open Mike Eagle
Morray
Andy Mineo|mineo
Futuristic
Beenzino
Cuban Doll
Spinabenz
Cam Meekins
Huey Mack
Xavier Wulf
KB|kb
City Morgue|zillakami|sosmula
NTM|suprême ntm
Tobi Lou
Enchanting
Erica Banks
Khaligraph Jones
Mega Ran
Kaliii
Teejayx6
Fat Nick
Hulvey
Anycia
Lady London
Sammy Adams
Elucid
Trip Lee
Scarlxrd
Wiki
Lakeyah
Dee-1|dee 1
Night Lovell
Duckwrth
Valee
Chris Travis
Sleazyworld Go|sleazyworld go
Lil Double 0
Maiya the Don
Katie Got Bandz
MC Frontalot|frontalot
Sasha Go Hard
Cozz
Tedashii
Da' T.R.U.T.H.|da truth
Sho Baraka
Quelle Chris
Ramirez
Pink Siifu
Topaz Jones
Medhane
""", ['Name a rapper'], MUS)
simple('furniture', """
Couch|sofa
Chair
Table
Bed
Desk
Dresser
Bookshelf|bookcase
Nightstand
Recliner|la z boy|lazboy
Dining chair|dining chairs|kitchen chair
Office chair|desk chair|swivel chair
Mattress
Lamp|floor lamp
Sofa bed|sleeper sofa|pull out couch|sleeper
Coffee table
Ottoman
Dining table|kitchen table
Stool|bar stool
Bench
Cabinet
Armchair
Loveseat
Futon
Crib
Wardrobe|armoire
TV stand|entertainment center
End table|side table
Rocking chair
Bean bag|bean bag chair
Patio furniture|patio chair|adirondack chair|lawn chair|outdoor furniture
Picnic table
Porch swing|swing
Folding chair|folding table|card table
Coat rack|hall tree|hat rack
Shoe rack
Bassinet|cradle
Changing table
Toy box|toy chest
Kitchen island|island
Pool table|ping pong table|foosball table
Standing desk
Gaming chair
Massage chair
Accent chair|club chair|lounge chair
Murphy bed
Trundle bed|trundle
Canopy bed|four poster bed
Waterbed
Sectional
Vanity
Chest|trunk
Hutch|china cabinet
Bunk bed
Hope chest|cedar chest
Loft bed
Bed frame
Air mattress
Chest of drawers
Mirror
Piano bench
Glider
Patio set
Sleigh bed
Platform bed
Computer desk
Storage bench
Window seat
Medicine cabinet
Locker
Daybed
Chaise lounge|chaise
Console table
Filing cabinet
Hammock
Shelf
Bar cart
Buffet|sideboard
Headboard
Footstool
High chair
Papasan chair|papasan
Wingback chair|wingback
Secretary desk|rolltop desk|writing desk
Credenza
Curio cabinet|display cabinet|curio
Home bar|bar
Wine rack
Gun cabinet|gun safe
Grandfather clock
Room divider|folding screen
Settee
Divan
Davenport
Chesterfield
Pouf
Step stool
Plant stand
Magazine rack
Umbrella stand
Lectern|podium
Workbench
Drafting table
Sewing table
Nesting tables
TV tray|tv trays
Box spring
Cot
Pew
Throne
Highboy
Lowboy
Tallboy
Baker's rack|bakers rack
Pie safe
Hoosier cabinet
Breakfast nook
Hat stand
Etagere
Poker table
Lift chair
Barcalounger
Eames chair|eames lounge chair
Director's chair|directors chair
Butterfly chair
Egg chair
Barrel chair
Slipper chair
Windsor chair
Ladder-back chair|ladderback
Bergere
Fauteuil
Camelback sofa
Tuxedo sofa
Fainting couch
Recamier
Tete-a-tete
Hassock
Drop-leaf table|drop leaf
Gateleg table
Pedestal table
Trestle table
Farmhouse table
Pub table
Bistro set
Tea cart
Washstand
Chifforobe
Semainier
Lingerie chest
Jewelry armoire
Steamer trunk
Barrister bookcase
Cube organizer
Media console
Display case
Trophy case
Mudroom bench
Garden bench
Sun lounger
""", ['Name a piece of furniture'], MIX)
simple('river', """
Mississippi
Colorado
Nile
Missouri
Ohio
Amazon
Thames
Hudson
Danube
Rio Grande
Ganges
Yangtze
Rhine
Seine
Potomac
Columbia
Yukon
Arkansas
Congo
Jordan
Red
Euphrates
Volga
Mekong
Snake
Tennessee
Indus
Yellow|huang he
Tigris
Zambezi
Delaware
St. Lawrence|saint lawrence
Niger
James
Susquehanna
York
Chattahoochee
Elbe
Tiber
Po
Orinoco
Brazos
Illinois
Loire
Shenandoah
Mackenzie
Dan
Connecticut
Cumberland
Murray
Kentucky
Charles
Platte
Allegheny
Sacramento
Savannah
Avon
Chicago
Schuylkill
New River|new
Cuyahoga
Rappahannock
Niagara
Wabash
Willamette
San Antonio
Pamunkey
Yellowstone
Wisconsin
Monongahela
Suwannee|swanee
Detroit
Kissimmee
Pecos
Des Moines
Fox
Sabine
Canadian
Cape Fear
St. Johns|saint johns
Harlem
Pearl
Anacostia
French Broad
Roanoke
St. Croix
Green
Elizabeth
East River
Trinity
Spokane
Kanawha
Mattaponi
Ottawa
Nueces
Neuse
Guadalupe
Bear
Patapsco
Bighorn
Truckee
Catawba
Rock
Penobscot
St. Clair
Apalachicola
Río de la Plata|rio de la plata|river plate
Patuxent
Narmada
Amu Darya|oxus
Godavari
Fraser
Kansas|kaw
Salt
Mohawk
Severn
Rhône|rhone
Meuse|maas
Minnesota
Vltava|moldau
Yamuna
Gila
Los Angeles
Kaveri|cauvery
White Nile
Alabama
Moselle
Merrimack
Russian
Blue Nile
Clinch
Krishna
Vistula
Chenab
Douro
Sutlej
Tombigbee
Tisza
Beas
Dnieper
Holston
Yazoo
Jhelum
Nansemond
Sava
Trent
Brahmaputra
Syr Darya
Dniester
Housatonic
Tagus
Guadalquivir
Genesee
Mersey
Spree
Ebro
Santee
Klamath
Okavango
Hooghly
Isar
Shannon
American
Kennebec
Amur
Main
Yenisei
Clyde
Scheldt
Moskva|moscow river
Bow
Atchafalaya
Don
Ravi
Oder
Blackwater
Wye
Irtysh
Ob
Tyne
Neva
Ashley
Cooper
Chickahominy
Neman
Ouse
Yadkin
Daugava
Madison
Somme
Appomattox
Tumen
Lena
Aare
Humboldt
Tay
Ural
Orontes
Weser
Liffey
Limpopo
Kern
Inn
Rogue
Drava
Rubicon
Adige
Aras|araxes
Mystic
Bug
Paraná|parana
Salmon
Virgin
Han
Maritsa
Medway
Tees
Republican
Kura
Garonne
White
Neckar
Saône|saone
Arno
Cam
Irrawaddy
South Platte
Peace
Deschutes
Yarra
Yalu
Neretva
Wolf
Salween
Kızılırmak|kizilirmak
Chao Phraya
Saskatchewan
Grand
Gambia
Vardar
Cimarron
Tamar
Angara
Drina
Volta
St. Marys
Marne
Tweed
San Joaquin
Miami|great miami
Pasig
Vaal
Tallahatchie
Santa Ana
Swan
Brisbane
Youghiogheny
Kama
Clark Fork
Scioto
Litani
Orange
Athabasca
Nelson
Frio
North Platte
Forth
Saint John|st. john
Powder
Raritan
Little Bighorn
Musi
Spey
Huai
Helmand
Oka
Pee Dee
Kootenay|kootenai
San Juan
Boyne
Murrumbidgee
Maumee
Prut
Havel
Gauley
Staunton
Rio Negro
Bronx
Passaic
Rivanna
Deep
Songhua
Piave
Copper
Terek
Kabul
Hawkesbury
Guadiana
Morava
Karun
Owens
Omo
Ouachita
Ubangi
Essequibo
Sakarya
Dvina
Milk
Flint
Magdalena
St. Joseph
Senegal
Niobrara
Kagera
Taedong
Dordogne
Kuban
Wear
Saale
Lualaba
Sumida
Shinano
Waikato
Black Warrior
Ucayali
Marañón|maranon
Pechora
Altamaha
Paraguay
São Francisco|sao francisco
Awash
Sepik
Salinas
Exe
Brandywine
Androscoggin
Fly
Iowa
Perfume
Tana
Eel
San Gabriel
Yakima
Warta
Coosa
Lehigh
Chari
Devils
Greenbrier
Olt
Darling
Shebelle
Merced
Minho|miño
Humber
Saigon
Ticino
Piscataqua
Buffalo
Bann
Little Colorado
Kolyma
Kamo
Skagit
Usk
Tug Fork
Duck
Assiniboine
Whanganui
Big Sioux
Snowy
Current
Kankakee
Ems
Citarum
Richelieu
Osage
Jubba
Benue
Lee
Hackensack
Lagan
Kuskokwim
Feather
Ord
Churchill
Göta|gota
Licking
Neches
Reuss
Uruguay
Nakdong
Saguenay
Cowpasture
Mojave
Liao
Kings
Cache la Poudre|poudre
Madeira
Maury
Duwamish
Slave
Meramec
Xingu
Mobile
Verde
Taff
Ocmulgee
Oise
Kapuas
Foyle
Red Deer
Hiwassee
Usumacinta
Santa Cruz
Todd
Tugela
Derwent
Cagayan
Glomma
Little Miami
Barrow
Little Tennessee
Volkhov
Narva
Muskingum
Cahaba
Animas
Jefferson
Balsas
Gunnison
Thompson
Skeena
Oconee
Tocantins
Rideau
Chagres
Xiang
Sangamon
Qu'Appelle|quappelle
Blackstone
Pend Oreille
San Marcos
Owyhee
Big Sandy
Stanislaus
Verdigris
Tone
Smith
Tanana
Juniata
Fitzroy
Boise
Saco
Yarmouk
Napo
Stikine
Pigeon
Torne
Solo
Yuba
Gallatin
Umpqua
Tuolumne
Purgatoire
Liard
Big Thompson
Clearwater
Rainy
Broad
Credit
Xi
Hai
Tippecanoe
Tapajós|tapajos
Lot
Comal
Tar
Pedernales
San Jacinto
Purus
Pascagoula
Tarn
Nolichucky
Olentangy
Yampa
Yodo
Putumayo
Cheyenne
Atbara
Madre de Dios
Atrato
Puyallup
Black
Kalamazoo
San Pedro
Suir
Rufiji
St. Francis
Flathead
Ogeechee
Cunene|kunene
Tygart
Smoky Hill
Kaskaskia
Clutha
Wind
Corrib
Cowlitz
Mahoning
Yaqui
Japurá|japura
Cheat
Tonlé Sap|tonle sap
Carson
Svir
Rapidan
Isère|isere
Neosho|grand river
Elwha
Sevier
Washita
Cauca
Medina
Albany
Kasai
Lachlan
Tuscarawas
Tallapoosa
Sweetwater
Saluda
Chama
Chehalis
Bío Bío|bio bio
Edisto
Little Missouri
Llano
Araguaia
Gasconade
Mahakam
Muskegon
John Day
Belle Fourche
Winooski
Min
Anadyr
Dolores
Congaree
Indigirka
Waccamaw
Choptank
Pilcomayo
Bitterroot
Farmington
Weber
Ruvuma
Winnipeg
Cache
Charente
Susitna
Napa
Volturno
Jialing
Sandusky
Calcasieu
Haw
Clarion
Christina
Adour
Big Black
Demerara
Nisqually
Var
Marias
Laramie
Hoh
Provo
Pánuco|panuco
Miramichi
Grijalva
Nass
Souris
Nore
Júcar|jucar
Big Muddy
Blanco
Elk
Conchos
Lerma
Chowan
Musselshell
Ausable
Payette
Big Blue
Segura
Monocacy
Oswego
Juruá|jurua
Chemung
Restigouche
Motagua
Suriname
Kemijoki
Beaver
Conemaugh
Wateree
Quinnipiac
Beni
Loup
Guyandotte
Concho
Tongue
Pamlico
Walker
Chenango
Satilla
Gatineau
Caroní|caroni
Kiskiminetas
Raquette
Porcupine
Kokosing
Koyukuk
Coco
Deerfield
Rio Puerco
Snohomish
Pajaro
Occoquan
Agusan
Wenatchee
Petaluma
Saint-Maurice|st. maurice
Skykomish
Gan
Moose
Naugatuck
Judith
Lempa
Daly
Salado
Mamoré|mamore
Wu
Oswegatchie
Bermejo
Chester
Elkhorn
Nanticoke
Pocomoke
Saline
Brantas
Powell
Pawtuxet
Wichita
Bill Williams
Guaviare
Kiamichi
Coal
Knife
Fuerte
Hatchie
Meta
San Miguel
Maipo
Onega
Oulujoki
Okanagan|okanogan
Meherrin
Duchesne
Price
Sankuru
Obion
Lamoille
The River Kwai|kwai|river kwai
Bad
The River Styx|styx|river styx
Quinault
Nottoway
Heart
Lavaca
Yalobusha
Dee
Apure
Ocoee
Bluestone
Solomon
Tioga
Unadilla
Mezen
Cannonball
Jemez
""", ['Name a river'], GEO)
simple('got', """
Jon Snow|jon|aegon
Daenerys|daenerys targaryen|khaleesi|dany|targaryen
Tyrion|tyrion lannister|lannister
Cersei|cersei lannister
Arya|arya stark
Sansa|sansa stark
Jaime|jaime lannister|jamie lannister
Ned Stark|ned|eddard stark
Joffrey
The Hound|hound|sandor clegane
Bran|bran stark
Khal Drogo|drogo
Brienne|brienne of tarth
Littlefinger|petyr baelish
Hodor
Robb Stark|robb
Theon|theon greyjoy
Samwell Tarly|sam|samwell|tarly
Tywin|tywin lannister
The Night King|night king
Varys
Catelyn Stark|catelyn
Jorah|jorah mormont
Melisandre|the red woman
Ygritte
Margaery|margaery tyrell|tyrell
Davos|davos seaworth
Stannis|stannis baratheon
Bronn
Ramsay|ramsay bolton|bolton
The Mountain|mountain|gregor clegane
Tormund
Missandei
Grey Worm
Oberyn|oberyn martell|martell
Gendry
Robert Baratheon|king robert|baratheon
Olenna|olenna tyrell
Drogon
Ghost
Jaqen H'ghar|jaqen
Daario Naharis|daario
Hot Pie
Walder Frey
Roose Bolton
Lysa Arryn|lysa
Robin Arryn|sweetrobin
Yara Greyjoy|yara|asha greyjoy
Qyburn
Maester Aemon|aemon
Jeor Mormont|lord commander mormont|the old bear
Benjen Stark|benjen|uncle benjen
Meera Reed|meera
Jojen Reed|jojen
Osha
Beric Dondarrion|beric
Mance Rayder|mance
Shireen
Loras Tyrell|loras
Ellaria Sand|ellaria
Barristan Selmy|barristan
Syrio Forel|syrio
Myrcella
Septa Unella|shame nun|the shame nun
The Three-Eyed Raven|three eyed raven
Wun Wun
Rhaegal
Viserion
Nymeria
Dolorous Edd|edd tollett
Podrick
Euron|euron greyjoy
Gilly
Viserys
Renly
Lyanna Mormont|lyanna
Shae
Tommen
Rickon
High Sparrow
Grand Maester Pycelle|pycelle
Maester Luwin|luwin
Lyanna Stark
Rhaegar Targaryen|rhaegar
The Mad King|aerys|mad king
Old Nan
Edmure Tully|edmure
The Blackfish|brynden tully|blackfish
Balon Greyjoy|balon
Thoros of Myr|thoros
Yoren
Ros
Ser Dontos|dontos
Ilyn Payne
Meryn Trant
Janos Slynt
Alliser Thorne|thorne
Olly
Pyp
Grenn
Craster
Rattleshirt|lord of bones
Styr
Karsi
Leaf
Selyse
Salladhor Saan
Xaro Xhoan Daxos
Pyat Pree
Illyrio
Mirri Maz Duur|mirri
Irri
Doreah
Rakharo
Hizdahr zo Loraq|hizdahr
Kraznys
Dickon Tarly|dickon
Randyll Tarly
Lancel Lannister|lancel
Kevan Lannister|kevan
Septa Mordane
Rodrik Cassel|rodrik
Jory Cassel
Lady Crane
Locke
Myranda
Mace Tyrell
Doran Martell
The Sand Snakes|sand snakes|obara|tyene
The Waif|waif
Shaggydog
Grey Wind
Qhono
Maester Wolkan
Archmaester Ebrose
Lommy
Anguy
""", ['Name a character from Game of Thrones'], TV_)
simple('mexfood', """
Taco|tacos
Burrito
Quesadilla
Enchilada|enchiladas
Nachos
Guacamole
Salsa
Tamale|tamales
Fajitas|fajita
Churro|churros
Chimichanga
Queso
Refried beans|beans
Rice|mexican rice|spanish rice
Black beans|pinto beans|frijoles
Margarita|margaritas
Fish taco|fish tacos|baja fish tacos
Taco salad
Burrito bowl|bowl
Tostada
Chips and salsa|chips
Elote|street corn|corn
Carnitas
Carne asada|carne
Al pastor
Mole
Pozole
Barbacoa
Chilaquiles
Huevos rancheros
Taquito|taquitos|flauta|flautas
Tortilla soup|chicken tortilla soup|sopa de tortilla
Chorizo
Queso fundido|choriqueso
Arroz con pollo
Salsa verde
Esquites
Street tacos
Breakfast burrito
Breakfast taco
Sour cream
Jalapenos|jalapeno
Cilantro
Lime|limes|limón
Hot sauce|cholula|tapatio|valentina
Corn tortilla
Flour tortilla
Tortilla chips
Milanesa
Albondigas
Chalupa
Quesabirria
Charro beans|frijoles charros
Fried ice cream
Jarritos
Mexican Coke
Corona|modelo|mexican beer|cerveza
Tajin
Crunchwrap|crunchwrap supreme
Mexican pizza
Seven-layer dip|7 layer dip|seven layer dip
Bean dip
Walking taco
Shrimp cocktail|coctel de camaron|coctel de camarones|campechana
Sopa de fideo|fideo
Chamoy
Dulce de leche|cajeta
Tinga|chicken tinga
Pollo asado|pollo
Chile verde|chili verde
Agua fresca|aguas frescas|jamaica
Concha|pan dulce|conchas
Paleta|paletas
Torta
Sopapilla
Empanada
Ceviche
Horchata
Pico de gallo
Birria
Menudo
Gordita
Sope
Chile relleno
Salsa macha
Salsa roja|red salsa
Lengua|tacos de lengua
Cochinita pibil|pibil
Carne guisada
Caldo de pollo|caldo de res|caldo
Migas
Molletes
Tlayuda
Huarache
Machaca
Aguachile
Carne asada fries
Camarones a la diabla|camarones
Chiles en nogada
Enfrijoladas
Entomatadas
Buñuelos|bunuelos
Michelada
Paloma
Tequila|mezcal
Champurrado|atole
Mexican hot chocolate|abuelita
Arroz con leche
Mangonada|chamoyada
Chicharrón|chicharrones|chicharron
Nopales|cactus
Jicama
Cotija|queso fresco
Crema
Tortilla
Tres leches
Flan
Tripas
Cabeza
Chile colorado
Picadillo
Tlacoyo
Memela
Panucho
Salbute
Pambazo
Cemita
Enmoladas
Papadzules
Mulita
Vampiro
Gringa
Alambre
Molcajete
Parrillada
Pescado zarandeado
Huachinango
Rajas
Calabacitas
Frijoles borrachos
Bolillo
Raspado
Capirotada
Tamarindo
Tostilocos|dorilocos
Duros|duritos
Chiles toreados
Escamoles
Chapulines
Huitlacoche
Poc chuc
Sopa de lima
Suadero
Bistec|bistec ranchero
Arrachera
Tampiqueña|carne a la tampiqueña
Discada
Rosca de reyes
Pan de muerto
Mazapan
Pulparindo
Cabrito
Consomé|consome
Camarones al mojo de ajo|mojo de ajo
Huachinango a la veracruzana|veracruz-style fish|pescado a la veracruzana
Garnacha|garnachas
Torta Ahogada
Lonche
Sincronizada|sincronizadas
Volcán|volcanes|volcan
Papas con chorizo|papas
Arroz verde|cilantro lime rice|green rice
Enchiladas suizas|suizas
Enchiladas verdes|enchiladas rojas
Enchiladas Potosinas
Pipián|pipian
Mole negro|mole verde|mole amarillo
Adobo|adobada|carne adobada
Mixiote|mixiotes
Caldo Tlalpeño|caldo tlalpeno
Caldo de camarón|caldo de mariscos|siete mares|caldo de siete mares
Oaxaca cheese|quesillo|queso oaxaca
Panela
Asadero
Chipotle|chipotle salsa|chipotles in adobo
Habanero|habanero salsa
Serrano
Pickled onions|cebollas encurtidas
Radishes|rábanos
Avocado|aguacate
Tomatillo|tomatillos
Corn tortillas|flour tortillas|masa
Totopos
Taco Shells|hard shell tacos|crispy tacos
Breakfast tacos
Wet burrito|smothered burrito|burrito mojado
California burrito
Mission burrito
Puffy tacos|puffy taco
Tacos dorados
Tacos de canasta|basket tacos
Tacos gobernador|gobernador
Tacos árabes|tacos arabes
Taco De Adobada
Machaca con huevo|machacado
Huevos a la mexicana|huevos con chorizo|chorizo and eggs
Huevos divorciados
Huevos motuleños|huevos motulenos
Polvorones|mexican wedding cookies
Orejas|orejas pastry
Marranitos|puerquitos|cochinitos
Coyotas
Chongos zamoranos|chongos
Jericalla
Gelatina|gelatina de leche
Pastel de elote|corn cake
Chocoflan|pastel imposible
Nieve|nieve de garrafa
Fresas con crema
Bionico|biónico
Fruta con chile|fruit with tajin|mango con chile
Flor De Calabaza|squash blossoms|squash blossom quesadilla
Limonada|agua de limón
Café de olla|cafe de olla
Tejate
Tepache
Pulque
Tejuino
Cantarito
Tequila Sunrise
Sidral Mundet|sidral
Sangría Señorial|sangria senorial
Topo Chico
Boing
Rompope
Ponche|ponche navideño
Kahlúa|kahlua
Sopa Seca
Chili Con Carne|chili
Sopapilla Cheesecake
Guisado|guisados|tacos de guisado
Chicharrón en salsa verde|chicharron en salsa
Costillas|ribs|costillas en salsa
Asado De Puerco|asado de boda
Cortadillo
""", ['Name a Mexican food'], FOOD)
simple('winteroly', """
Skiing|alpine skiing|downhill skiing
Figure skating
Ice hockey|hockey
Snowboarding
Curling
Bobsled|bobsleigh
Speed skating
Luge
Ski jumping
Skeleton
Biathlon
Cross-country skiing|cross country skiing|cross country
Short track|short track speed skating
Freestyle skiing|moguls|aerials
Nordic combined
Ski mountaineering
""", ['Name a sport in the Winter Olympics'], SP)
simple('font', """
Times New Roman|times
Arial
Comic Sans|comic sans ms
Helvetica
Calibri
Courier|courier new
Georgia
Verdana
Impact
Papyrus
Garamond
Futura
Cambria
Tahoma
Trebuchet|trebuchet ms
Century Gothic|gothic
Wingdings
Arial Black
Cooper Black|cooper
Old English (blackletter)|old english|blackletter
Bradley Hand
Curlz
Jokerman
Stencil
Algerian
Chalkboard
Monotype Corsiva|corsiva
Aptos
Bauhaus
Broadway
Gotham
Proxima Nova
San Francisco|sf pro
Lobster
Poppins
Roboto
Palatino
Rockwell
Baskerville
Bodoni
Gill Sans
Lucida|lucida sans|lucida console
Consolas
Segoe|segoe ui
Open Sans
Lato
Montserrat
Bookman
Franklin Gothic
Brush Script
Copperplate
Didot
Optima
Avenir
Century|century schoolbook
Webdings
Monaco
Geneva
Arial Narrow
Book Antiqua
Marker Felt
Zapfino
American Typewriter
Apple Chancery
Herculanum
Trajan
Kristen ITC|kristen
Chiller
Goudy Old Style|goudy
Perpetua
Constantia
Candara
Corbel
Menlo
Fira Code|fira
Source Sans|source code pro|source sans pro
Noto
Inter
Raleway
Oswald
Nunito
Playfair Display|playfair
Merriweather
Ubuntu
Droid Sans|droid
PT Sans
Akzidenz-Grotesk|akzidenz
Univers
Frutiger
Myriad|myriad pro
Minion|minion pro
Caslon
Sabon
Bembo
Clarendon
Pacifico
Bebas Neue|bebas
Dancing Script
Comic Neue
Charter
Hoefler Text|hoefler
Chicago
Symbol
Zapf Dingbats|dingbats
OCR-A|ocr a
DIN
Eurostile
Avant Garde
Kabel
Bank Gothic
Agency FB|agency
Harrington
Magneto
Ravie
Showcard Gothic
Vivaldi
Edwardian Script
Freestyle Script
French Script
Mistral
Ink Free
Gabriola
Sitka
Terminal
Fixedsys
""", ['Name a font'], MIX)
simple('zoo', """
Lion
Tiger
Elephant
Hippo|hippopotamus
Panda|giant panda
Polar bear
Bear|grizzly bear|black bear|brown bear
Gorilla
Snake
Cheetah
Wolf
Giraffe
Penguin
Leopard
Orangutan
Kangaroo
Horse|pony|donkey
Cougar|mountain lion|puma
Chimpanzee|chimp
Deer
Rhino|rhinoceros
Monkey
Crocodile
Capybara
Shark
Bat|fruit bat
Komodo dragon
Seal
Jaguar
Koala
Hyena
Peacock
Parrot
Red panda
Snow leopard
Goat
Frog|poison dart frog
Meerkat
Fox
Camel
Owl
Zebra
Dolphin
Alligator
Otter
Turtle|sea turtle
Sloth
Elk
Tasmanian devil
Flamingo
Armadillo
Raccoon
Walrus
Okapi
Bonobo
Sea lion
Wolverine
Bison|buffalo
Ostrich
Llama
Cassowary
Caracal
Porcupine
Binturong|bearcat
Lynx|bobcat
Lemur
Scorpion
Eagle|bald eagle
Tortoise
Emu
Beaver
Lizard|gecko|chameleon
Stingray|ray
Tapir
Pangolin
Monitor lizard
Mongoose
Butterfly
Tarantula|spider
Wild boar|boar
Platypus
Coyote
Serval
Ocelot
Hedgehog
Anteater
Dingo
Gila monster
Baboon
Sloth bear
Badger
Coati
Puffin
Gibbon
Skunk
Moose
Quokka
Aardvark
Wallaby
Antelope
Vulture|condor
Mandrill
Toucan
Echidna
Sun bear
Warthog
Iguana
Reindeer|caribou
Prairie dog
Heron
Falcon
Panther|black panther
Peccary|javelina
Gazelle
Swan
Spectacled bear|andean bear
Clouded leopard
Manatee
Przewalski's horse|przewalskis horse|wild horse
Capuchin
Kinkajou
Pelican
Marmoset
Fossa
Water buffalo
Spider monkey
Kookaburra
Hawk
Crane
Alpaca
African wild dog|painted dog|wild dog
Cockatoo
Stork
Howler monkey
Maned wolf
Wombat
Tamarin
Arctic fox
Yak
Naked mole-rat|naked mole rat
Ibis
Wildebeest|gnu
Bush baby|galago
Rhea
Hornbill
Aye-aye|aye aye
Musk ox
Sugar glider
Spoonbill
Mountain goat
Gharial
Kiwi
Fennec fox
Pygmy hippo
Dik-dik|dik dik
Macaque
Impala
Bighorn sheep
Caiman
Oryx
Springbok
Guanaco
Ibex
Eland
Bongo
Kudu
Red river hog
Addax
Proboscis monkey
Tree kangaroo
Siamang
Gelada
Colobus
""", ["Name an animal you'd see at a zoo"], MIX)
simple('hanks', """
Forrest Gump
Saving Private Ryan
Toy Story
The Green Mile|green mile
Cast Away|castaway
Catch Me If You Can
Apollo 13
The Terminal|terminal
A League of Their Own|league of their own
Toy Story 5
The Da Vinci Code|da vinci code
Philadelphia
You've Got Mail|youve got mail
Sleepless in Seattle
Big
Sully
Elvis
Captain Phillips
A Man Called Otto|man called otto
Splash
The Polar Express|polar express
Bridge of Spies
Greyhound
The Post
Toy Story 4
Cloud Atlas
Toy Story 3
Road to Perdition
The 'Burbs|the burbs|burbs
Toy Story 2
Angels & Demons|angels and demons
That Thing You Do!|that thing you do
Charlie Wilson's War|charlie wilsons war
Saving Mr. Banks|saving mr banks
Turner & Hooch|turner and hooch
Cars
Asteroid City
Extremely Loud & Incredibly Close|extremely loud and incredibly close
The Phoenician Scheme|phoenician scheme
Inferno
A Beautiful Day in the Neighborhood|beautiful day in the neighborhood
Finch
News of the World
Pinocchio
The Ladykillers|ladykillers
The Money Pit|money pit
Here
Toy Story of Terror!|toy story of terror
Toy Story That Time Forgot
Larry Crowne
Joe Versus the Volcano|joe vs the volcano
Bachelor Party
The Bonfire of the Vanities|bonfire of the vanities
Borat Subsequent Moviefilm|borat 2
The Simpsons Movie|simpsons movie
Radio Flyer
The Circle
Dragnet
Nothing in Common
Freaky Tales
A Hologram for the King|hologram for the king
Volunteers
Punchline
Ithaca
He Knows You're Alone|he knows youre alone
The Man with One Red Shoe|man with one red shoe
The Great Buck Howard|great buck howard
Mazes and Monsters
Every Time We Say Goodbye
Elvis Has Left the Building
The Celluloid Closet|celluloid closet
Magnificent Desolation: Walking on the Moon 3D|magnificent desolation
The David S. Pumpkins Halloween Special|david s pumpkins
Return with Honor
Shooting War
""", ['Name a movie starring Tom Hanks (voice roles count)'], TV_)
simple('schoolsupply', """
Pencil|pencils
Pen|pens
Notebook
Backpack|book bag|bookbag
Eraser
Ruler
Scissors
Glue|glue stick
Crayons|crayon
Markers|marker
Binder
Folder|folders
Calculator
Highlighter
Paper|loose leaf|notebook paper
Pencil sharpener|sharpener
Stapler
Tape
Colored pencils
Index cards|flash cards|notecards|cards
Protractor
Compass
Lunchbox|lunch box
Pencil case|pencil box|pencil pouch
Loose-leaf paper|lined paper
Water bottle
Tissues|kleenex|box of tissues
Headphones|earbuds
Construction paper
Graphing calculator|ti 84|ti-84|scientific calculator
Sticky notes|post-its|post it notes|sticky
Paper clips
Planner|agenda
Spiral notebook
Charger|laptop charger
Poster board
Tri-fold board|science fair board|trifold
Sketchbook|sketch pad
Notepad|legal pad
Staples
Binder clips
Masking tape
Duct tape
Bookmark
Workbook
Sticky tabs|page flags|tabs
Calendar
Thermos
Uniform|school uniform
Nap mat|rest mat
Recorder
Safety goggles|goggles
Whiteboard|dry erase board
Dry erase eraser|whiteboard eraser
Yardstick|meter stick
Atlas
Student ID|id card|lanyard
Hall pass
Permission slip
Homework folder|take-home folder
Band-Aids|bandaids
Mask|face mask
Apple for the teacher|apple
Glitter
Pipe cleaners
Popsicle sticks
Cardstock
Printer paper|copy paper
Locker shelf
Locker mirror|locker decorations|locker magnets
Stencils
Kindle
Textbook
Laptop|chromebook
Hole punch
Composition book
Dry erase marker|expo marker
Sharpie
Trapper Keeper
Clipboard
White-out|whiteout|correction tape
Hand sanitizer
Mechanical pencil|lead|pencil lead
Graph paper
Gel pens|gel pen
Erasable pen|erasable pens
Book cover|book covers|book sock
Dividers|tab dividers
Combination lock|lock|locker lock
Flash drive|usb drive|thumb drive
Watercolors|paint|paints|paintbrush
Chalk
Push pins|thumbtacks|tacks
Rubber bands|bands
Sheet protectors|page protectors
Pencil grips|pencil grip
Dictionary|thesaurus
Ziploc bags|ziploc|baggies
Disinfecting wipes|clorox wipes|wipes
Paper towels
Gym clothes|gym bag|gym shoes
Art smock|smock
Globe
Pencil topper|pencil toppers
Lunch money
Reinforcements|hole reinforcements
Label maker|labels
Book bag tag|name tag
Abacus
Slide rule
Inkwell|fountain pen|quill
Glue gun
Yarn
Oil pastels
Tracing paper
Staple remover
Brads|paper fasteners
Rubber cement
Zipper pouch
Lab coat
Lab notebook
Periodic table
Set square|triangle ruler
T-square
French curve
Sheet music
Stylus
Mouse pad
Blotter
Slate
Hornbook
Satchel
Book strap
""", ['Name a school supply'], MIX)
simple('island', """
Hawaii|big island
Puerto Rico
Cuba
Jamaica
Iceland
Bahamas
Ireland
Manhattan
Bermuda
Madagascar
Greenland
Bali
Fiji
Sicily
Long Island
Great Britain|britain|england|scotland|wales
Guam
Aruba
Barbados
Sri Lanka
Crete
Taiwan
Singapore
Malta
Cyprus
Tahiti
Easter Island
Oahu
Maui
Ibiza
Santorini
Tasmania
Curacao
Martha's Vineyard|marthas vineyard
Galapagos|galapagos islands
Sardinia
Bora Bora
Kauai
Corsica
Staten Island
Borneo
Zanzibar
Canary Islands|canaries
Mallorca|majorca
Alcatraz
Java
Nantucket
Key West
Cayman Islands|grand cayman|caymans
Turks and Caicos|providenciales
Catalina|santa catalina
Maldives
Seychelles
Sumatra
Mykonos
Outer Banks|obx
Rikers Island|rikers
St. Martin|sint maarten|st maarten|saint martin
St. Lucia|saint lucia
Newfoundland
Isle of Man
Capri
Coney Island
St. Thomas|st thomas
Florida Keys|the keys|keys
Faroe Islands|faroes
Jersey
Hispaniola
Prince Edward Island|pei
Okinawa
Antigua
Hilton Head
Svalbard
Little St. James|little saint james|epstein island
Galveston
Shetland
Tenerife
Isle of Wight
Cape Verde
Rhodes
Corfu
Virgin Islands|us virgin islands|usvi|british virgin islands|bvi
Azores
Guernsey
Mackinac|mackinac island
Vancouver Island
Madeira
Falkland Islands|falklands
Fire Island
Ellis Island
Orkney
Lanai
Tristan da Cunha
St. Helena|st helena
Trinidad
Skye|isle of skye
Block Island
Molokai
Cozumel
Lesbos
Elba
Ascension
Grenada
Montserrat
Phuket
Guadeloupe
Dominica
Martinique
Nauru
Anguilla
Jekyll Island|jekyll
Kiribati
St. Vincent|st vincent
Menorca|minorca
Gotland
Palau
Samoa
Gran Canaria
Lanzarote
South Georgia
Roanoke Island
Ocracoke
Vanuatu
Tonga
Parris Island
Tierra del Fuego
Hatteras
St. Barts|saint barthelemy|st barths
Ischia
Tuvalu
Kodiak
Pitcairn
Marco Island
American Samoa
New Caledonia
Naxos
Midway
Gozo
Kos
Zakynthos|zante
Roatan
Fuerteventura
St. Croix|st croix
Bonaire
Solomon Islands
Saipan
Assateague
Tangier Island|tangier
North Sentinel Island|north sentinel
Niihau
Sanibel
St. Kitts|st kitts
Mauritius
Mont-Saint-Michel|mont saint michel
New Guinea|papua new guinea
Wake Island
Hokkaido
Bahrain
Norfolk Island
Lampedusa
Tybee Island|tybee
Christmas Island
Chincoteague
Jeju
Paros
Kiawah
Niue
Reunion
Kyushu
Honshu
Diego Garcia
Nevis
Padre Island|south padre
Bikini Atoll
Hainan
Bimini
Åland|aland
Mayotte
Socotra
Isles of Scilly|scilly isles|scilly
Comoros
Ithaca
Cocos Islands|cocos (keeling) islands|keeling islands
Australia
Lakshadweep
Isla Mujeres
Japan
New Zealand
Formentera
St. John|st john
Bougainville
Kuril Islands|kurils
Bouvet Island
Mindanao
Treasure Island
Iwo Jima
Hvar
Tokelau
Tobago
Sakhalin
Wallis and Futuna
Heard Island
Kinmen
Shikoku
Cebu
Novaya Zemlya
Penang
Heligoland|helgoland
Tortola
Sulawesi
Saba
Channel Islands
Luzon
Wrangel Island
Sark
Anglesey
Guadalcanal
Chatham Islands
Tarawa
Zealand
Aleutian Islands|aleutians
Lundy
Andaman Islands|andamans
Kefalonia|cephalonia
Stromboli
Marquesas Islands|marquesas
Patmos
Sint Eustatius|statia
Palawan
Palmyra Atoll
Sable Island
Exuma
Unalaska
Qeshm
Jan Mayen
Clipperton
Kiritimati|christmas island (kiribati)
Macquarie Island
Mayo Island
South Island
Delos
Tsushima
Kwajalein
Iona
Vieques
Bioko
Langkawi
Hong Kong Island|hong kong
Haida Gwaii|queen charlotte islands
Alderney
Lofoten
Phu Quoc
Flores
Johnston Atoll
Chios
Attu
Eleuthera
Samos
Moorea
Koh Samui|samui
Euboea|evia
La Palma
Boracay
Baffin Island|baffin
Mull
Skellig Michael
Rarotonga|cook islands
Tinian
North Island
Lord Howe Island
Hydra
Bornholm
Mustique
Palm Jumeirah
Milos
Arran
Pantelleria
Penghu
Roosevelt Island
Batam
Timor
Lombok
Lemnos
São Miguel|sao miguel
Aran Islands
Manitoulin
Ikaria
Komodo
Siargao
Belle Isle
Cape Breton
Majuro
Isle Royale
Labuan
Islay
Kahoolawe
Fraser Island|k gari
Ios
Robben Island
St. Lawrence Island
Plum Island
New Providence
Hart Island
Lefkada
Aegina
Kangaroo Island
Syros
Ellesmere Island|ellesmere
Kythira
Djerba
Tortuga
Dokdo
Surtsey
Deception Island
Floreana
Holbox
Barbuda
New Britain
Mercer Island
Fernando de Noronha
Île de la Cité|ile de la cite
Enewetak
San Juan Islands|san juan island|orcas island
Lewis and Harris|lewis|harris
Île de Ré|ile de re
Devon Island
Fisher Island
Bainbridge Island|bainbridge
Yap
Bute
Farallon Islands|farallones
Philae
Whidbey Island|whidbey
Rottnest Island|rottnest
Gough Island
Rodrigues
Leyte
Pohnpei
Bohol
South Shetland Islands
Nicobar Islands
Dry Tortugas
San Nicolas Island
Rügen|rugen
Hormuz Island
Anna Maria Island|anna maria
Koh Phi Phi|phi phi
Samothrace
Sao Tome
Skopelos
Terceira
Fair Isle
Lipari
Randalls Island|randall's island
Elephant Island
Magdalen Islands
Bear Island
Daufuskie
Funafuti
La Gomera
Stewart Island
Robinson Crusoe Island
Rathlin
Thasos
Saaremaa
Elephantine
Salt Spring Island|saltspring
Barra
Aquidneck Island
Beaver Island
Anticosti
Skiathos
Korčula|korcula
Victoria Island
Ambergris Caye
Vestmannaeyjar|westman islands
San Andrés|san andres
Aitutaki
Governors Island
Avery Island
Sylt
Phillip Island
Isla Guadalupe|guadalupe island
Krk
Key Largo
Dauphin Island
Islamorada
Merritt Island
Achill
Isla Margarita|margarita island
Peleliu
Siesta Key
San Clemente Island
Paxos
Adak
Kiska
Yakushima
Isla de la Juventud|isle of youth
San Salvador Island
Murano
Cocos Island
Negros
El Hierro
Vashon Island
Princes' Islands|princes islands
Sumba
Kish Island|kish
Thursday Island
Toronto Islands
Karpathos
Symi
Campobello
Porto Santo
Salamis
Koh Phangan|ko pha ngan|ko phangan
New Ireland
Ross Island
Cumberland Island
Abaco
Waiheke Island|waiheke
Santa Cruz Island
Liberty Island
Gökçeada|imbros
Mangareva
Raiatea
Jura
Usedom
Lantau
Mindoro
Texel
Paradise Island
Inishmore
Viti Levu
Sentosa
Herm
St. Simons Island|st simons
Amelia Island
Sullivan's Island|sullivans island
Funen
Kalymnos
Tinos
Öland|oland
Virgin Gorda
Giglio
Procida
Samar
Angel Island|angel
Spetses
Vulcano
Panay
Vis
Gorée|goree
Espiritu Santo
Yas Island
Prince of Wales Island
Tongatapu
Bowen Island
Burano
Ishigaki
Príncipe|principe
Tory Island
Sumbawa
Apostle Islands
Brač|brac
Sado
Kosrae
Awaji
Star Island
Grand Turk
Skyros
Tanna
Pico
Ponza
Pawleys Island
Nuku Hiva
Mount Desert Island
Ulleungdo
Favignana
Magnetic Island
Shelter Island
Long Beach Island
Bequia
Lamu
Bozcaada|tenedos
King George Island
Ganghwa
San Blas Islands|guna yala
Marathon
Valentia
Andros
Koh Tao|ko tao
Saona
Grand Bahama
Bintan
Fehmarn
Bruny Island
Marajó|marajo
Groote Eylandt
Kelleys Island
Pemba
Leros
Utila
Grand Isle
Socorro
Chiloé|chiloe
Halmahera
Amorgos
Belle-Île|belle ile
Nosy Be
Grand Manan
City Island
South Orkney Islands
Longboat Key
Hiiumaa
Ford Island
Staffa
Grímsey|grimsey
Hamilton Island
Tioman
Ventotene
Serifos
Carriacou
Monhegan
Upolu
Balboa Island
Folegandros
Culebra
Porquerolles
Gonâve|gonave
Anacapa
Manus
Yerba Buena Island
Bocas del Toro
Sifnos
Vinalhaven
Cuttyhunk
Sapelo Island
Great Barrier Island
Inagua
Lamma
Santa Rosa Island
Cat Ba
Isles of Shoals
Île d'Orléans|ile d'orleans
Faial
Tutuila
Mona Island
Rab
Nias
Los Roques
Perim
Camano Island
Isabela Island|isabela
Canouan
Pulau Ubin
Caye Caulker
Corn Islands
Dahlak
Masirah
Bald Head Island|bald head
Pribilof Islands
Miyako
Heimaey
Banks Island
Melville Island
Edisto Island
Drummond Island
Savai'i|savaii
Belitung
Cres
Uist
Île d'Oléron|ile d'oleron|oleron
Put-in-Bay|south bass island|put in bay
Rock Island
Cayman Brac
Madeline Island
Peaks Island
Zamalek
Rangiroa
Tiran
Terschelling
Bois Blanc
Rota
Pag
Mafia Island
Mljet
Bangka
Washington Island
San Cristóbal Island|san cristobal
Lolland
Farasan Islands
Cabrera
Isle au Haut
Vanua Levu
Topsail Island
Ometepe
Torcello
Fripp Island
Cheung Chau
Huahine
Saadiyat Island
Efate
Lopez Island
Admiralty Island
Koh Chang|ko chang
Kotlin
Ilha Grande
Föhr|fohr
Con Dao
Coronado
Gasparilla Island
Isle of Palms
Baranof Island
Nunivak
Elephanta
Jost Van Dyke
Anegada
Seabrook Island
Kent Island
Ameland
Sauvie Island
Wallops Island
Water Island
Tubuai
Ship Island
Southampton Island
Failaka
Big Pine Key
Guanaja
Taveuni
Tiburón Island|tiburon island
Lido
Kerkennah
Sir Bani Yas
Babeldaob
Isla del Sol
Lošinj|losinj
Pine Island
Île-à-Vache|ile a vache
Cat Island
Vlieland
Fidalgo Island
Little Cayman
Captiva
Isla Navarino
Union Island
South Padre Island
Koh Lanta|ko lanta
Mustang Island
Coiba
Falster
Fernandina Island|fernandina
Grosse Ile
Gezira
Taquile
Bodie Island
Taboga
Smith Island
Absecon Island
Sea Island
Roda Island
Cayo Coco
Conanicut
Kamaran
Matagorda Island
Chuuk|truk
Bazaruto
Emerald Isle
Whitsunday Island
Brown's Island|browns island
Cayo Largo
St Kilda
Harbour Island
Providencia
Isla de la Plata
Holy Island|lindisfarne
""", ['Name an island'], GEO)
simple('mario', """
Mario
Luigi
Princess Peach|peach
Bowser|king koopa
Yoshi
Toad
Donkey Kong|dk
Wario
Waluigi
Daisy|princess daisy
Rosalina
Koopa Troopa|koopa
Goomba
Bowser Jr.|bowser junior
Diddy Kong
Toadette
Shy Guy
Birdo
Boo|king boo
Kamek
Koopalings|the koopalings|koopa kids|larry koopa|iggy|lemmy|ludwig|morton|roy koopa|wendy koopa
Dixie Kong
Funky Kong
Cranky Kong
Baby Peach
Baby Daisy
Metal Mario
Dr. Mario
Toadsworth
Professor E. Gadd|e gadd|professor e gadd
Cheep Cheep
Blooper
Thwomp
Luma|lumas
King K. Rool|k rool
Donkey Kong Jr.|dk jr
Monty Mole
Buzzy Beetle|buzzy
Spiny
Pokey
Whomp
Koopa Paratroopa|paratroopa
Paper Mario
Lumalee
Lakitu
Piranha Plant
Dry Bones
Pauline
Chain Chomp|chomp
Bob-omb|bobomb
Bullet Bill
Hammer Bro|hammer bros
Wiggler
Petey Piranha
Baby Mario
Baby Luigi
Captain Toad
Nabbit
Cappy
Pink Gold Peach
Baby Rosalina
Tanooki Mario
Boom Boom
Pom Pom
Poochy
Plessie
Wart
Tatanga
Mouser
Fawful
Geno
Mallow
Count Bleck
Dimentio
Vivian
Goombella
Starlow
Cackletta
Polterpup
Gooigi
Foreman Spike
Prince Florian|florian
Talking Flower
Captain Syrup
Paragoomba
Fire Bro
Boomerang Bro
Chargin' Chuck|charging chuck
King Bob-omb
Banzai Bill
Fuzzy
Swoop
Lava Bubble|podoboo
Ninji
Snifit
Mechakoopa
Reznor
Angry Sun
Tiara
The Broodals|broodals
Honey Queen
Lubba
MIPS
Dorrie
Koopa the Quick
F.L.U.D.D.|fludd
Shadow Mario
Gooper Blooper
Stanley the Bugman
""", ['Name a character from the Super Mario games'], POP)
simple('chips', """
Lay's|lays
Doritos
Cheetos
Pringles
Ruffles
Fritos
Tostitos
Sun Chips|sunchips
Takis
Funyuns
Goldfish
Cheez-It|cheez its|cheezits
Pretzels
Popcorn
Ritz|ritz crackers|ritz bits
Wheat Thins
Triscuit|triscuits
SkinnyPop|skinny pop
Chester's|chesters hot fries|hot fries|chesters
Cape Cod
Kettle|kettle brand
Utz
Wise
Herr's|herrs
Zapp's|zapps
Popchips
Stacy's|stacys
Bugles
Munchos
Smartfood
Gardetto's|gardettos
Corn Nuts|cornnuts
Dot's Pretzels|dots pretzels|dots
Pretzel Crisps|snack factory
Boom Chicka Pop|boomchickapop|angies
Cracker Jack|jack
Planters|planters peanuts|cheez balls
Lance|lance crackers|toastchee
Andy Capp's|andy capps hot fries|andy capps
On the Border
Late July
Siete
Harvest Snaps|snap pea crisps
Hippeas
Paqui
Dirty Chips|dirty potato chips|dirty
Club crackers|town house|club
Tato Skins|tgi fridays potato skins|keebler tato skins
Pirate's Booty|pirates booty
Terra
Miss Vickie's|miss vickies
Santitas
Munchies
Orville Redenbacher's|orville redenbacher
Pop Secret
Pepperidge Farm
Saltines|premium saltines
Quaker rice cakes|rice cakes
Trader Joe's|trader joes
Kirkland
Great Value
Act II
Beanitos
Food Should Taste Good
Good Health
Blue Diamond
David|david sunflower seeds
Wonderful Pistachios
Mission
Route 11
Popcorners
Veggie Straws
Chex Mix
Combos
Cheez Doodles|cheese doodles
Cheese puffs|cheese balls|utz cheese balls
Pork rinds|chicharrones
Tortilla chips
Corn chips
Potato chips
Pita chips
Baked Lay's|baked lays
Hot Cheetos|flamin hot cheetos
Cool Ranch Doritos|cool ranch|ranch|doritos cool ranch
Lay's Stax|stax
Old Dutch
Snyder's|snyders
Rold Gold
Doritos Dinamita|dinamita
Cheetos Puffs
Ruffles Queso
Garden of Eatin'|garden of eatin
Tostitos Scoops|scoops
Golden Flake
Better Made
Grippo's|grippos
Martin's|martins
Middleswarth
Charles Chips
Tom's|toms
Uncle Ray's|uncle rays
Kettle chips|kettle-cooked chips
Tim's Cascade|tims
Boulder Canyon
Deep River
Jays
Mikesell's|mikesells
Sabritas|sabritones
Calidad
Juanita's|juanitas
Jiffy Pop
Walkers|walkers crisps
Hula Hoops
Calbee|shrimp chips
Quest chips|quest
Good Thins
Chicken in a Biskit
Clancy's|clancys
Mister Bee
Bachman
Xochitl
El Milagro
Barcel
Rancheritos
Churrumais
Baken-Ets
Mac's|macs pork rinds
O'Boisies
Better Cheddars
Sociables
Zesta
Carr's|carrs
Mary's Gone Crackers
Simple Mills
Lundberg
Gibble's|gibbles
Good's|goods
Hawaiian|hawaiian kettle chips
Wachusett
Humpty Dumpty
Hawaiian Kettle Style|hawaiian chips
Maui Style
Wavy Lays|lay's wavy
Nacho Cheese Doritos|nacho cheese
3d Doritos|doritos 3d
Way Better
Have'a|havea corn chips
Donkey|donkey chips
Crujitos
Totis
Turbos
Lesser Evil
Tayto
Smith's|smiths
Jagabee
Koikeya
Want Want
Jack 'n Jill|jack n jill
Piattos
Chippy
Oishi
Kurkure
Haldiram's|haldirams
Bamba
Bissli
Osem
Dipsy Doodles
Jax
O-Ke-Doke|okedoke
Unique Pretzels|unique
Flipz
Mister Salty
Quinlan
Tom Sturgis
Wege
Cheese Nips
Whales
Annie's Cheddar Bunnies|cheddar bunnies
Wilde
Jackson's|jacksons
Bare|bare apple chips
Seaweed snacks|gimme|annie chun's
Rice chips|rice works
Plantain chips|chifles|goya plantain chips
Banana chips
Yuca chips|cassava chips
Kale chips
Beet chips
Sweet potato chips
Lentil chips
Peatos
Pretz
Kappa Ebisen
Turtle Chips
Honey Butter Chips
Nongshim
Nova
Boy Bawang
V-cut
Tyrrells
McCoy's|mccoys
Monster Munch
Wotsits
Quavers
Skips
Frazzles
Twiglets
Space Raiders
Nik Naks|niknaks
Discos
Squares
Pom-bear|pom bear
Mini Cheddars
King|king crisps
Hunky Dorys
Golden Wonder
Seabrook
Burts|burts chips
Pipers
Proper|propercorn
Sensations
Red Rock Deli
Thins
Samboy
Twisties
Cheezels
Burger Rings
CC's|ccs
Grain Waves
Bluebird|bluebird chips
Simba
Willards
Ghost Pops
Flings
Bingo|bingo mad angles
Uncle Chipps|uncle chips
Balaji
Lorenz
Chio
funny-frisch|funny frisch
Erdnussflips|flips
Estrella
OLW
Kims
Maarud
Bret's|brets
Vico
Max
Hostess|hostess chips
Hickory Sticks
Hawkins Cheezies|cheezies
Ringolos
Covered Bridge
Yum Yum|yum yum chips
Krunchers|krunchers!
O'Grady's|ogradys
Doo Dads|doo-dads
Pizzarias
Ridged Chips|ripples
Salt and vinegar|salt & vinegar
Sour cream and onion|sour cream & onion
Barbecue|bbq chips|bbq
Cheddar and sour cream
Dill pickle chips|dill pickle
Jalapeño chips|jalapeno
All Dressed|all-dressed
Ketchup chips
""", ['Name a brand of chips or crunchy snacks'], FOOD)
simple('countrysinger', """
Dolly Parton|dolly
Taylor Swift
Johnny Cash
Shania Twain|shania
Morgan Wallen
Willie Nelson|willie
Carrie Underwood
Tim McGraw
Reba McEntire|reba
Lainey Wilson
Kacey Musgraves
Keith Urban
Blake Shelton
Garth Brooks
Miranda Lambert
Toby Keith
Luke Combs
Luke Bryan
Jelly Roll
John Denver
Waylon Jennings
Chris Stapleton
Kris Kristofferson
Zach Bryan
Ella Langley
Kenny Rogers
Faith Hill
George Strait
Alan Jackson
Brad Paisley
Randy Travis
Hank Williams
Patsy Cline
Glen Campbell
Kenny Chesney
Loretta Lynn
Post Malone
Darius Rucker
Billy Ray Cyrus
Hank Williams Jr.|hank jr|hank williams jr|bocephus
Maren Morris
Riley Green
Megan Moroney
Merle Haggard
Jason Aldean
LeAnn Rimes
June Carter Cash|june carter
Vince Gill
Tammy Wynette
Wynonna Judd|wynonna|the judds|naomi judd
Alabama
Kane Brown
Tyler Childers
Shaboozey
The Chicks|dixie chicks
Emmylou Harris
Kelsea Ballerini
Alison Krauss
Dwight Yoakam
Trace Adkins
George Jones
Thomas Rhett
Cody Johnson
Brooks & Dunn|brooks and dunn
Eric Church
Sugarland|jennifer nettles
Charlie Daniels|charlie daniels band
Conway Twitty
Sturgill Simpson
Little Big Town
Trisha Yearwood
Charley Pride
Tanya Tucker
Crystal Gayle
Lady A|lady antebellum
Hardy
Dierks Bentley
The Band Perry
Gretchen Wilson
Barbara Mandrell
Orville Peck
Billy Strings
Clint Black
The Oak Ridge Boys|oak ridge boys
Lyle Lovett
Rascal Flatts
Linda Ronstadt|ronstadt
Martina McBride
Scotty McCreery
Sara Evans
Marty Robbins
Travis Tritt
Carly Pearce
The Statler Brothers|statler brothers
Steve Earle
Ashley McBryde
Zac Brown Band|zac brown
Oliver Anthony
Kellie Pickler
Jordan Davis
Florida Georgia Line
Zach Top
Ronnie Milsap
Brandi Carlile|carlile
Gene Autry|autry
Buck Owens
Brantley Gilbert
Montgomery Gentry
Lee Ann Womack
Josh Turner
Jason Isbell
Charley Crockett
Dan + Shay|dan and shay
Marty Stuart
Parker McCollum
Lauren Alaina
Jo Dee Messina
Russell Dickerson
Roger Miller
Jon Pardi
Tucker Wetmore
Bailey Zimmerman
Don Williams
Tracy Lawrence
Billy Currington
Roy Rogers
Brenda Lee
Porter Wagoner
Lee Brice
Lorrie Morgan
Rosanne Cash
Sam Hunt
Jim Reeves
Elle King
Cole Swindell
Anne Murray
Craig Morgan
Joe Diffie
Lonestar
Tennessee Ernie Ford
Jana Kramer|kramer
Hank Williams III|hank 3
Tex Ritter|ritter
Bobbie Gentry|gentry
Juice Newton
Big & Rich|big and rich
Mindy McCready|mccready
Jimmie Rodgers
Sammy Kershaw
Chris Young
David Allan Coe|coe
Jake Owen
Justin Moore
Ricky Skaggs
Turnpike Troubadours
The Highwaymen|highwaymen
Midland
The Carter Family|carter family|mother maybelle carter
Neal McCoy
Keith Whitley|whitley
Colter Wall
Chase Rice
Gabby Barrett
Mickey Guyton
Connie Smith
Cassadee Pope
Dustin Lynch
Jerry Reed
Whiskey Myers
Sawyer Brown
Ernest
Dasha
The Marshall Tucker Band|marshall tucker band
Shenandoah
Lukas Nelson
John Michael Montgomery
Mary Chapin Carpenter
Mark Chesnutt
Ray Charles
Joe Nichols
Hunter Hayes
Brett Eldredge
Sheryl Crow
Townes Van Zandt|van zandt
Chris Janson
Gary Allan
Red Clay Strays|the red clay strays
Walker Hayes
Clay Walker
Skeeter Davis
Bill Monroe
Kid Rock
Diamond Rio
Old Dominion
Jamey Johnson
Brett Young
Carlene Carter
Lefty Frizzell|frizzell
Jimmy Buffett|buffett
Warren Zeiders
Roy Acuff
Tyler Hubbard
Deana Carter
Patty Loveless|loveless
Rodney Atkins
Ricochet
Norma Jean
Lynn Anderson
Eddie Rabbitt|rabbitt
Kitty Wells
Jewel
Bob Wills|bob wills and his texas playboys
Dottie West|west
Johnny Paycheck|paycheck
Freddy Fender|fender
Nitty Gritty Dirt Band
Hank Snow|snow
Terri Clark
Robert Earl Keen
John Anderson
Koe Wetzel|wetzel
The Highwomen|highwomen
Cody Jinks
Dan Seals
Ernest Tubb
Aaron Tippin
Jeannie C. Riley|jeannie c riley
Chely Wright
Eddy Arnold
Nate Smith
Phil Vassar
Wanda Jackson
Sam Barber
Jimmie Allen
Mitchell Tenpenny
Kip Moore
Michael Ray
Mac Davis
Tracy Byrd
Pam Tillis
Lee Greenwood|greenwood
Mickey Gilley|gilley
Dylan Scott
Faron Young
Exile
Brothers Osborne
The Bellamy Brothers|bellamy brothers
Ryan Adams
The Mavericks|mavericks|raul malo
Aaron Lewis
Collin Raye
Ray Price
Kathy Mattea|mattea
Easton Corbin
Suzy Bogguss|bogguss
Granger Smith
Charlie Rich|rich
Rhett Akins|akins
K.T. Oslin|kt oslin
Jimmy Dean
Tom T. Hall|tom t hall
Jean Shepard
Maddie & Tae|maddie and tae
Margo Price
Mark Wills
John Prine|prine
B.J. Thomas|bj thomas
Flatland Cavalry
Sierra Ferrell|ferrell
Jerry Jeff Walker
Ryan Bingham|bingham
Gram Parsons|parsons
Rodney Crowell|crowell
Uncle Kracker
Guy Clark
Mel Tillis|tillis
Jeannie Seely
Flatt and Scruggs|flatt & scruggs|lester flatt|earl scruggs
Bobby Bare|bare
Wyatt Flores|flores
The Avett Brothers|avett brothers
Donna Fargo
Treaty Oak Revival
Pat Green
Don Gibson
Sylvia
The Castellows|castellows
Randy Houser|houser
Asleep at the Wheel
Molly Tuttle|tuttle
Bobby Goldsboro|goldsboro
The Gatlin Brothers|larry gatlin|gatlin brothers
Ferlin Husky|husky
Lucinda Williams
Blue Rodeo
RaeLynn|raelynn
Janie Fricke|fricke
Ingrid Andress|andress
Heartland
Billy Joe Shaver|shaver
Colt Ford
John Conlee|conlee
Chris Lane
Chayce Beckham|beckham
Poco
Stephen Wilson Jr.|stephen wilson jr
Patti Page
The Louvin Brothers|louvin brothers
Old Crow Medicine Show|old crow
Pistol Annies
Jackson Dean
Webb Pierce
Sonny James
The Stanley Brothers|ralph stanley
Priscilla Block
Restless Heart
The Flying Burrito Brothers|flying burrito brothers
Gillian Welch|welch
Gene Watson
Ty Herndon|herndon
Nanci Griffith|griffith
Danielle Bradbery|bradbery
The Steeldrivers|steeldrivers
Blackhawk
Hank Thompson
Johnny Rodriguez
Sons of the Pioneers
T.G. Sheppard|tg sheppard
The Kentucky Headhunters|kentucky headhunters
Daryle Singletary|singletary
Pure Prairie League
Love and Theft
Morgan Evans
Drake Milligan|milligan
Vern Gosdin|gosdin
Doc Watson
Jan Howard
Brandy Clark
SHeDAISY|shedaisy
Confederate Railroad
Jessica Andrews
Parmalee
Eli Young Band
Drive-By Truckers|drive by truckers|patterson hood
LOCASH|locash
Dylan Gossett|gossett
Bela Fleck|béla fleck|fleck
Vincent Mason
Tenille Townes
49 Winchester
Hal Ketchum|ketchum
Ray Wylie Hubbard|hubbard
Josh Ross
Earl Thomas Conley|conley
Kameron Marlowe|marlowe
Corey Kent
Punch Brothers
Sierra Hull|hull
Steve Wariner|wariner
Ricky Van Shelton
Iris DeMent|dement
Conner Smith
Daniel O'Donnell|daniel odonnell
Avery Anna
Riders in the Sky
Patty Griffin|griffin
Todd Snider|snider
Moe Bandy
Muscadine Bloodline
David Nail
Little Texas
The Shires|shires
Billy Dean
Joe Ely|ely
Julie Roberts
Cross Canadian Ragweed|cody canada
James McMurtry|mcmurtry
Morgan Wade|wade
Bryan White
Doug Stone
David Lee Murphy
Highway 101
The Jayhawks|jayhawks
Jimmie Dale Gilmore
Hailey Whitters|whitters
Uncle Tupelo
Thompson Square
Stompin' Tom Connors|stompin tom connors|stompin tom
Jamie O'Neal|jamie oneal
Tyler Farr
The Reklaws|reklaws
Danielle Peck
Gloriana
Trampled by Turtles
Gary Morris
Aaron Watson|watson
Max McNown|mcnown
Chris Cagle|cagle
Rhonda Vincent
Tony Rice
Lucero
Corb Lund|lund
BR549|br5-49
Son Volt
Mandolin Orange|watchhouse
Ty Myers
Cyndi Thomson
Ole 60
Mark Collie
Trick Pony
Tenille Arts
Wade Hayes
Eric Paslay|paslay
David Rawlings
Darryl Worley|worley
Slim Dusty|dusty
Willie Jones
Gavin Adcock|adcock
Shane Smith & the Saints|shane smith and the saints
Ian Tyson|tyson
Charlie Robison|robison
Kevin Sharp
Prairie Oyster
Radney Foster|foster
Brittney Spencer
Dallas Smith
Randy Rogers|randy rogers band
Nickel Creek|chris thile
Ryan Hurd|hurd
Emerson Drive
Old 97's|old 97s|rhett miller
Jack Ingram
Whiskeytown
Del McCoury|del mccoury band
Jim Ed Brown|the browns
Casey Donahew|donahew
Nikki Lane
Sam Bush
Natalie Hemby|hemby
Stoney LaRue|larue
Gary P. Nunn
Reckless Kelly
Kasey Chambers|chambers
Wade Bowen|bowen
Tyler Braden
Brett Kissel|kissel
Sunny Sweeney|sweeney
Troy Cassar-Daley|troy cassar daley
Dean Brody
John Williamson
Andy Griggs
Hudson Westbrook|westbrook
Kevin Fowler|fowler
Hayes Carll|carll
Nathan Carter
Josh Abbott|josh abbott band
Tanner Adell|adell
Niko Moon|moon
Linda Martell|martell
Cowboy Troy
Ashley Monroe
Blanco Brown
Razzy Bailey
Paul Brandt|brandt
Roger Creager
Breland|breland
Bryan Martin
Butch Hancock
Lindsay Ell|ell
Dailey & Vincent|dailey and vincent
William Clark Green
Paul Cauthen|cauthen
James Barker Band
Johnny Reid
Kaitlin Butts|butts
DeFord Bailey|deford bailey
Charles Wesley Godwin|godwin
Jim Lauderdale|lauderdale
Michelle Wright
Waylon Wyatt
Steep Canyon Rangers
Cory Morrow
Greensky Bluegrass
George Canyon|canyon
Angaleena Presley|presley
High Valley
Gord Bamford|bamford
Yonder Mountain String Band
Lee Kernaghan|kernaghan
Lori McKenna|mckenna
Rissi Palmer
American Aquarium|bj barham
Carolyn Dawn Johnson
Emily Scott Robinson
Marty Raybon
Reyna Roberts
Jess Moskaluke|moskaluke
Chris Knight
Tim Hicks
Chapel Hart
Ward Thomas
Jamie Lin Wilson
James Otto|otto
Summer Dean
Doc Walker
Tiera Kennedy
Joshua Ray Walker
Dalton Domino
Aaron Pritchett|pritchett
Ian Munsick|munsick
The Road Hammers|road hammers
Stoney Edwards
James Blundell|blundell
The Infamous Stringdusters|infamous stringdusters
The Wolfe Brothers|wolfe brothers
Bruce Robison
O.B. McClinton
Kelly Willis|willis
Buddy Miller
Tebey
Jerrod Niemann|niemann
Ty England
Catherine Britt
Adam Brand
Zach John King
The McClymonts|mcclymonts
Blue Highway
George Birge|birge
Bucky Covington|covington
Benjamin Tod|lost dog street band
Lydia Loveless
Redferrin
Josh Gracin|gracin
Robert Ellis
Read Southall Band|read southall
Craig Campbell
Jimmy Wayne
Jason Michael Carroll
Ken Mellons
The Cadillac Three|cadillac three
Balsam Range
Caitlyn Smith
Tim Rushlow
Lily Rose
Jeff Bates
Frankie Ballard|ballard
Vincent Neil Emerson
Willi Carlisle
Kelsey Waldon|waldon
Travis Denning|denning
Nick Shoulders
Dalton Dover
Jeff Carson
Erin Rae
Josh Thompson
Restless Road
Trent Tomlinson|tomlinson
A Thousand Horses
Steve Holy|holy
Billy Yates
Lewis Brice
Filmore
Chris Bandi
Matt Stell|stell
Canaan Smith
Ricky Lynn Gregg
Blaine Larsen|larsen
Trent Willmon
Devin Dawson|dawson
The Swon Brothers|swon brothers
Clinton Gregory
Chase Bryant
Chance Peña|chance pena
Giovannie and the Hired Guns|giovannie & the hired guns
Jameson Rodgers
Callista Clark
Adam Doleac|doleac
Mike Ryan
Arlo McKinley
Braxton Keith
Randall King
Josh Meloy|meloy
Kolby Cooper
Pecos & the Rooftops|pecos and the rooftops
John R. Miller
Seaforth
Drayton Farley|farley
Jon Wolfe
""", ['Name a country music artist'], MUS)
simple('weather', """
Rain
Snow
Sunny|sun|sunshine
Wind|windy
Thunderstorm|storm|thunder
Tornado
Hurricane
Hail
Lightning
Fog|foggy
Hot|heat|hot weather|warm
Cold|freezing|cold weather|chilly
Showers|rain showers|scattered showers
Flurries|snow flurries|snow showers
Ice|icy|black ice
Clear|clear skies|fair
Downpour|pouring|torrential rain|cloudburst|heavy rain
Cloudy|clouds|overcast
Blizzard
Sleet
Drought
Heat wave
Flood|flooding|flash flood
Freezing rain
Drizzle
Mist
Monsoon
Typhoon
Cyclone
Dust storm|sandstorm
Ice storm
Frost
Humidity|humid
Polar vortex
Partly cloudy|partly sunny
Breezy|breeze
Gusty|gusts|wind gusts
Muggy
Dry
Mild
Cool
Frigid
Scorching|sweltering|scorcher
Stormy
Slush
Snow squall
Mudslide|landslide
Avalanche
Haboob
Windstorm
Sprinkles|sprinkling
Acid rain
Cold snap|cold spell
Arctic blast|deep freeze
Dew point
Sea breeze
Category 5|cat 5
Northern lights|aurora|aurora borealis
Pollen|high pollen
Gloomy|dreary|gray
Raining cats and dogs|cats and dogs
Tornado warning|tornado watch
Heat advisory
Dog days|dog days of summer
Marine layer|june gloom
Alberta clipper
Blowing snow
Sun dog|sundog
Virga
Cold front|warm front|front
Heat index
Wintry mix
Lake-effect snow|lake effect
Wildfire smoke|smoke
Gale|gale force winds
El Niño|el nino|la nina
Indian summer|summer
Funnel cloud
Storm surge
Whiteout
Tropical depression
Nor'easter|noreaster
Derecho
Waterspout
Haze
Smog
Rainbow
Dew
Wind chill
Tropical storm
Squall
Heat dome
Bomb cyclone
Atmospheric river|pineapple express
Supercell
Microburst|downburst
Thundersnow
Graupel
Sun shower|sunshower
Heat lightning
Santa Ana winds|santa anas
Chinook
Dust devil
Firenado|fire tornado|fire whirl
Hoarfrost|rime
Freezing fog
Trade winds
Jet stream
High pressure|low pressure|pressure system
Stationary front
Occluded front
Inversion
Lake breeze
Mistral
Sirocco
Foehn
Bora
Harmattan
Williwaw
Zephyr
Doldrums
Westerlies
Panhandle hook
Tropical wave
Wall cloud
Shelf cloud
Mammatus
Fogbow
St. Elmo's fire|st elmos fire
Ball lightning
Gustnado
Landspout
Macroburst
Wind shear
Ground blizzard
Snow devil
Diamond dust
Rime ice
Ice fog
Sea smoke|steam fog
Mizzle
Scotch mist
""", ['Name a type of weather'], SCI)
simple('carmodel', """
Camry|toyota camry
Civic|honda civic
Mustang|ford mustang
F-150|f150|ford f-150
Accord|honda accord
Corolla|toyota corolla
Silverado|chevy silverado
Model 3|tesla model 3
Wrangler|jeep wrangler
Prius
Corvette
RAV4|rav 4
CR-V|crv
Tacoma
Explorer
Model Y
Altima
Camaro
Charger
Challenger
Tahoe
Suburban
Highlander
4Runner|4 runner
Tundra
Sienna
Odyssey
Pilot
Jetta
Beetle|vw beetle|bug
Outback
Forester
Rogue
Sonata
Elantra
Telluride
Carnival
Bronco
Edge
Traverse
Blazer
Trailblazer
Colorado
Cruze
Avalon
Yaris
HR-V|hrv
Passport
Versa
Murano
Armada
Frontier
Titan
Kona
Palisade
Forte
Sportage
Legacy
Crosstrek
Tiguan
Atlas
Range Rover|rover
Navigator
Town Car
G-Wagon|g-class|g wagon
300|chrysler 300
Compass
Renegade
Liberty
Gladiator
Dakota
Journey
Neon
Crown Victoria|crown vic
Thunderbird|t-bird
Pinto
Hummer|h2|h3
Firebird|trans am
GTO
El Camino|camino
Chevelle
Monte Carlo
Bel Air
Nova
Mini Cooper|cooper
DeLorean|dmc-12
Aventador
Huracan
Volt
Maverick
Transit
Sprinter
F-250|f250|super duty|f-350
Fiesta
Cavalier
Cobalt
Grand Am
Grand Prix
Celica
Xterra
Eclipse
Lancer|evo
Mustang Mach-E|mach-e|mach e
Lightning|f-150 lightning
Excursion
Avalanche
S-10|s10
Acadia
Terrain
Enclave
Town & Country|town and country|country
Sebring
Land Rover Defender|defender
Countach
Testarossa
Veyron
Phantom
Ranger
Focus
Fusion
Taurus
Escalade
Grand Cherokee
Cherokee
Durango
Caravan|grand caravan
Miata
Cybertruck
Model S
Model X
Malibu
Impala
Equinox
Escape
Expedition
Sentra
Maxima
Pathfinder
Supra
Land Cruiser
Sequoia
Soul
Sorento
Optima|k5
Santa Fe
Tucson
Golf|gti
Passat
Impreza|wrx
Pacifica
Viper
PT Cruiser
Yukon
Sierra
911|porsche 911
Leaf|nissan leaf
Bolt|chevy bolt
Ridgeline
Fit|honda fit
Flex
EcoSport
Bronco Sport
Sonic
Spark
Trax
Astro
Canyon
Envoy
LeSabre
Regal
Riviera
Encore
Envision
CTS
Eldorado
DeVille
XT5
Sunfire
Aztek
Bonneville
G6
Cutlass|cutlass supreme
Alero
Dart
Avenger
Stratus
Intrepid
Magnum
Hornet
LeBaron
Voyager
Patriot
Wagoneer|grand wagoneer
MR2
Venza
C-HR|chr
Matrix
Echo
Tercel
FJ Cruiser
GR86
bZ4X
Element
Insight
Prelude
S2000
CR-Z|crz
NSX
Integra
RSX
TSX
MDX
RDX
Juke
Kicks
370Z|350z|400z
GT-R|gtr|skyline
Cube
Quest
G35|g37
Q50
QX60
QX80
Accent
Veloster
Ioniq|ioniq 5
Santa Cruz
Venue
Rio
Stinger
Seltos
Niro
EV6
EV9
Ascent
BRZ
Baja
CX-9|cx9
CX-30|cx30
CX-50|cx50
RX-7|rx7
RX-8|rx8
Outlander
Galant
3000GT
Montero
Touareg
Microbus|vw bus|id buzz
Rabbit
Karmann Ghia
ID.4|id4
A4
A6
Q5
Q7
R8
3 Series|328i|330i
5 Series
7 Series
M3
X5
X3
Z4
C-Class
E-Class
S-Class
GLE
Cayenne
Macan
Boxster
Cayman
Panamera
Taycan
RX 350|rx350
ES 350|es350
XC90
XC60
Evoque
F-Type
E-Type
Countryman
Fiat 500|cinquecento
Giulia
Stelvio
Continental
Aviator
MKZ
Grand Marquis
Cougar
Sable
Diablo
Urus
Murcielago
Gallardo
F40
Enzo
Chiron
Cullinan
Bentayga
Continental GT
DB5
Vantage
Gremlin
Pacer
Yugo
R1T
R1S
Lucid Air
""", ['Name a car model (the model, not the brand)'], MIX)
simple('reality', """
Survivor
Dancing with the Stars
The Voice|voice
American Idol
Jersey Shore
Below Deck
Love Island
The Amazing Race|amazing race
America's Got Talent|americas got talent|agt
The Real Housewives|real housewives|housewives
Vanderpump Rules
Hell's Kitchen|hells kitchen
Shark Tank
MasterChef
The Challenge|challenge
Keeping Up with the Kardashians|kardashians|the kardashians
The Masked Singer|masked singer
RuPaul's Drag Race|drag race|rupauls drag race
Big Brother
Love Is Blind
The Traitors|traitors
Selling Sunset
The Great British Baking Show|great british bake off|bake off
Married at First Sight
The Real World|real world
Deadliest Catch
Pawn Stars
The Bachelor|bachelor
Duck Dynasty
Storage Wars
Project Runway
90 Day Fiance
The Apprentice|apprentice
Top Chef
Summer House
Dance Moms
America's Next Top Model|top model|americas next top model
The Bachelorette|bachelorette
Fear Factor
Southern Charm
Too Hot to Handle
The Hills|hills
Naked and Afraid
19 Kids and Counting|19 kids
My 600-lb Life|my 600 lb life
Temptation Island
Cops
Sister Wives
American Ninja Warrior
Kitchen Nightmares
The X Factor|x factor
Here Comes Honey Boo Boo|honey boo boo
Teen Mom
The Biggest Loser|biggest loser
Love on the Spectrum
Queer Eye
Alone
MythBusters
Laguna Beach
Property Brothers
The Circle|circle
Dog the Bounty Hunter
Iron Chef
American Pickers
Ink Master
Gold Rush
So You Think You Can Dance
Chopped
Say Yes to the Dress
Bar Rescue
Catfish
The Simple Life|simple life
Jon & Kate Plus 8|jon and kate plus 8
The Osbournes|osbournes
Wipeout
Wife Swap
Extreme Makeover: Home Edition|extreme makeover
Iron Chef America
The Real Housewives of Beverly Hills|real housewives of beverly hills|rhobh
Perfect Match
The Real Housewives of Atlanta|real housewives of atlanta|rhoa
Special Forces|special forces: world's toughest test
Ghost Adventures
Jersey Shore: Family Vacation
Basketball Wives
Lip Sync Battle
The Real Housewives of New York City|rhony
MasterChef Australia
Below Deck Mediterranean
Dr. Pimple Popper
Punk'd|punkd
The Real Housewives of New Jersey|rhonj
The Real Housewives of Orange County|rhoc
Bad Girls Club
1000-lb Sisters|1000 lb sisters
The Mole|mole
The Girls Next Door|girls next door
The Real Housewives of Salt Lake City|rhoslc
The Traitors UK
Is It Cake?|is it cake
Beat Bobby Flay
The Ultimatum|ultimatum
Love It or List It
Cake Boss
Chrisley Knows Best
16 and Pregnant
Hardcore Pawn
RuPaul's Drag Race All Stars|drag race all stars
The Real Housewives of Potomac|rhop
Ice Road Truckers
The Surreal Life|surreal life
Fixer Upper
Forged in Fire
Ghost Hunters
Ridiculousness
River Monsters
Bachelor in Paradise
Pimp My Ride
Are You the One?|are you the one
The Valley|valley
MasterChef Junior
BattleBots
Flavor of Love
Viva La Bam
90 Day Fiance: Happily Ever After
Squid Game: The Challenge
Mob Wives
Hoarders
To Catch a Predator
Home Town
Rock of Love
Swamp People
FBoy Island
Counting Cars
Love Island USA
Married at First Sight Australia
Road Rules
Undercover Boss
Little People, Big World|little people big world
Worst Cooks in America
Man vs. Wild
American Chopper
Physical: 100|physical 100
Lego Masters
Supernanny
The Real Housewives of Miami
Top Gear
Alaskan Bush People
Ex on the Beach
House Hunters
The Grand Tour|grand tour
Making the Band
The First 48|first 48
Drive to Survive|formula 1: drive to survive
Trading Spaces
Nailed It!|nailed it
Diners, Drive-Ins and Dives|diners drive-ins and dives|triple d
Kid Nation
MTV Cribs|cribs
This Old House
Shahs of Sunset
Break Point
Total Divas
The Swan
The Apprentice UK
Wildboyz
Shark Tank India
Wicked Tuna
The Golden Bachelor|golden bachelor
Dirty Jobs
Toddlers & Tiaras|toddlers and tiaras
Married to Medicine
Joe Millionaire
Strictly Come Dancing|strictly
Floribama Shore
The Great Pottery Throw Down|great pottery throw down
Taskmaster
Intervention
Quarterback
Claim to Fame
Rob & Big|rob and big
Love & Hip Hop|love and hip hop
Britain's Got Talent|britains got talent|bgt
Winter House
Flip or Flop
My Super Sweet 16
Bling Empire
Blown Away
Live PD
Breaking Amish
Last Chance U
Cutthroat Kitchen
I'm a Celebrity...Get Me Out of Here!|im a celebrity get me out of here|i'm a celebrity
Life of Kylie
Cheer
60 Days In
Orange County Choppers
The Real Housewives of Dallas
Race Across the World
Made in Chelsea
Welcome to Wrexham
Rob Dyrdek's Fantasy Factory|fantasy factory
My Lottery Dream Home
Life Below Zero
America's Sweethearts: Dallas Cowboys Cheerleaders|dallas cowboys cheerleaders
The Only Way Is Essex|towie
Hogan Knows Best
Running Man
The Anna Nicole Show
Geordie Shore
Bigg Boss
Celebrity Big Brother
7 Little Johnstons
Tabatha's Salon Takeover|tabatha takes over
Selling the OC
Splitsvilla
Cupcake Wars
Guy's Grocery Games|guys grocery games
Dragons' Den|dragons den
The Celebrity Apprentice|celebrity apprentice
The Celebrity Traitors|celebrity traitors
I Love New York
Cheaters
Clarkson's Farm|clarksons farm
Owning Manhattan
The City|city
Run's House|runs house
Love Island UK
Jackass
Utopia
90 Day: The Other Way
The Block|block
My Strange Addiction
The Ultimate Fighter|ultimate fighter
Real World/road Rules Challenge|real world road rules challenge
American Gladiators
Mountain Men
The Great British Sewing Bee|sewing bee
Dream Home Makeover
Gogglebox
Kourtney and Khloe Take Miami
Star Search
Celebrity Rehab|celebrity rehab with dr. drew
SAS: Who Dares Wins|sas who dares wins
Alaska: The Last Frontier|alaska the last frontier
Indian Matchmaking
The Voice UK|voice uk
Beachfront Bargain Hunt
Newlyweds|newlyweds: nick and jessica
The Devil's Plan|devils plan
Indian Idol
Married to Real Estate
Single's Inferno|singles inferno
Restaurant: Impossible|restaurant impossible
Hotel Hell
The Island with Bear Grylls
Last Comic Standing
The Voice Australia|voice australia
Manor House
Running Wild with Bear Grylls|running wild
Big Brother UK
RuPaul's Drag Race UK|rupauls drag race uk|drag race uk
On Patrol: Live
Scream Queens
The Boulet Brothers' Dragula|dragula
Survivorman
The Bridge|bridge
House Hunters International
Celebrity Mole
My Kitchen Rules
Full Swing
Canada's Drag Race|canadas drag race
Tiny House Hunters|tiny house nation
OutDaughtered
Culinary Class Wars
Sexy Beasts
Siesta Key
Billy the Exterminator
The Repair Shop|repair shop
Average Joe
True Life
The Glee Project|glee project
The Traitors Australia|traitors australia
Paradise Hotel
Australian Survivor
Anthony Bourdain: Parts Unknown|parts unknown
Million Dollar Secret
Fast N' Loud|fast n loud
Made
Celebrity IOU
Beast Games
Dual Survival
House of Villains
WWE LFG|wwe legends and future greats
Great British Menu
First Dates
Physical: Asia|physical asia
Come Dine with Me
Halloween Wars
Bobby's Triple Threat|bobbys triple threat
Floor Is Lava
Rhythm + Flow|rhythm and flow
Dancing with Myself
Rise and Fall
Moonshiners
Robot Wars
The Great American Baking Show|great american baking show
Good Bones
The Masked Singer UK|masked singer uk
Dancing on Ice
Outlast
Transit Love|exchange
Legendary
The Next Food Network Star|food network star
Long Island Medium
Pinoy Big Brother
No Reservations|anthony bourdain: no reservations
Dancing with the Stars: Juniors|dancing with the stars juniors
The Curse of Oak Island|curse of oak island
Judge Judy
Millionaire Matchmaker
Street Outlaws
Tough Enough
Tournament of Champions
Million Dollar Listing
2 Days & 1 Night|2 days and 1 night
Chef's Table|chefs table
Hunted
Welcome to Plathville
Destination X
Next Level Chef
What Not to Wear
MasterChef Canada
Overhaulin'|overhaulin
Love Island: All Stars|love island all stars
Tough as Nails
Ax Men
Pop Stars|popstars
Bargain Hunt
Daisy of Love
Top Chef Masters
Extracted
Who Wants to Marry a Multi-Millionaire?|who wants to marry a multi-millionaire
America's Best Dance Crew|americas best dance crew|abdc
Deal or No Deal Island
Somebody Feed Phil
Terrace House
Flipping Out
Building the Band
Counting On
Last One Laughing|lol last one laughing
Escape to the Country
American Song Contest
Rock of Love Bus
Face Off
The Voice Kids|voice kids
Pop Idol
The Two Coreys|two coreys
Monster Garage
World's Toughest Race
Unsolved Mysteries
Sunderland 'Til I Die|sunderland til i die
Hard Knocks
Making It
Love Island Australia
Naked and Afraid XL
Extreme Couponing
Rehab Addict
Holmes on Homes
The Little Couple|little couple
Alone Australia
Ramsay's Kitchen Nightmares|ramsays kitchen nightmares
Ancient Aliens
Four Weddings
Homes Under the Hammer
Boys Planet
Man v. Food|man vs food|man v food
Gene Simmons Family Jewels
Sasuke
World of Dance
Junior Bake Off
Windy City Rehab
Room Raiders
Battle of the Network Stars
Drag Race Philippines
Buying Beverly Hills
Beyond Scared Straight
Miami Ink
Bake Off: The Professionals|bake off the professionals
Auction Hunters
RuPaul's Drag Race Global All Stars|rupauls drag race global all stars|global all stars
Return to Amish
Junkyard Wars
A Shot at Love with Tila Tequila|a shot at love
A Place in the Sun|place in the sun
Being Bobby Brown
Scrapheap Challenge
The Weakest Link|weakest link
Lego Masters Australia
La Casa de los Famosos
I Am Solo
Big Brother Australia
Project Greenlight
Parental Control
The Amazing Race Canada|amazing race canada
BBQ Brawl
MasterChef: The Professionals|masterchef the professionals
Hoarding: Buried Alive
RuPaul's Drag Race: UK vs. the World|rupauls drag race uk vs the world|uk vs the world
Australian Idol
Produce 101
America's Most Wanted|americas most wanted
The Traitors NZ|traitors nz|traitors new zealand
The Profit|profit
Expedition Unknown
Abby's Ultimate Dance Competition
The Great Canadian Baking Show|great canadian baking show
Date My Mom
La Isla De Las Tentaciones
Dr. Pol|the incredible dr. pol|the incredible dr pol
Tidying Up with Marie Kondo|tidying up
Celebrity Fit Club
Celebrity MasterChef
Grand Designs
Nashville Star
Barefoot Contessa
99 to Beat
Design Star|hgtv design star
Take Me Out
The Home Edit|get organized with the home edit
Crime Scene Kitchen
That's Amore!|thats amore
The Summit|summit
Girls Planet 999
The Sing-Off|sing off
Interior Design Masters
Rock Star: INXS|rock star inxs
Forensic Files
Glow Up
Top Chef: Just Desserts
Next in Fashion
King of Drag
The Genius|genius
Faking It
Secret Chef
Project Runway All Stars
LA Ink
The Great Food Truck Race|great food truck race
Black Ink Crew
Antiques Roadshow
Real Chance of Love
The Amazing Race Australia|amazing race australia
Gordon, Gino and Fred: Road Trip|gordon gino and fred
Skin Wars
Barbecue Showdown|the american barbecue showdown
We're Here|were here
Braxton Family Values
Show Me the Money
Kids Baking Championship
RuPaul's Drag Race Down Under|rupauls drag race down under|drag race down under
America's Got Talent: The Champions|americas got talent the champions|agt champions
The People's Court|peoples court
Expedition Robinson
Lockup
I'd Do Anything|id do anything
Germany's Next Topmodel|germanys next topmodel|germanys next top model
Street Woman Fighter
Canada's Drag Race: Canada vs. the World|canadas drag race canada vs the world|canada vs the world
Strange Love
The Great Australian Bake Off|great australian bake off
Canadian Idol
The Taste|taste
24 in 24: Last Chef Standing|last chef standing
Drag Race España|drag race espana
I Kissed a Girl
Roadies|mtv roadies
Popstars: The Rivals|popstars the rivals
Canada's Worst Driver|canadas worst driver
Megan Wants a Millionaire
The Contender|contender
The F Word|f word
Location, Location, Location|location location location
Mystery Diners
The Challenge: All Stars|challenge all stars
Kendra
The Next Iron Chef|next iron chef
Wildcard Kitchen
The Pickup Artist|pickup artist
Love Island Games
Most Haunted
The Final Table|final table
Gordon Ramsay's 24 Hours to Hell and Back|24 hours to hell and back
Dating Around
Koh-Lanta|koh lanta
While You Were Out
RuPaul's Secret Celebrity Drag Race|rupauls secret celebrity drag race|secret celebrity drag race
Growing Up Hip Hop
Good Eats
Canada's Got Talent|canadas got talent
Charm School
Building Off the Grid
Farmer Wants a Wife
Infinite Challenge
Receiver
Big Brother Canada
Next
Beauty and the Geek
Holey Moley
Changing Rooms
Eco-Challenge|eco challenge
The Challenge: World Championship|challenge world championship
Paris Hilton's My New BFF|my new bff
Hotel Impossible
Homestead Rescue
Ground Force
The Crocodile Hunter|crocodile hunter
I Kissed a Boy
Port Protection
My Fair Brady
Locked Up Abroad
Border Security
Miz & Mrs|miz and mrs
WWE Diva Search|diva search
Rock the Block
A Haunting|haunting
Nanny 911
Australia's Got Talent|australias got talent
WAGS|wags
The Challenge: USA|challenge usa
The Pioneer Woman|pioneer woman
Survivor UK
Foodtastic
The Colony|colony
Making the Cut
The Bachelor Australia|bachelor australia
Lizard Lick Towing
Couples Court
Iron Chef: Quest for an Iron Legend|iron chef quest for an iron legend
Divine Design
Big Brother Reindeer Games|reindeer games
Fame Academy
Rising Star
T.I. & Tiny: The Family Hustle|the family hustle
Ultimate Beastmaster
Tanked
Project Runway Canada
The Trust|trust|trust a game of greed
Castaway 2000
College Hill
Crikey! It's the Irwins|crikey its the irwins
Star Academy
For the Love of Ray J
Bering Sea Gold
Heart Signal
Naked and Afraid: Last One Standing|naked and afraid last one standing
The Dog Whisperer|dog whisperer
The GOAT|goat
Hyperdrive
Bizarre Foods|bizarre foods with andrew zimmern
Scott Baio Is 45...and Single
I Can See Your Voice
Sugar Rush
Race to Survive: Alaska|race to survive alaska|race to survive
House Rules
The Big Break|big break
Holly's World
30 Days
BBQ Pitmasters
Total Bellas
I Love Money
The Masked Dancer|masked dancer
Tempting Fortune
Exatlon|exatlón
Crazy Delicious
Curb Appeal
Endurance
Hot Bench
Queen of the Universe
Solitary
The Masked Singer Australia|masked singer australia
Flog It!|flog it
Gran Hermano
Dance 100
Britain's Next Top Model|britains next top model
Whodunnit?|whodunnit
Best Ink
Destination Truth
Drag Race France
Acapulco Shore
Asia's Next Top Model|asias next top model
Airline
Snake in the Grass
Pit Bulls & Parolees|pit bulls and parolees
Bachelor Pad
DIY SOS
RuPaul's Drag U|rupauls drag u
Shear Genius
Baldwin Hills
Bridezillas
The Quest|quest
Rescue 911
Finding Bigfoot
Shipwrecked
Paternity Court
Judge Mathis
Breaking Bonaduce
How Do You Solve a Problem Like Maria?|how do you solve a problem like maria
Operación Triunfo|operacion triunfo
Frontier House
Boy Meets Boy
The Four|the four: battle for stardom
Rock Star: Supernova|rock star supernova
Double Shot at Love
Meerkat Manor
Australia's Next Top Model|australias next top model
Murder in Small Town X
Unwrapped
Drink Masters
Drag Race México|drag race mexico
Divorce Court
Top Chef Canada
Keyshia Cole: The Way It Is
The American Baking Competition|american baking competition
Skating with the Stars
The Apprentice: Martha Stewart|apprentice martha stewart
Baking Impossible
Bullrun
Secrets of the Zoo
Any Dream Will Do
Ladette to Lady
Cake Wars
The Jump|jump
Rat in the Kitchen
The Boulet Brothers' Dragula: Titans|boulet brothers dragula titans|dragula titans
American Juniors
The 1900 House|1900 house
The Titan Games|titan games
How Clean Is Your House?|how clean is your house
Top Shot
Trading Spouses
The Golden Bachelorette|golden bachelorette
Halloween Baking Championship
Survivor South Africa
Who Wants to Be a Superhero?|who wants to be a superhero
Drag Race Italia
The Glass House|glass house
King of the Nerds
Australian Ninja Warrior
Big Brother: Over the Top|big brother over the top
The Littlest Groom
My Cat from Hell
South Beach Tow
Over the Rainbow
Surviving Paradise
Ninja Warrior UK
School of Chocolate
The Bachelorette Australia|bachelorette australia
Drag Race Thailand
Exatlón Estados Unidos|exatlon estados unidos
Operation Repo
Legally Blonde: The Musical – The Search for Elle Woods|legally blonde the musical the search for elle woods|search for elle woods
Alter Ego
Grease: You're the One That I Want!|grease youre the one that i want
Treehouse Masters
Splash
The Face|face
Call Me Mother
Stars on Mars
Supermodel Me
Opposite Worlds
Ultimate Survival Alaska
Colonial House
I Want to Work for Diddy
Salt Fat Acid Heat
Siren: Survive the Island|siren survive the island
Tool Academy
Win the Wilderness
Spring Baking Championship
America's Most Smartest Model|americas most smartest model
Clipped
Yes, Chef!|yes chef
Battle of the Blades
Steve Austin's Broken Skull Challenge|steve austins broken skull challenge|broken skull challenge
American Grit
Hulk Hogan's Celebrity Championship Wrestling|hulk hogans celebrity championship wrestling|celebrity championship wrestling
The Snake|snake
Pussycat Dolls Present: The Search for the Next Doll|pussycat dolls present the search for the next doll|search for the next doll
Drag Race Holland
Holiday Baking Championship
Baking It
Pirate Master
Bring the Funny
Ace of Cakes
Ugly Delicious
Project Runway: Junior|project runway junior
Street Food
Paranormal State
Cash in the Attic
Work of Art|work of art the next great artist
Emeril Live
World's Wildest Police Videos|worlds wildest police videos
Got to Dance
Drag Race Brasil
Throwdown! with Bobby Flay|throwdown with bobby flay
Pressure Cooker
Forged in Fire: Knife or Death|forged in fire knife or death|knife or death
Bad Girls All-star Battle|bad girls all star battle
Chopped Junior
The Amazing Race Asia|amazing race asia
Snack vs. Chef|snack vs chef
The Anonymous|anonymous
Zumbo's Just Desserts|zumbos just desserts
The Big Flower Fight|big flower fight
Sunday Best
30 Minute Meals
Under the Gunn
All or Nothing
Parking Wars
Cake Boss: Next Great Baker|cake boss next great baker|next great baker
For Love or Money
Top Chef Junior
Survivor New Zealand
On the Lot
Combat Missions
Best Baker in America
Frank the Entertainer in a Basement Affair
The Pussycat Dolls Present: Girlicious|pussycat dolls present girlicious|girlicious
It's Me or the Dog|its me or the dog
Puppy Bowl
Canada's Worst Handyman|canadas worst handyman
Sing Your Face Off
To Catch a Smuggler
Canada's Next Top Model|canadas next top model
Mad Mad House
The Last Alaskans|last alaskans
Battle of the Network Reality Stars
Dinner: Impossible|dinner impossible
Treasure Hunters
Buddy Games
Supermarket Stakeout
Iron Chef Gauntlet
Come Dance with Me
Hellevator
America's Most Talented Kid|americas most talented kid
The Great Interior Design Challenge|great interior design challenge
13: Fear Is Real|13 fear is real
Yukon Men
Jim Henson's Creature Shop Challenge|jim hensons creature shop challenge|creature shop challenge
Domino Masters
Ready for Love
Skating with Celebrities
The Bachelor Winter Games|bachelor winter games
The Big Family Cooking Showdown
Bachelor in Paradise Australia
Killer Camp
Food Network Challenge
Moolah Beach
Child Genius
Stars Earn Stripes
Grease Is the Word
Too Cute
Paula's Home Cooking
Sweet Genius
Estate of Panic
So You Think You Can Dance Australia
Dream Job
Make Me a Supermodel
Robot Combat League
The Cougar|cougar
The Contender Asia|contender asia
The Bachelor Presents: Listen to Your Heart|bachelor presents listen to your heart|listen to your heart
Platinum Hit
Fast Foodies
The Ultimate Surfer|ultimate surfer
4th and Long
Best Leftovers Ever!|best leftovers ever
Dance War: Bruno vs. Carrie Ann|dance war bruno vs carrie ann|dance war
The Bachelor Canada|bachelor canada
Top Design
Fashion Star
Restaurant Stakeout
Chopped Canada
The Rebel Billionaire: Branson's Quest for the Best|rebel billionaire bransons quest for the best|rebel billionaire
She's Got the Look|shes got the look
The Next Great American Band|next great american band
Gone Country
Love in the Wild
Harry Potter: Wizards of Baking|harry potter wizards of baking|wizards of baking
The Courtship|courtship
Animal Cops
Worst Bakers in America
So You Think You Can Dance Canada
Momma's Boys|mommas boys
Fat March
Ellen's Next Great Designer|ellens next great designer
Around the World in 80 Plates
Duets
Capture
Twin Love
Celebrity Circus
The Law Firm|law firm
The Influencer|influencer
America's Next Great Restaurant|americas next great restaurant
The Fashion Show|fashion show
Mr. Personality|mr personality
The Great American Recipe|great american recipe
Clash of the Choirs
Age of Love
The Real Dirty Dancing|real dirty dancing
Canada's Smartest Person|canadas smartest person
The Next Action Star|next action star
Can You Duet
The Winner Is|winner is
Live to Dance
The Chopping Block|chopping block
Unan1mous|unanimous
Who Wants to Marry My Dad?|who wants to marry my dad
The Starlet|starlet
Million Dollar Mile
Styled to Rock
America's Top Dog|americas top dog
Pooch Perfect
Coupled
Border Wars
America's Toughest Jobs|americas toughest jobs
The Zoo|zoo
Cosplay Melee
Step It Up and Dance
Spartan: Ultimate Team Challenge|spartan ultimate team challenge
The Benefactor|benefactor
More to Love
Greatest American Dog
Fight Master: Bellator MMA|fight master bellator mma|fight master
Cosmic Love
Launch My Line
Superstars of Dance
Groomer Has It
Brother vs. Brother|brother vs brother
Project Accessory
Haute Dog
The Shot|shot
Craft Wars
Kitchen Casino
Recipe for Deception
""", ['Name a reality TV show'], TV_)
simple('unit', """
Inch|inches
Foot|feet
Mile|miles
Pound|pounds
Meter|meters
Yard|yards
Gallon|gallons
Ounce|ounces
Centimeter|centimeters
Kilometer|kilometers
Liter|liters
Cup|cups
Gram|grams
Kilogram|kilograms|kilo
Second|seconds
Minute|minutes
Hour|hours
Teaspoon
Tablespoon
Pint
Quart
Ton
Millimeter
Milliliter
Degree|degrees
Acre
Fahrenheit
Celsius
Watt
Volt
Calorie
Horsepower
Knot
Light-year|light year
Decibel
Kelvin
Amp|ampere
Ohm
Joule
Hertz
Newton
Fathom
Furlong
League
Carat
Byte
Gigabyte
Megabyte
Nautical mile
Stone
Bushel
Hectare
Parsec
Mole
Lumen
Pascal
PSI|pounds per square inch
BTU
Dozen
Day|days
""", ['Name a unit of measurement'], SCI)
simple('lake', """
Lake Superior|superior
Lake Michigan|michigan
Lake Tahoe|tahoe
Lake Ontario|ontario
Lake Erie|erie
Loch Ness
Great Salt Lake|salt lake
Lake Victoria|victoria
Lake Huron|huron
Lake Powell|powell
Crater Lake
Lake Como|como
Lake Baikal|baikal
Lake Mead|mead
Lake Champlain|champlain
Lake Okeechobee|okeechobee
Caspian Sea|caspian
Lake Titicaca|titicaca
Dead Sea
Lake Placid|placid
Lake Geneva|geneva
Lake Lanier|lanier
Lake Tanganyika|tanganyika
Lake Pontchartrain|pontchartrain
Lake George
Lake of the Ozarks|ozarks
Lake Havasu|havasu
Lake Winnipesaukee|winnipesaukee
Great Slave Lake
Lake Norman|norman
Smith Mountain Lake|smith mountain
Lake Garda|garda
Flathead Lake|flathead
Lake Malawi|malawi
Lake Winnipeg|winnipeg
Great Bear Lake
Lake Louise|louise
Lake Nicaragua|nicaragua
Walden Pond|walden
Yellowstone Lake
Seneca Lake|seneca
Lake Chelan|chelan
Lake Anna|anna
Lake Travis|travis
Lake Lucerne|lucerne
The Finger Lakes|finger lakes
Lake Gaston|gaston
Cayuga Lake|cayuga
Lake Jocassee
Lake Lure
Lake Hartwell
Lake Texoma|texoma
Lake St. Clair
Lake Murray
Lake of the Woods
Caddo Lake
Buggs Island Lake|kerr lake|buggs island
Lake Itasca
Torch Lake
Lake Wallenpaupack
Lake Marion
Raystown Lake
Lake Minnetonka
Table Rock Lake
Moosehead Lake
Candlewood Lake
Chautauqua Lake
Lake Winnebago
Deep Creek Lake
Oneida Lake
Salton Sea
Mille Lacs
Mono Lake
Jordan Lake|jordan
Sebago Lake
Lake Hopatcong
Crystal Lake
Devils Lake
Pyramid Lake
Higgins Lake
Lake Waban
Reelfoot Lake
Lake Manasarovar|manasarovar
Possum Kingdom Lake
Lake Texcoco
Lake Agassiz
Issyk-Kul|lake issyk-kul|issyk kul
Lake Wylie
Lough Neagh
Lake Bonneville
Lake Cumberland
Lake Pend Oreille
China Lake
Spirit Lake
Toledo Bend
Lake Martin
Clear Lake
Lake Eufaula
Lake Ohrid
Chilika Lake|chilka lake
Pangong Tso|pangong lake
Lake Kivu
Lake Natron
High Rock Lake
Lake Van
Lake Balkhash
Plitvice Lakes
Rutland Water
Hussain Sagar
Lake Berryessa
Lake Washington
West Lake
Aral Sea
Lake Okanagan|okanagan lake
Beaver Lake
Norris Lake
Eibsee
Lake Volta
Kentucky Lake
Lake Urmia
Lake Oconee
Lake Ouachita
Lake Oswego
Bear Lake
Lake Trasimeno
Lake Maracaibo
Lake Constance
Lake Sevan
Qinghai Lake|koko nor
Loch Lomond
Lake Mendota
Sea of Galilee|lake kinneret|kinneret
Lake Vänern|lake vanern|vanern
Lake Windermere|windermere
Lake Coeur d'Alene|coeur d'alene
Tonlé Sap|tonle sap
Lake Maggiore
Lake Bled
Pitch Lake
Donner Lake
Lake Skadar|lake shkodra|lake scutari
Bde Maka Ska|lake calhoun
Lake Hillier
Quabbin Reservoir
Königssee|konigssee
Lake Balaton
Lake Chad
Lake Zurich
Lake Iseo
Lake Saimaa|saimaa
Leech Lake
Serpentine|the serpentine
Namtso|lake namtso|nam co
Big Bear Lake
Lake Atitlán|lake atitlan
Lake Tana
Loch Morar
Lake Ladoga
Lake Annecy
Heaven Lake|tianchi
Lake Nahuel Huapi|nahuel huapi lake
Lake Missoula
Lake Toba
Loktak Lake
Lake Peipus
Lake Khövsgöl|lake khovsgol|khuvsgul
Sun Moon Lake
Utah Lake
Moraine Lake
Mountain Lake
Shasta Lake
Lake Mälaren|lake malaren|malaren
Hoàn Kiếm Lake|hoan kiem lake
Laguna de Bay|laguna lake
Wannsee
Lake Keowee
Lake Lahontan
Falcon Lake|falcon reservoir
Lake Neusiedl|neusiedler see
Lake Crescent
Lake Assal
Lake Onega
Lake Turkana
Grasmere
Lake Pichola
Lake Vostok
Lake Lewisville
Lake Lugano
Lake Guntersville
Sambhar Lake
Bull Shoals Lake
Lake Starnberg|starnberger see
Lake Austin
Vembanad
Lake Mungo
Dale Hollow Lake
Wastwater|wast water
Lake Allatoona
Lake Eyre
Wular Lake
Lake Conroe
Lake Vyrnwy
Lake Sunapee
Gatun Lake
Claytor Lake
Lake Nasser
Lake Biwa
Lake Kariba
Chiemsee|lake chiem
Lake Oahe
Lake Chapala
Lake Argyle
Lake Tuz
Lake Retba|lac rose
Lake Prespa
Lake Albano
Lewis Smith Lake|smith lake
Lake Simcoe
Lake Minnewanka
Loch Katrine
Falls Lake
Taal Lake
Houghton Lake
Kielder Water
Lake Albert
Percy Priest Lake|j. percy priest lake
Lake Attersee|attersee
Poyang Lake
Lake Hula
Lake Nipigon
Dal Lake
Onondaga Lake
Lake Athabasca
Lake Orta
Lake Zaysan
Lady Bird Lake|town lake
Tegernsee
Derwentwater|derwent water
Lake Taupo
Lake Bolsena
Ullswater
Lake Tai|taihu
Lake Vättern|lake vattern|vattern
Coniston Water
Lake Qarun
Lake Ashi
Llyn Tegid|bala lake
Lake Wobegon
Loch Awe
Lake Bracciano
Lake Sakakawea
Convict Lake
Lake Tekapo
Lake Poopó|lake poopo
Lake Junaluska
Lake Burton
Lake Macquarie
Elephant Butte Lake|elephant butte reservoir
Lake Jesup
Lake McDonald
Lake Enriquillo
Lake Bohinj
Lake Arthur
Lake Merritt
Lake Charlevoix
Loch Fyne
Lake Tōya|lake toya
Shuswap Lake
Grand Lake St. Marys
Lake Kawaguchi|kawaguchiko
Lough Erne
Saranac Lake
Peyto Lake
Lake Brienz
Lake Ray Hubbard
Lake Bosumtwi
Loch Tay
Otsego Lake
Lake Muskoka
Sam Rayburn Reservoir|lake sam rayburn
Lake Barkley
Wörthersee|worthersee|lake worth (austria)
Loch Linnhe
Lake Pepin
Lake Wolfgang|wolfgangsee
Lake Vermilion
Lake Union
Lough Corrib
Lake Nakuru
Lake Naivasha
Lake Cachuma
Lake Seminole
Lake Almanor
Song-Kul|son kul
Loch Leven
Canyon Lake
Emerald Lake
Lake Elton
Lake Neuchâtel|lake neuchatel
Flaming Gorge Reservoir|flaming gorge
Lake Monona
Lake McConaughy
Buttermere
Nainital Lake|naini lake
Lac du Bourget|lake bourget
Jenny Lake
Squam Lake
Lake Elsinore
Lake Prince
Lake Meade
Western Branch Reservoir
Lake Ilopango
Karakul
Briery Creek Lake
Saratoga Lake
Lake Drummond
Lake Caroline
Lake Frederick
Dongting Lake
Hungry Mother Lake
Lake Burley Griffin
Flannagan Reservoir|john w. flannagan reservoir
Reindeer Lake
Carvins Cove
Lake Suwa
Lough Derg
Truman Lake|harry s. truman reservoir
Tygart Lake
Klamath Lake|upper klamath lake
Summersville Lake
Swift Creek Reservoir|swift creek|swift creek lake
Red Lake
Lake Nipissing
Lake Wakatipu
Keuka Lake
Lake Chatuge
Dillon Reservoir|lake dillon
Watauga Lake
Philpott Lake
Lake Apopka
Lake Rhodhiss
Erhai Lake|erhai
Maligne Lake
Indian Lake
Lake Nemi
Lake Willoughby
Inle Lake
Haweswater
Lake Thun
Lake Okoboji|okoboji
Skaneateles Lake
Loch Shiel
Priest Lake
Lake Pukaki
Lake Isabella
Lake Memphremagog
Lake Mjøsa|lake mjosa|mjosa
Lake Lanao
Pushkar Lake
Lay Lake
Lake Jordan
Douglas Lake
Lake Argentino
Blue Mesa Reservoir
Lake Mohave
Lake Thurmond|clarks hill lake|j. strom thurmond lake
Lake Tohopekaliga|lake toho
Lake Chesdin
Yamdrok Lake
Lake Moomaw
Wallowa Lake
Lake Khanka
Kootenay Lake
Fontana Lake
Lake Wānaka|lake wanaka
Diablo Lake
Lake Sainte-Croix|lac de sainte-croix
Orange Lake
Fort Peck Lake
Folsom Lake
Jackson Lake
Canandaigua Lake
Loch Lochy
Lake Sammamish
Lake Toxaway
Lake Manitoba
Old Hickory Lake
Lake Tharthar
Lake Oroville
General Carrera Lake|lake buenos aires
Lake Sinclair
Grand Lake
Uvs Lake
Lake Assad
Loch Maree
Lake Bistineau
Center Hill Lake
Lake Wawasee
Lake Tenkiller|tenkiller ferry lake
Lake Hallstatt|hallstätter see
Lake Livingston
Lake Fork
Ammersee
Green Lake
Lake Inari
Lake Nacimiento
Lake James
Lake Ronkonkoma
Lake Whitney
Thirlmere
Lake Edward
Lake Managua
Lake Bangweulu
Lake Casitas
Lake Taneycomo
Loch Earn
Tellico Lake
Achensee|lake achen
Lake Buchanan
Lake Ilmen
Greers Ferry Lake
Navajo Lake
Lake Winnipegosis
Horsetooth Reservoir
Lake Moultrie
Kelimutu
Lugu Lake
Badin Lake
Lake Worth Lagoon
Lake Coatepeque
Bassenthwaite Lake
Lough Ree
Lake Waccamaw
Garibaldi Lake
Gull Lake
Lake Corpus Christi
Lake LBJ|lake lyndon b. johnson
Lake Eola
Fallen Leaf Lake
Pymatuning Lake|pymatuning reservoir
Broken Bow Lake
Patoka Lake
Grapevine Lake|lake grapevine
Dian Lake|dianchi
Strawberry Reservoir
Lake Kyoga
Lake Yamanaka
Lake Pátzcuaro|lake patzcuaro
Lake Tawakoni
Weiss Lake
Mark Twain Lake
Lake Nockamixon
Walloon Lake
Lake Scott
Ross Barnett Reservoir
Newfound Lake
Lake Arenal
Carlyle Lake
Cherokee Lake
Medina Lake
Lake Eildon
Lake Pedder
Lake Butler
Sardis Lake
Lake Mattamuskeet
Greenwood Lake
Lake Borgne
Nickajack Lake
Redfish Lake
Lake Chūzenji|lake chuzenji
Lake Bogoria
Lake Hāwea|lake hawea
Llyn Padarn
Pickwick Lake
Watts Bar Lake
Lake Müritz|muritz
Schroon Lake
Lake Manyara
Lake Te Anau
Chickamauga Lake
Lake Tillery
Hebgen Lake
Cave Run Lake
Lake Towada
Lake Torrens
Tims Ford Lake
Lake Billy Chinook
Lake Sebu
Rend Lake
Lake Thunderbird
Lake Shelbyville
Wachusett Reservoir
Logan Martin Lake
Loch Raven Reservoir|loch raven
Wilson Lake
Buckeye Lake
Joe Pool Lake
Castle Rock Lake
Lake Rukwa
Lake Ngami
Payette Lake
Lake Granby
Lake Amistad|amistad reservoir
Trinity Lake
Lake Baringo
Lake Mweru
Lake Gogebic
Lough Mask
Lake Harriet
Lake Mashū|lake mashu
Lake Hefner
Lake Glenville
Lake Eyasi
Lake Siljan
Moses Lake
Lake Quinault
Milford Lake
Lake Päijänne|lake paijanne
Lakes of Killarney|lough leane
Lake Maxinkuckee
Lake Nokomis
Conneaut Lake
Lake of the Isles
Arkabutla Lake
Lake Matano
Lake Weir
Lake Quinsigamond
Lake Hamana
Mountain Island Lake
Stockton Lake
Conesus Lake
Lake Barcroft
Lake Batur
Lake Waco
Lavon Lake|lake lavon
Belton Lake
Lake Kasumigaura
Jamaica Pond
Lake Monroe
Lake Bomoseen
Waterton Lake
Lake Rotorua
Choke Canyon Reservoir
Bass Lake
Lake Maurepas
Wheeler Lake
Lake Banyoles
Lake Zell|zeller see
Raquette Lake
Lake Blue Ridge
Lake Meredith
Pomme de Terre Lake
Laurel River Lake
Lake Llanquihue
Lake Manapouri
West Point Lake
Mullett Lake
Lake Zoar
Songkhla Lake
Flagstaff Lake
Lake Kussharo
Rydal Water
Lake Wendouree
Nolin Lake
False River
Saguaro Lake
Cheat Lake
Harveys Lake
Eagle Mountain Lake
Keystone Lake
Lake Delton
Canyon Ferry Lake
Lake Greenwood
Lake Catherine
Tuttle Creek Lake
Ross Lake
Glen Lake
Owasco Lake
Norfork Lake
Lake Granbury
Lake Jackson
Lake Sanabria
Whiskeytown Lake
Lake Dardanelle
Rough River Lake
Clinton Lake
South Holston Lake
Lake Waramaug
Lake Wateree
Lake Yojoa
Lake Agnes
Long Lake
Lake St. Lucia
Lake Arrowhead
Lake Leelanau
Boone Lake
Lake Worth
Burt Lake
Lake Lillinonah
Jordanelle Reservoir
Cheney Reservoir
Lake Springfield
Lake Herrington|herrington lake
Perry Lake
Lake Rabun
Lake Habbaniyah
Lake Inawashiro
Rangeley Lake
Lake Blackshear
Lake Izabal
Lake Seliger
Lake Harris
Lake Wappapello
Lake Charles
Lake Cuitzeo
Liberty Reservoir
Lake Kissimmee
Green River Lake
Lake Valencia
Great Pond
Creve Coeur Lake
Mirror Lake
Taylorsville Lake
DeGray Lake
Lake Istokpoga
Benbrook Lake
Lake Tuscaloosa
Lake Maninjau
June Lake
Leesville Lake
Lake Talquin
Lake Harding
Grenada Lake
Bantam Lake
Lake Gairdner
Barren River Lake
White Bear Lake
Lake Tarpon
Lake Jindabyne
Lake Conway
Stonewall Jackson Lake
Lake Sentani
Cross Lake
Lake Santeetlah
Lake Decatur
Lake Wingra
Spy Pond
Calcasieu Lake
Lake Junín|lake junin
Fort Loudoun Lake
Stillhouse Hollow Lake
Lake Phelps
Lake Marble Falls
Inks Lake
Fremont Lake
Enid Lake
Lake Poso
Lake Baskunchak
Lake Accotink
Lake Santa Fe
Tupper Lake
Dove Lake
Shoshone Lake
Lake Mohawk
Cedar Creek Lake
Lake Louisa
Lake Russell
Lake Bratan|lake beratan
Lake Eustis
Lake Singkarak
Burke Lake
Catahoula Lake
Mosquito Lake
Lake Claiborne
Blue Mountain Lake
Lake Griffin
Budd Lake
Lake Hickory
Lake Manatee
Lake Monticello
Lake Pleasant
Lake Osborne
Roosevelt Lake|theodore roosevelt lake
Lake Dora
Lake Hamilton
Lake Maury|mariners' lake
Lake Ida
Sandy River Reservoir
Lake Chicot
""", ['Name a famous lake'], GEO)
simple('stranger', """
Eleven|el|jane
Mike|mike wheeler
Dustin|dustin henderson
Steve|steve harrington
Hopper|jim hopper
Will|will byers
Lucas|lucas sinclair
Max|max mayfield
Nancy|nancy wheeler
Joyce|joyce byers
Jonathan|jonathan byers
Eddie|eddie munson
Robin|robin buckley
Billy|billy hargrove
Vecna|henry creel|one|henry|mr whatsit
Barb|barbara
Erica|erica sinclair
Chrissy Cunningham|chrissy
Alexei
Jason Carver|jason
Dr. Owens|sam owens|owens
Ted Wheeler|ted
Holly Wheeler|holly
Demodogs|demodog
Tommy H.|tommy
Vickie
Dustin's mom (Claudia Henderson)|claudia henderson|claudia|dustins mom
Benny Hammond|benny
Lonnie Byers|lonnie
Neil Hargrove|neil|billys dad
Yuri
Enzo (Dmitri)|enzo|dmitri|dmitri antonov
Murray|murray bauman
Demogorgon|the demogorgon
Dr. Brenner|brenner|papa
Bob|bob newby
Argyle
Suzie
Karen Wheeler|karen|mrs wheeler
The Mind Flayer|mind flayer
Kali|eight
Mr. Clarke
Dart|dartagnan
Victor Creel
Wayne Munson|uncle wayne|wayne
Grigori|the russian terminator
Mayor Kline|larry kline|kline
Heather Holloway|heather
Mrs. Driscoll|doris driscoll|driscoll
Terry Ives
Becky Ives
Keith
Fred Benson
Patrick McKinney
Angela
Eden
Lt. Colonel Sullivan|sullivan
Ms. Kelley|ms kelly
Susan Hargrove
Officer Powell|powell
Officer Callahan|callahan
Flo
Connie Frazier|connie
Mr. Sinclair
Mrs. Sinclair
Mews
Chester
Yertle|yurtle
Demobats
Dr. Kay
Derek Turnbow|derek
Tom Holloway
Virginia Creel
Alice Creel
""", ['Name a character from Stranger Things'], TV_)
simple('thanksgiving', """
Turkey
Stuffing|dressing
Mashed potatoes
Gravy
Cranberry sauce|cranberries
Pumpkin pie
Green bean casserole|green beans|casserole
Sweet potatoes|yams|sweet potato casserole
Rolls|dinner rolls|bread
Mac and cheese|macaroni and cheese
Corn
Pecan pie
Ham
Apple pie|apple
Cornbread
Butter
Rice|rice and gravy
Marshmallows|marshmallow
Leftover turkey sandwich|leftovers|leftover sandwich|turkey sandwich
Hawaiian rolls|kings hawaiian
Crescent rolls|crescents
Apple cider|cider
Fried turkey|deep fried turkey
Tofurky|tofurkey
Whipped cream|cool whip
Scalloped potatoes|au gratin potatoes
Roasted vegetables|vegetables|veggies
Cheese board|charcuterie board|cheese and crackers|charcuterie
Pumpkin cheesecake|cheesecake
Wine
Collard greens|greens
Deviled eggs
Brussels sprouts
Carrots|glazed carrots
Corn pudding
Sweet potato pie
Salad
Creamed corn
Creamed spinach
Squash casserole
Turducken
Cranberry relish|relish
Butternut squash soup|soup
Jello salad|ambrosia|jello|jell-o salad
Biscuits
Butternut squash|squash
Broccoli casserole|broccoli rice casserole
Cornbread dressing
Pumpkin bread
Pumpkin roll
Wild rice
Acorn squash|acorn
Cranberry bread
Turkey legs|drumstick|turkey leg
Smoked turkey
Chestnuts|roasted chestnuts
Relish tray|pickles|olives
Parsnips
Rutabaga|turnips|turnip greens
Banana pudding
Peach cobbler|cobbler
Chocolate pie|chocolate cream pie
Waldorf salad
Cheese ball
Seven-layer salad|7 layer salad|seven layer salad
Sausage balls
Cranberry Jell-O mold|cranberry mold|jello mold
Pumpkin soup
Sweet potato rolls
Apple crisp
Succotash
Giblet gravy|giblets
Creamed onions|pearl onions
Oyster dressing|oyster stuffing
Sausage stuffing
Cranberry salad
Roasted potatoes
Potato salad
Rice dressing|dirty rice
Peas|green peas
Beets
Cauliflower|cauliflower gratin
Asparagus
Coleslaw
Parker House rolls
Sweet Potato Biscuits
Cherry pie
Bread pudding
Mincemeat pie|mince pie
Chess pie
Buttermilk pie
Sweet potato soufflé|sweet potato souffle
Pernil
Arroz con gandules
Chitlins|chitterlings
Stuffed mushrooms
Spinach dip|spinach artichoke dip
Shrimp cocktail
Nuts|mixed nuts
Wild rice stuffing
Cornish hens|cornish game hen
Roast duck|duck
Roast goose|goose
Fruit Salad
Pumpkin cookies
Popovers
Spoonbread|spoon bread
Hashbrown casserole|funeral potatoes
Pineapple Casserole
Macaroni Salad
Watergate salad|pistachio fluff
Cranberry fluff
Pretzel salad|strawberry pretzel salad
Snickers Salad
""", ['Name a Thanksgiving food'], FOOD)
simple('rockband', """
The Beatles|beatles
Led Zeppelin
The Rolling Stones|rolling stones|stones
Pink Floyd
Queen
AC/DC|acdc|ac dc
Fleetwood Mac
Eagles|the eagles
Metallica
Nirvana
Guns N' Roses|guns n roses|guns and roses
Linkin Park
Red Hot Chili Peppers|chili peppers
Foo Fighters
Lynyrd Skynyrd
Journey
U2
Radiohead
Pearl Jam
Green Day
Rush
The Who|who
Van Halen
My Chemical Romance
Black Sabbath
Kiss
The Beach Boys|beach boys
Bon Jovi
Aerosmith
Weezer
Oasis
The Strokes|strokes
Coldplay
Creedence Clearwater Revival|ccr|creedence
Blink-182|blink 182
The Smashing Pumpkins|smashing pumpkins
The Doors|doors
Alice in Chains
Paramore
The Killers|killers
Chicago
Slipknot
Depeche Mode
ZZ Top
Def Leppard
Grateful Dead
Motley Crue
The Police|police
The Cure|cure
Duran Duran
Nickelback
Heart
R.E.M.|rem
Tool
System of a Down
Twenty One Pilots|21 pilots
Fall Out Boy
Imagine Dragons
Toto
Rage Against the Machine
Genesis
Deep Purple
Mumford & Sons|mumford and sons
Stone Temple Pilots
Maroon 5
Creed
Steely Dan
Iron Maiden
Arctic Monkeys
Ramones|the ramones
Soundgarden
Panic! at the Disco|panic at the disco
Goo Goo Dolls
Talking Heads
Styx
Yes
The Smiths|smiths
Dire Straits
Foreigner
Muse
The Cranberries|cranberries
Boston
Blondie
The Clash|clash
Kings of Leon
Scorpions
Sublime
Megadeth
The Kinks|kinks
Electric Light Orchestra|elo
The Doobie Brothers|doobie brothers
Pantera
INXS
Judas Priest
The Allman Brothers Band|allman brothers
Evanescence
Korn
Incubus
Hootie & the Blowfish|hootie and the blowfish
Florence and the Machine|florence + the machine
The White Stripes|white stripes
Cream
Dave Matthews Band|dave matthews
The Offspring|offspring
REO Speedwagon
Sex Pistols
Santana
Joy Division
Limp Bizkit
The Cars|cars
Tears for Fears
Avenged Sevenfold|a7x
New Order
Audioslave
The Band
Queens of the Stone Age|qotsa
Smash Mouth
Tame Impala
Third Eye Blind
The Yardbirds|yardbirds
The Black Crowes|black crowes
Sum 41
Anthrax
Kansas
Good Charlotte
No Doubt
Slayer
Supertramp
3 Doors Down
Jefferson Airplane
The Byrds|byrds
Matchbox Twenty|matchbox 20
Poison
The Animals|animals
Motorhead
Pixies
Primus
The Black Keys|black keys
Faith No More
Counting Crows
Papa Roach
Whitesnake
Disturbed
Simple Plan
Staind
Lamb of God
Cheap Trick
Greta Van Fleet
Phish
GWAR
Sonic Youth
Three Days Grace
Shinedown
The Pretenders|pretenders
Bring Me the Horizon
Sleep Token
The All-American Rejects|all american rejects
Train
Bad Company
Barenaked Ladies
Breaking Benjamin
Tom Petty and the Heartbreakers|tom petty
Simple Minds
Bush
The Velvet Underground|velvet underground
Ghost
Quiet Riot
311
The 1975
Modest Mouse
Blur
Maneskin
Interpol
Five Finger Death Punch
Jane's Addiction|janes addiction
The Bangles|bangles
Skid Row
Twisted Sister
Death Cab for Cutie|death cab
Arcade Fire
Jimmy Eat World
King Crimson
Live
The Zombies|zombies
Sugar Ray
Velvet Revolver
Europe
Hoobastank
Yeah Yeah Yeahs
Roxy Music
Franz Ferdinand
Blues Traveler
Skillet
Jethro Tull
The Stone Roses|stone roses
Godsmack
Foster the People
Garbage
The Go-Go's|go gos|the go gos
P.O.D.|pod
Thirty Seconds to Mars|30 seconds to mars
Hole
Fontaines D.C.|fontaines dc
The Runaways|runaways
Thin Lizzy
AFI
The Replacements|replacements
The Moody Blues|moody blues
The Lumineers|lumineers
The Hollies|hollies
Wilco
Collective Soul
T. Rex|t rex
Siouxsie and the Banshees|siouxsie & the banshees
Eagles of Death Metal
OneRepublic|one republic
Emerson, Lake & Palmer|emerson lake and palmer|elp
Rainbow
Everclear
Faces
Cage the Elephant
Taking Back Sunday
Seether
Bad Religion
The Verve|verve
Cocteau Twins
Chevelle
Procol Harum
Squeeze
The Fray|fray
The Wallflowers|wallflowers
Uriah Heep
Spandau Ballet
Ratt
Snow Patrol
Gin Blossoms
10cc
Vampire Weekend
Keane
UB40|ub40
Survivor
Sweet|the sweet
The Human League|human league
Dropkick Murphys
Wet Leg
The Stooges|stooges
The Stranglers|stranglers
The War on Drugs|war on drugs
Social Distortion
Rise Against
Night Ranger
Loverboy
King Gizzard & the Lizard Wizard|king gizzard and the lizard wizard|king gizzard
Blind Faith
Free
Puddle of Mudd
Traffic
NOFX
Culture Club
The Small Faces|small faces
Warrant
Cinderella
The Waterboys|waterboys
Manic Street Preachers|manics
Status Quo
Suede
Pulp
Slade
Echo & the Bunnymen|echo and the bunnymen
Bowling for Soup
Tokio Hotel
Lifehouse
The Damned|damned
New Found Glory
The National|national
My Bloody Valentine
Nazareth
Yellowcard
Of Monsters and Men
Alabama Shakes
Manfred Mann
Madness
A Day to Remember
Humble Pie
Rancid
Dashboard Confessional
The Guess Who|guess who
Rammstein
The Jam
Buddy Holly and the Crickets|the crickets
The Used|used
Widespread Panic
Herman's Hermits|hermans hermits
Bauhaus
XTC|xtc
A Flock of Seagulls|flock of seagulls
Switchfoot
Orchestral Manoeuvres in the Dark|omd
The Mamas & the Papas|mamas and the papas
Men at Work
Bloc Party
All Time Low
The Shins|shins
Air Supply
The Script|script
Wolf Alice
Royal Blood
Mott the Hoople
Wheatus
Daughtry
The Beaches|beaches
The Specials|specials
UFO
James
Venom
The Monkees|monkees
The Corrs|corrs
Sepultura
Happy Mondays
The Spencer Davis Group|spencer davis group
The Jesus and Mary Chain|jesus and mary chain
Silverchair
Spin Doctors
The Pogues|pogues
The Proclaimers|proclaimers
Fountains of Wayne
Crowded House
Patti Smith Group|patti smith
Ten Years After
Black Country, New Road|black country new road
Buzzcocks
The Dave Clark Five|dave clark five
Babymetal
The Last Dinner Party|last dinner party
Kasabian
Slowdive
Nightwish
Primal Scream
Soul Asylum
My Morning Jacket
Saxon
The Psychedelic Furs|psychedelic furs
Big Country
Alexisonfire
The B-52's|b-52s|the b52s
America
O.A.R.|oar
Bachman-Turner Overdrive|bto|bachman turner overdrive
The Troggs|troggs
Gentle Giant
Gerry and the Pacemakers
Three Dog Night
Blue Oyster Cult|blue öyster cult|boc
Camel
Sabaton
Buffalo Springfield
Bastille
Little River Band
Stereophonics
Kaiser Chiefs
Devo
Steppenwolf
Black Midi|black midi
The English Beat|the beat|english beat
Belle and Sebastian|belle & sebastian
Misfits|the misfits
Idles|idles
Black Flag
Nothing but Thieves
Amyl and the Sniffers|amyl & the sniffers
Ultravox
The Searchers|searchers
The Tragically Hip|tragically hip|the hip
HIM|him
Gojira
Opeth
Them
Deftones
Two Door Cinema Club
Triumph
Bruce Springsteen and the E Street Band|e street band
In Flames
The Cardigans|cardigans
Broken Social Scene
Diamond Head
Flogging Molly
Bee Gees
Grand Funk Railroad|grand funk
Midnight Oil
Gorillaz
The Marshall Tucker Band|marshall tucker band
Metric
Elastica
Travis
The Libertines|libertines
The Prodigy|prodigy
The xx|xx
Van der Graaf Generator
Canned Heat
The Charlatans|charlatans
Little Feat
Relient K
Biffy Clyro
Fugazi
Eve 6
The La's|the las
.38 Special|38 special
Helloween
Mogwai
Bob Seger & the Silver Bullet Band|bob seger and the silver bullet band|silver bullet band
The Kooks|kooks
Semisonic
Wet Wet Wet
Lush
Turnstile
Dead Kennedys
Golden Earring
Can
Split Enz
Blood, Sweat & Tears|blood sweat and tears
Editors
Accept
A Perfect Circle|perfect circle
Supergrass
Bread
The Lovin' Spoonful|lovin spoonful
Deacon Blue
They Might Be Giants|tmbg
Mastodon
Inspiral Carpets
Crosby, Stills & Nash|crosby stills and nash|csn|csny|crosby stills nash and young
The Boomtown Rats|boomtown rats
DragonForce
Wolfmother
Texas
Jet
The Mars Volta|mars volta
The Turtles|turtles
Sly and the Family Stone|sly & the family stone
Catfish and the Bottlemen
Wham!|wham
Razorlight
New York Dolls
Pet Shop Boys
The Undertones|undertones
April Wine
The Church|church
Elbow
The Fratellis|fratellis
Pierce the Veil
At the Drive-In|at the drive in
Ween
Static-X|static x
Fun.|fun
MGMT|mgmt
Joan Jett & the Blackhearts|joan jett and the blackhearts
Ride
Billy Talent
Molly Hatchet
X Japan
Ash
Motionless in White
Cake
Mazzy Star
The Alarm|alarm
Wings|paul mccartney and wings
The Neighbourhood|neighbourhood|the nbhd
The Alan Parsons Project|alan parsons project
4 Non Blondes|four non blondes
The Cult|cult
Badfinger
Husker Du|hüsker dü
The Pretty Reckless|pretty reckless
Teenage Fanclub
The Temper Trap|temper trap
Volbeat
Bad Brains
Coheed and Cambria
Simply Red
Icehouse
Killswitch Engage
Foals
Talk Talk
The Association|association
The New Pornographers|new pornographers
MC5|mc5
Temple of the Dog
Falling in Reverse
The Hives|hives
Vanilla Fudge
Within Temptation
Tommy James and the Shondells
Portishead
Phoenix
LCD Soundsystem|lcd soundsystem
Iron Butterfly
Paul Revere & the Raiders|paul revere and the raiders
Underoath
Finger Eleven
Doves
The Rascals|the young rascals|rascals
Knocked Loose
Eurythmics
Chumbawamba
Our Lady Peace
Theory of a Deadman
The James Gang|james gang
Napalm Death
The Warning|warning
Mountain
Minor Threat
Bon Iver
Sevendust
Television
Nine Inch Nails|nin
Del Amitri
Fuel
Mana|maná
Bay City Rollers
Lacuna Coil
Stiff Little Fingers
Brand New
The Mighty Mighty Bosstones|mighty mighty bosstones
Saga
Stone Sour
Frightened Rabbit
Focus
The Cramps|cramps
Trivium
The Steve Miller Band|steve miller band
One OK Rock|one ok rock
Placebo
The Melvins|melvins
The Easybeats|easybeats
Presidents of the United States of America|the presidents of the united states of america
Silverstein
boygenius|boy genius
Asia
The Beautiful South|beautiful south
Thompson Twins
Violent Femmes
Sunny Day Real Estate
Wolf Parade
Bullet for My Valentine
Descendents
Bad Omens
Love
Dexys Midnight Runners|dexys
The Sisters of Mercy|sisters of mercy
The Ventures|ventures
The Wombats|wombats
Erasure
Kyuss
Inhaler
Drive-By Truckers|drive by truckers
Public Image Ltd|pil
Alice Cooper
Mike + The Mechanics|mike the mechanics|mike and the mechanics
Mother Mother
Sleeping with Sirens
Gang of Youths
Spiritbox
Black Veil Brides
Geese
Frankie Goes to Hollywood
Hum
Dinosaur Jr.|dinosaur jr
Haim|haim
The Flaming Lips|flaming lips
Kodaline
Operation Ivy
Type O Negative
Portugal. The Man|portugal the man
Hawkwind
The Darkness|darkness
Big Brother and the Holding Company
The Rasmus|rasmus
Drowning Pool
Cold Chisel
The Germs|germs
Dream Theater
Death from Above 1979|death from above
X
Yazoo|yaz
Flyleaf
Candlebox
The Avett Brothers|avett brothers
Quicksilver Messenger Service
Mad Season
Alter Bridge
Whiskey Myers
Big Wreck
Circle Jerks
Mungo Jerry
Anberlin
Everything but the Girl
Blackfoot
Helmet
Marilyn Manson
Pavement
Ice Nine Kills
Them Crooked Vultures
The Housemartins|housemartins
Dead or Alive
Turbonegro
Pennywise
Neutral Milk Hotel
Soda Stereo
Westside Cowboy
Escape the Fate
The 13th Floor Elevators|13th floor elevators
Architects
Toad the Wet Sprocket
The Minutemen|minutemen
Ministry
Killing Joke
Prefab Sprout
Huey Lewis and the News|huey lewis & the news
10,000 Maniacs|10000 maniacs
The Breeders|breeders
Babyshambles
Atlanta Rhythm Section
Big Thief
Asking Alexandria
Mudvayne
Tedeschi Trucks Band
The Fall|fall
Foghat
Saliva
Therapy?|therapy
Coal Chamber
Local H
The J. Geils Band|j geils band
Halestorm
Cradle of Filth
W.A.S.P.|wasp
Level 42
Better Than Ezra
The Vines|vines
The Box Tops|box tops
Blue Cheer
Cobra Starship
Bill Haley & His Comets|bill haley and his comets
Bow Wow Wow
Nelson
Fairport Convention
Reel Big Fish
Boys Like Girls
July Talk
L7|l7
Maximo Park|maxïmo park
Goldfinger
Arkells
McFly
The Modern Lovers|modern lovers
Great White
Carcass
Soft Cell
The Living End|living end
Loathe
The Power Station|power station
EMF
Smokie
The Sundays|sundays
Hoodoo Gurus
Of Mice & Men|of mice and men
The Outfield|outfield
The Calling|calling
Vertical Horizon
Marianas Trench
Khruangbin
Screaming Trees
Extreme
Throbbing Gristle
Powderfinger
The Shadows|shadows
Sloan
The Tea Party|tea party
Edward Sharpe and the Magnetic Zeros
Mother Love Bone
Thursday
Sleater-Kinney|sleater kinney
The Buggles|buggles
Carbon Leaf
Enter Shikari
Queensryche|queensrÿche
Alkaline Trio
Mxpx
Busted
I Prevail
Squid
Fear Factory
Soft Machine
The Durutti Column|durutti column
Chvrches
Pere Ubu
Danzig
Glass Animals
Veruca Salt
Gang of Four
Generation X
Quicksand
Lordi
Built to Spill
Wishbone Ash
Haircut One Hundred|haircut 100
Hedley
Porno for Pyros
Bolt Thrower
Shame
Moby Grape
alt-J|alt j
Super Furry Animals
The Sheepdogs|sheepdogs
Paradise Lost
Less Than Jake
Stereolab
Thrice
Trapt
TV on the Radio
Asian Kung-Fu Generation|asian kung fu generation
White Zombie
Blackberry Smoke
L.A. Guns|la guns
Vixen
Failure
The Style Council|style council
Machine Head
Adam and the Ants
Sleaford Mods
Bleachers
Bikini Kill
Kajagoogoo
Country Joe and the Fish
The Jeff Beck Group|jeff beck group
Budgie
ABC
Marillion
Harvey Danger
Saint Etienne|st etienne
Yo La Tengo
Fleet Foxes
The Verve Pipe|verve pipe
Wang Chung
Berlin
Skunk Anansie
Default
Lord Huron
Corrosion of Conformity
Testament
Against Me!|against me
Circa Survive
Japan
Cabaret Voltaire
John Mayall & the Bluesbreakers|john mayall and the bluesbreakers|bluesbreakers
Living Colour
Go West
Porcupine Tree
Mr. Big|mr big
Gong
Men Without Hats
Crass
Goose
Renaissance
Caifanes
B'z|bz
The Slits|slits
Dr. Feelgood|dr feelgood
Glassjaw
Animal Collective
Mr. Mister|mr mister
Young the Giant
The Move|move
Marcy Playground
Lit
Band of Horses
In This Moment
Vulfpeck
The Linda Lindas|linda lindas
The Tremeloes|tremeloes
Concrete Blonde
Dokken
The Foundations|foundations
Lagwagon
The Last Shadow Puppets|last shadow puppets
Tesla
Heaven 17
The Knack|knack
Wire
Molotov
Rainbow Kitten Surprise
Mudhoney
Letters to Cleo
The Raconteurs|raconteurs
Sleep
Swing Out Sister
Clutch
Exodus
Fastball
Showaddywaddy
Mayday Parade
Cafe Tacvba|café tacvba|cafe tacuba
Atomic Rooster
Marmalade
Missing Persons
Walk the Moon
Guided by Voices
Mud
Passion Pit
Tonic
Cutting Crew
The Courteeners|courteeners
Ocean Colour Scene
I Mother Earth
The Ting Tings|ting tings
Nathaniel Rateliff & the Night Sweats|nathaniel rateliff and the night sweats|night sweats
Basement
The Hooters|hooters
The Lightning Seeds|lightning seeds
Ladytron
Scritti Politti
Spoon
Feeder
Dishwalla
T'Pau|tpau
The Fabulous Thunderbirds|fabulous thunderbirds
Anti-Flag|anti flag
Seven Mary Three|7 mary 3
Godflesh
Steeleye Span
X-Ray Spex|x ray spex
Something Corporate
Soul Coughing
AWOLNATION|awolnation
Discharge
Uncle Tupelo
Skindred
Heroes del Silencio|héroes del silencio
The Bonzo Dog Doo-Dah Band|bonzo dog doo dah band|bonzo dog band
The Pretty Things|pretty things
Os Mutantes
Johnny Hates Jazz
The Smithereens|smithereens
The Honeydrippers|honeydrippers
The Vamps|vamps
Ian Dury and the Blockheads|blockheads
Jawbreaker
The Struts|struts
Kula Shaker
Bob Vylan
Goldfrapp
Pentangle
Yard Act
The Blue Nile|blue nile
Spooky Tooth
Cowboy Junkies
Aztec Camera
Transvision Vamp
Moist
Electric Wizard
Zoe|zoé
Hanoi Rocks
Visage
The Chameleons|chameleons
The Rutles|rutles
The Levellers|levellers
The Seeds|seeds
Haken
The Dictators|dictators
Savoy Brown
Anathema
The Firm|firm
The Divine Comedy|divine comedy
Static Dress
Edison Lighthouse
Stryper
Curiosity Killed the Cat
Don Broco
Geordie
UK Subs
The Get Up Kids|get up kids
China Crisis
Indochine
No Use for a Name
Brand X
Neon Trees
My Dying Bride
The Romantics|romantics
Reef
Saves the Day
The Exploited|exploited
The Academy Is...|the academy is
Godley & Creme|godley and creme
Spacemen 3
The Royston Club|royston club
Strawbs
Sparta
The Revivalists|revivalists
The Incredible String Band|incredible string band
The Pineapple Thief|pineapple thief
'Til Tuesday|til tuesday
Wah!|wah
The Coral|coral
The Interrupters|interrupters
Superchunk
Mando Diao
Magazine
Curved Air
Son Volt
White Town
Middle of the Road
Pilot
Barclay James Harvest
Motion City Soundtrack
Cast
Alvvays
Spiritualized
Lindisfarne
Girlschool
Modern English
White Lion
Catatonia
Baroness
TesseracT
Strawberry Switchblade
The Dead Weather|dead weather
Jesus Jones
Dave Dee, Dozy, Beaky, Mick & Tich|dave dee dozy beaky mick and tich
The Fixx|fixx
The Promise Ring|promise ring
Code Orange
Funeral for a Friend
Overkill
Bleed from Within
Firehouse
Blossoms
The Walkmen|walkmen
Broadcast
Neck Deep
The Georgia Satellites|georgia satellites
Soft Play|slaves
The Rubettes|rubettes
Crossfade
Swervedriver
We the Kings
Caravan
Grizzly Bear
Scouting for Girls
Japanese Breakfast
Blancmange
Altered Images
Reverend and the Makers
Dare
Rival Sons
Love Affair
The Mission|mission
Death Angel
Fishbone
The Molotovs|molotovs
Freddie and the Dreamers
The Nice|nice
British Sea Power|sea power
The Kingsmen|kingsmen
Los Fabulosos Cadillacs
Sham 69
Pop Will Eat Itself
The Maine|maine
Billy J. Kramer and the Dakotas|billy j kramer and the dakotas|billy j kramer
The Gaslight Anthem|gaslight anthem
Arab Strap
Highly Suspect
Tygers of Pan Tang
Mammoth WVH|mammoth wvh
The Motels|motels
Car Seat Headrest
Klaxons
Gov't Mule|govt mule
The Tornados|tornados
The Head and the Heart|head and the heart
Chicken Shack
Winger
GBH
King's X|kings x
Embrace
UK
New Model Army
The Wedding Present|wedding present
Babes in Toyland
Holding Absence
Mercury Rev
Coverdale–Page|coverdale page
The Skids|skids
Slaughter
Wednesday
Fields of the Nephilim
Orange Juice
Sleeper
The Blow Monkeys|blow monkeys
Grouplove
Shed Seven
The Rezillos|rezillos
Throwing Muses
Jack's Mannequin|jacks mannequin
Caamp
Catherine Wheel
Sylosis
Cute Is What We Aim For
The Starting Line|starting line
Monster Magnet
Dead Sara
Wizzard
Sebadoh
Fightstar
The Vaccines|vaccines
Naked Eyes
Scandal
The Maccabees|maccabees
Wunderhorse
The Crazy World of Arthur Brown|crazy world of arthur brown
Man/Woman/Chainsaw|man woman chainsaw
Salvation
Pylon
The Zutons|zutons
The Hoosiers|hoosiers
The Wonder Stuff|wonder stuff
The Outlaws|outlaws
The Vaselines|vaselines
Starset
Palma Violets
A Certain Ratio
The Teardrop Explodes|teardrop explodes
Quarterflash
Everything Everything
Runrig
The Feeling|feeling
The Associates|associates
Bad Manners
The dB's|the dbs
The Selecter|selecter
Telephone|téléphone
Mt. Joy|mt joy
The Primitives|primitives
Jawbox
The Boo Radleys|boo radleys
The Vapors|vapors
The Honeycombs|honeycombs
Nova Twins
The Korgis|korgis
Tubeway Army
Wargasm
Cockney Rebel|steve harley and cockney rebel
Big in Japan
Nektar
The Hold Steady|hold steady
Pastel
The Lotus Eaters|lotus eaters
Glass Tiger
The Cribs|cribs
The Fortunes|fortunes
Colosseum
Be-Bop Deluxe|be bop deluxe
Magnum
Bombay Bicycle Club
Amen Corner
Samson
The Lemon Twigs|lemon twigs
Gomez
Cock Sparrer
Thunder
Carter the Unstoppable Sex Machine|carter usm
Kix
The Soup Dragons|soup dragons
Gene
Ned's Atomic Dustbin|neds atomic dustbin
The Mekons|mekons
Anti-Nowhere League|anti nowhere league
Malevolence
The Horrors|horrors
Paper Lace
Curve
Pale Waves
Wallows
Arcadia
The Bluebells|bluebells
The Ruts|ruts
Space
Dry Cleaning
The Bluetones|bluetones
The Enemy|enemy
Family
The Icicle Works|icicle works
Gallows
The Raincoats|raincoats
We've Got a Fuzzbox and We're Gonna Use It|weve got a fuzzbox and were gonna use it|fuzzbox
The Mindbenders|mindbenders
Lime Garden
The String Cheese Incident|string cheese incident
Felt
Cathedral
Anaal Nathrakh
Johnny Kidd & the Pirates|johnny kidd and the pirates
GTR
Fat White Family
High on Fire
Dodgy
Climie Fisher
Fates Warning
Starsailor
Chapterhouse
Bury Tomorrow
The Herd|herd
Rolo Tomassi
Eddie and the Hot Rods
Noah and the Whale
Babybird
The Wildhearts|wildhearts
Symphony X
Danny Wilson
The Farm|farm
You Me at Six
Trapeze
The Equals|equals
Tad
Monuments
Creeper
The Birds|birds
Hard-Fi|hard fi
The Twilight Sad|twilight sad
Breathe
Cockney Rejects
Fu Manchu
Raven
The Quireboys|quireboys
Living in a Box
Subhumans
Rockpile
Vinegar Joe
Big Big Train
Praying Mantis
The Reytons|reytons
IQ
Yonaka
Groundhogs
Henry Cow
Gillan
Babe Ruth
The Christians|christians
Pale Saints
Sailor
Sad Café|sad cafe
Dirty Honey
Black Box Recorder
Stone the Crows
The Swinging Blue Jeans|swinging blue jeans
The Pink Fairies|pink fairies
The Skinner Brothers|skinner brothers
Mansun
Mystery Jets
Fiction Factory
The Lathums|lathums
Gun
The Magic Numbers|magic numbers
Benediction
Dead Pony
Witchfinder General
Chelsea
Honeymoon Suite
Idlewild
All About Eve
Hue and Cry
Palaye Royale
Deaf Havana
Angelic Upstarts
Grim Reaper
Temples
The Glitter Band|glitter band
Blodwyn Pig
Brinsley Schwarz
Edgar Broughton Band
The Nashville Teens|nashville teens
The Creation|creation
The Big Moon|big moon
Extreme Noise Terror
Racey
Band of Skulls
Comus
Los Campesinos!|los campesinos
Angel Witch
The Soft Boys|soft boys
The Only Ones|only ones
City Boy
While She Sleeps
The Merseybeats|merseybeats
Longpigs
999
HMLTD
The Amazons|amazons
Xentrix
The Noisettes|noisettes
Tribes
Echobelly
The Motors|motors
Britny Fox
Television Personalities
Tank
Man
Dorothy
Kenickie
Elvis Costello and the Attractions|attractions
Mclusky
Gorky's Zygotic Mynci|gorkys zygotic mynci
The Adverts|adverts
The Music|music
The Vibrators|vibrators
Terrorvision
Arrows
The Subways|subways
The Temperance Movement|temperance movement
Bis
Onslaught
Umphrey's McGee|umphreys mcgee
The Darling Buds|darling buds
The Automatic|automatic
Overpass
Archers of Loaf
Protomartyr
Vanity Fare
Sikth
Little Angels
The Pastels|pastels
Glasvegas
FM
Voice of the Beehive
The View|view
The Snuts|snuts
Swell Maps
Turin Brakes
Threshold
Then Jerico
Bulletboys
The Joy Formidable|joy formidable
Goodbye Mr Mackenzie
I Am Kloot
Pendragon
Frank Carter & the Rattlesnakes|frank carter and the rattlesnakes
We Were Promised Jetpacks
Hatfield and the North
The Men They Couldn't Hang|men they couldnt hang
Cancer
Wolfsbane
The Chats|chats
Comsat Angels
Clock DVA
Trixter
It Bites
The Escape Club|escape club
Athlete
The Mock Turtles|mock turtles
Boston Manor
Nothing More
The Futureheads|futureheads
Frost*|frost
Christie
The Dogs D'Amour|dogs damour
The Driver Era|driver era
Svalbard
65daysofstatic
Heavenly
The Idle Race|idle race
The Members|members
Orange Goblin
Sweet Savage
The Business|business
Lone Justice
The Monochrome Set|monochrome set
moe.|moe
Hot Milk
Parquet Courts
Conflict
Hello
Oceansize
Slik
Hadouken!|hadouken
Tigertailz
Arena
Slow Club
The Action|action
Northside
The Almighty|almighty
Leaf Hound
The Flower Pot Men|flower pot men
Sabbat
Classix Nouveaux
Unit 4 + 2|unit 4 2
Reuben
The Silencers|silencers
White Plains
Juicy Lucy
Love and Money
Red Rum Club
Dirty Pretty Things
Greenslade
Spock's Beard|spocks beard
Twin Atlantic
Egg
Waterparks
Mallory Knox
Girl
The March Violets|march violets
The Mighty Lemon Drops|mighty lemon drops
801
The Twang|twang
Paice Ashton Lord
Pallas
Skyclad
The Pigeon Detectives|pigeon detectives
Milburn
Superfood
Marmozets
Red Lorry Yellow Lorry
National Health
Akercocke
The Hunna|hunna
New Young Pony Club
Gryphon
Stray
The Ivy League|ivy league
Demon
The Backseat Lovers|backseat lovers
The Field Mice|field mice
Menswear|menswe r
Theaudience
The Glorious Sons|glorious sons
Penetration
Tomorrow
Delta 5
Bang Tango
Evile
Stackridge
The Pipettes|pipettes
Dinosaur Pile-Up|dinosaur pile up
Moose
Electrelane
Section 25
Young Guns
Goat Girl
Blitzkrieg
Capercaillie
These New Puritans
Kvelertak
The Fourmost|fourmost
Loop
The Applejacks|applejacks
The Enid|enid
Dream State
Transatlantic
As Everything Unfolds
Acid Reign
Deaf School
Love Sculpture
Peach Pit
Heartworms
Moose Blood
The Blackout|blackout
Does It Offend You, Yeah?|does it offend you yeah
Re-Flex|re flex
Kissing the Pink
Ten
Kaleidoscope
Hundred Reasons
The Auteurs|auteurs
The Mysterines|mysterines
Satan
Late of the Pier
Warhorse
The Woodentops|woodentops
Bruford
English Teacher
Kid Kapichi
The 101ers|101ers
Ghost Dance
McCarthy
Trees
Lower Than Atlantis
Miss Black America
The Lurkers|lurkers
Rialto
Kenny
Josef K
Circa Waves
The Answer|answer
John's Children|johns children
Badflower
The Delgados|delgados
Landscape
Shack
Kilburn and the High Roads
Trash Boat
And So I Watch You from Afar
BMX Bandits
Pupil Slicer
The Slow Readers Club|slow readers club
Bal-Sagoth|bal sagoth
Hotlegs
Talulah Gosh
Cud
Those Damn Crows
The Real People|real people
Quatermass
Third Ear Band
Employed to Serve
The Railway Children|railway children
The Records|records
Alternative TV
Sports Team
The Cooper Temple Clause|cooper temple clause
Subway Sect
Conjurer
Future of the Left
The Long Blondes|long blondes
Million Dead
Inglorious
Pram
The Telescopes|telescopes
Hacktivist
Massive Wagons
Rise to Remain
High Tide
Porridge Radio
The Rockin' Berries|rockin berries
Ducks Deluxe
Honeybus
Do Nothing
The Casuals|casuals
Shy
Marion
Another Sunny Day
It's Immaterial|its immaterial
The Eighties Matchbox B-Line Disaster|eighties matchbox b line disaster
Hurricane #1|hurricane 1|hurricane no 1
Sharks
Vukovi
Mega City Four
Liverpool Express
Swim Deep
Spector
Eater
Senseless Things
Thirteen Senses
The Rakes|rakes
Skin
Aereogramme
Strangelove
Puressence
The Sherlocks|sherlocks
Pulled Apart by Horses
Sea Girls
Field Music
The Shop Assistants|shop assistants
Little Man Tate
Kids in Glass Houses
The Duke Spirit|duke spirit
Peace
We Are the Ocean
Dalek I Love You
The Downliners Sect|downliners sect
Black
Yourcodenameis:milo|yourcodenameis milo
Black Spiders
May Blitz
The Virginmarys|virginmarys
The Loft|loft
Supercharge
Hell Is for Heroes
The Artwoods|artwoods
Demob Happy
The Sunshine Underground|sunshine underground
Delphic
Hawklords
Kingmaker
The Sorrows|sorrows
Crispy Ambulance
Denim
Amplifier
Larrikin Love
Twelfth Night
Forward Russia
Racing Cars
Salad
Turbowolf
Haven
The Clause|clause
The Electric Soft Parade|electric soft parade
Urusei Yatsura
Heaven's Basement|heavens basement
Latin Quarter
Hood
World of Twist
The Others|others
Toy
Tucky Buzzard
Drenge
The Little Flames|little flames
The Paramounts|paramounts
Hard Stuff
Symposium
Heavy Stereo
Black Peaks
Hookworms
The Holloways|holloways
Vex Red
The Dead 60s|dead 60s
The Bodines|bodines
Pretty Vicious
The Hara|hara
Devil Sold His Soul
Picture Parlour
Mellow Candle
The Three Johns|three johns
Stone Broken
Geneva
The Yachts|yachts
Northern Uproar
60 Ft. Dolls|60 ft dolls
Dutch Uncles
Keo
Biff Bang Pow!|biff bang pow
The Passage|passage
South
The Treatment|treatment
The Weather Prophets|weather prophets
The Stairs|stairs
Good Shoes
Pink Military
Rose of Avalanche
The Paddingtons|paddingtons
Thousand Yard Stare
The Family Cat|family cat
The Stands|stands
Eagulls
Vistas
Courting
Artery
The Bandits|bandits
The Luka State|luka state
The June Brides|june brides
Hondo Maclean
Jaws
The Wolfhounds|wolfhounds
The Flatmates|flatmates
Boy Azooga
The Crookes|crookes
Canterbury
Ikara Colt
The Sea Urchins|sea urchins
Smaller
Kinesis
God Damn
Jarcrew
Hawk Eyes
Milk Teeth
Hoggboy
Engerica
Heart of a Coward
""", ['Name a rock band'], MUS)
simple('shape', """
Circle
Square
Triangle
Rectangle
Star
Heart
Oval
Diamond|rhombus
Hexagon
Octagon
Pentagon
Cube
Sphere
Cone
Cylinder
Pyramid
Trapezoid
Parallelogram
Crescent
Semicircle
Cross
Arrow
Ellipse
Heptagon
Decagon
Nonagon
Prism
Kite
Dodecagon
Tetrahedron
Torus
Spiral
""", ['Name a shape'], SCI)
simple('catbreed', """
Tabby
Maine Coon
Orange tabby|orange cat|ginger cat|orange
Siamese
Ragdoll
Bengal
Persian
Calico
Sphynx|hairless
British Shorthair|british
Black cat
Abyssinian
Manx
Norwegian Forest Cat|norwegian forest
Scottish Fold
Siberian
Savannah
Russian Blue
Tortoiseshell|tortie
Domestic shorthair|house cat|alley cat|mutt|domestic short hair
Tuxedo cat
Bombay
Tuxedo
Burmese
Persian chinchilla|chinchilla
American Shorthair
Domestic longhair
Turkish Angora
Munchkin
British Longhair
Devon Rex
Himalayan
Birman
Minuet (Napoleon)|napoleon|minuet
Egyptian Mau
Oriental Shorthair|oriental
Cyprus
Chartreux
Cornish Rex
Turkish Van
Polydactyl (Hemingway) cat|polydactyl|hemingway cat
Exotic Shorthair
Nebelung
Tonkinese
Mackerel tabby
Balinese
Snowshoe
Spotted tabby
Japanese Bobtail|japanese
American Wirehair
Aegean
Bobcat
Ragamuffin
Lykoi
Ocicat
European Burmese
Caracal
Lynx
Scottish Straight
Selkirk Rex
Singapura
Havana Brown
Torbie
Pallas's cat|pallas cat|manul
American Bobtail
Serval
Korat
Dilute calico
Ocelot
Khao Manee
Dwelf
Harlequin
Pixie-bob|pixiebob
Somali
American Curl
Peterbald
Bicolor|bi-color
Toyger
Genetta
Chausie
LaPerm
Donskoy
Highlander
Kinkalow
Black-footed cat
Cymric
European Shorthair
Elf cat|elf
Leopard cat|asian leopard cat
Sand cat
Thai|wichienmaat|traditional siamese
Foldex
Cheetoh
Javanese
Jaguarundi
Burmilla
Kurilian Bobtail
Desert Lynx
Arabian Mau
Fishing cat
Safari Cat
Sokoke
Serengeti
Jungle cat
Colorpoint Shorthair
Tennessee Rex
Oriental Longhair
Wildcat|african wildcat|european wildcat
Domestic medium hair
Neva Masquerade
Gray cat|grey cat|gray
Ojos Azules
Classic tabby
Chantilly-Tiffany|tiffany|chantilly
Ticked tabby
Minskin
Rusty-spotted cat
Dilute tortie
Margay
Ukrainian Levkoy
Australian Mist
German Rex
Bambino
York Chocolate
Seychellois
Tiffanie
Russian White
Brazilian Shorthair
Mekong Bobtail
California Spangled
Skookum
Oncilla
Lambkin
Barn cat
Toybob
Suphalak
Geoffroy's cat
White cat|white
Pointed|colorpoint|seal point|blue point|flame point|lynx point
""", ['Name a breed or type of cat'], MIX)
simple('toy90', """
Tamagotchi
Furby
Beanie Babies|beanie baby
Game Boy|gameboy
Super Soaker
Tickle Me Elmo
Pogs
Polly Pocket
Nerf|nerf gun
Skip-It|skip it
Bop It
Easy-Bake Oven|easy bake oven
Lite-Brite|lite brite
Etch A Sketch
Hot Wheels
Barbie
Lego|legos
Power Rangers
Pokemon cards
Yo-yo|yoyo
Slinky
Mr. Potato Head
Rubik's Cube|rubiks cube
Stretch Armstrong
Giga Pet|giga pets
Talkboy
Moon Shoes
Sock'em Boppers|sock em boppers
Koosh ball|koosh
Gak
Silly Putty
Play-Doh|play doh|playdough
K'Nex|knex
Micro Machines
Troll dolls|trolls
Cabbage Patch Kids|cabbage patch
American Girl|american girl doll
Discman|cd player
Pager|beeper
Walkman
Game Gear
Sega Dreamcast|dreamcast
Virtual Boy
Digimon
Dream Phone
Mall Madness
Crossfire
Don't Wake Daddy|dont wake daddy
Power Wheels
Laser tag|lazer tag
Slip 'N Slide|slip n slide|slip and slide
Baby Alive
Pretty Pretty Princess
Star Wars toys|star wars figures
Toy Story toys|buzz lightyear|woody doll
Barney|barney doll
Teletubbies
Happy Meal toys|mcdonalds toys
Tech Deck|fingerboard
RC car|remote control car|tyco rc
Yak Bak
Floam
Gel pens
Trapper Keeper
Caboodles
Magic 8 Ball
Sea-Monkeys|sea monkeys
Hacky Sack
Nerf Vortex football|vortex football|vortex
Snoopy Sno-Cone Machine|sno cone machine|snow cone machine
Skateboard
Thomas the Tank Engine trains|thomas the tank engine|thomas trains
My Little Pony
Care Bears
Littlest Pet Shop
Razor scooter|scooter
Nintendo 64|n64
PlayStation
Sega Genesis|sega
HitClips|hit clips
Sky Dancers
Creepy Crawlers
Magna Doodle
Spirograph
View-Master|viewmaster
G.I. Joe|gi joe
Transformers
Tonka|tonka truck
Lisa Frank
Slap bracelet|slap bracelets
Rollerblades
Teddy Ruxpin
Bratz
Mighty Max
Doodle Bear
Teenage Mutant Ninja Turtles|ninja turtles|tmnt
Super Nintendo|snes
Street Sharks
Hungry Hungry Hippos
Game Boy Color
Tiger handheld games|tiger electronics
Boombox
Nano Pets
Pogo Ball
Sega Saturn
Atari Jaguar
Girl Talk
Mouse Trap
Operation
Perfection
Guess Who
Connect Four|connect 4
Jenga
Twister
Magic: The Gathering|magic cards|magic the gathering
Baseball cards|trading cards
Mood ring
Water Wiggler|water snake
Sticky hand|wacky wallwalker
Crocodile Mile
Puppy Surprise
Betty Spaghetty
Spice Girls dolls
Beast Wars
Jurassic Park toys
Sing & Snore Ernie|sing and snore ernie
Crazy Bones|gogos
Matchbox cars|matchbox
Stomp Rocket
Perler beads
Chia Pet
Monster in My Pocket
Dr. Dreadful|dr dreadful
My First Sony
Password Journal|dear diary
Brain Warp
Mr. Bucket|mr bucket
Grape Escape
13 Dead End Drive
Gooey Louie
Loopin' Louie|loopin louie|looping louie
Elefun
Crocodile Dentist
Talkgirl
Game Genie
Sega CD
Polaroid i-Zone|i-zone|izone
Laser pointer
PalmPilot|palm pilot
Lava lamp
Light-up sneakers|light up shoes|la lights|light up sneakers
Tiger Game.com|game com
""", ['Name a toy or gadget that was big in the 1990s'], POP)
simple('proglang', """
Python
JavaScript|js|react|react js|node|node js|jquery|angular|vue
Java
C, C++ or C#|c|c plus plus|cpp|c sharp|csharp|c++|c#
Ruby
PHP
Swift|apple
HTML
SQL
Go|golang
Rust
Kotlin
Shell script|shell|sh|script
JSON
XML
Markdown
LaTeX|latex
TypeScript
CSS
R
MATLAB
Perl
Scala
Objective-C|objective c
Visual Basic|vb|basic
Fortran
COBOL
Pascal
Lisp
Haskell
Dart
Lua
Assembly
Bash
PowerShell
Julia
Elixir
Erlang
Clojure
Scratch
Ada
Prolog
Zig
F#|f sharp|fsharp
OCaml
Scheme
Racket
Smalltalk
ALGOL
APL
Forth
Logo
Nim
VBA
Octave
WebAssembly|wasm
QBasic|qbasic
TI-BASIC|ti basic
Turbo Pascal
Brainfuck
Common Lisp
JScript
Crystal
Elm
CoffeeScript
ActionScript
ColdFusion
ABAP
Apex
Solidity
VHDL
Verilog
LabVIEW
SAS
Stata
Mathematica|wolfram|wolfram language
Tcl
Awk
PL/SQL|plsql
GraphQL
YAML
Groovy
Delphi
Hack
Carbon
Mojo
Gleam
Raku
PostScript
Simula
Standard ML|sml
Idris
Lean
GDScript
Processing
AppleScript
VBScript
AutoHotkey|ahk
Batch|batch file
HyperTalk
LOLCODE
RPG
PL/I|pl1
JCL
Haxe
Eiffel
Agda
Coq|rocq
PureScript
Miranda
Emacs Lisp|elisp
AutoLISP
GLSL
HLSL
XSLT
T-SQL|tsql
Cypher
Datalog
Odin
Chapel
Ballerina
MoonScript
Squirrel
Rexx
MUMPS
Befunge
Malbolge
Piet
INTERCAL
ArnoldC
Karel
Blockly
App Inventor
GW-BASIC
Object Pascal
Modula-2|modula
Oberon
CLU
BCPL
SNOBOL
COMAL
Plankalkul
FLOW-MATIC
Autocode
JOVIAL
NewtonScript
Dylan
LiveScript
Vala
Ceylon
Nemerle
Mercury
Rebol
Wren
Janet
Fennel
""", ['Name a programming language'], SCI)
simple('dc', """
Batman
Superman
Wonder Woman
The Flash|flash
Aquaman
Robin
Green Lantern
Harley Quinn
Catwoman
Supergirl
Batgirl
Cyborg
Shazam
Green Arrow|arrow
Nightwing
Black Adam|adam
Martian Manhunter
Hawkman
Hawkgirl
Zatanna
Blue Beetle
Black Canary
Raven
Starfire
Beast Boy
Constantine|john constantine
Kid Flash
Doctor Fate|dr fate|doctor
Krypto|krypto the superdog
Mera
Wonder Twins|zan and jayna
Stargirl
Power Girl
Rorschach
Doctor Manhattan|dr manhattan
Aqualad
Vixen|mari mccabe
Batman Beyond|terry mcginnis
Arsenal|speedy|roy harper
Wonder Girl|donna troy
Mister Miracle|mr miracle
Captain Atom
Steel
Mr. Terrific|mister terrific
Jonah Hex
Lobo
Miss Martian
The Question
Katana
Red Robin
Swamp Thing
Batwoman
Booster Gold
Plastic Man
The Atom|atom
Firestorm
Static|static shock
Superboy
Black Lightning
Huntress
Red Hood
Damian Wayne
Peacemaker
Big Barda
Orion
Red Tornado
Elongated Man
Animal Man
Deadman
The Spectre|spectre
Hawk and Dove
Metamorpho
Nite Owl
Silk Spectre
Ace the Bat-Hound
Impulse
Jay Garrick
Bumblebee
Robotman
Negative Man
Elasti-Girl
Atom Smasher
Hourman
Wildcat
Alan Scott
John Stewart
Guy Gardner
Kyle Rayner
Jessica Cruz
Simon Baz
Phantom Stranger
Etrigan the Demon|etrigan|demon
Adam Strange
Sgt. Rock
Mary Marvel
Spoiler
Batwing
Tempest
Artemis|artemis crock
Red Arrow
Jesse Quick
Max Mercury
Highfather
Jon Kent
Icon
Vigilante
Starman
Doctor Mid-Nite|dr midnite
Sandman|wesley dodds|dream|morpheus
Black Orchid
Fire|beatriz da costa
Ice|tora olafsdotter
Jade
Obsidian
Jericho
Apache Chief
Black Vulcan
El Dorado
Zatara
Ragman
Judomaster
Blackhawk
Gleek
Rocket Red
Captain Marvel Jr.|freddy freeman
Bat-mite
Crazy Jane
The Chief
Terra
Rip Hunter
White Canary|sara lance
Vibe|cisco ramon
Killer Frost|caitlin snow
Commander Steel|citizen steel
Cyclone
Liberty Belle
Johnny Thunder
Dr. Occult
Madame Xanadu
Blue Devil
Amethyst|amethyst princess of gemworld
Warlord|travis morgan
Kamandi
OMAC
The Creeper|creeper|jack ryder
Nightshade
Thunder|anissa pierce
Lightning|jennifer pierce
Halo
Geo-Force
Azrael|jean-paul valley
Orphan|cassandra cain|black bat
Signal|the signal|duke thomas
Bluebird|harper row
Oracle
Naomi
Yara Flor|wonder girl yara flor
Nubia
Hippolyta|queen hippolyta
Antiope
Saturn Girl
Cosmic Boy
Lightning Lad
Brainiac 5
Mon-El
Ultra Boy
Phantom Girl
Chameleon Boy
Shadow Lass
Wildfire
Timber Wolf
Dream Girl
Bouncing Boy
Triplicate Girl
Doctor Light|dr. light kimiyo hoshi
Captain Comet
Ambush Bug
Midnighter
Apollo
Grifter
Rocket|raquel ervin
Hardware
Captain Carrot
Detective Chimp
Bwana Beast
Congorilla
The Ray|ray
Black Condor
Phantom Lady
Uncle Sam
Human Bomb
Doll Man
Resurrection Man
Aztek
Zauriel
Tomorrow Woman
Maxima
Agent Liberty
Gangbuster
Guardian|jim harper
Natasha Irons
Eradicator
Superwoman|lana lang
Valor
Flamebird
Sideways
""", ['Name a DC Comics hero'], POP)
simple('seinfeld', """
Jerry|jerry seinfeld
George|george costanza
Elaine|elaine benes
Kramer|cosmo kramer
Newman
Frank Costanza|frank
Estelle Costanza|estelle
The Soup Nazi|soup nazi
Uncle Leo
Puddy|david puddy
J. Peterman|peterman
Jackie Chiles
Babu|babu bhatt
Kenny Bania|bania
Susan|susan ross|ross
Art Vandelay|vandelay
Keith Hernandez
Mulva (Dolores)|mulva|dolores
The Maestro|maestro|bob cobb
The Close Talker|close talker
The Low Talker|low talker
Man Hands|man hands girl|gillian
Mr. Wilhelm|wilhelm
Mr. Kruger|kruger
Izzy Mandelbaum|mandelbaum|izzy
H.E. Pennypacker|pennypacker
Dr. Van Nostrand|van nostrand|martin van nostrand|dr. martin van nostrand
Bob Sacamano|sacamano
Little Jerry Seinfeld (the rooster)|little jerry|little jerry seinfeld
Nana
Babs Kramer|babs|kramers mom
Russell Dalrymple|russell|dalrymple
Mr. Bookman (the library cop)|bookman|library cop|mr bookman
Morty Seinfeld|morty
Helen Seinfeld|helen
George Steinbrenner|steinbrenner
Mr. Pitt
Tim Whatley
Mickey|mickey abbott
Lloyd Braun
Crazy Joe Davola|joe davola
Bubble Boy
Sue Ellen Mischke
Poppie
Jack Klompus
Mr. Lippman|lippman
Mr. Ross|henry ross|susans dad
Mrs. Ross|susans mom
Jake Jarmel
Sally Weaver
The Drake
Marla the Virgin|marla|the virgin
Sidra
Rabbi Kirschbaum|the rabbi|rabbi
Darin the intern|darin
Slippery Pete
Bob and Cedric|cedric
Ramon the pool guy|ramon|pool guy
Mr. Thomassoulo|thomassoulo
Dr. Reston|reston
Alton Benes|elaines dad
Kel Varnsen|varnsen
The Wig Master|wig master
The Jimmy
Donna Chang
Jean-Paul|jean paul
Ping
Noreen
Dan the High Talker|high talker
Fragile Frankie Merman|frankie merman|merman|frankie
Lanette
Stan the caddy
Gary Fogel
Brody
Sid Fields
Manya
Mabel Choate
Rusty the horse|rusty
Tor Eckman
Franklin Delano Romanowski|fdr
Sal Bass
Lomez
Mr. Morgan
Joe Mayo
Tony
Cousin Jeffrey
Rava
Ray
Gene
Feldman
Darryl
Marcelino
Mr. Tuttle
Dr. Wexler
Leland
Deena
Shelly
Gwen
Patty
Jenna
Meryl
Nina
Vanessa
Laura
Naomi
Karen
Ellen
Jodi
Tia Van Camp|tia
Claire|the waitress
Ruthie Cohen|ruthie
Larry the Cook|larry
Kevin|bizarro jerry
Vargas
Cheryl
Donald O'Brien|donald
Mel Sanger
Ned Isakoff|ned
Rudy|rudy's antique boutique
Steve Gendason|gendason
Bobby
Father Curtis
Sister Roberta
Ricky
Earl Haffler
Katya
Misha
Duncan Meyer
Lola
Alec Berg
Alan
Ada
Hal Kitzmiller
Dugan
Eddie Sherman
Peggy
Lou Filerman
Sam
Roy
Dr. Siegel
Zach
Tom Pepper
Stu Chermak
The Pigman|pigman
Farfel
Golden Boy
Ralph
The Wiz|nobody beats the wiz
Susie
Eric the Clown
The Cable Guy|nick
Mr. Marbles|mr marbles
""", ['Name a character from Seinfeld'], TV_)
simple('coffee', """
Latte
Cappuccino
Espresso|shot|espresso shot
Americano
Mocha|mochaccino|chocolate
Macchiato|caramel macchiato
Iced coffee
Cold brew|cold
Frappuccino|frappe
Iced latte
Vanilla latte|caramel latte|flavored latte
Flat white
Black coffee|drip coffee|drip|coffee|regular coffee|brewed coffee|cup of joe|black|hot coffee
Cortado
Cafe au lait
White chocolate mocha|white mocha
Shaken espresso|iced shaken espresso|brown sugar shaken espresso
Cafe con leche|cafe con leche
Affogato
Irish coffee
Red eye
Breve
Ristretto
Turkish coffee
Vietnamese coffee|vietnamese iced coffee|ca phe sua da|cà phê sữa đá
Nitro cold brew|nitro
Pour over
French press
Pumpkin spice latte|psl
Decaf
Peppermint mocha
Iced americano
Iced mocha
Hazelnut latte|hazelnut coffee
Oat milk latte|oatmilk latte
Espresso martini
Caramel frappuccino
Java chip frappuccino|java chip
Half-caff|half caff
Double double
Sweet cream cold brew|vanilla sweet cream cold brew
Blonde roast
Dark roast
Light roast
Medium roast
French roast
Breakfast blend
House blend
Pike Place
French vanilla
Cream and sugar|coffee with cream and sugar|light and sweet
Baileys and coffee|baileys|bailey's coffee
Iced caramel macchiato
Coolatta|frozen coffee|frozen cappuccino
McCafe
Eggnog latte
Pistachio latte
Kona coffee|kona
Colombian
Arabica
Bottled frappuccino
Protein coffee|proffee
Mushroom coffee
Toffee nut latte
Maple latte
Keurig cup|keurig|k cup|k-cup
Instant coffee|instant
Latte macchiato
Espresso Float
Espresso macchiato
Mocha Frappuccino
Doppio
Lungo
Cuban coffee|cafe cubano|cortadito
Chai latte|dirty chai
Matcha latte|matcha
Dalgona coffee|whipped coffee|dalgona
Bulletproof coffee|butter coffee
Espresso con panna|con panna
Long black
Piccolo
Cafe bombon|café bombón
Mazagran
Cinnamon dolce latte
Gingerbread latte
Caramel brulée latte|caramel brulee latte
Lavender latte
Honey latte
Spanish latte
Cold foam cold brew|cold foam
Iced cappuccino
Mocha frappe
Coffee milk
Mexican coffee
Cafe de olla|café de olla
Carajillo
Caffè corretto|corretto
Greek frappe
Freddo espresso|freddo cappuccino|freddo
Galão|galao
Café crème|cafe creme
Noisette|café noisette|cafe noisette
Marocchino
Bicerin
Einspänner|einspanner|vienna coffee
Egg coffee
Yuenyeung|yuanyang
Kopi luwak
Moka pot coffee|moka pot|stovetop espresso
AeroPress|aeropress
Percolator coffee|percolator
Cowboy coffee
Chicory coffee|chicory
Chemex
Siphon coffee
Greek coffee
Colada
Spanish coffee
Kopi|kopi o|kopi c
Blue Mountain|jamaican blue mountain
Yirgacheffe|ethiopian|ethiopian yirgacheffe
Sumatra|sumatran
Robusta
Espresso Romano
Shakerato
Bica
Gibraltar
Black eye
Dead eye
Mélange|wiener melange|melange
Shot in the dark
Canned coffee|boss coffee
Espresso tonic
Tiramisu latte
Raf coffee
Cafe miel
Short black
Magic
Babyccino
Coconut coffee
Thai iced coffee|oliang
Arabic coffee|qahwa|gahwa
Café Touba|cafe touba
Ethiopian coffee|buna|jebena
Qishr
Kaapi|filter coffee|south indian filter coffee|madras coffee
Ipoh white coffee|white coffee
Meia de leite
Café Pingado|pingado
Cafezinho
Tinto
Crema Di Caffè|crema di caffe
Caffè Ginseng|ginseng coffee
Zebra Mocha|tuxedo mocha
Mexican mocha
Salted Caramel Mocha
Chestnut praline latte|chestnut praline
Sugar cookie latte
Soy Latte
Skinny latte|skinny vanilla latte
Blonde latte|blonde espresso
Siphon|vacuum pot|syphon
Nespresso|pod coffee
Café misto|caffe misto|misto
Steamer|vanilla steamer
Coffee Lemonade
Iced espresso
Blended coffee|ice blended|coffee frappe
Coffee milkshake
Kahlúa and Coffee|kahlua coffee
Jamaican coffee
Café royal|cafe royale
Café brûlot|cafe brulot
Rüdesheimer Kaffee|rudesheimer coffee
Pharisäer|pharisaer
Kaffeost
Kopi tubruk
Kopi joss
Guillermo
Antoccino
Café allongé|allonge|café allongé
Café Gourmand|cafe gourmand
Café liégeois|cafe liegeois
Eiskaffee|ice cream coffee
Milchkaffee
Schümli
Koffie verkeerd
Café del tiempo|cafe del tiempo
Café solo|cafe solo
Café Manchado|leche manchada
Barraquito|zaperoco
Café asiático|cafe asiatico
Carioca
Lágrima|lagrima
Marrón|marron
Guayoyo
Negrito|café negro|cafe negro
Perico
Tetero
Coffee Bag
Java
Geisha|gesha
Peaberry
Swiss Water Decaf
Christmas Blend
""", ['Name a coffee drink'], FOOD)
simple('composer', """
Mozart
Beethoven
Bach
Hans Zimmer|zimmer
John Williams|williams
Chopin
Tchaikovsky
Wagner
Danny Elfman|elfman
Vivaldi
Lin-Manuel Miranda|lin manuel miranda
Andrew Lloyd Webber|lloyd webber|webber
Liszt
Debussy
Schubert
Mahler
Rachmaninoff
Bernstein|leonard bernstein
Handel
Brahms
Gershwin
Ennio Morricone|morricone
Stravinsky
Haydn
Engelbert Humperdinck|humperdinck
Alan Menken|menken
Mendelssohn
Shostakovich
Dvorak
Philip Glass
Verdi
Irving Berlin|berlin
Schumann
Puccini
Ravel
Scott Joplin|joplin
Satie
Prokofiev
Elgar
Copland
Holst
Grieg
Sibelius
Burt Bacharach|bacharach
Rossini
Trent Reznor|reznor|trent reznor and atticus ross
Britten
Vaughan Williams
Schoenberg
Bartók|bartok
Quincy Jones
Bizet
Berlioz
Giorgio Moroder|moroder|giorgio
Hoagy Carmichael|carmichael
John Barry|barry
Thomas Tallis|tallis
Pachelbel
Mark Mothersbaugh|mothersbaugh
Jonny Greenwood|greenwood
John Carpenter
Vangelis
Purcell
Arthur Sullivan (Gilbert and Sullivan)|gilbert and sullivan|arthur sullivan|sullivan
Carl Orff|orff|carl
Alexander Scriabin|scriabin
Stephen Schwartz
Ryuichi Sakamoto|sakamoto
Jonathan Larson|larson
Marvin Hamlisch|hamlisch
Stephen Foster
James Newton Howard
Ramin Djawadi|djawadi
Thomas Newman
Kurt Weill|weill
Aram Khachaturian|khachaturian
Robert Lopez|kristen anderson-lopez|the lopezes|bobby lopez
Stephen Sondheim|sondheim|stephen
Astor Piazzolla|piazzolla
Olivier Messiaen|messiaen
Max Richter
John Powell|powell
Ludovico Einaudi|einaudi
Carl Maria von Weber|von weber|weber
Ludwig Göransson|ludwig goransson|goransson
Christoph Willibald Gluck|gluck
Randy Newman|newman
Salieri
Duke Ellington
Elmer Bernstein
George M. Cohan|cohan
Joaquin Rodrigo|rodrigo|joaquin
Cole Porter
Vince Guaraldi|guaraldi
Hildegard von Bingen|hildegard
Jean-Baptiste Lully|lully
James Horner
Lalo Schifrin|schifrin
Maurice Jarre|jarre
Francis Poulenc|poulenc
Michael Kamen|kamen
Bill Conti|conti
Alan Silvestri
Antonio Carlos Jobim|jobim
Harold Arlen|arlen
Jerome Kern|kern
Paul Hindemith|hindemith
Leos Janacek|janacek|janáček
Alfred Newman
Alexandre Desplat|desplat
Johann Johannsson|jóhann jóhannsson|johannsson
Ottorino Respighi|respighi
Pasek and Paul|benj pasek|justin paul
C.P.E. Bach|cpe bach|carl philipp emanuel bach
Hildur Gudnadottir|hildur guðnadóttir|hildur
Saint-Saëns|saint saens
Jean-Philippe Rameau|rameau
Howard Shore
Paganini
Michael Giacchino|giacchino
Strauss
Manuel de Falla|de falla|falla
Claude-Michel Schonberg|schonberg|claude-michel schönberg
Carter Burwell|burwell
John Cage
Meredith Willson
Palestrina|giovanni palestrina
Alban Berg
Jules Massenet|massenet
Fanny Mendelssohn|fanny hensel
Justin Hurwitz|hurwitz
Nino Rota|rota
Cesar Franck|franck|césar franck
Henry Mancini|mancini
Joe Hisaishi|hisaishi
Luigi Boccherini|boccherini
Karlheinz Stockhausen|stockhausen
Richard Rodgers|rodgers and hammerstein
Chevalier de Saint-Georges|joseph bologne|chevalier|saint-georges
Max Bruch|bruch
Anton Webern|webern
John Kander|kander|kander and ebb
Tomaso Albinoni|albinoni
Angelo Badalamenti|badalamenti
Marc Shaiman|shaiman
Isaac Albeniz|albeniz|albéniz
Jerry Goldsmith
William Byrd
Leo Delibes|delibes
Toby Fox
Sherman Brothers|richard sherman|robert sherman|the sherman brothers|sherman
John Adams
Heitor Villa-Lobos|villa-lobos|villa lobos
Max Steiner|steiner
Mussorgsky
Billy Strayhorn|strayhorn
Rimsky-Korsakov|rimsky korsakov
Erich Wolfgang Korngold|korngold
Frank Loesser|loesser
Samuel Barber
Nadia Boulanger|boulanger
Gyorgy Ligeti|ligeti|györgy ligeti
Mikhail Glinka|glinka
Nicholas Britell|britell
Franz Lehar|lehar|lehár
Bernard Herrmann
Arvo Pärt|arvo part|part
Steve Reich
Fauré|faure
Amy Beach|beach
Dieterich Buxtehude|buxtehude
Koji Kondo
Smetana
Bellini
Carl Czerny|czerny
Jule Styne|styne
Sousa
Martin O'Donnell|marty odonnell|martin odonnell
Carl Nielsen|nielsen
Clara Schumann
Terence Blanchard|blanchard
Ruggero Leoncavallo|leoncavallo
Pietro Mascagni|mascagni
Nobuo Uematsu
W.C. Handy|wc handy
Monteverdi
Bruckner
Patrick Doyle
John Rutter|rutter
Muzio Clementi|clementi
Paul Dukas|dukas
Rachel Portman|portman
Francois Couperin|couperin
Krzysztof Penderecki|penderecki
Borodin
Offenbach
Clint Mansell|mansell
Eric Whitacre|whitacre
Pierre Boulez|boulez
Scarlatti
Bear McCreary|mccreary
Frederick Loewe|loewe|lerner and loewe
Jason Robert Brown
Leopold Mozart
Charles Ives
Jeremy Soule|soule
Karl Jenkins
Telemann
Yann Tiersen|tiersen
Brian Tyler
Edgard Varese|varese|varèse
Gorecki|henryk gorecki|górecki
Percy Grainger|grainger
Frederick Delius|delius
Samuel Coleridge-Taylor|coleridge-taylor
Harry Gregson-Williams|gregson-williams
Florence Price
William Grant Still
Donizetti
Yoko Shimomura|shimomura
Gounod
William Walton
Corelli
David Arnold
Lorne Balfe|balfe
Jerry Herman|herman
Tan Dun
Charles Strouse|strouse
Mike Post
John Field
Jeanine Tesori|tesori
Junkie XL (Tom Holkenborg)|junkie xl|tom holkenborg|holkenborg
Terry Riley
Josquin des Prez|josquin
Leroy Anderson
Jerry Bock
Henry Jackman|jackman
Francisco Tarrega|tarrega|tárrega
Basil Poledouris|poledouris
Lili Boulanger
Iannis Xenakis|xenakis
Alberto Ginastera|ginastera
Johann Nepomuk Hummel|hummel
Dimitri Tiomkin|tiomkin
John Tavener|tavener
Guillaume de Machaut|machaut
Darius Milhaud|milhaud|darius
Alexander Glazunov|glazunov
Steve Jablonsky|jablonsky
Morton Feldman|feldman
Harry Partch|partch
Miklos Rozsa|rozsa|rózsa
Ethel Smyth|smyth
Toru Takemitsu|takemitsu
Heinrich Schutz|schutz|schütz
Michael Haydn
Henry Cowell|cowell
Enrique Granados|granados
Hubert Parry|parry
Franz von Suppe|suppe|von suppé
Gerald Finzi|finzi|gerald
Elliott Carter
Malcolm Arnold
Galt MacDermot|macdermot
Edward MacDowell|macdowell
Morten Lauridsen|lauridsen
Ferde Grofe|grofe|grofé
George Crumb|crumb
Virgil Thomson
Barbara Strozzi|strozzi
Milton Babbitt|babbitt
Lou Harrison
Michael Tippett|tippett
Tom Kitt
Shirley Walker|walker
Cy Coleman
Germaine Franco
Mitch Leigh
""", ['Name a famous composer'], MUS)
simple('utensil', """
Spoon
Fork
Knife
Spatula
Whisk
Ladle
Tongs
Peeler|vegetable peeler|potato peeler
Can opener
Cutting board
Measuring cup|measuring cups
Colander|strainer
Grater|cheese grater
Rolling pin
Pizza cutter
Corkscrew|wine opener
Bottle opener
Garlic press
Potato masher|masher
Wooden spoon
Chopsticks
Frying pan|skillet|pan|pot|saucepan
Oven mitt|pot holder|oven mitts
Mixing bowl
Cookie cutter|cookie cutters
Cookie sheet|baking sheet|sheet pan
Bread knife
Paring knife
Spork
Straw
Pepper grinder|pepper mill|salt shaker
Kitchen timer|egg timer|timer
Skewers
Toothpicks
Ice cream scoop
Turkey baster|baster
Meat thermometer|thermometer
Kitchen scissors|shears|kitchen shears
Zester
Mortar and pestle
Funnel
Sifter
Pastry brush|basting brush
Measuring spoons
Slotted spoon
Mandoline
Salad spinner
Meat tenderizer|mallet
Steak knife
Butter knife
Cleaver
Carving knife
Carving fork
Teaspoon
Tablespoon
Soup spoon
Salad tongs|salad servers
Nutcracker
Melon baller
Apple corer
Skimmer
Kitchen scale|food scale
Cooling rack
Pie server|cake server
Cheese slicer|cheese knife|cheese plane
Citrus juicer|lemon squeezer|juicer|reamer
Jar opener
Ice pick
Ice cube tray
Cocktail shaker|shaker|jigger
Muddler
Bench scraper|dough scraper
Pastry cutter|pastry blender
Piping bag|pastry bag
Trivet
Splatter screen
Steamer basket
Tea infuser|tea ball|tea strainer
French press
Knife sharpener|whetstone|honing steel|sharpening steel|sharpening stone
Kitchen torch
Kitchen twine|twine
Cheesecloth
Pizza peel|pizza stone
Wok
Dutch oven
Seafood cracker|crab cracker|lobster cracker
Oyster knife|shucker
Grapefruit spoon
Honey dipper
Potato ricer|ricer
Food mill
Tortilla press
Bamboo steamer
Rice paddle
Spider strainer|spider
Fish spatula
Offset spatula
Egg separator
Egg slicer
Sieve|mesh strainer
Rubber spatula|scraper|silicone spatula
Cookie scoop
Dough Docker
Biscuit cutter
Pastry Wheel
Balloon Whisk
Egg beater
Spiralizer
Julienne peeler
Avocado slicer
Strawberry huller
Cherry pitter|olive pitter
Mezzaluna
Pineapple corer
Corn holders|corn skewers
Herb Scissors
Herb stripper
Garlic peeler
Ginger grater
Nutmeg grater
Oil Mister|oil sprayer
Fat separator|gravy separator
Marinade Injector|meat injector
Meat claws|bear claws|shredding claws
Grill brush
Grill Fork|bbq fork
Burger press
Chinois
Drum Sieve
Pasta fork|spaghetti server|pasta server|spaghetti spoon
Pasta cutter|ravioli stamp|ravioli cutter
Gnocchi board
Dough Whisk|danish dough whisk
Jar lifter|canning tongs
Canning funnel
Bottle brush
Stirrer|swizzle stick
Bar spoon
Hawthorne strainer|cocktail strainer
Ice tongs
Ice scoop
Channel Knife
Wine stopper|bottle stopper
Foil cutter
Aerator
Coffee scoop
Tamper
Milk frother|frother
Matcha Whisk|chasen
Sushi mat|bamboo mat|makisu
Wok spatula|wok chuan|chuan
Wok ladle|hoak
Santoku|santoku knife
Nakiri
Boning knife
Fillet knife
Utility knife
Tomato knife
Clam knife
Grapefruit knife
Butter spreader
Butter curler
Fish scaler
Seafood fork|cocktail fork|oyster fork|crab pick
Escargot tongs|snail tongs
Fondue fork
Dessert fork
Salad fork
Dinner fork
Dessert spoon
Demitasse spoon|espresso spoon
Iced tea spoon
Sugar spoon
Serving spoon
Serving fork
Slotted turner
Sauce spoon
Marrow spoon
Caviar spoon
Baby spoon
Punch Ladle
Gravy ladle
Sugar tongs
Cake tester
Candy thermometer
Oven thermometer
Instant-read thermometer
Cutting Mat
Bowl scraper
Spurtle
Spoonula
Tasting spoon
Mixing spoon
Molinillo
Ulu|ulu knife
Coconut scraper|coconut grater
Chapati rolling pin|belan
Hammer
Screwdriver
Wrench
Pliers
Saw|handsaw
Tape measure
Level
Chisel
File
Hacksaw
Crowbar|pry bar
Clamp
Vise
Awl
Trowel
Shovel|spade
Rake
Hoe
Pitchfork
Axe|hatchet
Pruning shears|pruners|secateurs
Hedge clippers|hedge shears
Loppers
Wire cutters
Tin snips
Box Cutter
Putty knife
Plane|hand plane
Allen wrench|hex key
Socket wrench|ratchet
Hand drill
Staple gun
Caulk gun
Paint Scraper
Paintbrush|paint brush
Paint roller|roller
Plunger
Tweezers
Pinking Shears
""", ['Name a kitchen utensil or hand tool (nothing you plug in)'], FOOD)
simple('mall', """
Macy's|macys
Gap
Victoria's Secret|victorias secret
Bath & Body Works|bath and body works
Foot Locker
Hot Topic
Apple Store|apple
American Eagle
Hollister
Abercrombie & Fitch|abercrombie
JCPenney|jc penney|penneys
Nordstrom
Sears
Old Navy
Spencer's|spencers
Claire's|claires
GameStop
Build-A-Bear|build a bear
Sephora
H&M|h and m
Forever 21
Express
Aeropostale
PacSun
Zumiez
Journeys
Finish Line
Lids
Kay Jewelers|kay
Zales
Pandora
Yankee Candle
Brookstone
Sunglass Hut
Target
Dick's Sporting Goods|dicks
Belk
Kohl's|kohls
Ulta
Lululemon
Aerie
Pink
Coach
Michael Kors
J.Crew|j crew
Hallmark
Food court
Starbucks
Chick-fil-A|chick fil a
Panda Express
Arcade
Movie theater|amc|regal|movies|theater
Phone case kiosk|kiosk|cell phone kiosk|phone kiosk
Pretzel stand|pretzelmaker|wetzels pretzels|pretzels
Cookie stand|great american cookies|mrs fields|cookies
Santa photos|santa|easter bunny|pictures with santa
Massage chairs|massage chair
Dippin' Dots|dippin dots
Charlotte Russe
Rue21|rue 21
American Girl
Best Buy
Hair salon|regis|mastercuts
Nail salon
Carousel
Kids play area|play area|playground
Burlington
Candy store|candy|candy shop
Dillard's|dillards
Banana Republic
Zara
Lego Store|lego
Disney Store
Buckle
Vans
Lush
Barnes & Noble|barnes and noble
Things Remembered
Wet Seal
Limited Too
Justice
KB Toys|kay bee toys
Sam Goody
FYE
RadioShack|radio shack
Suncoast
The Sharper Image|sharper image
Champs
Torrid
Tilly's|tillys
Auntie Anne's|auntie annes
Cinnabon
Sbarro
Orange Julius
Piercing Pagoda|banter
Lord & Taylor|lord and taylor
Neiman Marcus
Saks Fifth Avenue|saks
Bloomingdale's|bloomingdales
Von Maur
Hecht's|hechts
Thalhimers
Miller & Rhoads|miller and rhoads
Montgomery Ward|wards
Boscov's|boscovs
Kate Spade
Tiffany & Co.|tiffany|tiffanys
Swarovski
Fossil
Oakley
Athleta
Anthropologie
Urban Outfitters
Free People
Ann Taylor|loft
White House Black Market|whbm
Chico's|chicos
Talbots
Lane Bryant
Windsor
Francesca's|francescas
Altar'd State|altard state
BoxLunch|box lunch
Earthbound Trading|earthbound
The Body Shop|body shop
Kiehl's|kiehls
Perfumania
Jared
Helzberg
Men's Wearhouse|mens wearhouse
Jos. A. Bank|jos a bank
Brooks Brothers
Tommy Bahama
Levi's|levis
Lucky Brand
True Religion
Guess
Calvin Klein
Nike
Adidas
Under Armour
Skechers
Payless
Famous Footwear
Shoe Dept.|shoe dept|shoe department
DSW|dsw
Aldo
Steve Madden
Clarks
Crocs
UGG|ugg
Fanatics
Hibbett
The Children's Place|childrens place
Gymboree
Carter's|carters
Janie and Jack
Toys "R" Us|toys r us
FAO Schwarz
Calendar kiosk|go calendars|calendar club
Glamour Shots
Waldenbooks
B. Dalton|b dalton
Borders
EB Games|electronics boutique|babbages
Camelot Music
Musicland
Gadzooks
Contempo Casuals
Merry-Go-Round
Chess King
County Seat
Structure
The Limited|limited
Delia's|delias
Hot Dog on a Stick
Sarku Japan
Charleys Cheesesteaks|charleys
Villa Pizza
Häagen-Dazs|haagen dazs
Rainforest Cafe
The Cheesecake Factory|cheesecake factory
P.F. Chang's|pf changs
Dave & Buster's|dave and busters
Microsoft Store
Verizon or T-Mobile store|verizon|t mobile|at&t|phone store
Tesla
Teavana
See's Candies|sees candy
Godiva
Lindt
Rocky Mountain Chocolate Factory
IT'SUGAR|itsugar
Williams Sonoma
Pottery Barn
Crate & Barrel|crate and barrel
Kirkland's|kirklands
As Seen on TV
Spirit Halloween
Hickory Farms
LensCrafters|lens crafters
GNC|gnc
""", ['Name a store or stand you would find in a shopping mall'], MIX)
simple('gameshow', """
Jeopardy!|jeopardy
Family Feud
The Price Is Right|price is right
Wheel of Fortune
Who Wants to Be a Millionaire|millionaire
Deal or No Deal
Fear Factor
Match Game
Let's Make a Deal|lets make a deal
The Chase|chase
American Gladiators|gladiators
Press Your Luck
Hollywood Squares
The Floor
The Wall|wall
Where in the World Is Carmen Sandiego?|carmen sandiego
Whose Line Is It Anyway?|whose line is it anyway
Wipeout
Password
Supermarket Sweep
The Dating Game|dating game
What's My Line?|whats my line
The Gong Show|gong show
The 1% Club|1 percent club|one percent club
Beast Games
Pyramid|the 100000 pyramid|25000 pyramid
Name That Tune
Are You Smarter Than a 5th Grader?|are you smarter than a fifth grader|5th grader
Squid Game: The Challenge|squid game the challenge
Cash Cab
The Weakest Link|weakest link
To Tell the Truth
Taskmaster
Legends of the Hidden Temple
American Ninja Warrior|ninja warrior
Nickelodeon Guts|guts
Is It Cake?|is it cake
Go
Countdown
You Bet Your Life
Bullseye
Figure It Out
Scrabble
The Newlywed Game|newlywed game
Takeshi's Castle|most extreme elimination challenge|mxc
Idiot Savants
Truth or Consequences
Lingo
Power of 10
Card Sharks
I've Got a Secret|ive got a secret
Paranoia
Would I Lie to You?|would i lie to you
8 Out of 10 Cats Does Countdown|8 out of 10 cats
The Quiz with Balls
Have I Got News for You
QI
Password Plus
University Challenge
The $64,000 Question|64000 question
Super Password
Chain Reaction
Pointless
Twenty-One|twenty one|21
The Joker's Wild|jokers wild
Tic-Tac-Dough|tic tac dough
What Would You Do?
Win Ben Stein's Money|win ben steins money
Only Connect
Concentration
Beat Shazam
Celebrity Wheel of Fortune
Richard Osman's House of Games|house of games
Funny You Should Ask
Remote Control
The Bank Job
Love Connection
Scattergories
The Crystal Maze|crystal maze
1 vs. 100|1 vs 100|one vs one hundred
The Cube
Never Mind the Buzzcocks|buzzcocks
The Chair
25 Words or Less
Hollywood Game Night
HQ Trivia|hq
The Traitors|traitors
Tattletales
Beat the Clock
Floor Is Lava|the floor is lava
Blind Date
Singled Out
Fort Boyard
Tipping Point
Don't Forget the Lyrics|dont forget the lyrics
Catchphrase|catch phrase
Sale of the Century
Get a Clue
Minute to Win It
Ellen's Game of Games|game of games
Shop 'til You Drop|shop til you drop
Trivial Pursuit|trivial pursuit: america plays
America Says
Fun House
Wild & Crazy Kids|wild and crazy kids
Double Dare 2000
Nick Arcade|nickelodeon arcade
Whammy!|whammy|whammy the all-new press your luck
Hole in the Wall
Blankety Blank
Running Man
Jeopardy! Masters|jeopardy masters
Blockbusters
BrainSurge|brain surge
Master Minds|mastermind
Queen for a Day
Wild 'n Out|wild n out
Celebrity Jeopardy!|celebrity jeopardy
Celebrity Family Feud
A Question of Sport|question of sport
Divided
Eggheads
Show Me the Money
The Generation Game|generation game
I Can See Your Voice
Test Pattern
Family Fortunes
Starcade
Knightmare
Definition
Double Dare
@midnight|at midnight|after midnight
Dog Eat Dog
Next
Greed
Pop Culture Jeopardy!|pop culture jeopardy
They Think It's All Over
Total Wipeout
Beat the Chasers
Treasure Hunt|the new treasure hunt
People Puzzler
Pictionary
Camouflage
Body Language
Split Second
Idiotest
Get the Picture
Raid the Cage
Baggage
Million Dollar Password
Finders Keepers
Pitfall
99 to Beat
Hit Man
Impossible
Make Me Laugh
The Krypton Factor|krypton factor
Win, Lose or Draw|win lose or draw
High Rollers
Cash Cab Music
Sasuke
Family Feud Canada
Catch 21
Golden Balls
Russian Roulette
Spicks and Specks
Michael McIntyre's The Wheel|the wheel
Have You Been Paying Attention?|have you been paying attention
Game Changer
Rumor Has It
Monopoly
Almost Anything Goes
Tenable
Perfect Match
Personality
Separation Anxiety
Duel
Going for Gold
Cheat
Studs
Holey Moley
Street Smarts
Bridge of Lies
Who Wants to Be a Super Millionaire|super millionaire
Um, Actually|um actually
Make the Grade
Gambit
The Singing Bee|singing bee
Call My Bluff
Generation Gap
Jackpot
Fifteen to One|15 to 1
Person, Place or Thing|person place or thing
The Million Pound Drop|million pound drop
Battle of the Network Stars
Common Knowledge
Wordplay
Hot Ones the Game Show|hot ones: the game show
Room Raiders
Play Your Cards Right
The Hustler
Identity
Child's Play|childs play
Now You See It
Thank God You're Here|thank god youre here
Hip Hop Squares
Strike It Lucky|strike it rich
The $1.98 Beauty Show|1.98 beauty show
Millionaire Hot Seat|hot seat
Make Some Noise
The Big Fat Quiz of the Year|big fat quiz
Switch
Debt
Just Men!
Whew!|whew
Jeux Sans Frontieres|jeux sans frontières
Limitless Win|ant & dec's limitless win
Three's a Crowd|threes a crowd
Ultimate Tag
That's My Jam|thats my jam
The Titan Games|titan games
Hard Quiz
Fandango
Spin the Wheel
Barmageddon
Family Double Dare
Super Sloppy Double Dare
Uh Oh!|uh oh
The $64,000 Challenge|64000 challenge
Couch Potatoes
Boggle
ElimiDate|elimidate
Head Hunters
You Don't Know Jack|you dont know jack
Lucky 13
Million Dollar Money Drop|the money drop|money drop
The Chamber
Trivia Quest
Capital One College Bowl|college bowl|g.e. college bowl
Peer Pressure
Silent Library
Sports Jeopardy!|sports jeopardy
Without Prejudice?|without prejudice
Jep!|jep
Beat the Geeks
Who Dares Wins
Shuffle
10 Seconds
Mental Samurai
Friend or Foe?
Alphabetical
Runway
The Big Showdown
Acting Crazy
Wheel 2000
Rock & Roll Jeopardy!|rock and roll jeopardy
Sandblast
In for a Penny
Temptation
Change of Heart
The Misery Index|misery index
Hot Potato
The Blame Game
Just Like Mom
Snake Oil
Unbeatable
Pros Vs. Joes|pros vs joes
Reach for the Top
Stump the Schwab
Ejector Seat
Trapped!|trapped
Quicksilver
Kidstreet
He Said, She Said|he said she said
Dismissed
Winning Streak
Bob's Full House
It Takes Two
Bumper Stumpers
Two Tribes
Video & Arcade Top 10|video and arcade top 10
Bowling for Dollars
Take Me Out
Chain Letters
Downfall
3-2-1
Through the Keyhole
Face the Music
Shipmates
Big Break
Total Blackout|blackout
Front Page Challenge
Family Game Fight!|family game fight
Hellevator
It's a Knockout|its a knockout
Trashed
Dialing for Dollars
Jumble
Don't|dont
Crackerjack
Babushka
Second Chance
Splatalot!|splatalot
Game of Talents
Set for Life
Talk About
Dale's Supermarket Sweep
The Big Spin|big spin
Amne$ia|amnesia
Give Us a Clue
Nickelodeon's Unfiltered|unfiltered
You Don't Say|you dont say
My Dad Is Better Than Your Dad
Hardball
Emogenius
Top Card
Awake: The Million Dollar Game|awake
Dotto
Dream House
Tug of Words
Raven
Double Talk
Lotería Loca|loteria loca
Video Village
Click
The Hit List
Celebrity Squares
Jungle Run
The Adventure Game|adventure game
Free 4 All
Ninja Warrior UK
Liars Club|the liars club
Winsanity
Flinch
Stump the Stars|pantomime quiz
The Edge
Second Honeymoon
Mr. & Mrs.|mr and mrs|all star mr & mrs
Canada's Smartest Person|canadas smartest person
Dr. I.Q.|dr iq
Get Your Own Back
Screen Test
Juvenile Jury
Masquerade Party
Three on a Match
The Magnificent Marble Machine|magnificent marble machine
Winner Take All
Small Fortune
I Literally Just Told You
Musical Chairs
Eye Guess
Tooned In
Celebrity Sweepstakes
PDQ|p.d.q.
Think Fast
Trump Card
Break the Bank
2 Minute Drill|two minute drill
Trust Me I'm a Game Show Host|trust me im a game show host
My Family's Got Guts|my familys got guts
Born Lucky
Bamzooki
Wanted
Webheads
Kay Kyser's Kollege of Musical Knowledge|kollege of musical knowledge
The Who, What, or Where Game|who what or where game
Bruce Forsyth's Hot Streak|hot streak
Caesars Challenge|caesar's challenge
Cannonball
The Cross-Wits|cross-wits|crosswits
Moolah Beach
Red or Black?|red or black
Stop the Music
Pay Cards!|pay cards
Fifty Fifty|50:50
The Big Payoff
Inside the Box
Runaround
Interceptor
Play Your Hunch
The Diamond Head Game|diamond head game
The Answer Run
The Challengers
Masters of the Maze
Seven Keys
Say When!!|say when
The Void
Inquizition
Missing Links
All-Star Blitz|all star blitz
The Movie Game
The Great Egg Race|great egg race
Make That Spare
Snap Judgment
Keep It Spotless
Shafted
1000 Heartbeats
Mindreaders
Number Please
Bargain Hunters
Get the Message
Sports Challenge
Touch the Truck
The Boss
5 Gold Rings|five gold rings
Rhyme and Reason
Brains & Brawn|brains and brawn
The Noise
Friends Like These
Cheggers Plays Pop
Moneyball
Winner Takes All
Anything for Money
Incredible Games
Quiz Kids Challenge
Every Second Counts
Ice Warriors
Rebound
The Vault
Sitting on a Fortune
Breakaway
Turnabout
Ask the Family
Slime Time
Winning Combination
Catchpoint
Britain's Brightest Family|britains brightest family
Talking Telephone Numbers
Punchlines
Decimate
Perfection
Secret Fortune
Lucky Ladders
Chase the Case
The Exit List|exit list
Pressure Pad
Take on the Twisters
Hive Minds
Odd One Out
Top of the Form
Today's the Day|todays the day
Raise the Roof
""", ['Name a TV game show'], TV_)
simple('horror', """
Freddy Krueger|freddy
Jason Voorhees|jason
Michael Myers
Chucky
Pennywise|it
Ghostface
Leatherface
Hannibal Lecter|hannibal
Jigsaw
Dracula
Frankenstein|frankensteins monster
Norman Bates
Pinhead
Candyman
Carrie
Zombies|zombie|walkers|the walking dead
Godzilla
King Kong
Ghosts|ghost|poltergeist
The Exorcist demon|pazuzu|the exorcist|the demon
Gremlins|gizmo|stripe|gremlin
The Thing
Cujo
The Grady twins|the twins from the shining|the twins|twins from the shining
Nosferatu|count orlok
The Creeper|jeepers creepers
Annabelle
Samara|the ring girl
Jack Torrance|jack nicholson the shining
The Babadook|babadook
The Mummy|mummy
The Wolf Man|wolfman|wolf man
The Xenomorph|xenomorph|alien
Predator
Jaws|the shark
Art the Clown|art
M3GAN|megan
Krampus
The Nun|valak
Regan|the exorcist girl|regan macneil
Damien
Patrick Bateman
Annie Wilkes
Buffalo Bill|jame gumb
The Grabber|black phone
Esther|orphan
Death (Final Destination)|death|final destination
The Headless Horseman|headless horseman
Dr. Jekyll and Mr. Hyde|mr hyde|jekyll and hyde
The Phantom of the Opera|phantom of the opera|phantom
The Bride of Frankenstein|bride of frankenstein
The Fly
Christine
Leprechaun
Pumpkinhead
The Blair Witch|blair witch
Freddy Fazbear|five nights at freddys|fnaf
Tiffany|bride of chucky
Pamela Voorhees|jasons mom|mrs voorhees
Deadites|evil dead|the evil dead
The Grudge|kayako|toshio
Pearl
Longlegs
The Tethered|red from us|tethered|red|adelaide
Cocaine Bear
The Meg|megalodon
Sharknado
Billy the Puppet
Beetlejuice
Slender Man|slenderman
The Invisible Man|invisible man
Creature from the Black Lagoon|creature
The Blob|blob
The Tall Man|phantasm
Victor Crowley
Captain Spaulding|firefly family|otis
The Strangers|man in the mask|dollface
Bughuul|sinister|mr boogie
Carrie's mother|margaret white
The Lipstick-Face Demon|insidious|red face demon
Bathsheba|the conjuring
The Crooked Man
La Llorona
Bloody Mary
The Boogeyman|boogeyman
Brahms|the boy
Slappy|goosebumps dummy
The Fisherman|ben willis|i know what you did last summer
Rosemary's baby|rosemarys baby
Sam|sam trick r treat
Amanda Young
The Bride in Black|parker crane
Jean Jacket
Rose Armitage|the armitages
Igor
Sweeney Todd
Pod people|body snatchers
Killer Klowns|killer klowns from outer space
Graboids|tremors|graboid
Anaconda
Piranhas|piranha
The Birds|birds
The smile entity|smile|the smile demon
It Follows|the follower
The Pale Man|pans labyrinth
Lestat|interview with the vampire
Mama
The Woman in Black
Mary Shaw|dead silence
Black Phillip|the witch
Paimon|hereditary
Pyramid Head|silent hill
Djinn|wishmaster
Nemesis
Critters|the critters|krites
Gage Creed|church
Randall Flagg
Kurt Barlow|barlow
Children of the Corn|isaac|malachai
Blacula
Claudia
David|the lost boys|david lost boys
Jerry Dandrige|jerry dandridge
Santanico Pandemonium
Barnabas Collins
Deacon Frost
Eli|eli let the right one in
Cloverfield Monster|clover|cloverfield
The Host|gwoemul
Them!|giant ants
Lake Placid crocodile|crocodile
Henrietta
Evil Ed
Herbert West|re-animator|reanimator
Dr. Giggles
Dr. Phibes|the abominable dr. phibes
Dr. Frankenstein|victor frankenstein|henry frankenstein
Renfield
Dr. Moreau
Dr. Caligari|cesare
Count Zaroff
The Golem|golem
Mrs. Lovett
John Doe|se7en killer
Francis Dolarhyde|the tooth fairy|red dragon
Mason Verger
Harry Powell|reverend harry powell
Max Cady
Baby Jane Hudson|baby jane
Billy Loomis
Stu Macher|stu
Roman Bridger
Jill Roberts
The Miner|harry warden
Angela Baker|angela
Cropsy
Madman Marz
Billy Chapman|killer santa
Billy|billy black christmas
Horace Pinker
Dr. Decker
Rawhead Rex
The Cenobites|cenobites
Julia Cotton
Frank Cotton
Daniel Robitaille
The Hitcher|john ryder
Mick Taylor|wolf creek
The Collector
Otis Driftwood
Baby Firefly|baby
Dr. Satan
Three Finger
Papa Jupiter|jupiter
The Sawyer Family|sawyer family|drayton sawyer|chop top|chop-top
Sheriff Hoyt
Uber Jason
Bub
Tarman|tar man
The Infected|infected|rage zombies
The Crawlers|crawlers
The Facehugger|facehugger
The Queen|alien queen|xenomorph queen
Springtrap|william afton
Chica
Bonnie
Foxy
Vecna
Demogorgon|the demogorgon
The Mind Flayer|mind flayer
Harold the Scarecrow|harold
The Jangly Man
The Bye Bye Man|bye bye man
The Empty Man
The Gingerdead Man|gingerdead man
Jack Frost|jack frost killer snowman
Matilda Dixon
Diana|lights out
Glen|glenda
The Puppets|puppet master|blade puppet master
Dolly Dearest
The Ventriloquist dummy|fats
Zuul|gozer
Vigo|vigo the carpathian
Audrey II|audrey 2
Dr. Frank-N-Furter|frank n furter|frank-n-furter
Killer Tomatoes|attack of the killer tomatoes
The Stuff
Belial
Sharktopus
""", ['Name a famous horror movie villain or monster'], TV_)
simple('painter', """
Leonardo da Vinci|da vinci|leonardo
Vincent van Gogh|van gogh
Pablo Picasso|picasso
Frida Kahlo|frida|kahlo
Andy Warhol|warhol
Michelangelo
Salvador Dali|dali
Bob Ross
Claude Monet|monet
Rembrandt
Banksy
Jackson Pollock|pollock
Basquiat
Georgia O'Keeffe|okeeffe|georgia okeeffe
Gustav Klimt|klimt
Caravaggio
Goya
Henri Matisse|matisse
Raphael
Edvard Munch|munch
Norman Rockwell|rockwell
Magritte
Gauguin
Vermeer
Renoir
Keith Haring|haring
Hieronymus Bosch|bosch
Rothko
Kandinsky
Cezanne
Diego Rivera|rivera
Degas
Edward Hopper|hopper
Lucian Freud
Francis Bacon
Botticelli|sandro botticelli
Hokusai
Chagall
Roy Lichtenstein|lichtenstein
Manet|edouard manet
Yayoi Kusama|kusama
John Singer Sargent|sargent
Titian
David Hockney|hockney
William Blake
Mondrian
Velazquez
Seurat|georges seurat
Egon Schiele|schiele
Miro|joan miro
El Greco
Thomas Kinkade|kinkade
Andrew Wyeth|wyeth
Peter Paul Rubens|rubens
Mary Cassatt|cassatt
Albrecht Dürer|durer|albrecht durer
Donatello
Millet|jean-francois millet
Paul Klee|klee
Toulouse-Lautrec|toulouse lautrec|henri de toulouse-lautrec
Artemisia Gentileschi|gentileschi
Willem de Kooning|de kooning
Jan van Eyck|van eyck
Grandma Moses
Takashi Murakami|murakami
Duchamp|marcel duchamp
Hans Holbein|holbein
Jasper Johns|johns
Robert Rauschenberg|rauschenberg
Winslow Homer
Jacques-Louis David|jacques louis david
Max Ernst
Hilma af Klint
Giotto
John James Audubon|audubon
Grant Wood
John Constable|constable
Cy Twombly|twombly
Thomas Cole
Delacroix|eugene delacroix
Courbet|gustave courbet
Gerhard Richter
Anthony van Dyck|van dyck
Albert Bierstadt|bierstadt
Lee Krasner|krasner
Pissarro|camille pissarro
Thomas Gainsborough|gainsborough
Kehinde Wiley
Maxfield Parrish
Fernando Botero|botero
Henri Rousseau|rousseau
Berthe Morisot|morisot
Fra Angelico
Ingres|jean-auguste-dominique ingres
Shepard Fairey
Tintoretto
Tamara de Lempicka|lempicka
Malevich|kazimir malevich
N.C. Wyeth|nc wyeth
Peter Max
Poussin|nicolas poussin
Thomas Hart Benton
Amy Sherald
Braque|georges braque
Gilbert Stuart|stuart
William-Adolphe Bouguereau|bouguereau
Frans Hals
Thomas Eakins|eakins
KAWS|kaws
Jean-Leon Gerome|gérôme|gerome
Canaletto
Lucas Cranach|cranach
Leonora Carrington|carrington
Elisabeth Vigee Le Brun|vigée le brun|vigee le brun
Helen Frankenthaler|frankenthaler
David Alfaro Siqueiros|siqueiros
Jacob Lawrence
John William Waterhouse|waterhouse
Dante Gabriel Rossetti|rossetti
LeRoy Neiman
John Everett Millais|millais
L.S. Lowry|ls lowry|lowry
Piero della Francesca
Giorgio De Chirico|de chirico
Odilon Redon|redon
Gustave Caillebotte|caillebotte
William Hogarth|hogarth
George W. Bush|george bush
Bob Dylan
Winston Churchill|churchill
Sylvester Stallone|stallone
Theodore Gericault|géricault|gericault
Jim Carrey
Raja Ravi Varma|ravi varma
Joshua Reynolds|reynolds
Remedios Varo|varo
Otto Dix|dix
Gustave Moreau|moreau
Pierre Bonnard|bonnard
Anthony Hopkins
Giovanni Bellini|bellini
Jean-Antoine Watteau|watteau
Franz Marc|marc
Oskar Kokoschka|kokoschka
Tony Bennett
Frederic Edwin Church|frederic church|church
Turner|j.m.w. turner
Masaccio
Camille Corot|corot
Ai Weiwei
José Clemente Orozco|orozco
Rosa Bonheur|bonheur
Guido Reni|reni
Veronese|paolo veronese
Rogier van der Weyden|van der weyden
Alice Neel
Claude Lorrain|lorrain
Tiepolo|giovanni battista tiepolo
Andrea Mantegna|mantegna
Paul Signac|signac
H.R. Giger|hr giger|giger
Chaim Soutine|soutine
Whistler|james mcneill whistler
Amrita Sher-Gil|sher-gil
John Trumbull|trumbull
Francois Boucher|boucher
Lawrence Alma-Tadema|alma-tadema
Alphonse Mucha|mucha
Peter Blake
Ernst Ludwig Kirchner|kirchner
Giorgione
Faith Ringgold
Frederic Leighton|leighton
Edward Burne-Jones|burne-jones
Andrei Rublev|rublev
Max Beckmann|beckmann
William Holman Hunt
Alfred Sisley|sisley
Jeff Koons|koons
Andre Derain|derain
Damien Hirst|hirst
Caspar David Friedrich|friedrich
Annibale Carracci|carracci
Frederic Remington|remington
Ilya Repin|repin
Margaret Keane|keane
Honore Daumier|daumier
Charles M. Russell|charles russell
Francisco de Zurbaran|zurbarán|zurbaran
Hans Memling|memling
Paolo Uccello|uccello
George Grosz|grosz
Anselm Kiefer|kiefer
Bridget Riley|riley
Sonia Delaunay
Georges de La Tour|de la tour
Matthias Grunewald|grünewald|grunewald
Correggio
Frank Frazetta|frazetta
Fernand Leger|léger|leger
Umberto Boccioni|boccioni
Jean-Baptiste-Simeon Chardin|chardin
Ivan Aivazovsky|aivazovsky
Hiroshige|utagawa hiroshige
Pieter Bruegel|bruegel|brueghel|pieter bruegel the elder
Jamie Wyeth
Modigliani|amedeo modigliani
Parmigianino
Emil Nolde|nolde
Benjamin West
Fragonard|jean-honore fragonard
Francis Picabia|picabia
Robert Delaunay|delaunay
Wayne Thiebaud|thiebaud
George Catlin|catlin
M.F. Husain|mf husain|husain
Jan Steen|steen
Giorgio Morandi|morandi
Romare Bearden|bearden
Dorothea Tanning|tanning
Edouard Vuillard|vuillard
Rachel Ruysch|ruysch
Juan Gris|gris
Arshile Gorky|gorky
Judith Leyster|leyster
Jacob van Ruisdael|ruisdael
Arnold Bocklin|böcklin
Joaquin Sorolla|sorolla
Kerry James Marshall
Raoul Dufy|dufy
John Singleton Copley|copley
Yves Tanguy|tanguy
Chuck Close|close
Josef Albers|albers
George Stubbs|stubbs
Pieter de Hooch|de hooch
Wyland
Joan Mitchell|mitchell
Tom Thomson
Ed Ruscha|ruscha
Stanley Spencer
Agnes Martin
Childe Hassam|hassam
Kara Walker
Alex Grey
Yoshitomo Nara|nara
Robert Henri|henri
Emily Carr|carr
Barnett Newman|newman
Maurice de Vlaminck|vlaminck
Charles Willson Peale|peale
Sol LeWitt|lewitt
Frank Auerbach|auerbach
August Macke|macke
Eva Gonzales
George Bellows|bellows
Anders Zorn|zorn
Utamaro|kitagawa utamaro
Frank Stella|stella
Patrick Nagel|nagel
Theo Van Doesburg|van doesburg
Zhang Daqian
Ivan Shishkin|shishkin
Alma Thomas
Thomas Moran|moran
William Merritt Chase|chase
Emanuel Leutze|leutze
Paul Delvaux|delvaux
Franz Kline|kline
Georg Baselitz|baselitz
Robert Motherwell|motherwell
Hans Hofmann|hofmann
Ellsworth Kelly|kelly
Boris Vallejo|vallejo
George Caleb Bingham|bingham
Clyfford Still|still
Horace Pippin|pippin
John Sloan|sloan
Marsden Hartley|hartley
Bartolome Esteban Murillo|murillo
Charles Demuth|demuth
Mark Bradford
Alex Katz|katz
Philip Guston|guston
Jusepe de Ribera|ribera
Richard Diebenkorn|diebenkorn
Carl Larsson|larsson
John Steuart Curry
Stuart Davis
Arthur Dove|dove
James Rosenquist|rosenquist
Wifredo Lam|lam
Akseli Gallen-Kallela|gallen-kallela
Vilhelm Hammershoi|hammershøi|hammershoi
Roberto Matta|matta
Qi Baishi
Ad Reinhardt|reinhardt
Tom Wesselmann|wesselmann
Sesshu|sesshū toyo
Natalia Goncharova|goncharova
Tarsila do Amaral|tarsila
Rufino Tamayo|tamayo
Sigmar Polke|polke
Sidney Nolan|nolan
Ferdinand Hodler|hodler
Xu Beihong
Neo Rauch|rauch
Antoni Tapies|tàpies|tapies
Lawren Harris
Arthur Boyd
William Alexander|bill alexander
""", ['Name a famous painter'], MIX)
simple('parks', """
Leslie Knope|leslie
Ron Swanson|ron
April Ludgate|april
Andy Dwyer|andy
Tom Haverford|tom
Ann Perkins|ann
Ben Wyatt|ben
Chris Traeger|chris
Donna Meagle|donna
Jerry Gergich|jerry|garry|larry|terry
Jean-Ralphio|jean ralphio
Lil' Sebastian|lil sebastian|little sebastian
Tammy|tammy 2|tammy two
Mona-Lisa|mona lisa
Mark Brendanawicz|mark
Shauna Malwae-Tweep|shauna
Marlene Griggs-Knope|marlene|leslies mom
Jennifer Barkley|jennifer
Dave Sanderson|dave|sanderson
Justin Anderson|justin|anderson
Johnny Karate
Janet Snakehole
Ken Hotate
Dennis Feinstein
Gayle Gergich|gayle
DJ Roomba
Brandi Maxxxx|brandi maxxx|brandi
Wendy Haverford|wendy
Kyle
Tammy Zero|tammy 0|rons mom
Craig
Perd Hapley|perd
Joan Callamezzo|joan
Councilman Jamm|jamm|councilman
Bobby Newport
Burt Macklin|burt|bert
Duke Silver
Diane
Orin
Ethel Beavers
Dr. Saperstein|saperstein
Champion
Greg Pikitis|pikitis
Lindsay Carlisle Shay|lindsay
Sewage Joe|joe fantringham
Councilman Dexhart|bill dexhart|dexhart
Councilman Howser|howser
Mayor Gunderson|gunderson
Ingrid de Forest|ingrid
Typhoon Montalban|typhoon
Ron Dunn
Jessica Wicks
Nick Newport Sr.|nick newport
Marcia Langman|marcia
Marshall Langman
Annabel Porter|annabel
Trish Ianetta|trish
Carl Lorthner
Paul Iaresco
Barney Varmn
Derry Murbles
August Clementine
Crazy Ira and The Douche|the douche|crazy ira
Pistol Pete Disellio|pistol pete
Tynnyfer
Dr. Richard Nygard|nygard
Linda Lonegan
Millicent Gergich|millicent
Harris
Lawrence
Fielding Milton|councilman milton
Detlef Schrempf
""", ['Name a character from Parks and Recreation'], TV_)
simple('sandler', """
Grown Ups
Uncut Gems
Click
50 First Dates|fifty first dates
Happy Gilmore
Big Daddy
The Waterboy|waterboy
Just Go with It
Punch-Drunk Love|punch drunk love
That's My Boy|thats my boy
The Longest Yard|longest yard
The Wedding Singer|wedding singer
Billy Madison
Anger Management
Pixels
Blended
Hustle
Hotel Transylvania
Leo
Happy Gilmore 2
Mr. Deeds
Murder Mystery
You Don't Mess with the Zohan|zohan|dont mess with the zohan
Grown Ups 2
Jack and Jill
Jay Kelly
Little Nicky
Hotel Transylvania 3
Hubie Halloween
Hotel Transylvania 2
Spanglish
Zookeeper
You Are So Not Invited to My Bat Mitzvah|bat mitzvah
Spaceman
Murder Mystery 2
Funny People
Bedtime Stories
Reign Over Me
I Now Pronounce You Chuck & Larry|chuck and larry
Bulletproof
The Ridiculous 6|ridiculous six
Eight Crazy Nights
Coneheads
Airheads
The Do-Over|do over
Men, Women & Children|men women and children
The Meyerowitz Stories|meyerowitz stories
Sandy Wexler
The Cobbler|cobbler
The Week Of
Mixed Nuts
Going Overboard
Shakes the Clown
""", ['Name a movie starring Adam Sandler'], TV_)
simple('chinese', """
Fried rice
Lo mein
General Tso's chicken|general tso|general tsos
Orange chicken
Egg roll|egg rolls
Sweet and sour chicken|sweet and sour pork|sweet and sour
Dumplings|potstickers|pot stickers
Wonton soup|wontons|wonton
Kung pao chicken|kung pao
Beef and broccoli|broccoli beef|beef
Crab rangoon
Chicken and broccoli|chicken with broccoli
White rice|steamed rice|rice
Sesame chicken
Chow mein
Egg drop soup
Hot and sour soup
Teriyaki chicken|chicken teriyaki|chicken on a stick
Boneless spare ribs|spare ribs|ribs
Shrimp with lobster sauce|shrimp in lobster sauce|shrimp
Hunan chicken|hunan beef
Garlic chicken|chicken with garlic sauce
Mongolian beef
Spring roll|spring rolls
Peking duck|duck
Fortune cookie
Mapo tofu|tofu
Moo shu pork|moo shu
Egg foo young
Cashew chicken
Chicken fried rice
Shrimp fried rice
Pork fried rice
Shumai|siu mai
Honey chicken
Coconut shrimp
Bok choy
Duck sauce
Hot mustard
Soy sauce
Crispy noodles|fried noodles
Hot tea|tea
Roast pork
Roast duck
Pepper steak
Chicken wings|fried chicken wings|wings
Orange beef|crispy beef
String beans|green beans|szechuan green beans|dry fried green beans
Singapore noodles|mei fun|rice noodles|singapore mei fun
Happy Family
Chop suey
Black pepper chicken
Beijing beef
Almond chicken|almond boneless chicken
Fried wontons|wonton
Lemon chicken
Dim sum
Chow fun
Szechuan chicken|szechuan beef
Bourbon chicken
Honey walnut shrimp
Moo goo gai pan
Sweet and sour chicken balls|chicken balls
Lettuce wraps
Scallion pancake|scallion pancakes
Bao|pork bun|bao bun
Soup dumplings|xiao long bao|xlb
Dan dan noodles|dan dan
Chow mein sandwich
Hot pot
Congee|jook
Twice-cooked pork|twice cooked pork|double cooked pork
Salt and pepper shrimp|salt and pepper squid
Eggplant in garlic sauce|yu xiang eggplant|eggplant
Buddha's delight|buddhas delight|mixed vegetables
Sesame balls
Egg tart
Almond cookie
Pu pu platter|pupu platter
Wonton strips
Chinese donuts|sugar donuts|chinese donut|chinese doughnuts
Lion's head meatballs|lions head
Char siu|bbq pork
Brown rice
House special fried rice|young chow fried rice|yangzhou fried rice
Soy sauce chicken
Pan-fried noodles
Cold sesame noodles|sesame noodles
Zha jiang mian|zhajiangmian
Beef with snow peas
Sweet and sour shrimp
Kung pao shrimp
Triple Delight
Seafood Delight
Dragon and Phoenix
Subgum
Home style tofu|bean curd home style
General Tso's tofu|sesame tofu
Walnut shrimp
Shrimp toast
Chicken with Mushrooms
Chicken with mixed vegetables|chicken and vegetables
Pineapple chicken
Mushroom chicken
String bean chicken
SweetFire chicken|sweetfire chicken breast
Pork with garlic sauce|shredded pork with garlic sauce|yu xiang pork
Chinese broccoli|gai lan
Wonton noodle soup
Beef noodle soup
House special soup
Sizzling rice soup
Zongzi
Yat gaw mein|yakamein
Wor wonton soup|wor wonton
Chicken corn soup|chicken and corn soup
Wonton egg drop soup|wonton egg drop mix
Vegetable Soup
Har gow|shrimp dumplings
Pork buns|char siu bao|bbq pork buns|steamed buns
Sticky rice|lo mai gai|lotus leaf rice
Turnip cake|lo bak go
Cheung fun|rice noodle rolls|rice rolls
Chicken feet|phoenix claws
Pineapple Chunks
Sweet and sour sauce
Chili Oil
Mongolian chicken
Szechuan Shrimp
Kung Pao Tofu
Sha cha beef|sa cha beef
Cumin lamb|cumin beef
Chongqing chicken|la zi ji|mala chicken
Three cup chicken|san bei ji
Drunken chicken
White cut chicken|hainanese chicken
Crispy duck|crispy aromatic duck
Red braised pork|hong shao rou
Dongpo pork
Steamed fish|whole fish|steamed whole fish
Sweet and sour fish|squirrel fish
Fish with black bean sauce|black bean sauce
Clams in black bean sauce
Lobster Cantonese|lobster with ginger and scallion|ginger scallion lobster
Typhoon Shelter Crab
Roast duck noodle soup
Lanzhou noodles|hand-pulled noodles|lamian
Biang biang noodles
Liangpi|cold skin noodles
Rou jia mo|chinese hamburger
Jianbing
Scallion oil noodles
St. Paul sandwich
Egg fried rice
Pineapple fried rice
Combination fried rice|combo fried rice
Snow pea leaves|pea shoots
Water spinach|ong choy
Garlic Broccoli|broccoli with garlic sauce
Tofu and vegetables|bean curd with vegetables
Salt and Pepper Tofu
Vegetable dumplings
Pork dumplings
Wontons in chili oil|spicy wontons|red oil wontons
Bang bang chicken
Smashed Cucumber|cucumber salad
Fried chicken|fried half chicken|chinese fried chicken
Fried Scallops
Fried shrimp|jumbo shrimp|fried jumbo shrimp
Fried crab sticks|crab sticks
Fried fish|fried whiting
Teriyaki beef|beef teriyaki|beef on a stick
Chicken fingers|chinese chicken fingers
Ginger beef
Honey Garlic Wings|honey garlic chicken|honey garlic ribs
Chinese chicken salad
Moo Shu Chicken|moo shu vegetables
War su gai
Springfield cashew chicken
""", ['Name a dish from a Chinese takeout menu'], FOOD)
simple('clothingitem', """
Shirt|t-shirt|tee
Pants
Socks
Shoes|sneakers
Hat|cap
Jacket
Dress
Shorts
Jeans
Sweater
Underwear|boxers|briefs
Coat
Skirt
Scarf
Gloves
Belt
Tie|necktie
Hoodie|sweatshirt
Boots
Sandals|flip-flops|flip flops
Suit
Blazer
Vest
Bra
Leggings
Pajamas|pjs
Robe|bathrobe
Swimsuit|bathing suit|trunks|bikini
Tank top
Cardigan
Overalls
Romper
Jumpsuit
Mittens
Beanie
Tuxedo
Blouse
Polo
Sweatpants|joggers
Heels|high heels
Yoga pants
Swim trunks
Button-down shirt|button down|dress shirt|button up
Khakis|chinos|slacks|dress pants
Jersey
Windbreaker
Parka|puffer|puffer jacket|winter coat
Fleece|quarter zip|pullover
Baseball cap|ball cap
Slippers
Raincoat
Poncho
Bow tie
Suspenders
Kilt
Turtleneck
Crop top
Tights|pantyhose|stockings|nylons
Capris
Cargo shorts|cargo pants
Sundress
Gown|ball gown|evening gown
Onesie
Nightgown
Camisole|cami
Undershirt
Long johns|thermal underwear|thermals
Scrubs
Uniform
Apron
Earmuffs
Bandana
Visor
Cover-up|sarong|coverup
Bodysuit
Skort
Leather jacket
Denim jacket|jean jacket
Trench coat
Peacoat|pea coat
Bomber jacket|bomber
Letterman jacket|varsity jacket
Sport coat|sports coat
Tracksuit|track suit|track pants
Leotard
Tutu
Wetsuit
Snow pants|ski pants|snowsuit
Rain boots|galoshes
Loafers
Clogs|crocs
Jorts
Sweater vest
Bell-bottoms|bell bottoms
Henley
Flannel
Overcoat|topcoat
Tunic
Shawl|wrap
Cape|cloak
Kimono
Sari|saree
Toga
Caftan|kaftan
Lederhosen
Cummerbund
Corset
Shapewear|spanx
Jeggings
Muumuu
Chaps
Ascot|cravat
Culottes
Petticoat
Bloomers
Shrug|bolero
Anorak
Dashiki
Hijab
Yarmulke|kippah
Spats
Pinafore
Serape
Hanbok
Cheongsam|qipao
Dirndl
Kurta
Salwar kameez|shalwar kameez
Lehenga
Sherwani
Abaya
Burqa|burka
Thobe|thawb|dishdasha
Keffiyeh
Turban
Slip
Negligee|nightie
Lingerie
Girdle
Garter|garter belt
Thong|g-string
Boxer briefs
Bib
Smock
Lab coat
Coveralls|boiler suit
Rash guard
Board shorts|boardshorts
Speedo
Unitard
Singlet
Gi|karate gi
Gauchos
Palazzo pants
Corduroys|cords
Skinny jeans
Mom jeans
Bermuda shorts|bermudas
Hot pants|short shorts|daisy dukes
Miniskirt|mini skirt
Maxi dress|maxi skirt
Pencil skirt
Poodle skirt
Cocktail dress
Wedding dress|wedding gown
Little black dress|lbd
Wrap Dress
Halter top|halter
Tube top
Peasant top|peasant blouse
Raglan|baseball tee
Long-sleeve shirt|long sleeve
Muscle shirt|sleeveless shirt
Hawaiian shirt|aloha shirt
Guayabera
Bowling shirt
Rugby shirt
Thermal
Twinset
Ruana
Duster
Housecoat|housedress
Smoking jacket
Dinner jacket
Morning coat|tailcoat|tails
Frock coat
Bolo tie
Pocket square|handkerchief|hanky
Cufflinks
Headband
Sweatband|wristband
Veil
Hood
Balaclava|ski mask
Neck gaiter|gaiter
Leg warmers
Gaiters
Knee socks|knee-highs|knee highs
Ankle socks|no-show socks
Crew socks
Tube socks
Toe socks
Compression socks
Slipper socks
Flats|ballet flats
Moccasins
Snow boots
Cowboy boots
Ski jacket
Rain pants
Waders
Hunting vest|camo
Safety Vest|high-vis vest
Face Mask
Maternity clothes|maternity pants
Nursing bra
Sports bra
Bralette
Training Bra
Jockstrap|jock strap|athletic supporter|cup
Compression shorts|bike shorts|spandex
Basketball shorts|gym shorts|athletic shorts
Members Only jacket
Shacket
Chore coat
Duffle coat|duffel coat
Car coat
Mackintosh|mac
Barn jacket|field jacket
Safari jacket
Nehru jacket
Mao suit
Zoot suit
Leisure suit
Pantsuit
Three-piece suit
Seersucker|seersucker suit
Morning suit
Graduation gown|cap and gown
Judge's Robe|robes
Cassock
Habit|nun's habit
Clerical Collar
Tallit|prayer shawl
Bustle
Bodice
Chemise
Pantaloons
Breeches|knickers|knickerbockers|plus fours
Doublet
Codpiece
Jerkin
Tabard
Loincloth
Grass skirt
Footie pajamas|footed pajamas|footies
Nightshirt
Nightcap
Bed Jacket
Union suit
Ugly Christmas sweater|christmas sweater
""", ['Name an item of clothing'], MIX)
simple('appleprod', """
iPhone
iPad
MacBook|macbook pro|macbook air
Apple Watch|watch
AirPods|airpods pro
iPod
iMac
Apple TV
Mac mini
HomePod
AirTag|airtags
Vision Pro|apple vision pro
Apple Pencil
Mac Pro
Magic Mouse
Magic Keyboard
iPod Touch
iPhone case|case|phone case|silicone case|ipad case|smart cover
iPad Pro
iPad mini
iPad Air
Apple Watch Ultra
iOS
Siri
iTunes
Apple Music
iCloud
Apple Pay
App Store
Safari
FaceTime
iMessage
iPhone charger (Lightning cable)|charger|lightning cable|iphone charger
Beats headphones|beats
iPod Nano
iPod Shuffle
Mac Studio
AirPods Max
Apple II|apple 2
Macintosh|mac
Newton
iBook
PowerBook
Lisa
Studio Display
EarPods
MagSafe charger|magsafe
macOS|mac os
Apple Arcade
Apple Fitness+|apple fitness
Apple News
Apple Maps
Apple Card
CarPlay
Find My
GarageBand
iMovie
Final Cut Pro|final cut
Logic Pro
Keynote
Pages
Numbers
Xcode
Apple Intelligence
Magic Trackpad
Pro Display XDR
Cinema Display|apple cinema display
AirPort|airport express|airport extreme
Time Capsule
iPod Classic
iPod mini
iPod Hi-Fi|ipod hifi
eMac
iMac Pro
Power Mac|power macintosh
Apple I|apple 1
Apple III|apple 3
Polishing Cloth|apple polishing cloth
iPhone Air
Apple Wallet
iPadOS
watchOS
Apple silicon (M-series chips)|m1 chip|apple silicon|m1|silicon
QuickTake
Pippin
""", ['Name a product made by Apple'], MIX)
simple('looney', """
Bugs Bunny|bugs
Daffy Duck|daffy
Porky Pig|porky
Tweety|tweety bird
Sylvester
Elmer Fudd|elmer
Wile E. Coyote|wile e coyote|coyote
Road Runner|roadrunner
Taz|tasmanian devil
Yosemite Sam
Foghorn Leghorn
Marvin the Martian|marvin
Speedy Gonzales|speedy
Pepe Le Pew|pepe
Lola Bunny|lola
Granny
Mac and Tosh|mac|tosh
Sylvester Jr.|sylvester junior
Barnyard Dawg
Petunia Pig|petunia
Rocky and Mugsy|rocky|mugsy
Ralph Wolf
Hector the Bulldog|hector
Hippety Hopper
The Monstars|monstars
Slowpoke Rodriguez|slowpoke
Miss Prissy|prissy
Beaky Buzzard|beaky
Cecil Turtle|cecil
The Three Bears|three bears
Hugo the Abominable Snowman|abominable snowman|hugo
K-9|k9
Michigan J. Frog|michigan j frog
Gossamer
Henery Hawk
Penelope Pussycat|penelope
Sam Sheepdog|sam the sheepdog
Witch Hazel
Charlie Dog
Hubie and Bertie|hubie|bertie
Marc Antony and Pussyfoot|pussyfoot|marc antony
Claude Cat
Egghead Jr.|egghead
Spike and Chester
Count Blood Count
Nasty Canasta
Blacque Jacque Shellacque
The Crusher|crusher
Pete Puma
Playboy Penguin
Melissa Duck
Colonel Shuffle
Gabby Goat
Cool Cat
Merlin the Magic Mouse|merlin
Tina Russo
Squeaks the Squirrel|squeaks
Instant Martians
Mr. Swackhammer|swackhammer
Goopy Geer
Foxy
Bosko
""", ['Name a Looney Tunes character'], TV_)
simple('nut', "Peanut|peanuts|butter|peanut butter|monkey nut|groundnut|goober|goobers|ground nut\nAlmond|almonds\nCashew|cashews\nWalnut|walnuts\nPecan|pecans\nPistachio|pistachios\nHazelnut|hazelnuts|filbert\nMacadamia|macadamia nut|queensland nut\nBrazil nut\nChestnut\nPine nut|pine nuts|pinon|pignoli|pinyon\nWater chestnut\nNutmeg\nCorn nut|corn nuts\nBlack walnut\nAcorn\nLock nut|locknut|lock-nut|cap nut|square nut|t-nut|t nut|coupling nut|flange nut|jam nut\nMixed nuts|honey roasted nuts|honey roasted|trail mix nuts|cocktail nuts\nDoughnut|donut|do-nut\nGrape-Nuts|grape nuts|grape nut\nConker|conkers\nBuckeye|horse chestnut\nLug nut\nWing nut\nHex nut\nPalm nut\nCoconut\nHickory nut\nBeechnut\nKola nut\nTiger nut|chufa\nMarcona almond\nButternut\nCandlenut|kukui nut|kukui\nGinkgo nut\nBaru nut\nPili nut\nSacha inchi\nBetel nut|areca nut\nShea nut\nSoy nut\nLychee nut\nBunya nut\nMalabar chestnut\nChinquapin\nCobnut|cob nut|kentish cob\nHeartnut\nMongongo nut|mongongo\nParadise nut|sapucaia\nKaruka\nYeheb nut|yeheb\nBambara groundnut|bambara\nBreadnut|maya nut|ramon nut\nHican\nBitternut|bitternut hickory\nMockernut\nNangai nut|canarium nut\nOkari nut\nSouari nut\nGabon nut|coula\nRed walnut\nCedar nut|siberian pine nut\nSpanish peanut\nVirginia peanut\nValencia peanut\nBitter Almond\nJapanese Walnut\nOyster Nut\nPequi\nChilean hazelnut|gevuina\nIvory Nut|tagua nut|tagua\nSweet Chestnut|spanish chestnut\nAmerican chestnut\nChinese chestnut\nArgan nut|argan\nKluwak|keluak|pangium\nTropical Almond|indian almond|sea almond\nChironji|charoli\nOgbono|dika nut|african mango nut\nCoquito Nut|coquito|chilean wine palm nut\nBabassu|babassu nut", ['Name a kind of nut'], FOOD)
simple('bondbat', """
Daniel Craig|craig
Christian Bale|bale
Sean Connery|connery
Ben Affleck|affleck
Michael Keaton|keaton
Robert Pattinson|pattinson
Pierce Brosnan|brosnan
George Clooney|clooney
Roger Moore
Val Kilmer|kilmer
Adam West
Timothy Dalton|dalton
George Lazenby|lazenby
""", ['Name an actor who has played James Bond or Batman in a movie'], TV_)

# ── Sixteen new kinds of Closest question, each used once ──
GC = numlist('gamecount', """
Deck of cards|playing cards|cards|poker;52
Chess|chess pieces;32
Monopoly|monopoly board;40
Scrabble|scrabble tiles;100
Uno|uno cards;108
Dominoes|domino;28
Checkers;24
Jenga;54
Connect Four|connect 4;42
Risk;42
Bingo|bingo balls;75
Mahjong;144
Tarot|tarot cards;78
Backgammon;30
Clue|clue cards;21
Catan|settlers of catan;19
Roulette|roulette wheel;38
Bowling|bowling pins;10
Pool|billiards;16
Golf|golf course;18
Tic-tac-toe|tic tac toe;9
Sudoku;81
Yahtzee;5
Darts|dartboard;20
Twister;24
Battleship;5
Rubik's Cube|rubiks cube;54
""", POP)
closest('Name a game with a number of pieces, cards, tiles or spaces closest to 50', POP, 'k-gamecount', 'gamecount', 50, '50', GC, lambda v: f'{int(v)}', 'ratio', 6)
BS = numlist('bandsize', """
The Beatles|beatles;4
BTS;7
One Direction|1d;5
NSYNC|n sync;5
Backstreet Boys;5
Spice Girls;5
Destiny's Child|destinys child;3
Queen;4
Nirvana;3
U2;4
Led Zeppelin;4
Jonas Brothers;3
TLC;3
The Jackson 5|jackson 5|jackson five;5
ABBA;4
Bee Gees;3
Simon & Garfunkel|simon and garfunkel;2
Daft Punk;2
OutKast;2
Twenty One Pilots|21 pilots;2
The White Stripes|white stripes;2
Hall & Oates|hall and oates;2
Blackpink;4
Hanson;3
Wu-Tang Clan|wu tang clan|wu tang;9
Slipknot;9
Kiss;4
Coldplay;4
Metallica;4
Green Day;3
Blink-182|blink 182;3
Migos;3
Beastie Boys;3
Salt-N-Pepa|salt n pepa;3
Run-DMC|run dmc;3
Pentatonix;5
Boyz II Men|boyz 2 men;4
New Kids on the Block|nkotb;5
Fifth Harmony;5
The Supremes|supremes;3
ZZ Top;3
Rush;3
The Police|police;3
The Doors|doors;4
Ramones|the ramones;4
Red Hot Chili Peppers|chili peppers;4
The Chicks|dixie chicks;3
Rascal Flatts;3
Florida Georgia Line;2
Brooks & Dunn|brooks and dunn;2
The Black Keys|black keys;2
S Club 7;7
Earth, Wind & Fire|earth wind and fire;9
Lynyrd Skynyrd;7
""", MUS)
closest('Name a famous band or group with closest to 7 members (classic lineup)', MUS, 'k-bandsize', 'bandsize', 7, '7 members', BS, lambda v: f'{int(v)} members', 'abs', 6)
SL = numlist('seasonlen', """
NFL|football;17
NBA|basketball;82
MLB|baseball;162
NHL|hockey;84
MLS|major league soccer;34
WNBA;44
Premier League|epl|english premier league;38
College football|ncaa football;12
NASCAR|nascar cup series;36
Formula 1|f1|formula one;24
CFL;18
La Liga;38
Bundesliga;34
Serie A;38
NWSL;26
IndyCar;17
UFL;10
""", SP)
closest('Name a pro league or series whose regular season has closest to 45 games or races per team', SP, 'k-seasonlen', 'seasonlen', 45, '45', SL, lambda v: f'{int(v)} a season', 'ratio', 5)
import geonamescache as _g
_cities = [v for v in _g.GeonamesCache().get_cities().values() if v['countrycode'] == 'US']
def _geo(name):
    nm = {'New York': 'New York City', 'Washington, D.C.': 'Washington'}.get(name, name)
    c = max((v for v in _cities if v['name'] == nm), key=lambda v: v['population'])
    return c['latitude'], c['longitude']
RV = DS['rvacity']; _ll = {i: _geo(e['d']) for i, e in enumerate(RV)}
closest('Name a major US city that sits closest to 40 degrees north latitude', GEO, 'k-citylat', 'rvacity', 40, '40° N', {i: [v[0]] for i, v in _ll.items()},
        lambda v: f'{v:.1f}° N', 'abs', 12)
closest('Name a major US city that sits closest to 100 degrees west longitude', GEO, 'k-citylon', 'rvacity', 100, '100° W', {i: [-v[1]] for i, v in _ll.items()},
        lambda v: f'{v:.1f}° W', 'abs', 25)
AC = numlist('areacode', """
New York|nyc|new york city|manhattan;212
Los Angeles|la;213
Chicago;312
Miami;305
Atlanta;404
Washington, D.C.|washington|dc|washington dc;202
San Francisco|sf;415
Boston;617
Houston;713
Dallas;214
Las Vegas|vegas;702
Philadelphia|philly;215
Seattle;206
Denver;303
Phoenix;602
New Orleans;504
Nashville;615
Richmond;804
Detroit;313
Cleveland;216
Pittsburgh;412
Baltimore;410
Charlotte;704
Austin;512
San Antonio;210
San Diego;619
Portland;503
Memphis;901
Honolulu|hawaii;808
Anchorage|alaska;907
St. Louis|saint louis;314
Kansas City;816
Minneapolis;612
Milwaukee;414
Indianapolis|indy;317
Columbus;614
Cincinnati;513
Louisville;502
Oklahoma City|okc;405
Albuquerque;505
Jacksonville;904
Orlando;407
Tampa;813
Raleigh;919
Virginia Beach|norfolk;757
Salt Lake City;801
Sacramento;916
Tucson;520
Buffalo;716
Omaha;402
Tulsa;918
El Paso;915
Fort Worth;817
San Jose;408
Oakland;510
""", GEO)
closest("Name a big US city whose original area code is closest to 500", GEO, 'k-areacode', 'areacode', 500, '500', AC, lambda v: f'({int(v)})', 'abs', 300)
closest('Name the planet with closest to 20 known moons', SCI, 'k-planet-moons', 'planet', 20, '20 moons',
        {PL[k]: [v] for k, v in {'Mercury': 0, 'Venus': 0, 'Earth': 1, 'Mars': 2, 'Jupiter': 95, 'Saturn': 274, 'Uranus': 28, 'Neptune': 16}.items()},
        lambda v: f'{int(v)} moon' + ('' if v == 1 else 's'), 'abs', 30)
SD = numlist('sides', """
Triangle;3
Square;4
Rectangle;4
Pentagon;5
Hexagon;6
Octagon;8
Heptagon|septagon;7
Nonagon;9
Decagon;10
Rhombus|diamond;4
Trapezoid;4
Parallelogram;4
Kite;4
Dodecagon;12
Hendecagon|undecagon;11
Star|five-pointed star;10
Circle;0
Oval|ellipse;0
Semicircle;2
Crescent;2
""", SCI)
closest('Name a flat shape with closest to 7 sides', SCI, 'k-sides', 'sides', 7, '7 sides', SD, lambda v: f'{int(v)} sides', 'abs', 8)
GL = numlist('gamelen', """
Football|nfl|college football;60
Basketball|nba;48
Soccer;90
Hockey|ice hockey|nhl;60
College basketball|ncaa basketball|wnba;40
Rugby;80
Lacrosse;60
Water polo;32
Handball|team handball;60
Field hockey;60
Australian rules football|aussie rules;80
Netball;60
Boxing|boxing title fight;36
MMA|ufc|ufc title fight;25
Futsal;40
High school football;48
High school basketball;32
""", SP)
closest('Name a sport whose regulation game clock is closest to 45 minutes', SP, 'k-gamelen', 'gamelen', 45, '45 minutes', GL, lambda v: f'{int(v)} min', 'abs', 30)
UL = numlist('unitlen', """
Mile|miles;5280
Foot|feet;1
Yard|yards;3
Inch|inches;0.08333
Meter|meters|metre;3.281
Kilometer|kilometers|km;3281
Centimeter|centimeters|cm;0.03281
Millimeter|mm;0.003281
Nautical mile;6076
Furlong;660
Fathom;6
League;15840
Chain;66
Rod;16.5
Cubit;1.5
Hand;0.3333
Light-year|light year;31000000000000000
""", SCI)
def fmt_ft(v): return f'{v:,.0f} ft' if v >= 10 else f'{v:g} ft'
closest('Name a unit of length closest to 1,000 feet', SCI, 'k-unitlen', 'unitlen', 1000, '1,000 feet', UL, fmt_ft, 'ratio', 50)
STR = numlist('strings', """
Guitar|acoustic guitar|electric guitar;6
Violin|fiddle;4
Bass|bass guitar;4
Cello;4
Ukulele|uke;4
Banjo;5
Harp;47
Mandolin;8
Viola;4
Double bass|upright bass;4
Twelve-string guitar|12 string guitar|12-string;12
Piano;230
Balalaika;3
Erhu;2
Koto;13
Pedal steel guitar|pedal steel|steel guitar;10
""", MUS)
closest('Name a string instrument with closest to 5 strings', MUS, 'k-strings', 'strings', 5, '5 strings', STR, lambda v: ('about ' if v > 100 else '') + f'{int(v)} strings', 'abs', 10)
MX = numlist('maxscore', """
Bowling;300
SAT;1600
ACT;36
Credit score|fico;850
Blackjack|21;21
Gymnastics|perfect 10;10
Darts;180
NFL passer rating|passer rating|quarterback rating|qb rating;158.3
LSAT;180
MCAT;528
GRE;340
AP exam|ap test|ap;5
GPA;4
Snooker;147
Cribbage|cribbage hand;29
Diving;10
TOEFL;120
QBR;100
Skee-Ball|skeeball;100
Yahtzee;50
""", MIX)
closest('Name a test or game where the highest possible score is closest to 200', MIX, 'k-maxscore', 'maxscore', 200, '200', MX, lambda v: f'max {v:g}', 'ratio', 6)
AN = numlist('anniv', """
Gold|golden;50
Silver;25
Diamond;60
Paper;1
Ruby;40
Pearl;30
China;20
Crystal;15
Wood|wooden;5
Tin|aluminum;10
Cotton;2
Leather;3
Sapphire;45
Emerald;55
Coral|jade;35
Bronze;8
Copper|wool;7
Iron;6
Pottery;9
Steel;11
Silk|linen;12
Lace;13
Ivory;14
""", MIX)
closest('Name the traditional wedding anniversary gift for the year closest to the 28th', MIX, 'k-anniv', 'anniv', 28, '28th', AN, lambda v: f'year {int(v)}', 'abs', 30)
ZI = _idx('zodiac')
ZD = {'Aries': (3, 21), 'Taurus': (4, 20), 'Gemini': (5, 21), 'Cancer': (6, 21), 'Leo': (7, 23), 'Virgo': (8, 23), 'Libra': (9, 23), 'Scorpio': (10, 23),
      'Sagittarius': (11, 22), 'Capricorn': (12, 22), 'Aquarius': (1, 20), 'Pisces': (2, 19)}
closest('Name the zodiac sign whose season starts closest to the Fourth of July', MIX, 'k-zodiacdate', 'zodiac', doy(7, 4), 'July 4',
        {ZI[k]: [doy(*v)] for k, v in ZD.items()}, lambda v: 'starts ' + fmt_doy(v), 'abs', 100)
_alpha = sorted(s_['name'] for s_ in states)
closest('Name the US state that comes closest to 25th in alphabetical order', ST, 'k-alpha-state', 'state', 25, '25th',
        {i: [_alpha.index(s_['name']) + 1] for i, s_ in enumerate(states)}, lambda v: f'No. {int(v)}', 'abs', 15)

# Hand-built rounds: every topic and every kind of question appears once.
NEW_ROUNDS = {'r': [
    ['Name one of the original 151 Pokemon', 'Name a grocery store chain', 'Name a position on a football team', 'Name a mythical creature',
     'Name a kind of cookie', 'Name a rapper', 'Name a piece of furniture', 'Name a river'],
    ['Name a character from Game of Thrones', 'Name a Mexican food', 'Name a sport in the Winter Olympics', 'Name a font',
     "Name an animal you'd see at a zoo", 'Name a movie starring Tom Hanks (voice roles count)', 'Name a school supply', 'Name an island'],
    ['Name a character from the Super Mario games', 'Name a brand of chips or crunchy snacks', 'Name a country music artist', 'Name a type of weather',
     'Name a car model (the model, not the brand)', 'Name a reality TV show', 'Name a unit of measurement', 'Name a famous lake'],
    ['Name a character from Stranger Things', 'Name a Thanksgiving food', 'Name a rock band', 'Name a shape',
     'Name a breed or type of cat', 'Name a toy or gadget that was big in the 1990s', 'Name a programming language', 'Name a DC Comics hero'],
    ['Name a character from Seinfeld', 'Name a coffee drink', 'Name a famous composer', 'Name a kitchen utensil or hand tool (nothing you plug in)',
     'Name a store or stand you would find in a shopping mall', 'Name a TV game show', 'Name a famous horror movie villain or monster', 'Name a famous painter'],
    ['Name a character from Parks and Recreation', 'Name a movie starring Adam Sandler', 'Name a dish from a Chinese takeout menu', 'Name an item of clothing',
     'Name a product made by Apple', 'Name a Looney Tunes character', 'Name a kind of nut', 'Name an actor who has played James Bond or Batman in a movie'],
], 'c': [
    ['Name a game with a number of pieces, cards, tiles or spaces closest to 50', 'Name a famous band or group with closest to 7 members (classic lineup)',
     'Name a pro league or series whose regular season has closest to 45 games or races per team', 'Name a major US city that sits closest to 40 degrees north latitude',
     'Name the original Pokemon whose Pokedex number is closest to 100', "Name a big US city whose original area code is closest to 500",
     'Name the planet with closest to 20 known moons', 'Name a flat shape with closest to 7 sides'],
    ['Name a sport whose regulation game clock is closest to 45 minutes', 'Name a unit of length closest to 1,000 feet', 'Name a string instrument with closest to 5 strings',
     'Name a test or game where the highest possible score is closest to 200', 'Name the traditional wedding anniversary gift for the year closest to the 28th',
     'Name the zodiac sign whose season starts closest to the Fourth of July', 'Name the US state that comes closest to 25th in alphabetical order',
     'Name a major US city that sits closest to 100 degrees west longitude'],
]}
