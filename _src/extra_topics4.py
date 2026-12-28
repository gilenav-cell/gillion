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
Food 4 Less|food for less
Pick 'n Save|pick n save
Mariano's|marianos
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
City Market
Star Market
D'Agostino|dagostino
Associated
Food Emporium
Nob Hill
Save Mart
FoodMaxx|food maxx
Andronico's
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
Brownie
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
Drop bear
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
Siren Head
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
Lorna Doone
Linzer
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
Cuccidati
Polvorones
Kourabiedes
Kichel
Lebkuchen
Zimtsterne
Vanillekipferl
Krumkake
Rosettes|rosette
Sandbakkels
Kolaczki|kolacky
Chrusciki|angel wings
Benne wafers
Moravian cookies|moravian spice
Hermits|hermit
Haystacks
Cranberry orange|cranberry white chocolate
Grasshopper
Lemon-ups
Palmier|elephant ear
Langue de chat|cat's tongue
Sablé|sable
Speculoos|speculaas
Pepparkakor
Fattigmann
Biscochitos|bizcochitos
Galletas Marías|maria cookies|marie biscuit
Grandma's cookies|grandmas
Moon Pie|moonpie
Pinwheels
Double Stuf Oreo|double stuf|double stuffed oreo
SnackWell's|snackwells|devil's food cookie cakes
Tate's|tates
Peanut Butter Cup Cookie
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
Drake
Jay-Z|jay z|jayz
Kanye West|kanye|ye
Kendrick Lamar|kendrick
Snoop Dogg|snoop
Tupac|2pac|tupac shakur
The Notorious B.I.G.|biggie|notorious big|biggie smalls
Lil Wayne
Nicki Minaj|nicki
Cardi B
50 Cent|fifty cent
Dr. Dre|dre
Travis Scott
J. Cole|j cole
Nas
Ice Cube
Post Malone
Megan Thee Stallion|megan
Future
DMX
Ludacris
Missy Elliott|missy
Nelly
Busta Rhymes
LL Cool J
Wiz Khalifa
Kid Cudi
Tyler, the Creator|tyler the creator
A$AP Rocky|asap rocky
21 Savage
Lil Baby
Pitbull
Will Smith|fresh prince
Queen Latifah
Macklemore
Mac Miller
Chance the Rapper|chance
Big Sean
Rick Ross
2 Chainz|two chainz
Juice WRLD|juice world
Doja Cat
Lil Nas X
Jack Harlow
Eazy-E|eazy e
Diddy|puff daddy|p diddy
Coolio
Bad Bunny
Machine Gun Kelly|mgk
Pop Smoke
DaBaby|da baby
XXXTentacion
Playboi Carti|carti
Fetty Wap
Warren G
Master P
Lupe Fiasco
B.o.B|bob
Iggy Azalea
Ice Spice
Lil Yachty
Bow Wow|lil bow wow
Sir Mix-a-Lot|sir mix a lot
Xzibit
The Game|game
Nipsey Hussle|nipsey
French Montana
Young Jeezy|jeezy
Waka Flocka Flame|waka flocka
Chief Keef
Lil Durk
Kodak Black
NBA YoungBoy|youngboy
GloRilla
Sexyy Red
Doechii
Gunna
Wale
Fat Joe
Rakim
Flavor Flav
Method Man
Flo Rida
Ja Rule
Lauryn Hill
Ice-T|ice t
Vanilla Ice
MC Hammer|hammer
T.I.|ti
Andre 3000
Lil Uzi Vert
Gucci Mane
Young Thug
Meek Mill
Lil Jon
Soulja Boy
Pusha T
Logic
Quavo
Offset
Lil Kim
Eve
Common
Mos Def
Childish Gambino|donald glover
Tyga
Roddy Ricch
Polo G
Lil Peep
6ix9ine|tekashi
G-Eazy|g eazy
Russ
NF
Yelawolf
Tech N9ne|tech nine
Twista
Big Pun
Fabolous
Jadakiss
Cam'ron|camron
Juelz Santana
Jim Jones
Lloyd Banks
Yung Joc
Chamillionaire
Paul Wall
Mike Jones
Bun B
Pimp C
Scarface
Mystikal
Juvenile
Birdman
Trina
KRS-One|krs one
Chuck D
Rev Run
Slick Rick
Big Daddy Kane
Kool Moe Dee
Grandmaster Flash
Kurtis Blow
Biz Markie
Tone Loc
Nate Dogg
E-40|e 40
Too Short
Mac Dre
YG
ScHoolboy Q|schoolboy q
Vince Staples
Earl Sweatshirt
Denzel Curry
JID
Joey Badass|joey bada$$
A$AP Ferg|asap ferg
Desiigner
Swae Lee
Takeoff
Trippie Redd
Lil Tecca
Lil Pump
Lil Dicky
Saweetie
Latto
Rico Nasty
Azealia Banks
Remy Ma
Foxy Brown
Da Brat
MC Lyte
Central Cee
Stormzy
Skepta
Daddy Yankee
Yeat
Don Toliver
Baby Keem
Tierra Whack
Rapsody
Killer Mike
El-P|el p
MF DOOM|doom
Ghostface Killah|ghostface
Raekwon
RZA
GZA
Ol' Dirty Bastard|odb|ol dirty bastard
Redman
Q-Tip|q tip
Phife Dawg
Talib Kweli
Black Thought
Lil Romeo|romeo
Young MC
Skee-Lo|skee lo
Chingy
Plies
Kevin Gates
Boosie|lil boosie|boosie badazz
Moneybagg Yo
Yo Gotti
Juicy J
Project Pat
G Herbo
King Von
Kid Ink
A Boogie wit da Hoodie|a boogie
Lil Tjay
Fivio Foreign
Sheck Wes
Blueface
Hopsin
MC Ren
Melle Mel
Afrika Bambaataa|bambaataa
The Sugarhill Gang|sugarhill gang
Run-DMC|run dmc
Eric B. & Rakim|eric b and rakim
Doug E. Fresh|doug e fresh
Kool G Rap
Salt-N-Pepa|salt n pepa
Monie Love
Roxanne Shante|roxanne shanté
Heavy D
Kid 'n Play|kid n play
DJ Jazzy Jeff & the Fresh Prince
Fat Boys
Whodini
UTFO
Beastie Boys|ad-rock|mca|mike d
Public Enemy
EPMD|erick sermon
Inspectah Deck
U-God
Masta Killa
Cappadonna
Wu-Tang Clan|wu tang clan|wu-tang
A Tribe Called Quest|tribe called quest
De La Soul
Jungle Brothers
Leaders of the New School
Black Sheep
Brand Nubian
Grand Puba
Pete Rock
CL Smooth
Gang Starr|guru
DJ Premier|premier
Mobb Deep|prodigy|havoc
Big L
Styles P
Sheek Louch
The LOX|lox
Mase|ma$e
Junior M.A.F.I.A.|junior mafia
Craig Mack
Black Rob
Shyne
Tony Yayo|yayo
Young Buck
G-Unit|g unit
Memphis Bleek|bleek
Beanie Sigel|beans
Freeway
Young Gunz
Do or Die
Crucial Conflict
Bone Thugs-N-Harmony|bone thugs n harmony|bone thugs|krayzie bone|bizzy bone|layzie bone
St. Lunatics|murphy lee
J-Kwon|j kwon
D12|proof
Royce da 5'9"|royce da 59|royce
Obie Trice|obie
Danny Brown
Tee Grizzley|grizzley
Kash Doll
Icewear Vezzo
Babyface Ray
42 Dugg|dugg
Sada Baby
Trick Trick
Insane Clown Posse|icp
Kid Rock
Silkk the Shocker|silkk
C-Murder|c murder
Mia X
B.G.|bg
Turk
Hot Boys
Mannie Fresh
Big Tymers
Curren$y|currensy
Jay Electronica
Webbie
Fredo Bang
Rob49
UGK
Geto Boys|willie d|bushwick bill
Z-Ro|z ro
Slim Thug
Lil' Flip|lil flip
Lil Keke
Big Moe
Fat Pat
DJ Screw|screw
Trae tha Truth|trae
Maxo Kream
Sauce Walka
That Mexican OT|ot
BigXthaPlug|bigxthaplug|big x tha plug
Devin the Dude|devin
The D.o.c.|doc
Dorrough
Yella Beezy
Three 6 Mafia|three six mafia|dj paul
Gangsta Boo
La Chat
8Ball & MJG|8ball and mjg|eightball
Young Dolph|dolph
Key Glock|glock
Blac Youngsta
NLE Choppa|choppa
Pooh Shiesty|shiesty
Big Scarr
Duke Deuce
BlocBoy JB|blocboy
Al Kapone
OutKast|outkast
Big Boi
Goodie Mob|ceelo green|cee lo
OJ da Juiceman|oj da juiceman
Shawty Lo
D4L|fabo
Dem Franchize Boyz
Ying Yang Twins
Pastor Troy
Bone Crusher
Run the Jewels
Jermaine Dupri|jd
Kris Kross
Kilo Ali
Youngbloodz
Trillville
Rich Boy
Young Dro|dro
Migos
Rich Homie Quan|quan
Rae Sremmurd|slim jxmmi
EarthGang|earthgang
6lack
Baby Tate
Kali
Lil Keed
Lil Gotit
Nudy|young nudy
Trouble
K Camp
Rocko
Shop Boyz
Unk|dj unk
Roscoe Dash
Travis Porter
Cash Out|ca$h out
Trinidad James
iLoveMakonnen|ilovemakonnen
OG Maco
Bankroll Fresh
Peewee Longway
Ralo
Hoodrich Pablo Juan
Yung Bans
Destroy Lonely
Ken Carson
Trick Daddy
Ace Hood
DJ Khaled|khaled
Ski Mask the Slump God|ski mask
Smokepurpp
Wifisfuneral
City Girls|jt|yung miami
Luther Campbell|uncle luke|2 live crew
JT Money
Noname
Flo Milli
Coi Leray|coi
Bia
Young M.A|young ma
Cupcakke|cupcakke
Lady of Rage|the lady of rage
Yo-Yo|yo yo
Bahamadia
Jean Grae
Khia
Shawnna
Rah Digga
Charli Baltimore
Angie Martinez
Amil
Lil Mama
Dreezy
Kamaiyah
Tink
Leikeli47
Armani White
MC Eiht|eiht
Compton's Most Wanted|comptons most wanted
DJ Quik|quik
Kurupt
Daz Dillinger|daz
Tha Dogg Pound|dogg pound
Rbx
Ras Kass
Tha Alkaholiks|alkaholiks|tash
Cypress Hill|b-real|b real
House of Pain|everlast
The Pharcyde|pharcyde
Souls of Mischief
Del the Funky Homosapien|del
Hieroglyphics
Digital Underground|shock g|humpty hump
Spice 1
Mac Mall
Keak da Sneak
Mistah F.A.B.|mistah fab
The Jacka
Andre Nickatina|nickatina
San Quinn
Messy Marv
Richie Rich
Luniz|yukmouth
WC|dub c
Mack 10
Westside Connection
King Tee
Above the Law
Kid Frost|frost
Mellow Man Ace
Lighter Shade of Brown
Jurassic 5|chali 2na
Dilated Peoples|evidence
Madlib
Aesop Rock
Atmosphere|slug
Brother Ali
Sage Francis
Murs
Blu
People Under the Stairs
Ty Dolla $ign|ty dolla sign
Ab-Soul|ab soul
Jay Rock
Isaiah Rashad
Reason
Domo Genesis
Hodgy Beats|hodgy
Odd Future|ofwgkta
Anderson .Paak|anderson paak
Dom Kennedy
Casey Veggies
Problem
RJ
Mozzy
03 Greedo
Drakeo the Ruler|drakeo
Shoreline Mafia|ohgeesy
Lil B|the based god|based god
Kreayshawn
Iamsu!|iamsu
Sage the Gemini
Larry June
P-Lo|p lo
Guapdad 4000
Lil Mosey|mosey
Travis Thompson
Bubba Sparxxx|bubba
Nappy Roots
Jelly Roll
Struggle Jennings
Haystak
Upchurch
Colt Ford
Big Smo
Cowboy Troy
Vic Mensa
Saba
Smino
Mick Jenkins
Lil Bibby|bibby
Fredo Santana
Lil Reese
Calboy
Famous Dex
Rhymefest
Freddie Gibbs|gibbs
Kids See Ghosts
Shy Glizzy|glizzy
Goldlink
IDK|idk
Cordae|ybn cordae
YBN Nahmir|nahmir
No Malice|malice
Clipse
Timbaland
Magoo
Pharrell|pharrell williams
N.E.R.D.|nerd
Skillz|mad skillz
Nickelus F
Fam-Lay
DRAM|d.r.a.m.
Sheff G
Sleepy Hallow
Bobby Shmurda|shmurda
Rowdy Rebel
Capital Steez|steez
Flatbush Zombies|meechy darko
The Underachievers
A$AP Mob|asap mob
Max B
Chinx
Dave East
Troy Ave
Action Bronson|bronson
Westside Gunn
Conway the Machine|conway
Benny the Butcher|benny
Griselda
Roc Marciano
Ka
billy woods
Mach-Hommy
Your Old Droog
Skyzoo
Joell Ortiz
Joe Budden|budden
Slaughterhouse|crooked i|kxng crooked
Papoose
Saigon
Uncle Murda
Maino
Red Cafe
Vado
Smoke DZA
Peedi Crakk
Cassidy
Schoolly D
The Roots|roots|questlove
State Property
PnB Rock|pnb rock
Kur
Asher Roth
Tory Lanez|tory
Nav
Belly
Kardinal Offishall|kardinal
Maestro Fresh Wes
k-os|k os
Shad
Classified
Swollen Members
bbno$|bbno$|baby no money
Killy
Pressa
Smiley
Dizzee Rascal|dizzee
Wiley
Kano
Giggs
Dave|santan dave
AJ Tracey
Headie One
Aitch
Little Simz|simz
Slowthai|slowthai
Tinie Tempah|tinie
Tinchy Stryder
Chip|chipmunk
Wretch 32
Professor Green
The Streets|mike skinner
Roots Manuva
Loyle Carner
Digga D
Unknown T
Russ Millions
Tion Wayne
ArrDee|arrdee
Bugzy Malone
JME|jme
Ghetts
Lethal Bizzle|bizzle
M.I.A.|mia
Lady Leshurr
Stefflon Don
Ms Banks
The Kid Laroi|kid laroi
Hilltop Hoods
Bliss n Eso
Onefour
Residente|calle 13
Anuel AA|anuel
Myke Towers
Eladio Carrion|eladio carrión
Duki
Bizarrap|bzrp
Trueno
Nicki Nicole
C. Tangana|c tangana
MC Solaar|mc solaar
IAM
NTM|suprême ntm
Booba
PNL
Nekfeu
Orelsan
Die Antwoord
Nasty C
Cassper Nyovest
AKA
Sarkodie
M.I Abaga
Olamide
Phyno
Falz
Sho Madjozi
Khaligraph Jones
RM|rap monster
Suga|agust d
J-Hope|j hope
G-Dragon|gd
Psy
Jay Park
Zico
CL
Jessi
Epik High|tablo
Dok2
Beenzino
Keith Ape
Rich Brian|rich chigga
Higher Brothers
KOHH|kohh
Awich
Divine
Raftaar
Badshah
Yo Yo Honey Singh|honey singh
Emiway Bantai|emiway
Lil Tracy
Lil Xan
Lil Skies|skies
Iann Dior|iann dior
24kGoldn|24kgoldn
EST Gee|est gee
Cochise
SoFaygo|sofaygo
Nardo Wick
Stunna 4 Vegas
Toosii
Rod Wave
Morray
Lil Loaded
Big Boogie
Finesse2tymes|finesse 2 tymes
Hotboii
Jackboy
Rylo Rodriguez|rylo
NoCap|no cap
Quando Rondo|quando
Yungeen Ace
Foolio
Spinabenz
SpotemGottem|spotemgottem
Luh Tyler
Real Boston Richey
Bossman Dlow|bossman dlow|dlow
Hunxho
Lil Poppa
JayDaYoungan|jaydayoungan
Mo3
Trapboy Freddy
BabyTron|babytron
Veeze
Skilla Baby
Rio da Yung OG|rio da yung og
Peezy
Payroll Giovanni
Doughboyz Cashout
Teejayx6
Lucki
Valee
Comethazine
Ugly God
Bhad Bhabie|danielle bregoli
Matt Ox
Lola Brooke
Scar Lip
Cash Cobain
Kaliii
Monaleo
Anycia
Karrahbooo|karrahbooo
Lady London
Maiya the Don
Lakeyah
Erica Banks
Renni Rucci
Dess Dior
KenTheMan|kentheman
Enchanting
Asian Doll
Cuban Doll
Molly Brazy
Queen Key
Katie Got Bandz
Sasha Go Hard
Chella H
Rocky Badd
Mello Buckzz
Big30|big 30
Lil Double 0
Big Yavo
Sleazyworld Go|sleazyworld go
YTB Fatt
Kyle
Aminé|amine
Bas
Cozz
Lute
Omen
Dreamville
Lecrae
Andy Mineo|mineo
KB|kb
Trip Lee
Tedashii
Hulvey
Flame
Da' T.R.U.T.H.|da truth
Propaganda
Sho Baraka
Dee-1|dee 1
Token
Dax
Tom MacDonald|tom macdonald
Joyner Lucas|joyner
Chris Webby|webby
Futuristic
Hoodie Allen
Mike Stud
Sammy Adams
Cam Meekins
Huey Mack
Watsky
Wax
Dumbfoundead
MC Jin|jin
Traphik|timothy delaghetto
The Lonely Island|lonely island|andy samberg
MC Chris|mc chris
MC Frontalot|frontalot
Mega Ran
Open Mike Eagle
Jpegmafia|peggy
Death Grips|mc ride
clipping.|daveed diggs
Injury Reserve
Brockhampton|kevin abstract
Zack Fox
Tobi Lou
Duckwrth
Topaz Jones
Wiki
Mike
Navy Blue
Medhane
Pink Siifu
Quelle Chris
Elucid
Armand Hammer
Boldy James|boldy
Stove God Cooks
Rome Streetz
Jay Worthy
Ramirez
Pouya
Fat Nick
Bones
Xavier Wulf
Chris Travis
Night Lovell
Ghostemane
Scarlxrd
City Morgue|zillakami|sosmula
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
Nile
Amazon
Colorado
Missouri
Hudson
Thames
Ohio
Rio Grande
Potomac
James
Seine
Danube
Ganges
Yangtze
Columbia
Tennessee
Rhine
Jordan
Congo
Yukon
Snake
Arkansas
Red
Delaware
Mekong
Euphrates
Tigris
Volga
Niger
Zambezi
Yellow|huang he
Indus
St. Lawrence|saint lawrence
Susquehanna
Shenandoah
Rappahannock
Savannah
Chattahoochee
Sacramento
Platte
Cumberland
Brazos
Allegheny
Connecticut
Charles
Tiber
Po
Loire
Elbe
Orinoco
Murray
Mackenzie
Appomattox
York
Chickahominy
Pamunkey
Mattaponi
Rivanna
Roanoke
New River|new
Dan
Elizabeth
Anacostia
Niagara
Schuylkill
Suwannee|swanee
Willamette
Yellowstone
Illinois
Avon
Chicago
Cuyahoga
Wabash
Kentucky
Pecos
Nansemond
Clinch
Holston
Maury
Cowpasture
Patapsco
Patuxent
Monongahela
Kanawha
Greenbrier
Gauley
Cape Fear
Neuse
Yadkin
French Broad
Catawba
Santee
Cooper
Ashley
St. Johns|saint johns
Kissimmee
Apalachicola
Alabama
Tombigbee
Pearl
Yazoo
Sabine
Trinity
Guadalupe
San Antonio
Nueces
Canadian
Cimarron
Kansas|kaw
Republican
Niobrara
Minnesota
Wisconsin
Des Moines
Iowa
Rock
Fox
Detroit
St. Clair
Genesee
Mohawk
East River
Harlem
Housatonic
Merrimack
Kennebec
Penobscot
St. Croix
Green
Gila
Salt
Humboldt
Truckee
American
Russian
Klamath
Rogue
Deschutes
Spokane
Yakima
Skagit
Fraser
Bow
Athabasca
Peace
Saskatchewan
Ottawa
Bighorn
Powder
Madison
Gallatin
Jefferson
Salmon
Clearwater
Boise
Bear
Severn
Clyde
Shannon
Liffey
Rhône|rhone
Garonne
Douro
Tagus
Ebro
Arno
Vistula
Oder
Dnieper
Don
Ural
Ob
Yenisei
Lena
Amur
Brahmaputra
Irrawaddy
Chao Phraya
Han
Yalu
Darling
Limpopo
Orange
Senegal
Paraná|parana
Paraguay
Uruguay
Magdalena
Madeira
Rio Negro
Xingu
The River Styx|styx|river styx
The River Kwai|kwai|river kwai
Rubicon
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
Rosca de reyes
Pan de muerto
Mazapan
Pulparindo
Suadero
Bistec|bistec ranchero
Arrachera
Tampiqueña|carne a la tampiqueña
Discada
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
Salsa roja|red salsa
Salsa macha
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
Carne asada fries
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
Elephant
Giraffe
Tiger
Monkey
Zebra
Gorilla
Bear|grizzly bear|black bear|brown bear
Penguin
Hippo|hippopotamus
Rhino|rhinoceros
Kangaroo
Panda|giant panda
Polar bear
Flamingo
Crocodile
Alligator
Snake
Chimpanzee|chimp
Orangutan
Leopard
Cheetah
Koala
Sloth
Meerkat
Otter
Seal
Sea lion
Peacock
Parrot
Tortoise
Camel
Llama
Ostrich
Wolf
Deer
Elk
Turtle|sea turtle
Frog|poison dart frog
Lizard|gecko|chameleon
Bat|fruit bat
Owl
Eagle|bald eagle
Goat
Shark
Dolphin
Stingray|ray
Cougar|mountain lion|puma
Panther|black panther
Snow leopard
Walrus
Horse|pony|donkey
Red panda
Lemur
Hyena
Warthog
Gazelle
Bison|buffalo
Jaguar
Anteater
Armadillo
Porcupine
Tapir
Okapi
Capybara
Komodo dragon
Iguana
Baboon
Wallaby
Tasmanian devil
Toucan
Emu
Fox
Antelope
Mandrill
Gibbon
Bonobo
Marmoset
Tamarin
Howler monkey
Spider monkey
Capuchin
Lynx|bobcat
Ocelot
Serval
Caracal
Clouded leopard
Sun bear
Sloth bear
Spectacled bear|andean bear
Gila monster
Monitor lizard
Tarantula|spider
Scorpion
Butterfly
Hawk
Vulture|condor
Falcon
Crane
Stork
Pelican
Swan
Heron
Ibis
Spoonbill
Hornbill
Cockatoo
Kookaburra
Cassowary
Rhea
Kiwi
Puffin
Prairie dog
Beaver
Raccoon
Skunk
Badger
Wolverine
Mongoose
Aardvark
Pangolin
Hedgehog
Naked mole-rat|naked mole rat
Bush baby|galago
Aye-aye|aye aye
Fossa
Binturong|bearcat
Coati
Kinkajou
Peccary|javelina
Wild boar|boar
Red river hog
Pygmy hippo
Wildebeest|gnu
Impala
Kudu
Oryx
Eland
Bongo
Addax
Springbok
Dik-dik|dik dik
Water buffalo
Yak
Musk ox
Reindeer|caribou
Bighorn sheep
Mountain goat
Ibex
Alpaca
Guanaco
Przewalski's horse|przewalskis horse|wild horse
Dingo
African wild dog|painted dog|wild dog
Maned wolf
Coyote
Arctic fox
Fennec fox
Wombat
Echidna
Platypus
Tree kangaroo
Quokka
Sugar glider
Manatee
Siamang
Proboscis monkey
Gelada
Colobus
Macaque
Gharial
Caiman
Moose
""", ["Name an animal you'd see at a zoo"], MIX)
simple('hanks', """
Forrest Gump
Cast Away|castaway
Toy Story
Saving Private Ryan
Big
Apollo 13
The Green Mile|green mile
Sleepless in Seattle
You've Got Mail|youve got mail
A League of Their Own|league of their own
The Polar Express|polar express
Catch Me If You Can
Philadelphia
The Terminal|terminal
The Da Vinci Code|da vinci code
Captain Phillips
Sully
Elvis
Splash
Turner & Hooch|turner and hooch
The 'Burbs|the burbs|burbs
That Thing You Do!|that thing you do
Extremely Loud & Incredibly Close|extremely loud and incredibly close
Toy Story 5
Road to Perdition
Bridge of Spies
A Man Called Otto|man called otto
Angels & Demons|angels and demons
Saving Mr. Banks|saving mr banks
The Post
A Beautiful Day in the Neighborhood|beautiful day in the neighborhood
Greyhound
News of the World
Finch
Cloud Atlas
Charlie Wilson's War|charlie wilsons war
The Money Pit|money pit
Joe Versus the Volcano|joe vs the volcano
Bachelor Party
Larry Crowne
Inferno
The Ladykillers|ladykillers
Toy Story 2
Toy Story 3
Toy Story 4
Asteroid City
Here
Dragnet
Pinocchio
The Bonfire of the Vanities|bonfire of the vanities
Punchline
Nothing in Common
Volunteers
The Man with One Red Shoe|man with one red shoe
The Great Buck Howard|great buck howard
A Hologram for the King|hologram for the king
The Circle
Ithaca
Every Time We Say Goodbye
He Knows You're Alone|he knows youre alone
Mazes and Monsters
Radio Flyer
The Phoenician Scheme|phoenician scheme
The Simpsons Movie|simpsons movie
Cars
Elvis Has Left the Building
Borat Subsequent Moviefilm|borat 2
The David S. Pumpkins Halloween Special|david s pumpkins
Toy Story of Terror!|toy story of terror
Toy Story That Time Forgot
Magnificent Desolation: Walking on the Moon 3D|magnificent desolation
Freaky Tales
The Celluloid Closet|celluloid closet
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
Maui
Cuba
Jamaica
Puerto Rico
Manhattan
Long Island
Bahamas
Bermuda
Iceland
Ireland
Oahu
Kauai
Sicily
Bali
Madagascar
Great Britain|britain|england|scotland|wales
Greenland
Fiji
Tahiti
Bora Bora
Santorini
Mykonos
Ibiza
Crete
Guam
Aruba
Barbados
Key West
Nantucket
Martha's Vineyard|marthas vineyard
Hilton Head
Alcatraz
Catalina|santa catalina
Staten Island
Galapagos|galapagos islands
Easter Island
Tasmania
Sri Lanka
Java
Sumatra
Borneo
Taiwan
Singapore
Malta
Cyprus
Sardinia
Corsica
Mallorca|majorca
Capri
Zanzibar
Cayman Islands|grand cayman|caymans
Turks and Caicos|providenciales
Virgin Islands|us virgin islands|usvi|british virgin islands|bvi
St. Thomas|st thomas
St. Martin|sint maarten|st maarten|saint martin
Curacao
Canary Islands|canaries
Florida Keys|the keys|keys
Outer Banks|obx
Coney Island
Rikers Island|rikers
Belle Isle
Padre Island|south padre
Parris Island
Galveston
Sanibel
Marco Island
Tybee Island|tybee
Kiawah
Jekyll Island|jekyll
Block Island
Fire Island
Hatteras
Ocracoke
Tangier Island|tangier
Maldives
Seychelles
St. Lucia|saint lucia
Antigua
Trinidad
Hispaniola
Cozumel
Okinawa
Newfoundland
Vancouver Island
Prince Edward Island|pei
Chincoteague
Assateague
Roanoke Island
Mackinac|mackinac island
Kodiak
Ellis Island
Molokai
Lanai
Phuket
Rhodes
Corfu
Tenerife
Isle of Man
Isle of Wight
Little St. James|little saint james|epstein island
Skye|isle of skye
Orkney
Shetland
Jersey
Guernsey
Faroe Islands|faroes
Svalbard
Gotland
Elba
Ischia
Lampedusa
Naxos
Paros
Zakynthos|zante
Kos
Lesbos
Menorca|minorca
Formentera
Gran Canaria
Lanzarote
Fuerteventura
Madeira
Azores
Cape Verde
Hvar
Gozo
St. Helena|st helena
Ascension
Tristan da Cunha
Falkland Islands|falklands
South Georgia
Tierra del Fuego
Roatan
Ambergris Caye
Isla Mujeres
Holbox
Vieques
Culebra
St. John|st john
St. Croix|st croix
Tortola
Virgin Gorda
Anguilla
St. Barts|saint barthelemy|st barths
St. Kitts|st kitts
Nevis
Montserrat
Guadeloupe
Martinique
Dominica
Grenada
St. Vincent|st vincent
Tobago
Bonaire
Exuma
Eleuthera
Bimini
Niihau
Midway
Wake Island
Saipan
Palau
Tonga
Samoa
American Samoa
Tuvalu
Kiribati
Nauru
Vanuatu
New Caledonia
Solomon Islands
New Guinea|papua new guinea
Moorea
Rarotonga|cook islands
Pitcairn
Norfolk Island
Kangaroo Island
Fraser Island|k gari
Honshu
Hokkaido
Kyushu
Shikoku
Jeju
Hainan
Hong Kong Island|hong kong
Luzon
Mindanao
Cebu
Boracay
Palawan
Sulawesi
Lombok
Komodo
Timor
Langkawi
Penang
Koh Samui|samui
Koh Phi Phi|phi phi
Andaman Islands|andamans
Socotra
Bahrain
Mauritius
Reunion
Comoros
Sao Tome
Sakhalin
Baffin Island|baffin
Ellesmere Island|ellesmere
Victoria Island
Cape Breton
Aleutian Islands|aleutians
Whidbey Island|whidbey
San Juan Islands|san juan island|orcas island
Bainbridge Island|bainbridge
Angel Island|angel
Treasure Island
Coronado
Channel Islands
Captiva
Amelia Island
Anna Maria Island|anna maria
Key Largo
Islamorada
Dry Tortugas
St. Simons Island|st simons
Isle of Palms
Bald Head Island|bald head
Smith Island
Kent Island
Shelter Island
Roosevelt Island
Governors Island
Liberty Island
Mount Desert Island
Put-in-Bay|south bass island|put in bay
Brown's Island|browns island
Mayo Island
Australia
New Zealand
Japan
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
Baked Lay's|baked lays
Hot Cheetos|flamin hot cheetos
Cool Ranch Doritos|cool ranch|ranch|doritos cool ranch
Lay's Stax|stax
Old Dutch
Snyder's|snyders
Rold Gold
Garden of Eatin'|garden of eatin
Golden Flake
Better Made
Grippo's|grippos
Martin's|martins
Middleswarth
Charles Chips
Tom's|toms
Uncle Ray's|uncle rays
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
Wachusett
Humpty Dumpty
Hawaiian Kettle Style|hawaiian chips
Maui Style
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
Pretzels
Popcorn
Cheez Doodles|cheese doodles
Cheese puffs|cheese balls|utz cheese balls
Pork rinds|chicharrones
Tortilla chips
Corn chips
Potato chips
Pita chips
Good's|goods
Hawaiian|hawaiian kettle chips
Wavy Lays|lay's wavy
Cheetos Puffs
Nacho Cheese Doritos|nacho cheese
Doritos Dinamita|dinamita
3d Doritos|doritos 3d
Tostitos Scoops|scoops
Way Better
Have'a|havea corn chips
Donkey|donkey chips
Ruffles Queso
Crujitos
Totis
Turbos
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
Kettle chips|kettle-cooked chips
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
Johnny Cash
Garth Brooks
Taylor Swift
Carrie Underwood
Luke Bryan
Morgan Wallen
George Strait
Tim McGraw
Shania Twain|shania
Kenny Chesney
Blake Shelton
Miranda Lambert
Willie Nelson|willie
Reba McEntire|reba
Luke Combs
Chris Stapleton
Keith Urban
Brad Paisley
Alan Jackson
Toby Keith
Faith Hill
Zach Bryan
Kacey Musgraves
Jason Aldean
Eric Church
Thomas Rhett
Kane Brown
Lainey Wilson
Hank Williams
Patsy Cline
Loretta Lynn
Merle Haggard
Waylon Jennings
Kenny Rogers
Randy Travis
Dierks Bentley
Darius Rucker
Sam Hunt
Jelly Roll
Tyler Childers
Cody Johnson
Maren Morris
Kelsea Ballerini
Hank Williams Jr.|hank jr|hank williams jr|bocephus
John Denver
Glen Campbell
Kris Kristofferson
Tammy Wynette
Charlie Daniels|charlie daniels band
Wynonna Judd|wynonna|the judds|naomi judd
Trace Adkins
Sugarland|jennifer nettles
Little Big Town
Big & Rich|big and rich
Gretchen Wilson
Chris Young
Jake Owen
Hardy
Jordan Davis
Parker McCollum
Megan Moroney
Ella Langley
Shaboozey
Post Malone
Oliver Anthony
Lee Brice
Cole Swindell
Brantley Gilbert
Billy Currington
Dustin Lynch
Justin Moore
Lonestar
Joe Diffie
Charley Pride
Emmylou Harris
Alison Krauss
June Carter Cash|june carter
The Oak Ridge Boys|oak ridge boys
The Statler Brothers|statler brothers
George Jones
Conway Twitty
Trisha Yearwood
Martina McBride
LeAnn Rimes
Billy Ray Cyrus
Dwight Yoakam
Travis Tritt
Vince Gill
Brooks & Dunn|brooks and dunn
Rascal Flatts
Zac Brown Band|zac brown
Florida Georgia Line
Alabama
The Chicks|dixie chicks
Lady A|lady antebellum
Sturgill Simpson
Riley Green
Bailey Zimmerman
Jon Pardi
Old Dominion
Dan + Shay|dan and shay
Tracy Lawrence
Clint Black
Josh Turner
Scotty McCreery
Crystal Gayle
Barbara Mandrell
Tanya Tucker
Lee Ann Womack
Sara Evans
Jo Dee Messina
Montgomery Gentry
The Band Perry
Chase Rice
Chris Janson
Brett Young
Brett Eldredge
Hunter Hayes
Easton Corbin
Midland
Ernest
Russell Dickerson
Mitchell Tenpenny
Nate Smith
Warren Zeiders
Carly Pearce
Ashley McBryde
Gabby Barrett
Mickey Guyton
Jimmie Allen
Joe Nichols
Gary Allan
Phil Vassar
Rodney Atkins
Craig Morgan
John Michael Montgomery
Tracy Byrd
Mark Chesnutt
Sammy Kershaw
Collin Raye
Neal McCoy
Aaron Tippin
Clay Walker
Mark Wills
Diamond Rio
Shenandoah
Sawyer Brown
Ronnie Milsap
Don Williams
Marty Robbins
Jim Reeves
Ernest Tubb
Roy Acuff
Buck Owens
Roger Miller
Tennessee Ernie Ford
Porter Wagoner
Kitty Wells
Jimmie Rodgers
Bill Monroe
Ricky Skaggs
Billy Strings
Marty Stuart
Steve Earle
Lyle Lovett
Robert Earl Keen
Pat Green
Cody Jinks
Turnpike Troubadours
Colter Wall
Charley Crockett
Jason Isbell
Margo Price
Orville Peck
Kip Moore
Chris Lane
Granger Smith
Walker Hayes
Tyler Hubbard
Dylan Scott
Lauren Alaina
Kellie Pickler
Maddie & Tae|maddie and tae
Colt Ford
Zach Top
Dasha
Tucker Wetmore
The Carter Family|carter family|mother maybelle carter
Bob Wills|bob wills and his texas playboys
Gene Autry|autry
Roy Rogers
Tex Ritter|ritter
Eddy Arnold
Hank Snow|snow
Lefty Frizzell|frizzell
Webb Pierce
Faron Young
Ray Price
Don Gibson
Flatt and Scruggs|flatt & scruggs|lester flatt|earl scruggs
The Stanley Brothers|ralph stanley
The Louvin Brothers|louvin brothers
Hank Thompson
Ferlin Husky|husky
Sonny James
Skeeter Davis
Jean Shepard
Wanda Jackson
Brenda Lee
Connie Smith
Dottie West|west
Lynn Anderson
Jeannie C. Riley|jeannie c riley
Bobbie Gentry|gentry
Jeannie Seely
Jan Howard
Norma Jean
Donna Fargo
Anne Murray
Linda Ronstadt|ronstadt
Juice Newton
Sylvia
Janie Fricke|fricke
Rosanne Cash
Carlene Carter
K.T. Oslin|kt oslin
Kathy Mattea|mattea
Pam Tillis
Lorrie Morgan
Patty Loveless|loveless
Suzy Bogguss|bogguss
Mary Chapin Carpenter
Terri Clark
Deana Carter
Mindy McCready|mccready
Chely Wright
Jessica Andrews
Cyndi Thomson
Jamie O'Neal|jamie oneal
Julie Roberts
Danielle Peck
Jana Kramer|kramer
RaeLynn|raelynn
Cassadee Pope
Danielle Bradbery|bradbery
Ingrid Andress|andress
Priscilla Block
Hailey Whitters|whitters
Tenille Arts
Tenille Townes
Brandi Carlile|carlile
Brandy Clark
Elle King
Michael Ray
Tyler Farr
Randy Houser|houser
Jamey Johnson
Eric Paslay|paslay
David Nail
Whiskey Myers
Flatland Cavalry
Koe Wetzel|wetzel
Wyatt Flores|flores
Dylan Gossett|gossett
Sam Barber
Conner Smith
Corey Kent
Chayce Beckham|beckham
Jackson Dean
Lukas Nelson
Brothers Osborne
LOCASH|locash
Parmalee
Eli Young Band
Gloriana
Love and Theft
Thompson Square
Exile
Restless Heart
Blackhawk
Little Texas
Confederate Railroad
The Kentucky Headhunters|kentucky headhunters
Highway 101
Ricochet
Emerson Drive
Trick Pony
SHeDAISY|shedaisy
Pistol Annies
The Highwomen|highwomen
The Highwaymen|highwaymen
Asleep at the Wheel
Nitty Gritty Dirt Band
The Mavericks|mavericks|raul malo
BR549|br5-49
Riders in the Sky
Sons of the Pioneers
The Bellamy Brothers|bellamy brothers
The Gatlin Brothers|larry gatlin|gatlin brothers
The Marshall Tucker Band|marshall tucker band
Hank Williams III|hank 3
David Allan Coe|coe
Johnny Paycheck|paycheck
Jerry Reed
Tom T. Hall|tom t hall
Bobby Bare|bare
Mel Tillis|tillis
Charlie Rich|rich
Freddy Fender|fender
Johnny Rodriguez
Mickey Gilley|gilley
Moe Bandy
Gene Watson
John Conlee|conlee
Earl Thomas Conley|conley
Eddie Rabbitt|rabbitt
T.G. Sheppard|tg sheppard
Razzy Bailey
Lee Greenwood|greenwood
Gary Morris
Dan Seals
Steve Wariner|wariner
John Anderson
Keith Whitley|whitley
Vern Gosdin|gosdin
Ricky Van Shelton
Doug Stone
Ty Herndon|herndon
Bryan White
David Lee Murphy
Rhett Akins|akins
Wade Hayes
Daryle Singletary|singletary
Kevin Sharp
Billy Dean
Hal Ketchum|ketchum
Rodney Crowell|crowell
Darryl Worley|worley
Andy Griggs
Chris Cagle|cagle
Jack Ingram
Jerry Jeff Walker
Guy Clark
Townes Van Zandt|van zandt
Billy Joe Shaver|shaver
Ray Wylie Hubbard|hubbard
Gary P. Nunn
Joe Ely|ely
Jimmie Dale Gilmore
Butch Hancock
Radney Foster|foster
Randy Rogers|randy rogers band
Wade Bowen|bowen
Josh Abbott|josh abbott band
Aaron Watson|watson
Casey Donahew|donahew
Kevin Fowler|fowler
Roger Creager
Cory Morrow
Cross Canadian Ragweed|cody canada
Reckless Kelly
Stoney LaRue|larue
William Clark Green
Shane Smith & the Saints|shane smith and the saints
Treaty Oak Revival
Red Clay Strays|the red clay strays
49 Winchester
Muscadine Bloodline
Ole 60
The Castellows|castellows
Drake Milligan|milligan
Kameron Marlowe|marlowe
Bryan Martin
Tyler Braden
Josh Ross
Tanner Adell|adell
Brittney Spencer
Reyna Roberts
Tiera Kennedy
Willie Jones
Breland|breland
Blanco Brown
Cowboy Troy
Rissi Palmer
Linda Martell|martell
Stoney Edwards
O.B. McClinton
DeFord Bailey|deford bailey
Ray Charles
Mac Davis
B.J. Thomas|bj thomas
Jimmy Dean
Patti Page
Jim Ed Brown|the browns
Bobby Goldsboro|goldsboro
Jimmy Buffett|buffett
Kid Rock
Uncle Kracker
Sheryl Crow
Jewel
Aaron Lewis
Paul Brandt|brandt
Dean Brody
Brett Kissel|kissel
Dallas Smith
Tim Hicks
Gord Bamford|bamford
High Valley
The Reklaws|reklaws
James Barker Band
Lindsay Ell|ell
Jess Moskaluke|moskaluke
Tebey
Corb Lund|lund
Ian Tyson|tyson
Stompin' Tom Connors|stompin tom connors|stompin tom
George Canyon|canyon
Johnny Reid
Doc Walker
The Road Hammers|road hammers
Prairie Oyster
Blue Rodeo
Michelle Wright
Carolyn Dawn Johnson
Aaron Pritchett|pritchett
Lee Kernaghan|kernaghan
Slim Dusty|dusty
John Williamson
Kasey Chambers|chambers
Morgan Evans
Adam Brand
Troy Cassar-Daley|troy cassar daley
The McClymonts|mcclymonts
Catherine Britt
James Blundell|blundell
The Wolfe Brothers|wolfe brothers
Nathan Carter
Daniel O'Donnell|daniel odonnell
The Shires|shires
Ward Thomas
Rhonda Vincent
Dailey & Vincent|dailey and vincent
Del McCoury|del mccoury band
Doc Watson
Tony Rice
Sam Bush
Bela Fleck|béla fleck|fleck
Molly Tuttle|tuttle
Sierra Hull|hull
Sierra Ferrell|ferrell
Old Crow Medicine Show|old crow
The Avett Brothers|avett brothers
Trampled by Turtles
Nickel Creek|chris thile
Punch Brothers
Greensky Bluegrass
Yonder Mountain String Band
The Steeldrivers|steeldrivers
Balsam Range
Blue Highway
The Infamous Stringdusters|infamous stringdusters
Steep Canyon Rangers
Mandolin Orange|watchhouse
Gillian Welch|welch
David Rawlings
Lucinda Williams
Patty Griffin|griffin
Nanci Griffith|griffith
Iris DeMent|dement
John Prine|prine
Todd Snider|snider
Hayes Carll|carll
James McMurtry|mcmurtry
Robert Ellis
Ryan Bingham|bingham
Chris Knight
American Aquarium|bj barham
Drive-By Truckers|drive by truckers|patterson hood
Lucero
Uncle Tupelo
Son Volt
The Jayhawks|jayhawks
Old 97's|old 97s|rhett miller
Ryan Adams
Whiskeytown
Gram Parsons|parsons
The Flying Burrito Brothers|flying burrito brothers
Poco
Pure Prairie League
Nikki Lane
Lydia Loveless
Kelsey Waldon|waldon
Emily Scott Robinson
Erin Rae
Caitlyn Smith
Lori McKenna|mckenna
Natalie Hemby|hemby
Angaleena Presley|presley
Ashley Monroe
Sunny Sweeney|sweeney
Jamie Lin Wilson
Kaitlin Butts|butts
Summer Dean
Vincent Neil Emerson
Paul Cauthen|cauthen
Joshua Ray Walker
Dalton Domino
Charlie Robison|robison
Bruce Robison
Kelly Willis|willis
Jim Lauderdale|lauderdale
Buddy Miller
Marty Raybon
Mark Collie
Billy Yates
Ken Mellons
Jeff Carson
Ricky Lynn Gregg
Clinton Gregory
Tim Rushlow
Ty England
Jeff Bates
Blaine Larsen|larsen
Josh Gracin|gracin
Bucky Covington|covington
Jason Michael Carroll
Jimmy Wayne
James Otto|otto
Jerrod Niemann|niemann
Josh Thompson
Steve Holy|holy
Heartland
Trent Tomlinson|tomlinson
Trent Willmon
Craig Campbell
Frankie Ballard|ballard
Canaan Smith
Chase Bryant
A Thousand Horses
The Cadillac Three|cadillac three
The Swon Brothers|swon brothers
Niko Moon|moon
Lily Rose
Morgan Wade|wade
Callista Clark
Restless Road
Chapel Hart
Avery Anna
Redferrin
George Birge|birge
Dalton Dover
Ian Munsick|munsick
Randall King
Matt Stell|stell
Travis Denning|denning
Jameson Rodgers
Ryan Hurd|hurd
Devin Dawson|dawson
Adam Doleac|doleac
Lewis Brice
Filmore
Chris Bandi
Seaforth
Stephen Wilson Jr.|stephen wilson jr
Charles Wesley Godwin|godwin
Arlo McKinley
John R. Miller
Benjamin Tod|lost dog street band
Nick Shoulders
Willi Carlisle
Drayton Farley|farley
Chance Peña|chance pena
Waylon Wyatt
Hudson Westbrook|westbrook
Gavin Adcock|adcock
Braxton Keith
Ty Myers
Max McNown|mcnown
Zach John King
Vincent Mason
Josh Meloy|meloy
Kolby Cooper
Pecos & the Rooftops|pecos and the rooftops
Giovannie and the Hired Guns|giovannie & the hired guns
Read Southall Band|read southall
Mike Ryan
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
The Bachelor|bachelor
American Idol
Big Brother
The Amazing Race|amazing race
Keeping Up with the Kardashians|kardashians|the kardashians
Jersey Shore
The Voice|voice
Dancing with the Stars
Love Island
Love Is Blind
The Real Housewives|real housewives|housewives
The Bachelorette|bachelorette
Top Chef
Shark Tank
The Masked Singer|masked singer
America's Got Talent|americas got talent|agt
The Real World|real world
The Challenge|challenge
Below Deck
Vanderpump Rules
Selling Sunset
Too Hot to Handle
The Circle|circle
Hell's Kitchen|hells kitchen
MasterChef
Queer Eye
RuPaul's Drag Race|drag race|rupauls drag race
Teen Mom
90 Day Fiance
Married at First Sight
Bachelor in Paradise
Fear Factor
The Apprentice|apprentice
America's Next Top Model|top model|americas next top model
The Biggest Loser|biggest loser
Project Runway
Storage Wars
Pawn Stars
Deadliest Catch
Duck Dynasty
Dance Moms
Say Yes to the Dress
The Simple Life|simple life
Laguna Beach
The Hills|hills
The Traitors|traitors
Naked and Afraid
The Great British Baking Show|great british bake off|bake off
Chopped
American Ninja Warrior
The Osbournes|osbournes
Fixer Upper
House Hunters
Temptation Island
The Ultimatum|ultimatum
Summer House
Southern Charm
Cops
Wipeout
The Golden Bachelor|golden bachelor
Love on the Spectrum
Catfish
16 and Pregnant
Jon & Kate Plus 8|jon and kate plus 8
Sister Wives
Here Comes Honey Boo Boo|honey boo boo
Toddlers & Tiaras|toddlers and tiaras
19 Kids and Counting|19 kids
Hoarders
My 600-lb Life|my 600 lb life
Dr. Pimple Popper
Supernanny
Wife Swap
Trading Spaces
Extreme Makeover: Home Edition|extreme makeover
Property Brothers
Love It or List It
Flip or Flop
Kitchen Nightmares
Bar Rescue
Cake Boss
Cupcake Wars
Nailed It!|nailed it
Is It Cake?|is it cake
Iron Chef
Undercover Boss
So You Think You Can Dance
The X Factor|x factor
Making the Band
Lip Sync Battle
Ink Master
Punk'd|punkd
Jackass
Pimp My Ride
MTV Cribs|cribs
My Super Sweet 16
Road Rules
Newlyweds|newlyweds: nick and jessica
Flavor of Love
Rock of Love
I Love New York
The Surreal Life|surreal life
Bad Girls Club
Joe Millionaire
Are You the One?|are you the one
Ex on the Beach
FBoy Island
Perfect Match
The Mole|mole
Alone
Man vs. Wild
Dirty Jobs
Ice Road Truckers
Swamp People
Gold Rush
American Pickers
MythBusters
Ghost Hunters
Ghost Adventures
Dog the Bounty Hunter
Live PD
The First 48|first 48
Intervention
Million Dollar Listing
Bling Empire
Shahs of Sunset
Love & Hip Hop|love and hip hop
Basketball Wives
Mob Wives
Chrisley Knows Best
The Girls Next Door|girls next door
Hogan Knows Best
The Anna Nicole Show
Rob & Big|rob and big
Total Divas
Floribama Shore
Little People, Big World|little people big world
1000-lb Sisters|1000 lb sisters
Welcome to Plathville
Breaking Amish
Indian Matchmaking
Millionaire Matchmaker
The Swan
Kid Nation
Extreme Couponing
Good Bones
Home Town
Selling the OC
Married to Medicine
Lego Masters
Forged in Fire
BattleBots
Blown Away
Tough as Nails
American Chopper
Wicked Tuna
River Monsters
Hardcore Pawn
Counting Cars
Squid Game: The Challenge
Claim to Fame
Special Forces|special forces: world's toughest test
Beat Bobby Flay
Guy's Grocery Games|guys grocery games
Worst Cooks in America
Restaurant: Impossible|restaurant impossible
MasterChef Junior
Iron Chef America
Cutthroat Kitchen
Diners, Drive-Ins and Dives|diners drive-ins and dives|triple d
Halloween Wars
Jersey Shore: Family Vacation
The City|city
Siesta Key
Made
True Life
Next
Room Raiders
Date My Mom
Parental Control
Viva La Bam
Wildboyz
Rob Dyrdek's Fantasy Factory|fantasy factory
Ridiculousness
Kourtney and Khloe Take Miami
Life of Kylie
The Real Housewives of Beverly Hills|real housewives of beverly hills|rhobh
The Real Housewives of Atlanta|real housewives of atlanta|rhoa
The Real Housewives of New Jersey|rhonj
The Real Housewives of New York City|rhony
The Real Housewives of Orange County|rhoc
The Real Housewives of Salt Lake City|rhoslc
The Real Housewives of Potomac|rhop
The Real Housewives of Miami
The Real Housewives of Dallas
Below Deck Mediterranean
Winter House
Flipping Out
The Valley|valley
Buying Beverly Hills
Owning Manhattan
Dating Around
Sexy Beasts
Physical: 100|physical 100
Floor Is Lava
Rhythm + Flow|rhythm and flow
Tidying Up with Marie Kondo|tidying up
The Home Edit|get organized with the home edit
Dream Home Makeover
Cheer
Last Chance U
America's Sweethearts: Dallas Cowboys Cheerleaders|dallas cowboys cheerleaders
Drive to Survive|formula 1: drive to survive
Quarterback
Full Swing
Break Point
Receiver
Love Island USA
Love Island UK
Paradise Hotel
90 Day Fiance: Happily Ever After
90 Day: The Other Way
Four Weddings
Counting On
The Little Couple|little couple
7 Little Johnstons
OutDaughtered
Return to Amish
Long Island Medium
Hoarding: Buried Alive
My Strange Addiction
What Not to Wear
While You Were Out
House Hunters International
Windy City Rehab
Rehab Addict
Tiny House Hunters|tiny house nation
Beachfront Bargain Hunt
My Lottery Dream Home
Celebrity IOU
Rock the Block
Married to Real Estate
This Old House
Holmes on Homes
Design Star|hgtv design star
Curb Appeal
Divine Design
Survivorman
Dual Survival
Alaskan Bush People
Alaska: The Last Frontier|alaska the last frontier
Life Below Zero
Ax Men
Mountain Men
Moonshiners
Street Outlaws
Fast N' Loud|fast n loud
Orange County Choppers
Monster Garage
Overhaulin'|overhaulin
Auction Hunters
Billy the Exterminator
On Patrol: Live
Beyond Scared Straight
60 Days In
Lockup
To Catch a Predator
Cheaters
The Celebrity Apprentice|celebrity apprentice
The Profit|profit
Hotel Hell
Hotel Impossible
Tabatha's Salon Takeover|tabatha takes over
Miami Ink
LA Ink
Best Ink
Face Off
Skin Wars
The Great Pottery Throw Down|great pottery throw down
Making It
Top Gear
The Grand Tour|grand tour
Average Joe
Who Wants to Marry a Multi-Millionaire?|who wants to marry a multi-millionaire
The Littlest Groom
Rock of Love Bus
Charm School
Daisy of Love
Real Chance of Love
A Shot at Love with Tila Tequila|a shot at love
For the Love of Ray J
Celebrity Rehab|celebrity rehab with dr. drew
Celebrity Fit Club
Gene Simmons Family Jewels
Run's House|runs house
Being Bobby Brown
Breaking Bonaduce
My Fair Brady
Strange Love
The Two Coreys|two coreys
Scott Baio Is 45...and Single
Kendra
Holly's World
Paris Hilton's My New BFF|my new bff
Black Ink Crew
Growing Up Hip Hop
Braxton Family Values
T.I. & Tiny: The Family Hustle|the family hustle
Keyshia Cole: The Way It Is
College Hill
Baldwin Hills
Pop Stars|popstars
Star Search
Nashville Star
Rock Star: INXS|rock star inxs
The Sing-Off|sing off
The Four|the four: battle for stardom
World of Dance
America's Best Dance Crew|americas best dance crew|abdc
Abby's Ultimate Dance Competition
RuPaul's Drag Race All Stars|drag race all stars
The Boulet Brothers' Dragula|dragula
Legendary
We're Here|were here
Project Greenlight
The Glee Project|glee project
Last Comic Standing
The Next Food Network Star|food network star
The Next Iron Chef|next iron chef
Top Chef Masters
Top Chef: Just Desserts
The Taste|taste
MasterChef Australia
My Kitchen Rules
The Block|block
Married at First Sight Australia
The Traitors UK
I'm a Celebrity...Get Me Out of Here!|im a celebrity get me out of here|i'm a celebrity
Celebrity Big Brother
Strictly Come Dancing|strictly
Britain's Got Talent|britains got talent|bgt
The Great British Sewing Bee|sewing bee
Gogglebox
Made in Chelsea
The Only Way Is Essex|towie
Geordie Shore
Come Dine with Me
First Dates
Take Me Out
The Apprentice UK
Dragons' Den|dragons den
Race Across the World
Taskmaster
SAS: Who Dares Wins|sas who dares wins
The Island with Bear Grylls
Running Wild with Bear Grylls|running wild
Eco-Challenge|eco challenge
World's Toughest Race
The Contender|contender
The Ultimate Fighter|ultimate fighter
Hard Knocks
Welcome to Wrexham
All or Nothing
Sunderland 'Til I Die|sunderland til i die
WAGS|wags
Total Bellas
Miz & Mrs|miz and mrs
Tough Enough
American Gladiators
Battle of the Network Stars
Skating with the Stars
Dancing on Ice
Celebrity Mole
Boy Meets Boy
Beauty and the Geek
The Pickup Artist|pickup artist
Tool Academy
Bridezillas
Trading Spouses
Nanny 911
30 Days
The 1900 House|1900 house
Frontier House
Colonial House
Manor House
The Colony|colony
Opposite Worlds
Utopia
The Glass House|glass house
Solitary
Murder in Small Town X
Whodunnit?|whodunnit
Hunted
The Genius|genius
The Devil's Plan|devils plan
Single's Inferno|singles inferno
Terrace House
Heart Signal
I Am Solo
Transit Love|exchange
Running Man
Infinite Challenge
2 Days & 1 Night|2 days and 1 night
Produce 101
Boys Planet
Girls Planet 999
Street Woman Fighter
Show Me the Money
Bigg Boss
Roadies|mtv roadies
Splitsvilla
Indian Idol
Shark Tank India
Gran Hermano
La Casa de los Famosos
Acapulco Shore
Exatlon|exatlón
La Isla De Las Tentaciones
The Jump|jump
Shipwrecked
Castaway 2000
Ladette to Lady
Faking It
How Clean Is Your House?|how clean is your house
Changing Rooms
Ground Force
DIY SOS
Grand Designs
Location, Location, Location|location location location
A Place in the Sun|place in the sun
Homes Under the Hammer
Escape to the Country
Antiques Roadshow
Bargain Hunt
Flog It!|flog it
Cash in the Attic
The Repair Shop|repair shop
Clarkson's Farm|clarksons farm
Gordon Ramsay's 24 Hours to Hell and Back|24 hours to hell and back
Gordon, Gino and Fred: Road Trip|gordon gino and fred
The F Word|f word
Ramsay's Kitchen Nightmares|ramsays kitchen nightmares
Next Level Chef
Secret Chef
Barbecue Showdown|the american barbecue showdown
Pressure Cooker
Snack vs. Chef|snack vs chef
Baking Impossible
School of Chocolate
Sugar Rush
Zumbo's Just Desserts|zumbos just desserts
Crazy Delicious
The Big Family Cooking Showdown
Best Leftovers Ever!|best leftovers ever
The Final Table|final table
Somebody Feed Phil
Chef's Table|chefs table
Ugly Delicious
Salt Fat Acid Heat
Street Food
Anthony Bourdain: Parts Unknown|parts unknown
No Reservations|anthony bourdain: no reservations
Bizarre Foods|bizarre foods with andrew zimmern
Man v. Food|man vs food|man v food
Unwrapped
Good Eats
Barefoot Contessa
30 Minute Meals
The Pioneer Woman|pioneer woman
Paula's Home Cooking
Emeril Live
Throwdown! with Bobby Flay|throwdown with bobby flay
Ace of Cakes
Food Network Challenge
Holiday Baking Championship
Spring Baking Championship
Kids Baking Championship
Halloween Baking Championship
Tournament of Champions
Supermarket Stakeout
The Great Food Truck Race|great food truck race
Restaurant Stakeout
Mystery Diners
Dinner: Impossible|dinner impossible
24 in 24: Last Chef Standing|last chef standing
Wildcard Kitchen
Paranormal State
A Haunting|haunting
Most Haunted
Finding Bigfoot
Ancient Aliens
The Curse of Oak Island|curse of oak island
Expedition Unknown
Destination Truth
Bering Sea Gold
Yukon Men
The Last Alaskans|last alaskans
Port Protection
Homestead Rescue
Building Off the Grid
Treehouse Masters
Tanked
Pit Bulls & Parolees|pit bulls and parolees
The Dog Whisperer|dog whisperer
It's Me or the Dog|its me or the dog
My Cat from Hell
Animal Cops
Crikey! It's the Irwins|crikey its the irwins
The Crocodile Hunter|crocodile hunter
Dr. Pol|the incredible dr. pol|the incredible dr pol
The Zoo|zoo
Secrets of the Zoo
Meerkat Manor
Too Cute
Puppy Bowl
Lizard Lick Towing
Operation Repo
South Beach Tow
Parking Wars
Airline
Border Security
To Catch a Smuggler
Border Wars
Locked Up Abroad
World's Wildest Police Videos|worlds wildest police videos
Rescue 911
Unsolved Mysteries
America's Most Wanted|americas most wanted
Forensic Files
Judge Judy
The People's Court|peoples court
Divorce Court
Judge Mathis
Hot Bench
Paternity Court
Couples Court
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
Lake Michigan|michigan
Lake Superior|superior
Lake Erie|erie
Lake Tahoe|tahoe
Lake Huron|huron
Lake Ontario|ontario
Great Salt Lake|salt lake
Loch Ness
Lake Victoria|victoria
Lake Champlain|champlain
Lake Okeechobee|okeechobee
Lake Powell|powell
Lake Mead|mead
Crater Lake
Lake Geneva|geneva
Lake Como|como
Lake Titicaca|titicaca
Lake Baikal|baikal
Caspian Sea|caspian
Dead Sea
Lake Placid|placid
Lake George
Lake Lanier|lanier
Smith Mountain Lake|smith mountain
Lake Anna|anna
Lake Havasu|havasu
Lake Pontchartrain|pontchartrain
Lake Tanganyika|tanganyika
Lake Winnipesaukee|winnipesaukee
Lake of the Ozarks|ozarks
Lake Norman|norman
Lake Travis|travis
Flathead Lake|flathead
Yellowstone Lake
Lake Louise|louise
Lake Gaston|gaston
Lake Winnipeg|winnipeg
Great Bear Lake
Great Slave Lake
Seneca Lake|seneca
Cayuga Lake|cayuga
Lake Chelan|chelan
Lake Malawi|malawi
Lake Nicaragua|nicaragua
Lake Garda|garda
Lake Lucerne|lucerne
Walden Pond|walden
Lake Texoma|texoma
Lake Okoboji|okoboji
Buggs Island Lake|kerr lake|buggs island
Claytor Lake
Lake Moomaw
Philpott Lake
Swift Creek Reservoir|swift creek|swift creek lake
Lake Chesdin
Lake Lure
Lake Jocassee
Lake Hartwell
Lake Murray
Lake Marion
Lake Wylie
High Rock Lake
Jordan Lake|jordan
Falls Lake
Deep Creek Lake
Raystown Lake
Lake Wallenpaupack
Chautauqua Lake
Oneida Lake
The Finger Lakes|finger lakes
Lake Sunapee
Moosehead Lake
Sebago Lake
Candlewood Lake
Lake Hopatcong
Saratoga Lake
Lake St. Clair
Torch Lake
Higgins Lake
Houghton Lake
Lake Charlevoix
Lake Minnetonka
Mille Lacs
Lake of the Woods
Leech Lake
Lake Itasca
Devils Lake
Lake Winnebago
Lake Mendota
Table Rock Lake
Lake Ouachita
Beaver Lake
Bull Shoals Lake
Caddo Lake
Toledo Bend
Lake Conroe
Lake Lewisville
Possum Kingdom Lake
Lake Eufaula
Lake Martin
Lake Guntersville
Reelfoot Lake
Norris Lake
Kentucky Lake
Lake Barkley
Lake Cumberland
Dale Hollow Lake
Lake Burton
Lake Oconee
Lake Allatoona
Lake Seminole
Lake Tohopekaliga|lake toho
Lake Apopka
Shasta Lake
Mono Lake
Big Bear Lake
Lake Arrowhead
Clear Lake
Salton Sea
Pyramid Lake
Lake Pend Oreille
Lake Coeur d'Alene|coeur d'alene
Priest Lake
Bear Lake
Utah Lake
Jackson Lake
Jenny Lake
Lake McDonald
Lake Washington
Lake Union
Lake Crescent
Diablo Lake
Moraine Lake
Emerald Lake
Peyto Lake
Lake Athabasca
Lake Manitoba
Lake Simcoe
Lake Nipissing
Lake Maracaibo
Lake Atitlán|lake atitlan
Lake Chapala
Lake Windermere|windermere
Loch Lomond
Lake Constance
Lake Maggiore
Lake Bled
Lake Balaton
Lake Ladoga
Aral Sea
Sea of Galilee|lake kinneret|kinneret
Lake Chad
Lake Turkana
Lake Kariba
Lake Nasser
Lake Toba
Dal Lake
Lake Biwa
Lake Taupo
Lake Wakatipu
Lake Eyre
Lake Vostok
Lake Wobegon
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
Mincemeat pie|mince pie
Butternut squash|squash
Broccoli casserole|broccoli rice casserole
Cornbread dressing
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
The Rolling Stones|rolling stones|stones
Led Zeppelin
Queen
Pink Floyd
AC/DC|acdc|ac dc
Nirvana
U2
Metallica
Guns N' Roses|guns n roses|guns and roses
Eagles|the eagles
Fleetwood Mac
Aerosmith
The Who|who
Van Halen
Journey
Bon Jovi
Red Hot Chili Peppers|chili peppers
Foo Fighters
Pearl Jam
Green Day
Linkin Park
Coldplay
Radiohead
The Doors|doors
Kiss
Lynyrd Skynyrd
Def Leppard
Rush
Black Sabbath
Blink-182|blink 182
Weezer
The Killers|killers
Maroon 5
Imagine Dragons
Fall Out Boy
Paramore
My Chemical Romance
Panic! at the Disco|panic at the disco
Nickelback
Creed
Oasis
The Police|police
Boston
Chicago
Styx
Heart
ZZ Top
The Beach Boys|beach boys
Creedence Clearwater Revival|ccr|creedence
Grateful Dead
Dave Matthews Band|dave matthews
Kings of Leon
Arctic Monkeys
The Strokes|strokes
Twenty One Pilots|21 pilots
Mumford & Sons|mumford and sons
Tool
Soundgarden
Alice in Chains
Stone Temple Pilots
The Smashing Pumpkins|smashing pumpkins
R.E.M.|rem
The Cure|cure
Depeche Mode
Duran Duran
Toto
Foreigner
REO Speedwagon
Poison
Motley Crue
Slipknot
System of a Down
Rage Against the Machine
Incubus
Third Eye Blind
Matchbox Twenty|matchbox 20
Goo Goo Dolls
Hootie & the Blowfish|hootie and the blowfish
Tom Petty and the Heartbreakers|tom petty
The Kinks|kinks
The Clash|clash
Ramones|the ramones
Talking Heads
Blondie
The Smiths|smiths
INXS
Genesis
Yes
Deep Purple
Cream
The Allman Brothers Band|allman brothers
Steely Dan
The Doobie Brothers|doobie brothers
Santana
Electric Light Orchestra|elo
Kansas
Scorpions
Iron Maiden
Judas Priest
Megadeth
Pantera
The Cars|cars
Dire Straits
The Black Keys|black keys
The White Stripes|white stripes
Muse
Sublime
311
Train
Sugar Ray
Smash Mouth
Bush
Live
Staind
Disturbed
Papa Roach
Audioslave
Avenged Sevenfold|a7x
Florence and the Machine|florence + the machine
The Lumineers|lumineers
The Cranberries|cranberries
Phish
The Black Crowes|black crowes
Lamb of God
GWAR
Counting Crows
No Doubt
The Offspring|offspring
Sum 41
Good Charlotte
Simple Plan
The All-American Rejects|all american rejects
Jimmy Eat World
3 Doors Down
Lifehouse
Evanescence
Korn
Limp Bizkit
Sex Pistols
Joy Division
New Order
Tears for Fears
The Band
Jefferson Airplane
The Byrds|byrds
The Animals|animals
The Zombies|zombies
The Yardbirds|yardbirds
Supertramp
Bad Company
Cheap Trick
Slayer
Anthrax
Motorhead
Whitesnake
Twisted Sister
Quiet Riot
Ratt
Cinderella
Warrant
Skid Row
Europe
Survivor
Night Ranger
Loverboy
Simple Minds
The Pretenders|pretenders
Pixies
Sonic Youth
The Replacements|replacements
Jane's Addiction|janes addiction
Faith No More
Primus
Collective Soul
Everclear
Barenaked Ladies
Blues Traveler
Widespread Panic
Puddle of Mudd
Godsmack
Shinedown
Breaking Benjamin
Three Days Grace
Seether
P.O.D.|pod
Hoobastank
Chevelle
Velvet Revolver
Queens of the Stone Age|qotsa
Franz Ferdinand
Interpol
Yeah Yeah Yeahs
Vampire Weekend
Arcade Fire
Modest Mouse
Death Cab for Cutie|death cab
The Shins|shins
Cage the Elephant
Foster the People
Tame Impala
The 1975
Greta Van Fleet
Maneskin
Bring Me the Horizon
Five Finger Death Punch
Ghost
Sleep Token
A Day to Remember
All Time Low
Yellowcard
New Found Glory
Taking Back Sunday
Dashboard Confessional
The Used|used
AFI
Rise Against
Bad Religion
NOFX
Rancid
Social Distortion
Dropkick Murphys
Flogging Molly
O.A.R.|oar
Wilco
The National|national
The War on Drugs|war on drugs
My Morning Jacket
Alabama Shakes
Of Monsters and Men
Garbage
Hole
The Bangles|bangles
The Go-Go's|go gos|the go gos
The Runaways|runaways
The Velvet Underground|velvet underground
The Stooges|stooges
T. Rex|t rex
Roxy Music
The Jam
The Stone Roses|stone roses
Blur
Pulp
The Verve|verve
Keane
Snow Patrol
The Fray|fray
OneRepublic|one republic
Daughtry
Switchfoot
Relient K
Skillet
Thirty Seconds to Mars|30 seconds to mars
Bowling for Soup
Fountains of Wayne
Wheatus
Eve 6
Semisonic
Spin Doctors
Gin Blossoms
Soul Asylum
The Wallflowers|wallflowers
Carbon Leaf
The Hollies|hollies
The Dave Clark Five|dave clark five
Herman's Hermits|hermans hermits
The Searchers|searchers
Gerry and the Pacemakers
The Small Faces|small faces
Faces
The Troggs|troggs
Them
The Spencer Davis Group|spencer davis group
Manfred Mann
Procol Harum
The Moody Blues|moody blues
Traffic
Blind Faith
Free
Humble Pie
Ten Years After
Jethro Tull
King Crimson
Emerson, Lake & Palmer|emerson lake and palmer|elp
Gentle Giant
Camel
Van der Graaf Generator
10cc
Slade
Sweet|the sweet
Mott the Hoople
Status Quo
Thin Lizzy
UFO
Uriah Heep
Nazareth
Rainbow
Saxon
Venom
Diamond Head
The Damned|damned
Buzzcocks
The Stranglers|stranglers
Siouxsie and the Banshees|siouxsie & the banshees
Echo & the Bunnymen|echo and the bunnymen
Bauhaus
The Psychedelic Furs|psychedelic furs
Big Country
The Alarm|alarm
The Waterboys|waterboys
XTC|xtc
Squeeze
Madness
The Specials|specials
The English Beat|the beat|english beat
UB40|ub40
Spandau Ballet
The Human League|human league
Orchestral Manoeuvres in the Dark|omd
Ultravox
A Flock of Seagulls|flock of seagulls
Culture Club
Happy Mondays
The Charlatans|charlatans
Inspiral Carpets
James
The La's|the las
Primal Scream
My Bloody Valentine
Ride
Slowdive
Lush
The Jesus and Mary Chain|jesus and mary chain
Cocteau Twins
Suede
Elastica
Supergrass
Manic Street Preachers|manics
Stereophonics
Travis
Doves
Elbow
Kasabian
The Libertines|libertines
Babyshambles
Razorlight
Kaiser Chiefs
Bloc Party
The Kooks|kooks
Editors
Maximo Park|maxïmo park
The Fratellis|fratellis
The Wombats|wombats
Two Door Cinema Club
Foals
Bastille
Royal Blood
Catfish and the Bottlemen
Wolf Alice
Idles|idles
Fontaines D.C.|fontaines dc
Shame
Black Midi|black midi
Black Country, New Road|black country new road
Squid
Wet Leg
The Last Dinner Party|last dinner party
Inhaler
Nothing but Thieves
Biffy Clyro
Frightened Rabbit
Mogwai
Teenage Fanclub
Belle and Sebastian|belle & sebastian
The Proclaimers|proclaimers
Texas
Del Amitri
Deacon Blue
Wet Wet Wet
The Pogues|pogues
The Boomtown Rats|boomtown rats
The Undertones|undertones
Stiff Little Fingers
Therapy?|therapy
Ash
The Script|script
Kodaline
The Corrs|corrs
Midnight Oil
Men at Work
Crowded House
Split Enz
Cold Chisel
The Easybeats|easybeats
Little River Band
Air Supply
Icehouse
Hoodoo Gurus
The Church|church
Silverchair
Powderfinger
The Living End|living end
Jet
Wolfmother
The Vines|vines
King Gizzard & the Lizard Wizard|king gizzard and the lizard wizard|king gizzard
Gang of Youths
Amyl and the Sniffers|amyl & the sniffers
The Temper Trap|temper trap
The Guess Who|guess who
Bachman-Turner Overdrive|bto|bachman turner overdrive
April Wine
Triumph
Saga
The Tragically Hip|tragically hip|the hip
Our Lady Peace
The Tea Party|tea party
I Mother Earth
Moist
Sloan
Big Wreck
Finger Eleven
Billy Talent
Theory of a Deadman
Default
Hedley
Marianas Trench
Broken Social Scene
Metric
The New Pornographers|new pornographers
Wolf Parade
Death from Above 1979|death from above
Alexisonfire
Silverstein
Arkells
The Sheepdogs|sheepdogs
Mother Mother
July Talk
The Beaches|beaches
Steppenwolf
Accept
Helloween
Rammstein
Can
Tokio Hotel
The Hives|hives
The Cardigans|cardigans
Mando Diao
Opeth
In Flames
Sabaton
Volbeat
Turbonegro
HIM|him
Nightwish
The Rasmus|rasmus
Lordi
Golden Earring
Focus
Within Temptation
Lacuna Coil
Phoenix
Indochine
Telephone|téléphone
Gojira
Heroes del Silencio|héroes del silencio
Mana|maná
Cafe Tacvba|café tacvba|cafe tacuba
Caifanes
Soda Stereo
Los Fabulosos Cadillacs
Molotov
Zoe|zoé
Sepultura
Os Mutantes
X Japan
B'z|bz
One OK Rock|one ok rock
Babymetal
Asian Kung-Fu Generation|asian kung fu generation
Buddy Holly and the Crickets|the crickets
Bill Haley & His Comets|bill haley and his comets
The Ventures|ventures
The Turtles|turtles
The Mamas & the Papas|mamas and the papas
The Lovin' Spoonful|lovin spoonful
The Association|association
Paul Revere & the Raiders|paul revere and the raiders
The Monkees|monkees
The Rascals|the young rascals|rascals
Tommy James and the Shondells
The Box Tops|box tops
Buffalo Springfield
Big Brother and the Holding Company
Quicksilver Messenger Service
Moby Grape
Country Joe and the Fish
Love
The Seeds|seeds
The 13th Floor Elevators|13th floor elevators
Iron Butterfly
Vanilla Fudge
Blue Cheer
MC5|mc5
Sly and the Family Stone|sly & the family stone
Canned Heat
Three Dog Night
Grand Funk Railroad|grand funk
Mountain
Blood, Sweat & Tears|blood sweat and tears
The James Gang|james gang
America
Bread
The Marshall Tucker Band|marshall tucker band
The Outlaws|outlaws
Molly Hatchet
.38 Special|38 special
Blackfoot
Atlanta Rhythm Section
Little Feat
Drive-By Truckers|drive by truckers
Blue Oyster Cult|blue öyster cult|boc
Alice Cooper
New York Dolls
Television
The Dictators|dictators
Patti Smith Group|patti smith
The Modern Lovers|modern lovers
Devo
Pere Ubu
The B-52's|b-52s|the b52s
The dB's|the dbs
Pylon
Husker Du|hüsker dü
The Minutemen|minutemen
Black Flag
Dead Kennedys
Circle Jerks
Bad Brains
Minor Threat
Fugazi
Descendents
Misfits|the misfits
X
The Germs|germs
Pennywise
Operation Ivy
Mxpx
Lagwagon
No Use for a Name
Less Than Jake
Reel Big Fish
The Mighty Mighty Bosstones|mighty mighty bosstones
Goldfinger
Toad the Wet Sprocket
Candlebox
Better Than Ezra
Fastball
Marcy Playground
The Verve Pipe|verve pipe
Tonic
Seven Mary Three|7 mary 3
Dishwalla
Vertical Horizon
The Calling|calling
Cake
Soul Coughing
They Might Be Giants|tmbg
Presidents of the United States of America|the presidents of the united states of america
Harvey Danger
Local H
Hum
Failure
Helmet
Quicksand
Jawbox
Jawbreaker
Sunny Day Real Estate
The Get Up Kids|get up kids
The Promise Ring|promise ring
Saves the Day
Brand New
Thursday
Boys Like Girls
We the Kings
Mayday Parade
The Maine|maine
Cute Is What We Aim For
The Academy Is...|the academy is
Cobra Starship
Motion City Soundtrack
The Starting Line|starting line
Something Corporate
Jack's Mannequin|jacks mannequin
Anberlin
Underoath
Thrice
Circa Survive
Coheed and Cambria
The Mars Volta|mars volta
At the Drive-In|at the drive in
Sparta
Glassjaw
Pierce the Veil
Sleeping with Sirens
Of Mice & Men|of mice and men
Asking Alexandria
Black Veil Brides
Falling in Reverse
Escape the Fate
Bullet for My Valentine
Trivium
Killswitch Engage
Mastodon
Baroness
A Perfect Circle|perfect circle
Deftones
Stone Sour
Mudvayne
Static-X|static x
Coal Chamber
Sevendust
Drowning Pool
Alter Bridge
Trapt
Saliva
Fuel
Crossfade
Flyleaf
Halestorm
The Pretty Reckless|pretty reckless
In This Moment
Anti-Flag|anti flag
Alkaline Trio
The Gaslight Anthem|gaslight anthem
Against Me!|against me
The Interrupters|interrupters
Turnstile
Knocked Loose
Code Orange
Bad Omens
Spiritbox
Rival Sons
The Struts|struts
Dirty Honey
Highly Suspect
Portugal. The Man|portugal the man
Fun.|fun
Walk the Moon
Young the Giant
Grouplove
Neon Trees
AWOLNATION|awolnation
The Neighbourhood|neighbourhood|the nbhd
MGMT|mgmt
Passion Pit
Built to Spill
Pavement
Guided by Voices
Dinosaur Jr.|dinosaur jr
The Breeders|breeders
Throwing Muses
Yo La Tengo
Sebadoh
Superchunk
Archers of Loaf
Neutral Milk Hotel
The Flaming Lips|flaming lips
Mercury Rev
Spoon
TV on the Radio
LCD Soundsystem|lcd soundsystem
The Walkmen|walkmen
The Hold Steady|hold steady
Grizzly Bear
Animal Collective
Fleet Foxes
Bon Iver
Band of Horses
The Raconteurs|raconteurs
The Dead Weather|dead weather
Kyuss
Eagles of Death Metal
Them Crooked Vultures
Temple of the Dog
Mad Season
Mother Love Bone
Mudhoney
Screaming Trees
Tad
The Melvins|melvins
L7|l7
Babes in Toyland
Bikini Kill
Sleater-Kinney|sleater kinney
Veruca Salt
Letters to Cleo
4 Non Blondes|four non blondes
Joan Jett & the Blackhearts|joan jett and the blackhearts
Quarterflash
Missing Persons
Berlin
'Til Tuesday|til tuesday
The Motels|motels
Scandal
Lone Justice
Concrete Blonde
10,000 Maniacs|10000 maniacs
The Sundays|sundays
Mazzy Star
Cowboy Junkies
Big Thief
Alvvays
Haim|haim
boygenius|boy genius
The Linda Lindas|linda lindas
The Warning|warning
Huey Lewis and the News|huey lewis & the news
Asia
The Knack|knack
The Romantics|romantics
The Outfield|outfield
The Fixx|fixx
Men Without Hats
Wang Chung
Mr. Mister|mr mister
Cutting Crew
Glass Tiger
Honeymoon Suite
W.A.S.P.|wasp
Dokken
Winger
Tesla
Great White
L.A. Guns|la guns
Slaughter
Firehouse
Extreme
Mr. Big|mr big
White Lion
Stryper
Kix
Britny Fox
Bulletboys
Trixter
Nelson
Bang Tango
Hanoi Rocks
Vixen
Living Colour
King's X|kings x
Fishbone
Porno for Pyros
Testament
Exodus
Overkill
Death Angel
Machine Head
Fear Factory
White Zombie
Ministry
Nine Inch Nails|nin
Marilyn Manson
Type O Negative
Danzig
Corrosion of Conformity
Clutch
Monster Magnet
Fu Manchu
Sleep
High on Fire
Electric Wizard
Kvelertak
Dream Theater
Queensryche|queensrÿche
Fates Warning
Symphony X
Porcupine Tree
Marillion
Spock's Beard|spocks beard
Transatlantic
Umphrey's McGee|umphreys mcgee
moe.|moe
The String Cheese Incident|string cheese incident
Gov't Mule|govt mule
Tedeschi Trucks Band
Goose
Vulfpeck
Khruangbin
The Head and the Heart|head and the heart
Edward Sharpe and the Magnetic Zeros
Lord Huron
Rainbow Kitten Surprise
Mt. Joy|mt joy
Caamp
The Backseat Lovers|backseat lovers
Wallows
Peach Pit
The Driver Era|driver era
Waterparks
Palaye Royale
Nothing More
Starset
Badflower
Dorothy
The Glorious Sons|glorious sons
Dead Sara
Mammoth WVH|mammoth wvh
Geese
Wednesday
Wunderhorse
English Teacher
The Lemon Twigs|lemon twigs
Bleachers
Japanese Breakfast
Car Seat Headrest
Parquet Courts
Protomartyr
The Chats|chats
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
Siamese
Persian
Maine Coon
Tabby
Bengal
Sphynx|hairless
Ragdoll
Calico
British Shorthair|british
Scottish Fold
Black cat
Orange tabby|orange cat|ginger cat|orange
Domestic shorthair|house cat|alley cat|mutt|domestic short hair
Russian Blue
American Shorthair
Abyssinian
Burmese
Himalayan
Norwegian Forest Cat|norwegian forest
Savannah
Manx
Birman
Devon Rex
Cornish Rex
Exotic Shorthair
Siberian
Turkish Angora
Tuxedo cat
Domestic longhair
Bombay
Munchkin
Tonkinese
Balinese
Tuxedo
Tortoiseshell|tortie
Ragamuffin
Chartreux
Snowshoe
Ocicat
Egyptian Mau
Havana Brown
Korat
Nebelung
Oriental Shorthair|oriental
Singapura
Somali
Turkish Van
American Curl
American Bobtail
Japanese Bobtail|japanese
LaPerm
Selkirk Rex
Lykoi
Peterbald
Pixie-bob|pixiebob
Burmilla
Cymric
Khao Manee
Chausie
Polydactyl (Hemingway) cat|polydactyl|hemingway cat
Javanese
American Wirehair
British Longhair
Serengeti
Highlander
Kurilian Bobtail
Sokoke
Donskoy
Minskin
Bambino
Dwelf
Ukrainian Levkoy
Oriental Longhair
Colorpoint Shorthair
European Shorthair
German Rex
Ojos Azules
Aegean
Arabian Mau
Tiffanie
York Chocolate
Mekong Bobtail
Brazilian Shorthair
Australian Mist
Minuet (Napoleon)|napoleon|minuet
Lambkin
Kinkalow
Toyger
European Burmese
California Spangled
Chantilly-Tiffany|tiffany|chantilly
Cheetoh
Cyprus
Persian chinchilla|chinchilla
Russian White
Scottish Straight
Seychellois
Thai|wichienmaat|traditional siamese
Elf cat|elf
Skookum
Genetta
Foldex
Neva Masquerade
Suphalak
Toybob
Tennessee Rex
Desert Lynx
Safari Cat
Domestic medium hair
White cat|white
Gray cat|grey cat|gray
Mackerel tabby
Classic tabby
Spotted tabby
Ticked tabby
Torbie
Dilute calico
Dilute tortie
Bicolor|bi-color
Harlequin
Pointed|colorpoint|seal point|blue point|flame point|lynx point
Barn cat
Bobcat
Lynx
Ocelot
Serval
Caracal
Wildcat|african wildcat|european wildcat
Sand cat
Pallas's cat|pallas cat|manul
Margay
Fishing cat
Jungle cat
Leopard cat|asian leopard cat
Black-footed cat
Rusty-spotted cat
Geoffroy's cat
Jaguarundi
Oncilla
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
Phantom Stranger
Etrigan the Demon|etrigan|demon
Adam Strange
Sgt. Rock
Mary Marvel
Spoiler
Batwing
Tempest
Jon Kent
Icon
Vigilante
Starman
Doctor Mid-Nite|dr midnite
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
Damian Wayne
Alan Scott
John Stewart
Guy Gardner
Kyle Rayner
Jessica Cruz
Simon Baz
Vixen|mari mccabe
Artemis|artemis crock
Red Arrow
Jesse Quick
Max Mercury
Highfather
Sandman|wesley dodds|dream|morpheus
Black Orchid
Fire|beatriz da costa
Ice|tora olafsdotter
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
Cousin Jeffrey
Mr. Morgan
Joe Mayo
Tony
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
Blue Mountain|jamaican blue mountain
Yirgacheffe|ethiopian|ethiopian yirgacheffe
Robusta
Espresso Romano
Shakerato
Bica
Gibraltar
Black eye
Dead eye
Shot in the dark
Canned coffee|boss coffee
Espresso tonic
Tiramisu latte
Raf coffee
Cafe miel
Espresso macchiato
Latte macchiato
Mélange|wiener melange|melange
Short black
Magic
Babyccino
Coconut coffee
Thai iced coffee|oliang
Kopi|kopi o|kopi c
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
Mocha Frappuccino
Coffee milkshake
Espresso Float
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
Sumatra|sumatran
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
Tchaikovsky
Chopin
Vivaldi
Handel
Brahms
Schubert
Haydn
John Williams|williams
Debussy
Wagner
Hans Zimmer|zimmer
Liszt
Stravinsky
Mahler
Verdi
Puccini
Rachmaninoff
Strauss
Mendelssohn
Dvorak
Schumann
Gershwin
Copland
Bernstein|leonard bernstein
Andrew Lloyd Webber|lloyd webber|webber
Danny Elfman|elfman
Alan Menken|menken
Ennio Morricone|morricone
Lin-Manuel Miranda|lin manuel miranda
Scott Joplin|joplin
Irving Berlin|berlin
Philip Glass
Ravel
Rossini
Bizet
Pachelbel
Sousa
Holst
Grieg
Shostakovich
Prokofiev
Satie
Berlioz
Elgar
Sibelius
Schoenberg
Bartók|bartok
Britten
Vaughan Williams
Purcell
Carl Orff|orff|carl
Tomaso Albinoni|albinoni
Luigi Boccherini|boccherini
Christoph Willibald Gluck|gluck
Carl Maria von Weber|von weber|weber
Franz Lehar|lehar|lehár
Engelbert Humperdinck|humperdinck
Max Bruch|bruch
Cesar Franck|franck|césar franck
Leo Delibes|delibes
Jules Massenet|massenet
Ottorino Respighi|respighi
Pietro Mascagni|mascagni
Ruggero Leoncavallo|leoncavallo
Manuel de Falla|de falla|falla
Isaac Albeniz|albeniz|albéniz
Joaquin Rodrigo|rodrigo|joaquin
Heitor Villa-Lobos|villa-lobos|villa lobos
Astor Piazzolla|piazzolla
Leos Janacek|janacek|janáček
Carl Nielsen|nielsen
Alexander Scriabin|scriabin
Aram Khachaturian|khachaturian
Mikhail Glinka|glinka
Paul Dukas|dukas
Francis Poulenc|poulenc
Olivier Messiaen|messiaen
Paul Hindemith|hindemith
Alban Berg
Anton Webern|webern
Kurt Weill|weill
William Byrd
Thomas Tallis|tallis
Palestrina|giovanni palestrina
Jean-Baptiste Lully|lully
Jean-Philippe Rameau|rameau
Francois Couperin|couperin
Dieterich Buxtehude|buxtehude
C.P.E. Bach|cpe bach|carl philipp emanuel bach
Muzio Clementi|clementi
Carl Czerny|czerny
Fanny Mendelssohn|fanny hensel
Amy Beach|beach
Stephen Foster
George M. Cohan|cohan
Jerome Kern|kern
Harold Arlen|arlen
Hoagy Carmichael|carmichael
Frederick Loewe|loewe|lerner and loewe
Burt Bacharach|bacharach
Marvin Hamlisch|hamlisch
John Kander|kander|kander and ebb
Jule Styne|styne
Frank Loesser|loesser
Meredith Willson
Stephen Schwartz
Claude-Michel Schonberg|schonberg|claude-michel schönberg
Arthur Sullivan (Gilbert and Sullivan)|gilbert and sullivan|arthur sullivan|sullivan
John Barry|barry
Elmer Bernstein
Maurice Jarre|jarre
Nino Rota|rota
Max Steiner|steiner
Erich Wolfgang Korngold|korngold
Alfred Newman
Thomas Newman
Alexandre Desplat|desplat
Hildur Gudnadottir|hildur guðnadóttir|hildur
Trent Reznor|reznor|trent reznor and atticus ross
Jonny Greenwood|greenwood
Rachel Portman|portman
Carter Burwell|burwell
James Newton Howard
John Powell|powell
Ramin Djawadi|djawadi
Mark Mothersbaugh|mothersbaugh
Vangelis
Giorgio Moroder|moroder|giorgio
Lalo Schifrin|schifrin
Bill Conti|conti
Michael Kamen|kamen
Marc Shaiman|shaiman
Justin Hurwitz|hurwitz
Nicholas Britell|britell
Terence Blanchard|blanchard
Quincy Jones
Vince Guaraldi|guaraldi
Max Richter
Ludovico Einaudi|einaudi
Eric Whitacre|whitacre
John Adams
John Rutter|rutter
Gorecki|henryk gorecki|górecki
Krzysztof Penderecki|penderecki
Gyorgy Ligeti|ligeti|györgy ligeti
Karlheinz Stockhausen|stockhausen
Pierre Boulez|boulez
Tan Dun
William Grant Still
Nadia Boulanger|boulanger
W.C. Handy|wc handy
Billy Strayhorn|strayhorn
Antonio Carlos Jobim|jobim
Ryuichi Sakamoto|sakamoto
Yann Tiersen|tiersen
Johann Johannsson|jóhann jóhannsson|johannsson
Patrick Doyle
Clint Mansell|mansell
Angelo Badalamenti|badalamenti
John Carpenter
Sherman Brothers|richard sherman|robert sherman|the sherman brothers|sherman
Robert Lopez|kristen anderson-lopez|the lopezes|bobby lopez
Pasek and Paul|benj pasek|justin paul
Jason Robert Brown
Jeanine Tesori|tesori
Jonathan Larson|larson
Jerry Herman|herman
Charles Strouse|strouse
Jerry Bock
Percy Grainger|grainger
Frederick Delius|delius
William Walton
Leroy Anderson
Edgard Varese|varese|varèse
Alberto Ginastera|ginastera
Chevalier de Saint-Georges|joseph bologne|chevalier|saint-georges
Monteverdi
Telemann
Scarlatti
Corelli
Paganini
Offenbach
Saint-Saëns|saint saens
Fauré|faure
Gounod
Donizetti
Bellini
Smetana
Mussorgsky
Rimsky-Korsakov|rimsky korsakov
Borodin
Bruckner
Salieri
Cole Porter
Duke Ellington
Richard Rodgers|rodgers and hammerstein
Stephen Sondheim|sondheim|stephen
John Cage
Steve Reich
Arvo Pärt|arvo part|part
Samuel Barber
Charles Ives
Howard Shore
James Horner
Alan Silvestri
Jerry Goldsmith
Henry Mancini|mancini
Bernard Herrmann
Randy Newman|newman
Ludwig Göransson|ludwig goransson|goransson
Michael Giacchino|giacchino
Koji Kondo
Nobuo Uematsu
Joe Hisaishi|hisaishi
Hildegard von Bingen|hildegard
Clara Schumann
Florence Price
Josquin des Prez|josquin
Guillaume de Machaut|machaut
Heinrich Schutz|schutz|schütz
John Field
Johann Nepomuk Hummel|hummel
Leopold Mozart
Michael Haydn
Francisco Tarrega|tarrega|tárrega
Enrique Granados|granados
Franz von Suppe|suppe|von suppé
Alexander Glazunov|glazunov
Darius Milhaud|milhaud|darius
Edward MacDowell|macdowell
Samuel Coleridge-Taylor|coleridge-taylor
Lili Boulanger
Ethel Smyth|smyth
Barbara Strozzi|strozzi
Ferde Grofe|grofe|grofé
Virgil Thomson
Elliott Carter
Milton Babbitt|babbitt
George Crumb|crumb
Lou Harrison
Henry Cowell|cowell
Harry Partch|partch
Morton Feldman|feldman
Iannis Xenakis|xenakis
Terry Riley
John Tavener|tavener
Toru Takemitsu|takemitsu
Karl Jenkins
Morten Lauridsen|lauridsen
Michael Tippett|tippett
Gerald Finzi|finzi|gerald
Hubert Parry|parry
Malcolm Arnold
Miklos Rozsa|rozsa|rózsa
Dimitri Tiomkin|tiomkin
Basil Poledouris|poledouris
Harry Gregson-Williams|gregson-williams
Bear McCreary|mccreary
David Arnold
Brian Tyler
Henry Jackman|jackman
Lorne Balfe|balfe
Junkie XL (Tom Holkenborg)|junkie xl|tom holkenborg|holkenborg
Steve Jablonsky|jablonsky
Shirley Walker|walker
Germaine Franco
Mike Post
Jeremy Soule|soule
Yoko Shimomura|shimomura
Martin O'Donnell|marty odonnell|martin odonnell
Toby Fox
Tom Kitt
Cy Coleman
Mitch Leigh
Galt MacDermot|macdermot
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
Cleaver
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
Avocado slicer
Strawberry huller
Cherry pitter|olive pitter
Mezzaluna
Steak knife
Butter knife
Carving knife
Carving fork
Teaspoon
Tablespoon
Soup spoon
Salad tongs|salad servers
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
Wheel of Fortune
The Price Is Right|price is right
Family Feud
Who Wants to Be a Millionaire|millionaire
Deal or No Deal
Let's Make a Deal|lets make a deal
Press Your Luck
Match Game
Password
Pyramid|the 100000 pyramid|25000 pyramid
Hollywood Squares
Wipeout
Fear Factor
Ellen's Game of Games|game of games
Hollywood Game Night
American Gladiators|gladiators
Where in the World Is Carmen Sandiego?|carmen sandiego
Nickelodeon Guts|guts
Figure It Out
The Weakest Link|weakest link
Cash Cab
Are You Smarter Than a 5th Grader?|are you smarter than a fifth grader|5th grader
Supermarket Sweep
Name That Tune
The Newlywed Game|newlywed game
The Dating Game|dating game
1 vs. 100|1 vs 100|one vs one hundred
Minute to Win It
The Wall|wall
The Chase|chase
Card Sharks
The Joker's Wild|jokers wild
Chain Reaction
Sale of the Century
The Gong Show|gong show
Love Connection
Beat the Clock
What's My Line?|whats my line
I've Got a Secret|ive got a secret
Truth or Consequences
You Bet Your Life
The $64,000 Question|64000 question
Twenty-One|twenty one|21
Win, Lose or Draw|win lose or draw
Pictionary
Scrabble
Shop 'til You Drop|shop til you drop
Remote Control
Street Smarts
Greed
The Floor
The 1% Club|1 percent club|one percent club
Is It Cake?|is it cake
Floor Is Lava|the floor is lava
Squid Game: The Challenge|squid game the challenge
Beast Games
Tic-Tac-Dough|tic tac dough
To Tell the Truth
Win Ben Stein's Money|win ben steins money
Double Dare
Legends of the Hidden Temple
Lingo
Beat Shazam
Hole in the Wall
Don't Forget the Lyrics|dont forget the lyrics
Whose Line Is It Anyway?|whose line is it anyway
Concentration
Singled Out
Nick Arcade|nickelodeon arcade
Finders Keepers
Fun House
Get the Picture
Make the Grade
BrainSurge|brain surge
Starcade
Bullseye
High Rollers
Tattletales
Split Second
Now You See It
Body Language
Scattergories
Trivial Pursuit|trivial pursuit: america plays
Identity
Power of 10
Duel
Russian Roulette
Dog Eat Dog
Idiotest
The Singing Bee|singing bee
Baggage
Common Knowledge
America Says
Master Minds|mastermind
People Puzzler
Hip Hop Squares
25 Words or Less
Funny You Should Ask
Person, Place or Thing|person place or thing
I Can See Your Voice
Mental Samurai
Spin the Wheel
The Hustler
Generation Gap
The Quiz with Balls
Raid the Cage
Lucky 13
The Cube
Taskmaster
Countdown
University Challenge
Takeshi's Castle|most extreme elimination challenge|mxc
HQ Trivia|hq
You Don't Know Jack|you dont know jack
Password Plus
Super Password
Million Dollar Password
Wild & Crazy Kids|wild and crazy kids
What Would You Do?
American Ninja Warrior|ninja warrior
Queen for a Day
Make Me Laugh
Blockbusters
Gambit
The Big Showdown
Jackpot
Whew!|whew
Hot Potato
Go
Just Men!
Child's Play|childs play
He Said, She Said|he said she said
Three's a Crowd|threes a crowd
Treasure Hunt|the new treasure hunt
The $1.98 Beauty Show|1.98 beauty show
Studs
Blind Date
The Blame Game
Change of Heart
ElimiDate|elimidate
Next
Room Raiders
Dismissed
Shipmates
Trashed
Idiot Savants
Beat the Geeks
Whammy!|whammy|whammy the all-new press your luck
Friend or Foe?
Paranoia
The Chamber
The Chair
Downfall
Set for Life
Million Dollar Money Drop|the money drop|money drop
Show Me the Money
My Dad Is Better Than Your Dad
Amne$ia|amnesia
Catch 21
Beat the Chasers
Tipping Point
Pointless
8 Out of 10 Cats Does Countdown|8 out of 10 cats
Only Connect
QI
Would I Lie to You?|would i lie to you
Have I Got News for You
Blankety Blank
Catchphrase|catch phrase
The Crystal Maze|crystal maze
Fort Boyard
Knightmare
Total Wipeout
The Generation Game|generation game
Play Your Cards Right
Family Fortunes
Bob's Full House
Strike It Lucky|strike it rich
The Krypton Factor|krypton factor
Going for Gold
Fifteen to One|15 to 1
The Million Pound Drop|million pound drop
Eggheads
A Question of Sport|question of sport
They Think It's All Over
Never Mind the Buzzcocks|buzzcocks
Richard Osman's House of Games|house of games
Limitless Win|ant & dec's limitless win
Michael McIntyre's The Wheel|the wheel
In for a Penny
Tenable
Bridge of Lies
Impossible
Golden Balls
The Bank Job
Who Dares Wins
Total Blackout|blackout
Celebrity Family Feud
Celebrity Jeopardy!|celebrity jeopardy
Celebrity Wheel of Fortune
Rock & Roll Jeopardy!|rock and roll jeopardy
Jeopardy! Masters|jeopardy masters
Pop Culture Jeopardy!|pop culture jeopardy
Sports Jeopardy!|sports jeopardy
Jep!|jep
Wheel 2000
The Titan Games|titan games
Ultimate Tag
Holey Moley
Don't|dont
Snake Oil
Game of Talents
Capital One College Bowl|college bowl|g.e. college bowl
Small Fortune
Family Game Fight!|family game fight
That's My Jam|thats my jam
Barmageddon
Switch
Tug of Words
Get a Clue
Divided
Winsanity
Emogenius
Hellevator
Trust Me I'm a Game Show Host|trust me im a game show host
Separation Anxiety
Face the Music
The Misery Index|misery index
Cash Cab Music
Lotería Loca|loteria loca
99 to Beat
The Traitors|traitors
Awake: The Million Dollar Game|awake
Cheat
Trivia Quest
Flinch
Born Lucky
The Big Spin|big spin
Bumper Stumpers
Definition
Talk About
Just Like Mom
Test Pattern
Kidstreet
Uh Oh!|uh oh
Video & Arcade Top 10|video and arcade top 10
Reach for the Top
Front Page Challenge
Canada's Smartest Person|canadas smartest person
Family Feud Canada
Pitfall
Acting Crazy
Inside the Box
Temptation
Hard Quiz
Spicks and Specks
Have You Been Paying Attention?|have you been paying attention
Millionaire Hot Seat|hot seat
Thank God You're Here|thank god youre here
It's a Knockout|its a knockout
Jeux Sans Frontieres|jeux sans frontières
Silent Library
Sasuke
Running Man
Wild 'n Out|wild n out
@midnight|at midnight|after midnight
You Don't Say|you dont say
Stump the Schwab
2 Minute Drill|two minute drill
Pros Vs. Joes|pros vs joes
Battle of the Network Stars
Almost Anything Goes
Dream House
Camouflage
Eye Guess
The Who, What, or Where Game|who what or where game
Three on a Match
Winning Streak
The Magnificent Marble Machine|magnificent marble machine
Musical Chairs
Pay Cards!|pay cards
Make That Spare
Bowling for Dollars
Dialing for Dollars
Stump the Stars|pantomime quiz
Masquerade Party
Juvenile Jury
Kay Kyser's Kollege of Musical Knowledge|kollege of musical knowledge
Dr. I.Q.|dr iq
Winner Take All
Break the Bank
Stop the Music
The Big Payoff
Dotto
The $64,000 Challenge|64000 challenge
Video Village
Seven Keys
Play Your Hunch
Number Please
Say When!!|say when
Missing Links
Get the Message
Call My Bluff
Snap Judgment
PDQ|p.d.q.
Personality
It Takes Two
The Movie Game
Sports Challenge
Celebrity Sweepstakes
The Diamond Head Game|diamond head game
Rhyme and Reason
The Cross-Wits|cross-wits|crosswits
Liars Club|the liars club
All-Star Blitz|all star blitz
Wordplay
Caesars Challenge|caesar's challenge
Trump Card
The Challengers
Quiz Kids Challenge
Monopoly
Boggle
Jumble
Shuffle
Debt
Inquizition
Quicksilver
Free 4 All
Hit Man
Mindreaders
Double Talk
Bargain Hunters
Bruce Forsyth's Hot Streak|hot streak
Second Chance
Second Honeymoon
Perfect Match
Couch Potatoes
Anything for Money
Fandango
Top Card
10 Seconds
Sandblast
Rumor Has It
Think Fast
Masters of the Maze
Peer Pressure
Brains & Brawn|brains and brawn
Click
Slime Time
My Family's Got Guts|my familys got guts
Webheads
Moolah Beach
Who Wants to Be a Super Millionaire|super millionaire
Splatalot!|splatalot
The Noise
Nickelodeon's Unfiltered|unfiltered
Tooned In
Keep It Spotless
Double Dare 2000
Family Double Dare
Super Sloppy Double Dare
Game Changer
Um, Actually|um actually
Make Some Noise
Hot Ones the Game Show|hot ones: the game show
The Big Fat Quiz of the Year|big fat quiz
Through the Keyhole
Give Us a Clue
Celebrity Squares
Mr. & Mrs.|mr and mrs|all star mr & mrs
Take Me Out
Dale's Supermarket Sweep
Ninja Warrior UK
The Void
Cannonball
Catchpoint
The Hit List
I Literally Just Told You
Moneyball
Sitting on a Fortune
The Answer Run
Winning Combination
Unbeatable
Decimate
Chase the Case
The Boss
Hardball
Head Hunters
Britain's Brightest Family|britains brightest family
Hive Minds
Two Tribes
Perfection
Breakaway
Pressure Pad
Secret Fortune
The Exit List|exit list
Red or Black?|red or black
Take on the Twisters
5 Gold Rings|five gold rings
Babushka
Alphabetical
Rebound
1000 Heartbeats
The Edge
Ejector Seat
Fifty Fifty|50:50
Lucky Ladders
Turnabout
Today's the Day|todays the day
Every Second Counts
Big Break
3-2-1
Punchlines
Winner Takes All
Odd One Out
Chain Letters
Talking Telephone Numbers
Runway
Raise the Roof
The Vault
Shafted
Friends Like These
Touch the Truck
Without Prejudice?|without prejudice
Wanted
Interceptor
The Adventure Game|adventure game
Ice Warriors
Incredible Games
Get Your Own Back
Raven
Jungle Run
Trapped!|trapped
Bamzooki
Crackerjack
Runaround
Cheggers Plays Pop
Screen Test
Top of the Form
Ask the Family
The Great Egg Race|great egg race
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
Sam|sam trick r treat
Amanda Young
The Bride in Black|parker crane
Jean Jacket
Rose Armitage|the armitages
Nemesis
Critters|the critters|krites
Gage Creed|church
Randall Flagg
Kurt Barlow|barlow
Children of the Corn|isaac|malachai
Carrie's mother|margaret white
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
Pablo Picasso|picasso
Vincent van Gogh|van gogh
Michelangelo
Claude Monet|monet
Rembrandt
Salvador Dali|dali
Andy Warhol|warhol
Frida Kahlo|frida|kahlo
Bob Ross
Henri Matisse|matisse
Renoir
Jackson Pollock|pollock
Georgia O'Keeffe|okeeffe|georgia okeeffe
Raphael
Banksy
Cezanne
Degas
Edvard Munch|munch
Gustav Klimt|klimt
Vermeer
Basquiat
Norman Rockwell|rockwell
Manet|edouard manet
Gauguin
Botticelli|sandro botticelli
Caravaggio
Goya
Kandinsky
Edward Hopper|hopper
Roy Lichtenstein|lichtenstein
Rothko
Magritte
Chagall
Seurat|georges seurat
Titian
El Greco
Velazquez
Hieronymus Bosch|bosch
Turner|j.m.w. turner
Whistler|james mcneill whistler
Andrew Wyeth|wyeth
Keith Haring|haring
Hokusai
Diego Rivera|rivera
Miro|joan miro
Mondrian
Donatello
Thomas Kinkade|kinkade
Grandma Moses
John Singer Sargent|sargent
Winslow Homer
Mary Cassatt|cassatt
Paul Klee|klee
Egon Schiele|schiele
Francis Bacon
Lucian Freud
David Hockney|hockney
Jasper Johns|johns
Robert Rauschenberg|rauschenberg
Willem de Kooning|de kooning
Cy Twombly|twombly
Gerhard Richter
Yayoi Kusama|kusama
Takashi Murakami|murakami
Kehinde Wiley
Amy Sherald
Jacob Lawrence
Grant Wood
Thomas Hart Benton
Thomas Cole
Albert Bierstadt|bierstadt
John James Audubon|audubon
Gilbert Stuart|stuart
Thomas Eakins|eakins
Maxfield Parrish
N.C. Wyeth|nc wyeth
LeRoy Neiman
Peter Max
Thomas Gainsborough|gainsborough
John Constable|constable
William Blake
Peter Paul Rubens|rubens
Anthony van Dyck|van dyck
Jan van Eyck|van eyck
Pieter Bruegel|bruegel|brueghel|pieter bruegel the elder
Albrecht Dürer|durer|albrecht durer
Hans Holbein|holbein
Frans Hals
Giotto
Fra Angelico
Tintoretto
Canaletto
Artemisia Gentileschi|gentileschi
Poussin|nicolas poussin
Fragonard|jean-honore fragonard
Jacques-Louis David|jacques louis david
Ingres|jean-auguste-dominique ingres
Delacroix|eugene delacroix
Courbet|gustave courbet
Millet|jean-francois millet
Pissarro|camille pissarro
Berthe Morisot|morisot
Toulouse-Lautrec|toulouse lautrec|henri de toulouse-lautrec
Henri Rousseau|rousseau
Modigliani|amedeo modigliani
Braque|georges braque
Duchamp|marcel duchamp
Max Ernst
Malevich|kazimir malevich
Tamara de Lempicka|lempicka
Fernando Botero|botero
David Alfaro Siqueiros|siqueiros
José Clemente Orozco|orozco
Hilma af Klint
Helen Frankenthaler|frankenthaler
Lee Krasner|krasner
Alice Neel
Faith Ringgold
Shepard Fairey
KAWS|kaws
Wyland
Masaccio
Piero della Francesca
Paolo Uccello|uccello
Andrea Mantegna|mantegna
Giovanni Bellini|bellini
Giorgione
Correggio
Parmigianino
Veronese|paolo veronese
Tiepolo|giovanni battista tiepolo
Guido Reni|reni
Annibale Carracci|carracci
Rogier van der Weyden|van der weyden
Hans Memling|memling
Lucas Cranach|cranach
Matthias Grunewald|grünewald|grunewald
Jan Steen|steen
Pieter de Hooch|de hooch
Jacob van Ruisdael|ruisdael
Judith Leyster|leyster
Rachel Ruysch|ruysch
Claude Lorrain|lorrain
Georges de La Tour|de la tour
Jean-Antoine Watteau|watteau
Francois Boucher|boucher
Jean-Baptiste-Simeon Chardin|chardin
Elisabeth Vigee Le Brun|vigée le brun|vigee le brun
Theodore Gericault|géricault|gericault
Camille Corot|corot
Honore Daumier|daumier
Rosa Bonheur|bonheur
William-Adolphe Bouguereau|bouguereau
Jean-Leon Gerome|gérôme|gerome
Alfred Sisley|sisley
Gustave Caillebotte|caillebotte
Eva Gonzales
Paul Signac|signac
Pierre Bonnard|bonnard
Edouard Vuillard|vuillard
Odilon Redon|redon
Gustave Moreau|moreau
Andre Derain|derain
Maurice de Vlaminck|vlaminck
Raoul Dufy|dufy
Juan Gris|gris
Fernand Leger|léger|leger
Robert Delaunay|delaunay
Sonia Delaunay
Francis Picabia|picabia
Chaim Soutine|soutine
Giorgio De Chirico|de chirico
Umberto Boccioni|boccioni
Giorgio Morandi|morandi
Oskar Kokoschka|kokoschka
Ernst Ludwig Kirchner|kirchner
Franz Marc|marc
August Macke|macke
Emil Nolde|nolde
Max Beckmann|beckmann
Otto Dix|dix
George Grosz|grosz
Theo Van Doesburg|van doesburg
Yves Tanguy|tanguy
Paul Delvaux|delvaux
Leonora Carrington|carrington
Remedios Varo|varo
Dorothea Tanning|tanning
Bridget Riley|riley
Peter Blake
Frank Auerbach|auerbach
L.S. Lowry|ls lowry|lowry
Stanley Spencer
Joshua Reynolds|reynolds
William Hogarth|hogarth
George Stubbs|stubbs
John Everett Millais|millais
Dante Gabriel Rossetti|rossetti
William Holman Hunt
Edward Burne-Jones|burne-jones
John William Waterhouse|waterhouse
Lawrence Alma-Tadema|alma-tadema
Frederic Leighton|leighton
Frederic Edwin Church|frederic church|church
Thomas Moran|moran
George Caleb Bingham|bingham
John Singleton Copley|copley
Benjamin West
Charles Willson Peale|peale
John Trumbull|trumbull
Emanuel Leutze|leutze
Frederic Remington|remington
Charles M. Russell|charles russell
George Catlin|catlin
Childe Hassam|hassam
William Merritt Chase|chase
Robert Henri|henri
George Bellows|bellows
John Sloan|sloan
Marsden Hartley|hartley
Charles Demuth|demuth
Stuart Davis
Arthur Dove|dove
John Steuart Curry
Jamie Wyeth
Horace Pippin|pippin
Romare Bearden|bearden
Alma Thomas
Kerry James Marshall
Kara Walker
Mark Bradford
Franz Kline|kline
Robert Motherwell|motherwell
Barnett Newman|newman
Clyfford Still|still
Arshile Gorky|gorky
Hans Hofmann|hofmann
Joan Mitchell|mitchell
Agnes Martin
James Rosenquist|rosenquist
Tom Wesselmann|wesselmann
Wayne Thiebaud|thiebaud
Ed Ruscha|ruscha
Richard Diebenkorn|diebenkorn
Frank Stella|stella
Ellsworth Kelly|kelly
Josef Albers|albers
Ad Reinhardt|reinhardt
Sol LeWitt|lewitt
Chuck Close|close
Alex Katz|katz
Philip Guston|guston
Anselm Kiefer|kiefer
Sigmar Polke|polke
Georg Baselitz|baselitz
Neo Rauch|rauch
Yoshitomo Nara|nara
Hiroshige|utagawa hiroshige
Utamaro|kitagawa utamaro
Sesshu|sesshū toyo
Zhang Daqian
Qi Baishi
Xu Beihong
Ai Weiwei
Raja Ravi Varma|ravi varma
M.F. Husain|mf husain|husain
Amrita Sher-Gil|sher-gil
Rufino Tamayo|tamayo
Wifredo Lam|lam
Tarsila do Amaral|tarsila
Roberto Matta|matta
Joaquin Sorolla|sorolla
Francisco de Zurbaran|zurbarán|zurbaran
Bartolome Esteban Murillo|murillo
Jusepe de Ribera|ribera
Antoni Tapies|tàpies|tapies
Ilya Repin|repin
Ivan Aivazovsky|aivazovsky
Ivan Shishkin|shishkin
Andrei Rublev|rublev
Natalia Goncharova|goncharova
Caspar David Friedrich|friedrich
Arnold Bocklin|böcklin
Ferdinand Hodler|hodler
Akseli Gallen-Kallela|gallen-kallela
Anders Zorn|zorn
Carl Larsson|larsson
Vilhelm Hammershoi|hammershøi|hammershoi
Alphonse Mucha|mucha
Tom Thomson
Emily Carr|carr
Lawren Harris
Sidney Nolan|nolan
Arthur Boyd
Damien Hirst|hirst
Jeff Koons|koons
Margaret Keane|keane
Patrick Nagel|nagel
Alex Grey
H.R. Giger|hr giger|giger
Frank Frazetta|frazetta
Boris Vallejo|vallejo
George W. Bush|george bush
Winston Churchill|churchill
Tony Bennett
Bob Dylan
Jim Carrey
Sylvester Stallone|stallone
Anthony Hopkins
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
Happy Gilmore
Billy Madison
The Waterboy|waterboy
Big Daddy
The Wedding Singer|wedding singer
50 First Dates|fifty first dates
Grown Ups
Click
Mr. Deeds
Anger Management
The Longest Yard|longest yard
Uncut Gems
Hustle
Murder Mystery
Little Nicky
Punch-Drunk Love|punch drunk love
Just Go with It
Blended
Jack and Jill
That's My Boy|thats my boy
Pixels
Hotel Transylvania 2
Hotel Transylvania 3
Murder Mystery 2
Bulletproof
Zookeeper
Hotel Transylvania
You Don't Mess with the Zohan|zohan|dont mess with the zohan
Bedtime Stories
Funny People
I Now Pronounce You Chuck & Larry|chuck and larry
Spanglish
Eight Crazy Nights
Hubie Halloween
The Do-Over|do over
Grown Ups 2
Happy Gilmore 2
Leo
Spaceman
Airheads
The Ridiculous 6|ridiculous six
Sandy Wexler
Reign Over Me
You Are So Not Invited to My Bat Mitzvah|bat mitzvah
The Week Of
The Meyerowitz Stories|meyerowitz stories
Men, Women & Children|men women and children
The Cobbler|cobbler
Jay Kelly
Coneheads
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
Lettuce wraps
Scallion pancake|scallion pancakes
Bao|pork bun|bao bun
Soup dumplings|xiao long bao|xlb
Dan dan noodles|dan dan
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
Chinese donuts|sugar donuts|chinese donut|chinese doughnuts
Lion's head meatballs|lions head
Char siu|bbq pork
Brown rice
Pan-fried noodles
Beef with snow peas
Sweet and sour shrimp
Kung pao shrimp
Triple Delight
Seafood Delight
Dragon and Phoenix
Subgum
Home style tofu|bean curd home style
Chinese broccoli|gai lan
Wonton noodle soup
Beef noodle soup
House special soup
Sizzling rice soup
Zongzi
Yat gaw mein|yakamein
Wonton strips
House special fried rice|young chow fried rice|yangzhou fried rice
Cold sesame noodles|sesame noodles
Zha jiang mian|zhajiangmian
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
Soy sauce chicken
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
Chow mein sandwich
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
Sweet and sour chicken balls|chicken balls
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
Bell-bottoms|bell bottoms
Henley
Flannel
Tunic
Shawl|wrap
Cape|cloak
Kimono
Sari|saree
Toga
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
Overcoat|topcoat
Caftan|kaftan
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
Sweater vest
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
