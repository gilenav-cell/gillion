def S(t):
    return [x.strip() for x in t.replace('\n', ' ').split(';') if x.strip()]

SPEC = {
 'cereal': [('@', S("""Cheerios; Honey Nut Cheerios; Frosted Flakes; Lucky Charms; Froot Loops|fruit loops; Cinnamon Toast Crunch; Cap'n Crunch|captain crunch|capn crunch; Rice Krispies; Corn Flakes|kellogg's corn flakes; Raisin Bran; Special K; Frosted Mini-Wheats|mini wheats|frosted mini wheats;
    Cocoa Puffs; Cocoa Pebbles; Fruity Pebbles; Trix; Apple Jacks; Corn Pops; Honey Bunches of Oats; Life; Chex|rice chex|corn chex|wheat chex; Kix; Reese's Puffs|reeses puffs; Cookie Crisp; Golden Grahams; Honeycomb; Honey Smacks|sugar smacks|smacks;
    Golden Crisp|super sugar crisp|sugar crisp; Count Chocula; Franken Berry|frankenberry; Boo Berry|booberry; Grape-Nuts|grape nuts; Total; Wheaties; Shredded Wheat; Fiber One; All-Bran|all bran; Raisin Nut Bran; Cracklin' Oat Bran|cracklin oat bran; Smart Start;
    Product 19; Crispix; Kashi GoLean|kashi|golean; Oatmeal Squares|quaker oatmeal squares; Quaker Oh's|oh's|ohs; King Vitaman; Waffle Crisp; Alpha-Bits|alpha bits; French Toast Crunch; Peanut Butter Crunch|peanut butter cap'n crunch; Crunch Berries|cap'n crunch's crunch berries;
    Oops! All Berries|oops all berries; Berry Berry Kix; Cocoa Krispies; Frosted Krispies; Rice Krispies Treats Cereal|rice krispies treats; Krave; Marshmallow Mateys; Golden Puffs; Tootie Fruities|tootie fruities; Fruity Dyno-Bites|dyno bites|dyno-bites;
    Cocoa Dyno-Bites; Malt-O-Meal|malt o meal; Cream of Wheat; Oatmeal|quaker oats|oats; Farina; Muesli; Granola; Alpen; Weetabix; Shreddies; Multi Grain Cheerios|multigrain cheerios; Frosted Cheerios; Apple Cinnamon Cheerios;
    Chocolate Cheerios; Fruity Cheerios; Honey Nut Chex; Chocolate Chex; Cinnamon Chex; Puffed Rice; Puffed Wheat; Cinnamon Life; Honey Kix; Basic 4; Oatmeal Crisp; Raisin Bran Crunch; Great Grains; Banana Nut Crunch;
    Blueberry Morning; Cranberry Almond Crunch; Just Right; Mueslix; Cinnabon cereal|cinnabon; Eggo cereal|eggo; Pop-Tarts cereal|pop-tarts crunch|pop tarts cereal; Nutter Butter cereal|nutter butter; Oreo O's|oreo os; Chips Ahoy! cereal|chips ahoy cereal;
    Sour Patch Kids Cereal; Smorz|smorz cereal; S'mores Crunch|s'mores grahams|smores crunch; Cinnamon Mini Buns|mini buns;
    C-3PO's|c3pos; Mr. T Cereal|mr t cereal; Urkel-Os|urkel os; Nintendo Cereal System; Teenage Mutant Ninja Turtles cereal|ninja turtles cereal; Ghostbusters cereal; Pac-Man cereal; Smurf-Berry Crunch|smurf berry crunch; Donkey Kong cereal; Gremlins Cereal;
    Strawberry Shortcake Cereal; Nerds cereal; Ice Cream Cones cereal; OJ's; Sprinkle Spangles; Hidden Treasures; Kaboom; Quisp; Quake; Freakies; Crazy Cow; Fruit Brute|frute brute;
    Yummy Mummy|fruity yummy mummy; Pink Panther Flakes; Sir Grapefellow; Baron von Redberry; Punch Crunch; Vanilly Crunch; Cinnamon Crunch; Christmas Crunch;
    Fruity Marshmallow Krispies; Razzle Dazzle Rice Krispies; Strawberry Rice Krispies|strawberry krispies; Bigg Mixx; Nut & Honey Crunch|nut and honey; Double Dip Crunch; 100% Bran;
    Bran Flakes; Fruit & Fibre|fruit and fibre; Sugar Puffs|honey monster puffs; Coco Pops; Ricicles; Frosties; Crunchy Nut|crunchy nut cornflakes; Golden Nuggets; Nesquik Cereal|nesquik; Chocapic; Lion cereal; Cini Minis|cini-minis;
    Curiously Cinnamon; Weetos; Ready Brek; Oatibix; Corn Bran; Cascadian Farm; Nature's Path|natures path; Barbara's Puffins|puffins; Kashi Heart to Heart|heart to heart;
    Ezekiel 4:9 cereal|ezekiel cereal; Bear Naked; Magic Spoon; Three Wishes; Catalina Crunch; Special K Red Berries|red berries; Vector; Chocolate Lucky Charms;
    Chocolate Frosted Flakes; Cinnamon Frosted Flakes; Frosted Toast Crunch; Chocolate Toast Crunch; Peanut Butter Toast Crunch; Apple Cinnamon Toast Crunch; Churros Cereal;
    Honey Maid S'mores|honey maid smores; Wheat Honeys; Rice Honeys; Sugar Jets|jets; Twinkles; Wackies; Puffa Puffa Rice;
    Concentrate; Pep|pep wheat flakes; Post Toasties|toasties; Grape-Nuts Flakes|grape nuts flakes; Team Flakes|team; Heartland; Halfsies; Country Morning; Buc Wheats|buc-wheats; Clusters; Triples;
    Fingos; Circus Fun; Dino Pebbles; Ripple Crisp; Wheat Hearts; Wheatena; Maypo; Cocoa Wheats; Ralston"""))],
 'cheese': [('@', S("""Cheddar; Mozzarella; Swiss; American|american cheese; Parmesan|parmigiano-reggiano|parmigiano reggiano|parmigiano; Provolone; Gouda; Brie; Feta; Blue cheese|bleu cheese|blue; Pepper Jack|pepperjack; Monterey Jack|jack; Colby; Colby Jack|colby-jack|cojack;
    Muenster|munster; Havarti; Gruyère|gruyere; Goat cheese|chèvre|chevre; Cream cheese; Cottage cheese; Ricotta; String cheese; Camembert; Gorgonzola; Roquefort; Stilton; Asiago; Romano|pecorino romano|pecorino; Manchego; Fontina; Emmental|emmentaler|emmenthal;
    Edam; Jarlsberg; Limburger; Mascarpone; Burrata; Halloumi; Paneer; Queso fresco; Cotija; Oaxaca|queso oaxaca; Queso blanco; Panela|queso panela; Chihuahua cheese|queso chihuahua|chihuahua; Asadero; Velveeta; Cheese curds|curds; Nacho cheese;
    Cheez Whiz|cheese whiz; Easy Cheese|spray cheese; Farmer Cheese|farmer's cheese; Neufchâtel|neufchatel; Boursin; Brick cheese|brick; Longhorn; Port Salut; Taleggio; Raclette; Comté|comte; Reblochon; Époisses|epoisses; Morbier;
    Tomme|tomme de savoie; Cantal; Mimolette; Saint-André|saint andre|st. andre; Saint-Nectaire|saint nectaire; Pont-l'évêque|pont l'eveque; Livarot; Brillat-Savarin|brillat savarin; Bleu d'Auvergne|bleu d'auvergne; Fourme d'Ambert; Ossau-Iraty|ossau iraty;
    Beaufort; Appenzeller; Tête de Moine|tete de moine; Vacherin|vacherin mont d'or; Sbrinz; Tilsit|tilsiter; Butterkäse|butterkase; Cambozola; Quark; Leerdammer; Maasdam; Leyden|leiden; Old Amsterdam;
    Danish blue|danablu; Esrom; Gjetost|brunost|brown cheese; Västerbotten|vasterbotten; Juustoleipä|bread cheese|juustoleipa; Grana Padano; Caciocavallo; Scamorza; Stracchino; Stracciatella;
    Robiola; Bel Paese; Montasio; Piave; Ricotta salata; Pecorino Toscano; Pecorino Sardo; Caciotta; Mahón|mahon; Idiazabal|idiazábal; Cabrales; Tetilla; Zamorano; Roncal; Murcia Al Vino|drunken goat;
    Serra da Estrela; São Jorge|sao jorge; Kasseri; Kefalotyri; Graviera; Mizithra|myzithra; Manouri; Kashkaval; Sirene; Labneh; Akkawi|ackawi; Nabulsi; Shanklish; Chhena|chenna;
    Cheshire; Red Leicester; Double Gloucester; Wensleydale; Lancashire; Caerphilly; Derby|sage derby; Cornish Yarg|yarg; Shropshire Blue; Stinking Bishop; Dunlop; Dubliner; Cashel Blue; White Stilton; Cotswold;
    Smoked gouda; Smoked cheddar; Sharp cheddar; White cheddar; Mild Cheddar; Baby Swiss; Lacey Swiss|lacy swiss; Marble cheese|marble cheddar|marble; Hoop cheese; Pimento cheese; Beer cheese; Pub cheese; Port wine cheese|port wine;
    Fromage Blanc; Cup Cheese; Liederkranz; Teleme; Dry Jack; Humboldt Fog; Maytag Blue; Point Reyes Blue|point reyes; Rogue River Blue; Cougar Gold; Pinconning; Tillamook; Babybel|mini babybel;
    Laughing Cow|the laughing cow; Kraft Singles|singles; Government cheese; Vegan Cheese; Bocconcini; Fior di latte; Buffalo mozzarella|mozzarella di bufala; Smoked mozzarella; Fresh mozzarella; Quesillo; Requesón|requeson;
    Queso añejo|queso anejo|anejo; Queso de bola; Kesong puti; Yak Cheese|chhurpi; Bryndza; Oscypek; Liptauer; Tvorog; Suluguni; Beyaz Peynir; Kaşar|kasar;
    Herve; Maroilles; Chimay; Passendale; Aged Gouda; Goat gouda; Saga Blue|saga; Castello; Fontal; Fontinella; Alpine Cheese"""))],
 'pasta': [('@', S("""Spaghetti; Penne; Fettuccine|fettuccini|fettucine; Linguine|linguini; Macaroni|elbow macaroni|elbows; Rigatoni; Lasagna|lasagne; Ravioli; Tortellini; Angel hair|capellini|angel hair pasta; Farfalle|bow tie|bowtie|bow ties; Rotini; Fusilli; Ziti;
    Orzo; Gnocchi; Orecchiette; Pappardelle; Tagliatelle; Bucatini; Manicotti; Cannelloni; Shells|conchiglie|shell pasta; Jumbo shells|stuffed shells|conchiglioni; Cavatappi|cellentani; Ditalini; Vermicelli; Gemelli; Campanelle; Radiatori|radiatore;
    Rotelle|wagon wheels|ruote; Tortelloni; Agnolotti; Cappelletti; Mezzaluna|mezzelune; Paccheri; Mostaccioli; Penne rigate; Penne Lisce; Mafaldine|mafalda|reginette; Casarecce; Cavatelli; Strozzapreti; Trofie; Garganelli; Maltagliati;
    Fregola|fregula; Pastina; Acini di pepe; Stelline|stars|little stars; Alphabet pasta|alphabets|abc pasta; Anelli|anelletti|rings; Tubetti|tubettini; Egg noodles; Spätzle|spaetzle|spatzle; Ramen; Udon; Soba; Rice noodles; Lo mein; Chow mein; Glass noodles|cellophane noodles;
    Couscous|israeli couscous|pearl couscous; Spaghettini; Spaghettoni; Bigoli; Pici; Chitarra|spaghetti alla chitarra; Tagliolini|taglierini; Tonnarelli; Trenette; Bavette; Lasagnette; Pizzoccheri; Scialatielli; Strangozzi;
    Fileja; Busiate; Lagane; Testaroli; Corzetti|croxetti; Farfalline; Farfalloni; Fusilli bucati|fusilli col buco; Fusilli lunghi|long fusilli; Calamarata; Candele; Zitoni; Maccheroni|maccheroncelli;
    Sedani|sedanini; Tortiglioni; Elicoidali; Mezze maniche; Mezzi rigatoni; Lumache; Lumaconi; Pipe rigate|pipette; Chifferi; Gomiti; Creste di gallo; Torchio|torchietti; Gigli; Fiori; Riccioli; Trottole; Vesuvio; Cencioni;
    Foglie d'ulivo|foglie d'ulivo; Malloreddus|gnocchetti sardi; Culurgiones; Pansotti; Casoncelli|casunziei; Anolini; Caramelle; Fagottini; Sacchetti|sacchettini|purses; Tortelli; Raviolini; Plin|agnolotti del plin;
    Pierogi; Pelmeni; Manti; Kreplach; Wontons|wonton; Whole wheat pasta|whole wheat; Chickpea Pasta; Zoodles|zucchini noodles; Shirataki;
    Tri-color rotini|tricolor rotini; Squid ink pasta|nero di seppia; Egg Pasta|pasta all'uovo; Quadretti|quadrucci; Grattini; Risoni; Semi di melone; Puntalette; Ditali;
    Ditaloni; Conchigliette|small shells; Strascinati; Capunti; Cicatelli; Gnudi; Passatelli; Ziti Rigati; Perciatelli;
    Fideo|fideos; Kluski; Somen; Mei Fun|rice vermicelli; Ho Fun|chow fun; SpaghettiOs|spaghettios|spaghetti-os"""))],
 'veg': [('@', S("""Carrot|carrots; Broccoli; Potato|potatoes; Tomato|tomatoes; Lettuce; Onion|onions; Corn; Cucumber|cucumbers; Spinach; Celery; Peas|green peas|pea; Green beans|green bean|string beans; Bell pepper|bell peppers|pepper|peppers|green pepper|red pepper;
    Cauliflower; Cabbage; Zucchini; Asparagus; Brussels sprouts|brussel sprouts; Kale; Sweet potato|sweet potatoes; Squash; Eggplant|aubergine; Mushroom|mushrooms; Garlic; Beet|beets|beetroot; Radish|radishes; Turnip|turnips; Pumpkin; Okra; Artichoke|artichokes;
    Leek|leeks; Scallion|scallions|green onion|green onions|spring onion; Shallot|shallots; Parsnip|parsnips; Rutabaga|swede; Yam|yams; Collard greens|collards; Swiss chard|chard; Arugula|rocket; Bok choy|pak choi; Romaine|romaine lettuce; Iceberg lettuce|iceberg;
    Butternut squash; Acorn squash; Spaghetti squash; Yellow squash|summer squash; Jalapeño|jalapeno|jalapenos; Habanero; Poblano; Serrano; Chili pepper|chile|chili|chilies; Lima beans|butter beans; Edamame|soybeans; Snap peas|sugar snap peas; Snow peas;
    Black-eyed peas|black eyed peas; Chickpeas|garbanzo beans; Lentils; Kidney beans; Black beans; Pinto beans; Fava Beans|broad beans; Wax beans; Watercress; Endive; Radicchio; Escarole; Frisée|frisee; Mustard greens; Turnip greens;
    Beet greens; Dandelion greens; Broccolini; Broccoli rabe|rapini; Kohlrabi; Fennel; Celeriac|celery root; Jicama|jícama; Daikon; Horseradish; Ginger; Water chestnut|water chestnuts; Bamboo shoots; Bean sprouts|sprouts; Alfalfa sprouts; Napa cabbage|chinese cabbage;
    Red cabbage|purple cabbage; Savoy cabbage; Red onion; Sweet Onion|vidalia onion|vidalia; Pearl onion|pearl onions; Chives; Ramps; Garlic scapes; Fiddleheads|fiddlehead ferns; Nopales|cactus; Chayote; Tomatillo|tomatillos; Plantain|plantains;
    Cassava|yuca|manioc; Taro; Lotus root; Burdock|gobo; Salsify; Sunchoke|jerusalem artichoke|sunchokes; Hearts of palm; Rhubarb; Sorrel; Purslane; Mizuna; Tatsoi; Mâche|mache|lamb's lettuce; Butter lettuce|bibb lettuce|boston lettuce; Red leaf lettuce|green leaf lettuce|leaf lettuce;
    Microgreens; Cherry tomato|cherry tomatoes|grape tomatoes; Roma tomato|plum tomato; Beefsteak Tomato; Russet potato|russet; Red potato|red potatoes; Yukon Gold|yukon gold potato; Fingerling potato|fingerlings;
    New potatoes; Baby Carrots; Banana pepper|banana peppers; Pepperoncini; Anaheim pepper|anaheim; Cubanelle; Shishito|shishito peppers; Ghost pepper; Pimento|pimiento; Delicata squash|delicata; Kabocha; Hubbard squash;
    Pattypan squash|pattypan; Bitter melon|bitter gourd; Winter Melon; Chinese Broccoli|gai lan; Choy sum; Water Spinach|kangkong|morning glory; Long beans|yardlong beans; Japanese Eggplant;
    Shiitake; Portobello|portabella; Cremini|crimini|baby bella; Oyster mushroom|oyster mushrooms; Enoki; Chanterelle; Morel|morels; Porcini; Button mushroom|white mushroom; Truffle|truffles; Seaweed|nori|kelp; Samphire|sea beans;
    Wasabi; Cardoon; Celtuce; Romanesco; Rainbow Chard; Lacinato kale|dinosaur kale|tuscan kale; Mung beans; Cannellini Beans|white beans;
    Pigeon Peas|gandules; Field peas|cowpeas; Crowder peas; Split peas; Pea Shoots; Corn on the cob|sweet corn; Baby corn; Hominy; Maize; Malanga|yautia;
    Ube|purple yam; Oca; Parsley Root; Chicory; Puntarelle; Nettles|stinging nettles; Amaranth Greens|callaloo; Moringa|drumstick; Methi|fenugreek leaves"""))],
 'spice': [('@', S("""Salt; Pepper|black pepper; Garlic powder|garlic; Onion powder; Paprika; Cinnamon; Oregano; Basil; Cumin; Chili powder; Parsley; Thyme; Rosemary; Ginger; Nutmeg; Cayenne|cayenne pepper; Red pepper flakes|crushed red pepper; Bay leaf|bay leaves;
    Cilantro|coriander leaves; Coriander|coriander seed; Dill; Sage; Mint; Turmeric; Cloves|clove; Vanilla; Saffron; Cardamom; Allspice; Curry powder|curry; Mustard seed|mustard|dry mustard|mustard powder; Fennel|fennel seed; Tarragon; Marjoram; Chives;
    Italian seasoning; Old Bay|old bay seasoning; Taco seasoning; Cajun seasoning|creole seasoning; Poultry seasoning; Pumpkin pie spice|pumpkin spice; Lemon pepper; Seasoned salt|lawry's|seasoning salt; Everything bagel seasoning|everything seasoning|everything but the bagel;
    Garlic salt; Celery Salt; Celery seed; White pepper; Smoked paprika|pimentón|pimenton; Star anise; Anise|aniseed; Caraway|caraway seeds; Poppy seed|poppy seeds; Sesame seed|sesame seeds|sesame; Juniper berries|juniper; Sumac; Za'atar|zaatar;
    Garam masala; Chinese five spice|five spice|five-spice powder; Herbes de Provence|herbs de provence; Fenugreek; Asafoetida|hing; Nigella seeds|nigella|kalonji; Ajwain|carom seeds; Amchur|amchoor|mango powder; Mace; Lavender; Lemongrass; Kaffir lime leaves|makrut lime leaves|lime leaves;
    Galangal; Thai basil; Holy basil|tulsi; Curry leaves; Epazote; Mexican oregano; Achiote|annatto; Chipotle|chipotle powder; Ancho|ancho chili powder|ancho chile; Guajillo; Aleppo pepper|aleppo; Gochugaru; Szechuan peppercorn|sichuan peppercorn|sichuan pepper;
    Pink peppercorn|pink peppercorns; Long Pepper; Grains of paradise; Tonka Bean; Wasabi; Horseradish; Savory|summer savory; Chervil; Lovage; Sorrel; Lemon balm; Lemon verbena; Hyssop;
    Peppermint; Spearmint; Chamomile; Licorice Root|licorice; Sassafras|filé|file powder|gumbo filé; Cream of tartar; MSG|accent; Adobo|adobo seasoning; Sazón|sazon; Tajín|tajin; Jerk seasoning|jerk; Berbere; Ras el hanout;
    Baharat; Dukkah; Harissa; Shichimi togarashi|togarashi; Furikake; Tandoori Masala|tandoori; Chaat masala; Panch phoron|panch phoran; Quatre épices|quatre epices; Mixed spice; Apple pie spice;
    Mulling spices; Pickling spice; Steak seasoning|montreal steak seasoning|montreal seasoning; Blackening Seasoning|blackened seasoning; Fajita seasoning; Chile De Árbol|chile de arbol; Black Cardamom;
    Black Salt|kala namak; Sea salt; Kosher salt; Himalayan pink salt|pink salt|himalayan salt; Fleur de sel; Smoked salt; Truffle salt; Dried Onion|minced onion; Dill seed; Fennel Pollen; Angelica; Rue;
    Shiso|perilla; Culantro|recao; Vietnamese coriander|rau ram; Pandan; Safflower; Cassia; Cinnamon Stick|cinnamon sticks; Vanilla bean;
    Garlic pepper; Sour Salt; Peppercorn|peppercorns; Bouquet garni; Fines herbes; Mrs. Dash|mrs dash|dash;
    Tony Chachere's|tony chachere's|tony's; Slap Ya Mama; Rubbed Sage; Winter savory; Nasturtium"""))],
}
import json
_A = json.load(open('anchors.json'))
SPEC = {ds: [(_A[ds] if a.startswith('@') else a, l) for a, l in g] for ds, g in SPEC.items()}
