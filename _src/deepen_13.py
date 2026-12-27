def S(t):
    return [x.strip() for x in t.replace('\n', ' ').split(';') if x.strip()]

SPEC = {
 'magazine': [('Car and Driver', S("""Variety; Billboard; Spin; Vibe; XXL; The Source; Hustler; Penthouse; FHM; Men's Journal; Outside; Runner's World; Muscle & Fitness|muscle and fitness; Shape; Self;
    Prevention; Health; Allure; InStyle; Marie Claire; Redbook; Woman's Day; Family Circle; Ladies' Home Journal; Real Simple; Country Living; HGTV Magazine; House Beautiful;
    Architectural Digest; This Old House; Garden & Gun|garden and gun; Texas Monthly; New York|new york magazine; Travel + Leisure|travel and leisure; Conde Nast Traveler; Smithsonian;
    Scientific American; Discover; Psychology Today; National Review; Mother Jones; The Week; U.S. News & World Report|us news; Harper's; The Saturday Evening Post|saturday evening post; Look;
    Nylon; Sassy; YM; Teen; Teen People; J-14; Bop; Nickelodeon Magazine|nick magazine; Disney Adventures; Sports Illustrated Kids|si kids; Zoobooks; American Girl; Cracked; National Lampoon;
    Game Informer; Nintendo Power; PC Gamer; Inc.; Fast Company; Entrepreneur; Money; Essence; OK!; In Touch; Star; National Enquirer|the enquirer; Life & Style; Soap Opera Digest; Guideposts;
    Road & Track|road and track; Hot Rod; Lowrider; Guns & Ammo|guns and ammo; Outdoor Life; Bassmaster; Golf Magazine; Thrasher; Slam; The Ring; Cigar Aficionado; Wine Spectator;
    Cook's Illustrated; Cooking Light; Taste of Home; Food Network Magazine; Magnolia Journal; Brides; The Knot; Parenting; High Times; Playgirl; Farmer's Almanac|old farmers almanac;
    Scholastic News|weekly reader|scholastic; Costco Connection; SkyMall; Watchtower|awake""")),
              ('The Hollywood Reporter', S("""NME; Mojo; Guitar World; Guitar Player; DownBeat; Kerrang; Details; Backpacker; Bicycling; Yoga Journal; Dwell; Elle Decor; Veranda; Family Handyman;
    Fine Woodworking; Los Angeles magazine; Chicago magazine; Washingtonian; Richmond Magazine; Virginia Living; Yankee; Sunset; Midwest Living; Coastal Living; Afar; New Scientist; Mental Floss;
    The Nation; The New Republic; Reason; Foreign Affairs; The Paris Review; Collier's; McCall's; Spy; Interview; i-D; Dazed; The Face; Jane; Girls' Life; Scout Life; Cricket; Cobblestone;
    Heavy Metal; Fangoria; Starlog; Wizard; Electronic Gaming Monthly|egm; GamePro; PC Magazine|pc mag; Macworld; Byte; 2600; Kiplinger's; Barron's; Harvard Business Review|hbr; Black Enterprise;
    Latina; People en Espanol; Hola|hello; Closer; Christianity Today; Sojourners; Hadassah; Automobile; Cycle World; Easyriders; Four Wheeler; Trailer Life; Boating; Yachting; Flying;
    Model Railroader; American Rifleman; Sports Afield; In-Fisherman; Ducks Unlimited; Powder; Surfer; Transworld Skateboarding; Black Belt; Baseball Digest; The Sporting News|sporting news;
    Beckett; Pro Wrestling Illustrated|pwi; WWE Magazine; Whisky Advocate; Saveur; Gourmet; Eating Well; Martha Stewart Weddings; FamilyFun; Working Mother; Dog Fancy; Cat Fancy; Horse & Rider;
    Birds & Blooms; Audubon; Sierra; Mother Earth News; Progressive Farmer; Successful Farming; Sky & Telescope; Astronomy; Archaeology; American Heritage; Military History; Soldier of Fortune;
    The Advocate; Ms.; Utne Reader; Adbusters; Monocle; Kinfolk; Lapham's Quarterly; McSweeney's; Granta; The Believer; Juxtapoz; Artforum; ARTnews; Aperture; Popular Photography;
    Sound & Vision; Stereophile; Realtor Magazine"""))],
 'cookie': [('Rugelach', S("""Double chocolate|double chocolate chip|chocolate chocolate chip; Oatmeal chocolate chip; Peanut butter blossom|kiss cookies|hershey kiss cookies; Thumbprint|jam thumbprint;
    Gingersnap|ginger snap; Molasses; Butter cookie|danish butter cookies; Spritz; Linzer; Pizzelle; Black and white; Whoopie pie; Ladyfingers|lady fingers; Madeleines|madeleine;
    Wafer|sugar wafers|vanilla wafers|nilla wafers; Animal crackers; Graham cracker; Fig Newton; Nutter Butter; Chips Ahoy; Samoas|caramel delites; Tagalongs; Do-si-dos; Trefoils;
    Girl Scout cookies; Milano; Famous Amos; Mrs. Fields; Crumbl|crumbl cookie; Insomnia|insomnia cookies; Keebler|fudge stripes; Pecan Sandies|sandies; Lorna Doone; Biscoff|speculoos;
    Stroopwafel; Italian wedding cookies|mexican wedding cookies|russian tea cakes|wedding cookies; Red velvet cookie|red velvet; Funfetti|birthday cake cookie|confetti cookie; S'mores cookie|smores;
    No-bake cookies|no bakes|no bake; Cookie cake|cookie pizza|pizookie; Cookie dough; Lemon cookie|lemon cooler; Pumpkin cookie|pumpkin spice; Toffee cookie|heath; Oatmeal scotchies|butterscotch;
    Coconut cookie|coconut; Almond cookie|chinese almond cookie; Chocolate crinkle|crinkle cookies|crinkle; Frosted sugar cookie|lofthouse; Christmas cookies|cutout cookies|cut-out cookies;
    Iced oatmeal; Golden Oreo; Circus animal cookies|frosted animal cookies|circus animals; Teddy Grahams; Monster cookies|monster cookie; Brown butter; Sandwich cookie; Vienna Fingers; Hydrox;
    Tim Tam; Digestives|digestive biscuit|digestive""")),
            ('M&M cookie', S("""Lemonades|lemon-ups; Chessmen; Levain; E.L. Fudge|el fudge; Hobnobs; Jammie Dodgers; Custard creams; Bourbon biscuit; Jaffa Cakes; Anzac biscuits|anzac; Florentines;
    Tuile; Amaretti; Pignoli; Rainbow cookies|seven layer cookies; Cuccidati; Alfajores; Polvorones; Kourabiedes; Hamantaschen; Mandelbrot|mandel bread; Kichel; Lebkuchen; Pfeffernusse;
    Springerle; Zimtsterne; Vanillekipferl; Krumkake; Rosettes; Sandbakkels; Kolaczki|kolacky; Chrusciki|angel wings; Benne wafers; Moravian cookies|moravian spice; Hermits; Lace cookies;
    Cowboy cookies; Kitchen sink cookie|compost cookie|kitchen sink; Haystacks; Brookie; Cranberry orange|cranberry white chocolate; Grasshopper"""))],
 'hat': [('Deerstalker', S("""Dad hat; Fitted cap|fitted|new era; Flat bill; Ski mask|balaclava; Earmuffs; Trapper hat|ear flap hat; Straw hat; Boater; Derby hat|kentucky derby hat; Fascinator;
    Pillbox hat|pillbox; Floppy hat; Church hat; Veil; Durag|do-rag|do rag; Shower cap; Swim cap; Hairnet; Scrub cap|surgical cap; Sailor hat|dixie cup; Captain's hat; Police hat;
    Firefighter helmet|fireman hat; Football helmet; Bike helmet|bicycle helmet; Motorcycle helmet; Batting helmet; Army helmet; Campaign hat|drill sergeant hat|smokey bear hat|ranger hat;
    Boonie hat|boonie; Tricorn|tricorne; Stovepipe hat|lincoln hat; Coonskin cap|raccoon hat; Viking helmet; Jester hat; Dunce cap; Wizard hat; Elf hat; Propeller hat|propeller beanie;
    Cheesehead; Mickey ears|mouse ears; Flower crown; Headdress|war bonnet; Mitre|miter|pope hat; Nun's habit|habit|wimple; Stetson; Ten-gallon hat|ten gallon; Pork pie hat|porkpie;
    Flat cap|ivy cap|paddy cap; Pom-pom hat|bobble hat; Head wrap|headwrap; Headscarf|head scarf|kerchief|babushka; Sweatband; Tinfoil hat|tin foil hat; Paper crown|burger king crown|paper hat;
    Welding helmet|welding mask; Nightcap|sleep cap; Umbrella hat; Beer helmet|beer hat; Leprechaun hat; Uncle Sam hat; Pilgrim hat; Aviator cap|aviator hat|pilot helmet; Riding helmet;
    Winter hat|knit hat; Keffiyeh|shemagh""")),
         ('Rain hat', S("""Cloche; Nurse cap; Garrison cap; Patrol cap; Green beret; Kepi; Bicorne|napoleon hat; Knight helmet; Cat ears; Bunny ears; Laurel wreath; Kufi; Taqiyah; Shtreimel; Zucchetto;
    Biretta; Mantilla; Tam o'shanter|tam; Glengarry; Balmoral; Tyrolean hat|alpine hat; Bearskin; Busby; Shako; Pickelhaube; Conical hat|rice hat; Gat; Papakha; Chullo; Gaucho hat;
    Akubra|slouch hat; Cork hat; Homburg; Trilby; Snood; Sun bonnet; Beekeeper hat|bee veil|mosquito net hat; Miner's helmet; Space helmet; Racing helmet; Jockey cap; Cowl; Turkey hat"""))],
 'mexfood': [('Esquites', S("""Fish taco|fish tacos; Street tacos; Breakfast burrito; Breakfast taco; Burrito bowl; Taco salad; Black beans; Pico de gallo|pico; Sour cream; Jalapenos|jalapeno; Cilantro; Lime;
    Hot sauce|cholula|tapatio|valentina; Corn tortilla; Flour tortilla; Tortilla chips|chips; Tortilla soup; Queso fundido; Chorizo; Chicharrones|chicharron; Lengua; Pollo asado;
    Tinga|chicken tinga; Chile verde; Milanesa; Albondigas; Gordita; Sope|sopes; Chalupa; Quesabirria; Camarones a la diabla|camarones; Nopales|cactus; Charro beans|frijoles charros;
    Arroz con pollo; Arroz con leche; Pan dulce|concha|conchas; Bunuelos; Paletas|paleta; Fried ice cream; Mexican hot chocolate|champurrado|atole; Agua fresca|jamaica|agua de jamaica;
    Jarritos; Mexican Coke; Michelada; Tequila; Corona|modelo|mexican beer|cerveza; Tajin; Crunchwrap|crunchwrap supreme; Mexican pizza; Seven-layer dip|7 layer dip|seven layer dip; Bean dip;
    Walking taco; Shrimp cocktail|coctel de camaron; Caldo de pollo; Caldo de res; Sopa de fideo|fideo; Carne guisada; Mezcal; Paloma; Chamoy; Dulce de leche|cajeta""")),
             ('Flan', S("""Tripas; Cabeza; Cochinita pibil|pibil; Chile colorado; Machaca; Picadillo; Huarache; Tlayuda; Tlacoyo; Memela; Panucho; Salbute; Pambazo; Cemita; Mollete; Enfrijoladas;
    Entomatadas; Enmoladas; Papadzules; Mulita; Vampiro; Gringa; Alambre; Molcajete; Parrillada; Aguachile; Pescado zarandeado; Huachinango; Rajas; Calabacitas; Frijoles borrachos; Bolillo;
    Raspado; Mangonada|chamoyada; Capirotada; Tamarindo; Tostilocos|dorilocos; Duros|duritos; Chiles en nogada; Chiles toreados; Escamoles; Chapulines; Huitlacoche; Poc chuc; Sopa de lima;
    Rosca de reyes; Pan de muerto; Mazapan; Pulparindo"""))],
 'coffee': [('Double double', S("""Vanilla latte; Caramel latte; Hazelnut latte; Iced latte; Oat milk latte; Peppermint mocha; White chocolate mocha|white mocha; Java chip|java chip frappuccino;
    Shaken espresso|brown sugar shaken espresso|iced shaken espresso; Sweet cream cold brew|vanilla sweet cream cold brew; Cold foam; Blonde roast; Dark roast; Light roast; Medium roast;
    French roast; Breakfast blend; House blend; Pike Place; French vanilla; Hazelnut coffee; Cream and sugar|coffee with cream and sugar|regular coffee|light and sweet;
    Instant coffee|nescafe|folgers crystals; K-cup|keurig|coffee pod; French press; Pour over; Espresso martini; Baileys and coffee|baileys; Bulletproof coffee|butter coffee;
    Dalgona|whipped coffee; Iced Americano; Iced mocha; Iced caramel macchiato; Iced cappuccino|iced capp; Coolatta; McCafe; Half-caff|half caff; Gingerbread latte; Eggnog latte;
    Cinnamon dolce latte; Lavender latte; Pistachio latte; Cafe con leche; Kona coffee|kona; Colombian; Arabica; Frappe|greek frappe; Bottled frappuccino; Coffee milk; Mexican coffee;
    Protein coffee|proffee; Mushroom coffee; Toffee nut latte; Honey latte; Maple latte""")),
            ('Chicory coffee', S("""Percolator coffee; Cowboy coffee; Moka pot|stovetop espresso; AeroPress; Chemex; Siphon coffee; Greek coffee; Cortadito; Colada; Cafe de olla; Cafe bombon; Carajillo;
    Spanish coffee; Egg coffee; Yuanyang; Kopi luwak|civet coffee; Kopi; Blue Mountain|jamaican blue mountain; Yirgacheffe|ethiopian; Sumatra; Robusta; Lungo; Ristretto; Doppio;
    Espresso con panna|con panna; Espresso Romano; Breve; Mochaccino; Marocchino; Bicerin; Shakerato; Freddo|freddo espresso|freddo cappuccino; Mazagran; Einspanner|vienna coffee; Galao; Bica;
    Piccolo; Long black; Gibraltar; Black eye; Dead eye; Shot in the dark; Canned coffee|boss coffee; Espresso tonic; Cascara; Spanish latte; Tiramisu latte; Raf coffee; Cafe miel"""))],
 'tea': [('Tetley', S("""Unsweet tea|unsweetened tea|unsweet; Peach tea; Raspberry tea; Sun tea; Hot tea; Decaf tea; Honey lemon tea|tea with honey; Milk tea; Thai tea|thai iced tea; Taro milk tea|taro;
    Long Island iced tea|long island; Twisted Tea; Gold Peak; Pure Leaf; Brisk; Nestea; Luzianne; Red Rose; Milo's|milos; Peace Tea; Fuze; Honest Tea; Teavana; Stash; Yogi; PG Tips;
    Yorkshire Tea|yorkshire gold|yorkshire; Constant Comment; Sleepytime; Throat Coat; Irish Breakfast; Lady Grey; Orange pekoe; Assam; Ceylon; Sencha; Yerba mate|mate; Turmeric tea|turmeric;
    Lavender; Lemongrass; Spearmint; Mint tea|moroccan mint; Echinacea; Elderberry; Dandelion; Cinnamon; Apple cinnamon; Orange spice; Vanilla chai; Chai latte; London Fog; Matcha latte;
    Blueberry; Pomegranate; Mango; Passion tea|passion fruit|passion tango; Detox tea; Sleep tea|bedtime tea; Breakfast tea; Harney & Sons|harney and sons; Traditional Medicinals;
    Republic of Tea; Turkey Hill; Hard tea""")),
         ('Tieguanyin', S("""Tejava; Ito En; Numi; Pukka; Barry's; Typhoo; Dilmah; Ahmad; Wissotzky; Tao of Tea; DavidsTea|david's tea; Smith Teamaker; Mighty Leaf; Good Earth; Smooth Move; Red Zinger;
    Lemon Zinger; Scottish Breakfast; Keemun; Lapsang souchong; Genmaicha; Hojicha; Gyokuro; Gunpowder; Dragon Well|longjing; Silver Needle; White peony|bai mu dan; Da Hong Pao; Guayusa;
    Tulsi|holy basil; Lemon balm; Nettle; Raspberry leaf; Valerian; Licorice root; Butter tea; Barley tea; Corn tea; Buckwheat tea|soba cha; Chrysanthemum; Rosehip|rose tea; Senna;
    Russian Caravan; Prince of Wales; Nilgiri; Kukicha; Bancha; Yellow tea; Cheese tea; Hong Kong milk tea; Teh tarik; Kashmiri chai|noon chai|pink tea; Sage tea; Nana tea|nana;
    Lemon verbena|louisa"""))],
}
