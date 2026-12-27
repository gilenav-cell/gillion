def S(t):
    return [x.strip() for x in t.replace('\n', ' ').split(';') if x.strip()]

SPEC = {
 'phobia': [('Dolls', S("""Hospitals|nosocomephobia|hospital; Tunnels|tunnel; Highways|freeways|the interstate|highway; Bats|chiroptophobia|bat; Worms|scoleciphobia|worm; Moths|mottephobia|moth;
    Butterflies|lepidopterophobia|butterfly; Fish|ichthyophobia; Lizards|herpetophobia|reptiles|lizard; Alligators|crocodiles|gators|alligator; Bears|bear; Wolves|lupophobia|wolf;
    Lice|bed bugs|bedbugs; Ticks|tick; Scorpions|scorpion; Centipedes|millipedes|centipede; Jellyfish; Snails and slugs|snails|slugs; Ants|myrmecophobia|ant;
    Mannequins|automatonophobia|mannequin; Puppets|pupaphobia|ventriloquist dummies|dummies; Mascots|masklophobia|people in costumes; Boats|ships|naviphobia; Car accidents|car crash|crashing|car wreck;
    The basement|basements|basement; Cemeteries|graveyards|coimetrophobia|cemetery|graveyard; Dead bodies|corpses|necrophobia; Knives|sharp objects|aichmophobia|knife; Guns|hoplophobia|gun;
    War|nuclear war|nucleomituphobia; Cancer|carcinophobia; Heart attack|cardiophobia|heart attacks; Surgery|tomophobia|anesthesia|going under; Childbirth|pregnancy|tokophobia|giving birth;
    Hell|hadephobia|going to hell; The devil|satan|demons|demonophobia|devil; The woods|forest|hylophobia|woods|forests; Outer space|space|astrophobia; Love|falling in love|philophobia;
    Nightmares|bad dreams|nightmare; Gaining weight|getting fat|obesophobia|weight gain; School|didaskaleinophobia|scolionophobia; Work|ergophobia|working; Tests|exams|testophobia|test taking;
    Going bald|baldness|phalacrophobia|bald; Being laughed at|embarrassment|humiliation|gelotophobia|being embarrassed; Being judged|judgment|criticism; Confrontation|conflict;
    Losing a loved one|losing someone|losing family; Abandonment|being abandoned; Being robbed|burglars|intruders|home invasion|break-in; Kidnapping|being kidnapped|kidnappers;
    Serial killers|murderers|being murdered|murder; Terrorism|terrorists|terrorist attack; Going to jail|jail|prison; Fainting|passing out; Math|numbers|arithmophobia;
    Phone calls|talking on the phone|telephonophobia; Robots and AI|robots|ai|artificial intelligence|robophobia; Eye contact; Ferris wheels|ferris wheel; Haunted houses|haunted house;
    Scary movies|horror movies; Hurricanes|hurricane; Floods|tsunamis|antlophobia|flood|tsunami; Quicksand; The end of the world|apocalypse|doomsday|armageddon; Decisions|decidophobia|making decisions;
    Growing up|responsibility|adulting|hypengyophobia; Trees|dendrophobia; Flowers|anthophobia; Paper|papyrophobia; Books|bibliophobia; Hair|chaetophobia|trichophobia; Teeth|odontophobia;
    Eyes|ommetaphobia; Clouds|nephophobia; Colors|chromophobia; Wind|ancraophobia|anemophobia; Rain|ombrophobia; Stairs|climacophobia|bathmophobia; Trains|siderodromophobia; Speed|tachophobia;
    God|theophobia; Church|ecclesiophobia; Vegetables|lachanophobia; Cooking|mageirocophobia; Baths|bathing|ablutophobia; Eggs|ovophobia; Bananas|bananaphobia; Dancing|chorophobia;
    Pills|swallowing pills|pharmacophobia; Poison|being poisoned|toxiphobia; Skeletons|skulls""")),
            ('Garlic', S("""Halloween|samhainophobia; Mushrooms|mycophobia; The sun|sunlight|heliophobia; The moon|selenophobia; The color yellow|xanthophobia|yellow; String|linonophobia; Knees|genuphobia;
    Chins|geniophobia; Kissing|philemaphobia; Wrinkles|rhytiphobia; Being forgotten|athazagoraphobia; Clocks|time|chronophobia; Silence|sedatephobia; Volcanoes|volcano; Fog|homichlophobia;
    Sinkholes|sinkhole; Whales|cetaphobia; Geese|goose; Cows|bovinophobia; Stickers|pittakionophobia; Ketchup|mortuusequusphobia; Feathers|pteronophobia; Opinions|allodoxaphobia;
    Everything|panophobia; Fear itself|phobias|phobophobia; Chopsticks|consecotaleophobia; Mother-in-law|pentheraphobia|in-laws|mother in law;
    A duck watching you|anatidaephobia|ducks watching you|ducks"""))],
 'beachtown': [('Fire Island', S("""Nags Head; Kitty Hawk; Kill Devil Hills; Duck; Corolla; Sandbridge; Chincoteague; Cape Charles; Rehoboth Beach|rehoboth; Bethany Beach|bethany; Dewey Beach|dewey;
    Ocean City; Hatteras|cape hatteras; Ocracoke; Emerald Isle; Wrightsville Beach|wrightsville; Carolina Beach; Topsail Beach|topsail|topsail island; Hilton Head|hilton head island;
    Tybee Island|tybee; Kiawah Island|kiawah; Folly Beach; Isle of Palms; Cocoa Beach; Daytona Beach|daytona; Key West; Miami Beach|south beach; Atlantic City; Cape May; Wildwood;
    Fort Lauderdale; Palm Beach; Boca Raton|boca; Delray Beach|delray; Jacksonville Beach|jax beach; St. Augustine|st augustine beach; Amelia Island|fernandina beach; Jekyll Island|jekyll;
    New Smyrna Beach|new smyrna; Vero Beach; Jupiter; Pompano Beach; Key Largo; Islamorada; Montauk; The Hamptons|hamptons|east hampton|southampton; Coney Island; Long Beach Island|lbi;
    Seaside Heights; Point Pleasant|point pleasant beach; Asbury Park; Avalon; Stone Harbor; Sea Isle City|sea isle; Cape Cod; Nantucket; Martha's Vineyard|marthas vineyard; Newport;
    Block Island; Hampton Beach; Old Orchard Beach; Ogunquit; Kennebunkport; Bar Harbor; North Myrtle Beach; Surfside Beach; Pawleys Island|pawleys; Murrells Inlet; Atlantic Beach;
    Oak Island; Holden Beach; Kure Beach; Surf City; Bald Head Island; Edisto Beach|edisto; Sullivan's Island|sullivans island; Fenwick Island; Lewes; Assateague;
    Buxton; Rodanthe; Avon; Hyannis; Chatham; Narragansett; Rockaway Beach|rockaway; Jones Beach; Belmar; Margate; Ventnor; Brigantine; Ocean Grove; Long Branch; Spring Lake; Manasquan""")),
               ('Ocean Isle Beach', S("""Garden City Beach|garden city; Litchfield Beach; Seabrook Island; Fripp Island; Hunting Island; Sea Island; Neptune Beach; Ponte Vedra Beach|ponte vedra;
    Flagler Beach; Ormond Beach; Melbourne Beach; Satellite Beach; Jensen Beach; Juno Beach; Deerfield Beach; Lauderdale-by-the-Sea; Hollywood Beach; Sunny Isles Beach|sunny isles; Key Biscayne;
    Marathon; Beach Haven; Lavallette; Bay Head; Sandy Hook; Long Beach; Westerly|watch hill; Misquamicut; Provincetown; Falmouth; Oak Bluffs; Edgartown; Plymouth; Hull|nantasket beach;
    Revere Beach; Gloucester; Rockport; Salisbury Beach; Plum Island; Rye; York Beach; Wells; Popham Beach; Old Saybrook; Southport; Beaufort; Morehead City; Calabash; Cherry Grove;
    Daufuskie Island|daufuskie; Carova; Salvo; Waves; Frisco; Southern Shores; Pine Knoll Shores; Indian Beach; North Topsail Beach; Caswell Beach; Pine Island"""))],
 'delimeat': [('Bresaola', S("""Roast beef; Bologna|baloney; Pastrami; Corned beef; Pepperoni; Prosciutto; Bacon; Hot dog|hot dogs|frankfurter|frank; Bratwurst|brat|brats; Italian sausage; Chorizo;
    Kielbasa|polish sausage; Andouille; Breakfast sausage; Liverwurst; Mortadella; Capicola|capocollo|gabagool; Soppressata; Genoa salami|genoa; Hard salami; Summer sausage; Beef jerky|jerky;
    Slim Jim; Spam; Pancetta; Knackwurst|knockwurst; Blood sausage|blutwurst; Boudin; Linguica; Braunschweiger; Head cheese; Olive loaf; Chicken breast|deli chicken; Honey ham;
    Black Forest ham; Virginia ham|smithfield ham; Country ham; Vienna sausage; Lil Smokies|cocktail weenies|cocktail sausages; Hot links; Scrapple; Pork roll|taylor ham;
    Lebanon bologna; Canadian bacon; Turkey bacon; Smoked turkey; Chicken sausage; Turkey sausage; Chipped beef|dried beef; Montreal smoked meat; Buffalo chicken;
    Kosher salami|hebrew national|beef salami; Tongue|beef tongue; Biltong; Jamon serrano|serrano ham|jamon; Jamon iberico|iberico ham; Speck; Coppa; Black pudding; Haggis; Bangers|banger;
    Half-smoke|half smoke; Pickle loaf|pickle and pimento loaf|pimento loaf; Tavern ham; Peppered turkey|cracked pepper turkey; Mesquite turkey; Oven roasted turkey|roast turkey""")),
              ('Cheddarwurst', S("""Lap cheong|chinese sausage; Longaniza|longganisa; Lardo; Culatello; Nduja; Finocchiona; Landjager; Cervelat; Thuringer; Mettwurst; Teewurst; Weisswurst; Bockwurst;
    Red hots; Ring bologna; Souse; Tasso; Peameal bacon; Beef bacon; Droewors; Pemmican; Salami cotto|cotto salami; Calabrese; Saucisson; Fuet; Sobrassada; Morcilla; Butifarra; Salchichon; Lomo;
    Cecina; Chistorra; Cotechino; Zampone; Luganega; Sujuk|sucuk; Basturma|pastirma; Kabanos; Krakowska; Kishka|kishke; White pudding; Cumberland sausage; Saveloy; Chipolata; Boerewors;
    Leberkase; Debrecener; Kasekrainer; Nurnberger; Jagdwurst; Sai ua; Loukaniko; Goetta; Livermush; Potted meat; Deviled ham; Rolled beef"""))],
 'florida': [('Stuart', S("""Jacksonville; Tallahassee; Fort Lauderdale; St. Petersburg|st pete; Key West; Naples; Fort Myers; Sarasota; Daytona Beach|daytona; Pensacola; Gainesville; Clearwater;
    West Palm Beach; Boca Raton|boca; Palm Beach; St. Augustine; Panama City|panama city beach; Destin; Ocala; Lakeland; Kissimmee; Cape Coral; Hialeah; Hollywood; Pompano Beach;
    Coral Gables; Miami Beach; Cocoa Beach; Melbourne; Port St. Lucie; Vero Beach; Jupiter; Delray Beach; Boynton Beach; Homestead; Key Largo; The Villages; Winter Park; Sanford;
    Titusville; Cape Canaveral; Bradenton; Venice; Punta Gorda; Port Charlotte; Marco Island; Sanibel; Tarpon Springs; Dunedin; Plant City; Winter Haven; Sebring; Okeechobee; Lake City;
    Fernandina Beach|amelia island; Cedar Key; Crystal River; Celebration; Lake Buena Vista; Mount Dora; DeLand; New Smyrna Beach; Fort Walton Beach; Coral Springs; Pembroke Pines; Aventura;
    Doral; Wellington; Palm Bay; Lehigh Acres; Islamorada; Marathon; Everglades City; Siesta Key; Anna Maria Island|anna maria; Weeki Wachee; Zephyrhills; Wesley Chapel; Clermont; Leesburg;
    Palm Coast; Deltona; Ormond Beach; Jacksonville Beach; Ponte Vedra|ponte vedra beach; Palatka; Starke; Immokalee; Belle Glade; Miramar; Davie; Weston; Plantation; Sunrise; Kendall;
    Miami Gardens; Palm Beach Gardens; Lake Worth; Riviera Beach; Largo; Brandon; Palm Harbor; New Port Richey; Spring Hill; Brooksville; Altamonte Springs; Apopka; Oviedo; Winter Garden;
    St. Cloud; Haines City; Bartow; Navarre; Seaside; Apollo Beach""")),
             ('Estero', S("""Captiva; Clewiston; Live Oak; Homosassa; Lutz; Windermere; Eustis; Flagler Beach; Mexico Beach; Port St. Joe; Crestview; Marianna; Quincy; Opa-locka; North Miami; Key Biscayne;
    Coconut Grove; Jensen Beach; Hobe Sound; Sebastian; Rockledge; Cocoa; Merritt Island; North Port; Englewood; Boca Grande; Arcadia; Wauchula; Davenport; Poinciana; Ocoee; Lake Mary; Longwood;
    Casselberry; Maitland; Tavares; Inverness; Dade City; Safety Harbor; Oldsmar; Pinellas Park; St. Pete Beach; Treasure Island; Madeira Beach; Indian Rocks Beach; Ruskin; Riverview; Palmetto;
    Longboat Key; Yeehaw Junction; Two Egg; Micanopy; Havana; Chipley; DeFuniak Springs|defuniak; Niceville; Milton; Gulf Breeze; Carrabelle; Steinhatchee; Dunnellon; Williston; Chiefland;
    High Springs; Alachua; Green Cove Springs; Orange Park; Macclenny; Lake Wales; Frostproof; Avon Park; Lake Placid; LaBelle; Moore Haven; Pahokee; Indiantown; Tequesta; Lantana;
    Hallandale Beach|hallandale; Dania Beach|dania; Tamarac; Lauderhill; Margate; Coconut Creek; Parkland; Cutler Bay; Pinecrest; Florida City; Big Pine Key; Tavernier"""))],
 'pizzatop': [('Pickles', S("""Kalamata olives|kalamata; Red onion|red onions; Caramelized onions; Fresh mozzarella|buffalo mozzarella|mozzarella; Blue cheese|bleu cheese; BBQ sauce|barbecue sauce;
    Buffalo sauce; Hot sauce|sriracha; Honey; Cherry tomatoes; Pepperoncini; Philly cheesesteak|cheesesteak; Chicken tenders|chicken fingers; Tater tots; Salmon|smoked salmon; Lobster; Walnuts;
    Pine nuts; Spam; Brisket; Carnitas; Black beans; Sour cream; Guacamole; Salsa; Spaghetti|pasta; Mashed potatoes; Brie; Cream cheese; American cheese; Swiss cheese|swiss; Pepper jack;
    Asiago; Romano|pecorino|pecorino romano; Rosemary; Parsley; Lemon; Nutella; Marshmallows; Chocolate|chocolate chips; Cinnamon sugar|cinnamon; Strawberries; Banana|bananas; Sweet potato;
    Carrots; Peas; Roasted garlic; Garlic butter; Sesame seeds; Vodka sauce; White sauce|garlic sauce; Vegan cheese|dairy-free cheese; Sardines; Calamari; Lamb; Duck; Kielbasa; Bratwurst;
    Sauerkraut; Kimchi; Curry; Coleslaw; Doritos|tortilla chips; Pastrami; Corned beef; Grapes; Peanuts; Gravy; Mayonnaise|mayo; M&Ms; Bean sprouts; Cranberries; Extra sauce;
    Italian beef; Giardiniera; Pepperoni cups|cup and char|old world pepperoni""")),
              ('Roasted red peppers', S("""Calabrian chiles|calabrian chili; Habanero; Poblano; Cherry peppers; Pumpkin; Leeks; Shallots; Fennel; Mussels; Scallops; Octopus; Squid; Caviar; Gold leaf;
    Pistachios; Kebab meat|doner|doner kebab; Nduja; Guanciale; Mortadella; Speck; Bresaola; Lardo; Short rib; Chicken tikka; Paneer; Tandoori chicken; Refried beans; Baked ziti|ziti; Beets;
    Radicchio; Escarole; Broccoli rabe|rapini; Thyme; Fig jam; Mascarpone; Stracciatella; Scamorza|smoked mozzarella; Fontina; Gruyere; Monterey Jack; Cotija; Everything bagel seasoning;
    Vegan pepperoni|plant-based sausage|beyond sausage"""))],
}
