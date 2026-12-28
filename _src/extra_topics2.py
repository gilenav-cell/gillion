# Batch 3: more one-off topics and more kinds of Closest question.
GROUP.update({'acc': 'conf', 'sec': 'conf', 'bigten': 'conf'})
KGROUP.update({'k-sbyear': 'champs', 'k-nbayear': 'champs', 'k-wsyear': 'champs',
               'k-pixar': 'movieyear', 'k-disney': 'movieyear', 'k-swfilm': 'movieyear', 'k-bestpic': 'movieyear', 'k-xmas': 'movieyear'})

simple('veg', """
Carrot|carrots
Broccoli
Potato|potatoes
Corn
Lettuce
Spinach
Onion|onions
Cucumber
Celery
Peas|pea
Green beans|green bean|string beans
Cauliflower
Bell pepper|pepper|peppers
Tomato
Asparagus
Zucchini
Kale
Cabbage
Mushroom|mushrooms
Sweet potato|yam|yams
Beans|black beans|kidney beans|pinto beans
Snap peas|sugar snap peas|snow peas
Chili pepper|hot pepper|poblano|serrano|habanero
Pickles|pickle
Lima beans|butter beans
Chickpeas|garbanzo beans
Lentils
Black-eyed peas|black eyed peas
Spaghetti squash|acorn squash
Yellow squash|summer squash
Brussels sprouts|brussel sprouts
Squash|butternut squash
Eggplant
Beet|beets
Radish
Garlic
Pumpkin
Avocado
Artichoke
Okra
Turnip
Leek
Arugula
Bok choy
Collard greens|collards
Parsnip
Jalapeno
Edamame
Scallion|green onion|green onions
Shallot
Fennel
Rutabaga
Swiss chard|chard
Kohlrabi
Watercress
Endive
Radicchio
Jicama
Rhubarb
Daikon
Broccolini|broccoli rabe|rapini
Sprouts|bean sprouts|alfalfa sprouts|microgreens
Seaweed|nori|kelp
Ginger
Horseradish
Chives
Tomatillo
Water chestnut|water chestnuts
Bamboo shoots
Baby corn
Napa cabbage
Mustard greens
Turnip greens
Dandelion greens
Escarole
Frisée|frisee
Romanesco
Yuca|cassava|yucca
Taro
Lotus root
Chayote
Nopales|cactus
Hearts of palm
Celery root|celeriac
Sunchoke|jerusalem artichoke
Salsify
Fiddleheads|fiddlehead ferns
Ramps
Cardoon
Fava beans|broad beans
Wax beans
Bitter melon
Pattypan squash|pattypan
Delicata squash|delicata
Kabocha
Sorrel
Purslane
Romaine|romaine lettuce
Iceberg lettuce|iceberg
Beet greens
Red cabbage|purple cabbage
Savoy cabbage
Red onion
Sweet Onion|vidalia onion|vidalia
Pearl onion|pearl onions
Garlic scapes
Plantain|plantains
Burdock|gobo
Mizuna
Tatsoi
Mâche|mache|lamb's lettuce
Butter lettuce|bibb lettuce|boston lettuce
Red leaf lettuce|green leaf lettuce|leaf lettuce
Cherry tomato|cherry tomatoes|grape tomatoes
Roma tomato|plum tomato
Beefsteak Tomato
Russet potato|russet
Red potato|red potatoes
Yukon Gold|yukon gold potato
Fingerling potato|fingerlings
New potatoes
Baby Carrots
Banana pepper|banana peppers
Pepperoncini
Anaheim pepper|anaheim
Cubanelle
Shishito|shishito peppers
Ghost pepper
Pimento|pimiento
Hubbard squash
Winter Melon
Chinese Broccoli|gai lan
Choy sum
Water Spinach|kangkong|morning glory
Long beans|yardlong beans
Japanese Eggplant
Shiitake
Portobello|portabella
Cremini|crimini|baby bella
Oyster mushroom|oyster mushrooms
Enoki
Chanterelle
Morel|morels
Porcini
Button mushroom|white mushroom
Samphire|sea beans
Celtuce
Rainbow Chard
Lacinato kale|dinosaur kale|tuscan kale
Pigeon Peas|gandules
Field peas|cowpeas
Crowder peas
Pea Shoots
Corn on the cob|sweet corn
Malanga|yautia
Ube|purple yam
Oca
Parsley Root
Chicory
Puntarelle
Nettles|stinging nettles
Amaranth Greens|callaloo
Moringa|drumstick
Methi|fenugreek leaves
""", ['Name a vegetable'], FOOD)
simple('pizzatop', """
Pepperoni
Sausage
Mushrooms|mushroom
Cheese|extra cheese|mozzarella
Onions|onion
Bacon
Green peppers|peppers|bell peppers
Pineapple
Olives|black olives
Ham
Chicken
Spinach
Tomatoes|tomato
Jalapenos|jalapeno
Basil
Banana peppers
Tomato sauce|marinara|red sauce|sauce
Parmesan|parm
Hot peppers|cherry peppers|pepperoncini|chili peppers
Red pepper flakes|crushed red pepper
Oregano
Anchovies|anchovy
Ground beef|beef|hamburger
Garlic
Meatballs|meatball
Canadian bacon
Feta
Artichokes|artichoke
Ricotta
Prosciutto
Salami
Pulled pork
Ranch|ranch drizzle
Alfredo sauce|white sauce|alfredo
Balsamic glaze|balsamic
Cheddar
Provolone
Gorgonzola|blue cheese
Burrata
Capicola|capocollo|gabagool
Soppressata
Pancetta
Chorizo
Potato|potatoes
Clams|clam
Avocado
Cilantro
Scallions|green onions
Pickles|pickle
Kalamata olives|kalamata
Red onion|red onions
Caramelized onions
Fresh mozzarella|buffalo mozzarella
BBQ sauce|barbecue sauce
Buffalo sauce
Hot sauce|sriracha
Cherry tomatoes
Philly cheesesteak|cheesesteak
Chicken tenders|chicken fingers
Tater tots
Salmon|smoked salmon
Walnuts
Pine nuts
Spam
Brisket
Carnitas
Black beans|beans
Sour cream
Guacamole
Salsa
Spaghetti|pasta
Mashed potatoes
Brie
Cream cheese
American cheese
Swiss cheese|swiss
Pepper jack
Asiago
Romano|pecorino|pecorino romano
Rosemary
Parsley
Lemon
Nutella
Marshmallows
Chocolate|chocolate chips
Cinnamon sugar|cinnamon
Strawberries
Sweet potato
Carrots
Peas
Roasted garlic
Garlic butter|butter
Sesame seeds
Vodka sauce
Vegan cheese|dairy-free cheese
Sardines
Calamari
Lamb
Duck|peking duck
Kielbasa
Bratwurst
Sauerkraut
Kimchi
Curry
Coleslaw
Doritos|tortilla chips
Pastrami
Corned beef
Grapes
Peanuts
Gravy
Mayonnaise|mayo
M&Ms
Bean sprouts
Cranberries
Italian beef
Giardiniera
Mac and cheese
French fries|fries
Kale
Cauliflower
Arugula
Broccoli
Eggplant
Sun-dried tomatoes|sundried tomatoes
Hot honey
Goat cheese
Pesto
Barbecue chicken|bbq chicken
Buffalo chicken
Steak
Shrimp
Zucchini
Corn
Egg
Capers
Truffle oil|truffle
Olive oil
Fig|figs
Pear
Apple
Butternut squash|squash
Brussels sprouts|brussels|sprouts
Asparagus
Tuna
Crab|lobster
Gyro meat|gyro
Taco meat|taco toppings
Hot dog|hot dogs
Lettuce|shredded lettuce
Turkey|turkey pepperoni
Tofu
Peach
Mango
Roasted red peppers
Calabrian chiles|calabrian chili|calabrian chilies
Habanero
Poblano
Pumpkin
Leeks
Shallots
Fennel
Mussels
Scallops
Octopus
Squid
Caviar
Gold leaf
Pistachios
Kebab meat|doner|doner kebab
Nduja
Guanciale
Mortadella
Speck
Bresaola
Lardo
Short rib
Chicken tikka
Paneer
Tandoori chicken
Refried beans
Baked ziti|ziti
Beets
Radicchio
Escarole
Broccoli rabe|rapini
Thyme
Fig jam
Mascarpone
Stracciatella
Scamorza|smoked mozzarella
Fontina
Gruyere
Monterey Jack
Cotija
Vegan pepperoni|plant-based sausage|beyond sausage
Green olives
Banana
Pomegranate
Cashews
Honey
Chili oil|calabrian chili oil
Andouille
Linguiça|linguica
Butter chicken
Pico De Gallo
Elote|street corn
Pierogi|pierogies
Bacon Ranch|chicken bacon ranch
Peanut Sauce
Teriyaki|teriyaki chicken
Bulgogi
Seaweed|nori
Mochi
Eel
Prawns|scampi
Crème fraîche|creme fraiche
Taleggio
Camembert
Cheese curds
Halloumi
Oaxaca Cheese
Raclette
Muenster
Seitan
Turkey sausage
Chicken sausage
Cup and char pepperoni|cup pepperoni|old world pepperoni
Sausage Crumbles
Fennel sausage
Hot sausage|spicy sausage
Sweet sausage
Breaded chicken|chicken cutlet|chicken parm
Eggplant parm|breaded eggplant
Quail Egg
Hard-boiled egg|boiled egg
Pickled onions|pickled red onions
Pickled Peppers
Garlic Confit
San Marzano tomatoes|san marzano
Roasted tomatoes
Bruschetta
Zucchini blossoms|squash blossoms
Porcini
Shiitake
Portobello|portobello mushrooms
Cremini|baby bella
Oyster mushrooms
Wild mushrooms|truffle mushrooms
Black Truffle|white truffle
Mint
Chives
Microgreens
Baby Spinach
Mixed greens|salad|caesar salad
Everything bagel seasoning
Cheese Crust
Apple Pie Filling|apple cinnamon
Oreo|oreos
Icing
Fruit|fresh fruit
""", ['Name a pizza topping'], FOOD)
simple('dessert', """
Ice cream
Cake|chocolate cake
Cookies|cookie
Brownies|brownie
Pie
Cheesecake
Cupcake|cupcakes
Donut|doughnut|donuts
Pudding
Apple pie
Tiramisu
S'mores|smores
Fudge
Milkshake
Sundae
Chocolate|chocolate bar|candy
Fruit|fresh fruit
Ice cream sandwich
Ice cream cake
Root beer float|float
Chocolate-covered strawberries|chocolate covered strawberries
Apple crisp|crisp|crumble
Snow cone|shaved ice|italian ice|water ice
Cotton candy
Caramel apple|candy apple
Cookie dough
Pound cake
Angel food cake
Creme brulee
Macarons|macaron
Cannoli
Churros|churro
Cobbler|peach cobbler
Banana pudding
Key lime pie
Pumpkin pie
Pecan pie
Gelato
Sorbet
Flan
Baklava
Eclair
Mousse|chocolate mousse
Tres leches
Carrot cake
Red velvet cake|red velvet
Lava cake
Cinnamon roll
Banana split
Funnel cake
Beignets|beignet
Crepes|crepe
Tart|fruit tart
Souffle
Strawberry shortcake|shortcake
Jello|jell-o|gelatin
Popsicle
Frozen yogurt|froyo
Rice Krispie treats|rice krispie treat|rice crispy treats|rice krispies treats
Mochi
Bread pudding
Panna cotta
Cream puff|profiterole
Whoopie pie
Blondie|blondies
Trifle
Baked Alaska
Bananas Foster
Lemon bars|lemon bar
Custard
Pavlova
Boston cream pie
Cake pops|cake pop
Coffee cake
Bundt cake
Icebox cake
Dirt cake|dirt pudding
Rice pudding
Tapioca
Sweet potato pie
Chess pie
Lemon meringue pie
Cherry pie|blueberry pie|peach pie
Cream pie|coconut cream pie|banana cream pie
French silk pie|chocolate silk pie
Mississippi mud pie|mud pie
Moon pie
Buckeyes
Truffles|chocolate truffles
Pralines
Peanut brittle|brittle
Toffee
Rugelach
Babka
Halva|halvah
Sufganiyot|jelly donut
Black and white cookie
Zeppole
Profiteroles
Macaroons
Madeleines
Tarte Tatin
Napoleon|mille feuille
Black Forest cake
Strudel|apple strudel
Sticky toffee pudding
Banoffee pie
Gulab jamun
Kulfi
Halo-halo|halo halo
Mango sticky rice
Egg tart|pastel de nata
Alfajores
Dulce de leche
Arroz con leche
Sopapillas
Knafeh|kunafa|kanafeh
Malabi|muhallebi
Turkish delight|lokum
Affogato
Spumoni
Dippin' Dots|dippin dots
Fried Oreos|deep fried oreos
Elephant ear|fried dough
Monkey bread
Dump cake
Fruit salad|ambrosia
Fruitcake
Yule log
Gingerbread
Eton mess
Lamington
Bingsu
Taiyaki
Brigadeiro
Loukoumades|lokma
Semifreddo
Zabaglione
Grasshopper pie
Shoofly pie
Hummingbird cake
Watergate salad
Sherbet
Parfait
Fried ice cream
Cherries jubilee
Tartufo
Sfogliatelle
Biscotti
Pizzelle
Struffoli
Panettone
Granita
Ice cream cone|drumstick
Klondike bar|klondike
Choco Taco
Fudgsicle|fudge pop
Creamsicle
Push-Up|push pop
Malt|malted
Blizzard|dq blizzard
McFlurry
Frosty
Concrete|frozen custard
Soft serve
Dole Whip
Leche flan
Turon
Ube Halaya
Mango pudding
Mooncake
Tangyuan
Red Bean Soup
Douhua|tofu pudding
Hotteok
Dango
Daifuku
Dorayaki
Anmitsu
Kakigori|kakigōri
Castella
Purin
Jalebi
Rasgulla
Rasmalai|ras malai
Kheer|payasam
Halwa|gajar halwa|carrot halwa
Barfi|burfi
Ladoo|laddu
Falooda
Basbousa
Ma'amoul|maamoul
Umm Ali|om ali
Qatayef|atayef
Galaktoboureko
Sholeh Zard
Faloodeh
Bastani
Malva pudding
Koeksister
Melktert|milk tart
Peppermint crisp tart
Anzac biscuits
Fairy bread
Spotted dick
Treacle tart
Bakewell tart
Jam roly-poly|roly poly
Bread and butter pudding
Christmas pudding|plum pudding|figgy pudding
Syllabub
Posset|lemon posset
Fool|gooseberry fool
Junket
Blancmange
Summer pudding
Knickerbocker glory
Arctic roll
Victoria sponge
Scones|scone
Shortbread
Cranachan
Tablet
Deep-fried Mars bar|deep fried mars bar
Sachertorte
Kaiserschmarrn
Linzer torte
Rote Grütze|rote grutze
Stollen
Lebkuchen
Stroopwafel
Poffertjes
Vla
Belgian waffle|waffle|waffles
Speculoos
Clafoutis
Île flottante|floating island|ile flottante
Opera cake
Paris-Brest
Pot De Crème|pot de creme
Crème caramel|creme caramel
Far Breton
Canelé|canele
Kouign-amann
Natillas
Crema catalana
Tarta de Santiago
Turrón|turron
Polvorones
Quindim
Pudim|pudim de leite
Chocotorta
Suspiro limeño|suspiro de limeña
Picarones
Mazamorra morada
Buñuelos|bunuelos
Capirotada
Paletas|paleta
Raspado|raspados
Mangonada|chamoyada
Fresas con crema
Gelatina|gelatina de mosaico|mosaic gelatin
Cajeta
Cocada|cocadas
Pan dulce|conchas
Rosca de reyes
Bionico|biónico
Tembleque
Arroz con dulce
Flan De Queso|cheese flan
Pastelitos|pastelito
Rum cake
Black cake
Gizzada
Grater cake
Sweet potato pudding
Toto
King cake
Doberge Cake
Snowball|sno-ball
Twinkie|twinkies
Ding Dong|ding dongs
Ho Hos|ho ho
Little Debbie|oatmeal creme pie|swiss rolls|zebra cakes|cosmic brownies
Pop-Tarts|pop tart
Oreos|oreo
Girl Scout cookies|thin mints
Kettle corn|caramel corn|popcorn
Saltwater taffy|taffy
Jell-O salad|jello salad
Strawberry pretzel salad
Poke cake
Texas sheet cake
Puppy chow|muddy buddies
No-bake cookies|no bake cookies
Seven-layer bars|magic bars|seven layer bars
Scotcheroos
Haystacks
Divinity
Bark|peppermint bark
Sugar cookies|sugar cookie
Chocolate chip cookies|chocolate chip cookie
Snickerdoodles|snickerdoodle
Cookie cake|pizookie
Dessert pizza|fruit pizza
Chocolate fondue|fondue
Chocolate fountain
Chocolate-dipped pretzels|chocolate covered pretzels
Yogurt
Applesauce
Baked apple|baked apples
Poached pear|poached pears
Peach Melba
Pear Belle Hélène|poire belle helene
Grilled Pineapple
Strawberries and cream
Whipped Cream
Turnover|apple turnover
Hand pie|fried pie
Dessert Empanada
Xango|cheesecake chimichanga
Churro Cheesecake
Sopapilla cheesecake
New York Cheesecake
Birthday cake
Wedding cake
German chocolate cake
Coconut cake
Chocolate cream pie|chocolate pie
Strawberry rhubarb pie|rhubarb pie
Peanut butter pie
Derby pie
Sugar cream pie
Buttermilk pie
After-dinner Mint|after dinner mints|mints
Fortune cookie|fortune cookies
Orange Slices|oranges
Sesame Balls|sesame ball
Che|chè
Pandan Waffle
Cendol|chendol
Ais kacang|ice kacang
Kuih|kueh
Pisang goreng|fried banana|banana fritter
Martabak Manis|terang bulan
Klepon|onde-onde
Bubur cha cha
Tub tim krob|red rubies
Coconut Ice Cream
Luk chup
Sangkaya|thai custard
Black sesame soup
Almond jelly|almond tofu
Grass jelly
Pineapple Cake|pineapple tart|pineapple tarts
Egg Waffle|bubble waffle|eggette
Mango pomelo sago|mango sago
Steamed milk pudding|double skin milk
Ginger milk curd
Put chai ko
Malay Sponge Cake|ma lai go
""", ['Name a dessert'], FOOD)
simple('breakfast', """
Eggs|egg|scrambled eggs
Bacon
Pancakes|pancake
Waffles|waffle
Cereal
Toast
Sausage
Oatmeal
Bagel
French toast
Hash browns|hashbrowns
Yogurt
Fruit|banana|berries|fresh fruit
Donut|donuts|doughnut
Coffee or juice|coffee|orange juice|oj|juice
Cinnamon roll|cinnamon rolls|cinnamon bun
Tater tots
Canadian bacon
McMuffin|egg mcmuffin|mcgriddle
Muffin
Omelet|omelette
Biscuits|biscuit
Grits
Granola
Croissant
Breakfast burrito
Avocado toast
English muffin
Smoothie
Breakfast sandwich
Home fries
Quiche
Ham
Pop-Tarts|pop tart|pop tarts
Eggs Benedict
Biscuits and gravy
Scone
Danish
Parfait
Steak and eggs
Corned beef hash|hash
Lox
Chilaquiles
Huevos rancheros
Shakshuka
Cream of Wheat
Toaster Strudel
Banana bread
Coffee cake
Scrapple
Chicken and waffles
Overnight oats
Acai bowl
Frittata
Crepes
Breakfast casserole|egg casserole|strata
Breakfast tacos|breakfast taco
Breakfast pizza
Egg bites
Pork roll|taylor ham
Grapefruit
Melon|cantaloupe
Cottage cheese
Protein shake|protein bar|granola bar
Cold pizza|leftover pizza
Apple fritter|fritter
Sticky buns|sticky bun|monkey bread
Egg in a hole|toad in the hole|egg in a basket
Blintzes|blintz
Matzo brei
Bialy
Bourekas
Jachnun
Malawach
Sabich
Kolache|kolaches
Beignets|beignet
Dutch baby
Johnnycakes|hoecakes|johnny cakes
Popover
Zucchini bread|pumpkin bread
Full English breakfast|english breakfast|beans on toast|full english|fry-up
Black pudding|blood sausage
Kippers
Muesli
Monte Cristo
Croque madame
Migas
Congee
Miso soup
Arepa|arepas
Plantains
Churros
Idli|dosa
Paratha
Menemen
Ful medames|ful
Labneh
Simit
Fried eggs|fried egg|sunny side up|over easy
Poached eggs|poached egg
Hard-boiled eggs|boiled egg|hard boiled egg|soft boiled egg
Eggo|eggo waffles|frozen waffles
Country ham
Turkey bacon
Smoothie bowl
Silver dollar pancakes
Blueberry pancakes
Chocolate chip pancakes
Belgian waffle|belgian waffles
French toast sticks
Pigs in a blanket
Sausage biscuit
Chicken biscuit
Chorizo and eggs|chorizo
Tamales
Baked beans
Bubble and squeak
Kedgeree
Crumpets|crumpet
Toast Soldiers|eggs and soldiers|dippy eggs
Potato Farl
White pudding
Ulster Fry
Dim sum
Natto
Tamagoyaki
Rice|steamed rice
Onigiri
Pho
Upma
Poha
Nasi Lemak
Kaya toast
Champorado
Tapsilog|silog
Longganisa|longanisa
Spam|spam and eggs|spam musubi
Loco moco
Portuguese sausage|linguiça|linguica
Gallo Pinto
Mangú|mangu
Ackee and saltfish
Fried Dumplings
Doubles
Börek|borek
Manakish|manakeesh
Bircher muesli
Quark
Brötchen|brotchen|cold cuts|cheese and cold cuts
Weisswurst
Rye bread|smørrebrød
Skyr
Syrniki
Blini
Kasha
Pain au chocolat|chocolate croissant
Tartine|bread and jam|toast and jam|bread and butter
Brioche
Baguette
Cornetto
Pan Con Tomate|pan tostado
Tortilla española|spanish tortilla|spanish omelette
Pastel de nata|pastéis de nata
Medialunas
Molletes
Pan dulce|concha|conchas
Atole|champurrado
Fried Apples
Red-eye Gravy|red eye gravy
Liver mush|livermush
Goetta
Fried bologna
Chipped beef on toast|sos|creamed chipped beef
Cheese grits
Shrimp and grits
Salmon Croquettes|salmon patties
Chicken Fried Steak|country fried steak
Pork chops|pork chop
Fried potatoes
Potato pancakes|latkes
Hash brown casserole
Skillet|breakfast skillet|scramble
Denver omelet|western omelet|denver omelette
Egg white omelet|egg whites
Scotch Egg
Breakfast bowl
Grain Bowl
Toast with peanut butter|peanut butter toast
Cinnamon toast
Raisin toast
Fried Bread
Bear claw
Long John
Cruller
Cronut
Bran Muffin
Corn muffin
Banana nut muffin
Breakfast cookie
Rice cake|rice cakes
Fruit salad
Applesauce
Raisins
Milk
Chocolate milk
Hot chocolate|cocoa
Carnation Instant Breakfast|instant breakfast
Hot Pocket|breakfast hot pocket
Malt-O-Meal
Farina
Cornmeal Mush|mush|fried mush
Croissan'wich|croissanwich
Breakfast Crunchwrap
French toast casserole|baked french toast
Stuffed french toast
Pain Perdu
Lemon Ricotta Pancakes
Potato hash|sweet potato hash
Tofu Scramble
""", ['Name a breakfast food'], FOOD)
simple('condiment', """
Ketchup
Mustard
Mayonnaise|mayo
Ranch
Hot sauce|tabasco
Barbecue sauce|bbq sauce|bbq
Soy sauce
Salsa
Relish
Sriracha
Honey mustard
Salad dressing|italian dressing|caesar dressing|dressing|vinaigrette
Butter
Salt and pepper|salt|pepper
Jelly or jam|jelly|jam|grape jelly|strawberry jam|preserves
Peanut butter
Pickles|pickle
Gravy
Blue cheese dressing|blue cheese|bleu cheese
Cheese sauce|nacho cheese|queso
Marinara|marinara sauce|pizza sauce
Olive oil|oil
Lemon juice|lemon|lime
Tartar sauce
Worcestershire sauce|worcestershire
Steak sauce|a1
Horseradish
Guacamole
Hummus
Aioli
Pesto
Tzatziki
Chimichurri
Wasabi
Teriyaki
Buffalo sauce
Sweet chili sauce|sweet chili
Miracle Whip
Sauerkraut|kraut
Kimchi
Chili oil
Oyster sauce
Tahini
Cranberry sauce
Applesauce|apple sauce
Nutella
Balsamic|balsamic vinegar
Big Mac sauce|special sauce|secret sauce
Cane's sauce|canes sauce|zaxbys sauce|zax sauce
Polynesian sauce
Pico de gallo
Hot honey
Garlic sauce|toum|garlic butter
Heinz 57
Chili sauce
Vinegar|malt vinegar
Honey
Maple syrup|syrup
Sour cream
Cocktail sauce
Thousand Island
Hoisin
Fish sauce
Chili crisp
Gochujang
Harissa
Chutney
Duck sauce
Sweet and sour sauce|sweet and sour
Chick-fil-A sauce|chick fil a sauce
Yum yum sauce
Remoulade
Fry sauce
Mumbo sauce|mambo sauce
Comeback sauce
Alabama white sauce|white barbecue sauce
Carolina Gold|mustard sauce
Apple butter
Mint jelly
Pepper jelly
Giardiniera
Sambal|sambal oelek
Ponzu
Eel sauce|unagi sauce
Zhoug|schug|skhug|zhug
Amba
Chamoy
Tajín|tajin
Piri piri|peri peri
Brown sauce|hp sauce
Marmite|vegemite
Banana ketchup
Curry ketchup
Honey butter
Liquid aminos|coconut aminos
Nuoc cham
XO sauce
Truffle oil
Dijon|dijon mustard
Alfredo|alfredo sauce
Chipotle mayo
Spicy mayo|sriracha mayo
Russian dressing
French dressing
Green goddess
Catalina
Raita
Tamarind sauce|tamarind chutney
Mint chutney|mint sauce
Achar|indian pickle
Ssamjang
Chili garlic sauce
Peanut sauce|satay sauce
Tonkatsu sauce|katsu sauce
Kewpie|kewpie mayo|japanese mayo
Rice Vinegar
Black vinegar
Plum sauce
Maggi|maggi seasoning
Kecap manis|sweet soy sauce
Branston Pickle|branston
Piccalilli
Salad cream
English Mustard|colman's
Whole grain mustard|stone ground mustard|grainy mustard
Spicy brown mustard|brown mustard|deli mustard|gulden's
Chinese hot mustard|hot mustard
Creole mustard
German Mustard|senf
Pickled onions|pickled red onions
Pickled jalapeños|pickled jalapenos|jalapenos
Banana peppers
Chow-chow|chow chow|chowchow
Pepper relish|hot pepper relish
Corn relish
Bacon Jam
Fig Jam
Marmalade
Lemon curd
Ghee
Salsa verde|green salsa
Mole
Enchilada sauce
Taco sauce
Crema|mexican crema
Valentina
Cholula
Tapatío|tapatio
Frank's RedHot|franks red hot|frank's
Texas Pete
Louisiana hot sauce|crystal|crystal hot sauce
Pickapeppa|pickapeppa sauce
Jerk sauce
Scotch bonnet sauce|pepper sauce
Mojo|mojo sauce
Sofrito
Ají|aji|aji verde
Salsa golf|salsa rosada|mayoketchup|mayo ketchup
Ghost Pepper Sauce
Apple Cider Vinegar
Red wine vinegar
Sesame oil
Agave|agave nectar
Molasses
Sorghum|sorghum syrup
Golden syrup
Chocolate syrup|chocolate sauce
Caramel sauce|caramel
Hot fudge
Hollandaise
Béarnaise|bearnaise
Au Jus
Peppercorn Sauce
Marie Rose|marie rose sauce
Tkemali
Ajvar
Skordalia
Romesco
Mojo picón|mojo picon
Bagna Cauda
Mostarda
Tapenade|olive tapenade
Baba ghanoush|baba ganoush
Muhammara
Sweet Baby Ray's|sweet baby rays
Grey Poupon
French's|frenchs
Arby's sauce|arbys sauce
Horsey sauce
Szechuan Sauce
Dill Relish
Sport Peppers
Parmesan|grated parmesan
Red pepper flakes|crushed red pepper
Furikake
Nutritional yeast|nooch
Tamari
Liquid smoke
Browning Sauce
Clotted cream
Crème fraîche|creme fraiche
Cream Cheese
Schmear
Lingonberry jam|lingonberry sauce|lingonberries
Curry Sauce
Maple Butter
Spicy Ketchup|sriracha ketchup
Mayochup|mayochup
Kranch
""", ['Name a condiment or sauce'], FOOD)
simple('friends', """
Rachel|rachel green
Ross|ross geller
Joey|joey tribbiani
Chandler|chandler bing
Monica|monica geller
Phoebe|phoebe buffay
Gunther
Janice
Mike|mike hannigan
Carol|carol willick
Emily|emily waltham
Richard|richard burke
Ben|ben geller
Emma|emma geller-green
Ursula|ursula buffay
Susan|susan bunch
Jack Geller|jack
Judy Geller|judy
Frank Jr.|frank|frank buffay jr.
Estelle|estelle leonard
Mr. Heckles|heckles
Ugly Naked Guy
Dr. Drake Ramoray|drake ramoray
Regina Phalange
Princess Consuela Banana Hammock|consuela|princess consuela|banana hammock
Ken Adams
Crap Bag
The Chick and the Duck|the chick|the duck|chick and duck
Hugsy
Fun Bobby
Mr. Treeger|treeger
Chloe the copy girl|chloe|copy girl
Alice|alice knight
Elizabeth|elizabeth stevens
Janine|janine lecroix
Joshua|joshua burgin
Amy Green|amy
Jill Green|jill
Rachel's dad (Dr. Green)|dr green|leonard green|rachels dad
Nora Bing|chandlers mom
Chandler's dad (Charles Bing)|charles bing|helena handbasket|chandlers dad
Will Colbert
Paul Stevens
Smelly Cat
Marcel
David
Paolo
Tag|tag jones
Pete|pete becker
Kathy
Charlie|charlie wheeler
Mona
Julie
Barry|barry farber
Mindy
Eddie|eddie menuek
Erica
Bonnie
Joanna
Mr. Zelner|zelner
Gavin|gavin mitchell
Sophie
Parker
Duncan
Roy the stripper
Sandy the nanny|sandy
Cassie
Mr. Waltham
Mrs. Waltham
Sandra Green|rachels mom
Gloria Tribbiani|joeys mom
Joey's sisters|gina|dina|gina tribbiani
Phoebe Abbott
Kate Miller
Cecilia Monroe
Richard Crosby
Kip
Aunt Iris
Ronni
Wayne
C.H.E.E.S.E.
Missy Goldberg|missy
Susie Moss|susie
Stephanie Schiffer
Julio
Hoshi
Clunkers
Mrs. Whiskerson
Pat the Dog
Al Zebooker
Dr. Ledbetter
Lowell
Mark Robinson|mark
Mr. Tribbiani|joseph tribbiani sr.
Dina Tribbiani
Mary Angela
Frank Buffay Sr.
Lily Buffay
Jack and Erica Bing|jack bing|erica bing
Leslie
Frank Jr. Jr.
Roger
Ryan
Gary
Eric
Rob Donnen
Danny
Russ
Dr. Tim Burke|tim burke
Molly
Nana
Dr. Leedbetter|donald ledbetter
Dr. Long
Dr. Oberman
Terry
Doug
Bob|toby
Steve|the restaurant owner
Ginger
Tommy|the screamer
Jade
Kim Clozzi|kim
Nancy
Melissa Warburton|melissa
Sergei
Mischa
Margha
Malcolm
Vince
Jason Hurley
Kyle
Whitney
Tim|monica's sous chef
Alan
Kiki
Joanne
Earl
Hilda
Zack
Owen
Precious
Benjamin Hobart|benji
Professor Spafford|spafford
Wendy
Clifford Burnett|cliff
Hope
Stu
Carl
Mackenzie
Erin
Kristen Lang|kristen
Katie
Mr. Kaplan
Bitsy Hannigan
Theodore Hannigan
Leonard Hayes
""", ['Name a character from Friends'], POP)
simple('simpsons', """
Homer|homer simpson
Bart|bart simpson
Lisa|lisa simpson
Marge|marge simpson
Maggie|maggie simpson
Mr. Burns|burns|montgomery burns
Ned Flanders|flanders|ned
Krusty|krusty the clown
Milhouse|milhouse van houten
Moe|moe szyslak
Apu|apu nahasapeemapetilon
Chief Wiggum|wiggum
Ralph|ralph wiggum
Smithers|waylon smithers
Nelson|nelson muntz
Principal Skinner|skinner
Barney|barney gumble
Sideshow Bob
Grandpa|abe|abe simpson|grampa|grampa simpson|abraham simpson|grandpa simpson
Patty|patty bouvier
Selma|selma bouvier
Lenny|lenny leonard
Carl|carl carlson
Comic Book Guy
Groundskeeper Willie|willie
Edna Krabappel|mrs krabappel|krabappel
Otto|otto mann
Dr. Hibbert|hibbert
Dr. Nick|dr nick riviera
Reverend Lovejoy|lovejoy
Mayor Quimby|quimby
Kent Brockman
Troy McClure
Lionel Hutz|lionel
Fat Tony
Martin|martin prince
Santa's Little Helper|santas little helper
Itchy
Scratchy
Cletus|cletus spuckler|cletus the slack-jawed yokel
Snake|snake jailbird
Sideshow Mel
Bumblebee Man
Snowball II|snowball
Kearney|kearney zzyzwicz
Dolph|dolph starbeam
Sherri and Terri|sherri|terri
Agnes Skinner|agnes
Kirk Van Houten|kirk
Luann Van Houten|luann
Helen Lovejoy|helen
Miss Hoover
Lunchlady Doris|lunch lady doris|doris
Rainier Wolfcastle|wolfcastle|mcbain
The Sea Captain|sea captain|captain mccallister
Crazy Cat Lady|cat lady
Gil Gunderson|gil|ol gil
Lou
Manjula|manjula nahasapeemapetilon
Uter|üter zörker
Frank Grimes|grimey|grimes
Hank Scorpio|scorpio
Mr. Teeny
Bleeding Gums Murphy|bleeding gums
Poochie
Rich Texan|the rich texan
Squeaky-Voiced Teen|squeaky voiced teen|pimply faced teen
Spider-Pig|spider pig|plopper
Blinky
Jasper|jasper beardsley
Duffman
Professor Frink|frink
Rod|rod flanders
Todd|todd flanders
Maude|maude flanders
Jimbo|jimbo jones
Kang
Kodos
Disco Stu
Hans Moleman|moleman
Superintendent Chalmers|chalmers
Database
Wendell|wendell borton
Lewis
Janey|janey powell
Allison Taylor
Jessica Lovejoy
Sanjay|sanjay nahasapeemapetilon
Dr. Marvin Monroe|marvin monroe|marvin
Herman|herman hermann
Lindsey Naegle
Cookie Kwan
Sideshow Cecil|cecil|cecil terwilliger
Artie Ziff
Lurleen Lumpkin|lurleen
Mona Simpson
Herb Powell|herbert powell|herb
Jacqueline Bouvier
Ling Bouvier|ling
Baby Gerald|gerald
Blue-Haired Lawyer|blue haired lawyer
Judge Snyder
Judge Harm|judge constance harm
Eddie
Drederick Tatum
Akira
Luigi Risotto
Captain Lance Murdock|lance murdock
Rex Banner
Ruth Powers
Laura Powers
Roger Meyers Jr.
Arnie Pye
Bill and Marty
Radioactive Man
Fallout Boy
Mr. Largo
Mrs. Glick
Old Jewish Man
Brandine|brandine spuckler
Shauna Chalmers
Stampy
Pinchy
Mr. Sparkle
Lard Lad
Jebediah Springfield|jebediah
Leopold
Capital City Goofball
Booberella
The Yes Guy|yes guy
Legs and Louie
Johnny Tightlips
Larry Burns
Birch Barlow
Declan Desmond
Kumiko|kumiko albertson
Mrs. Muntz
Number One
Guy Incognito
Hugo|hugo simpson
Lyle Lanley|lanley
Jub-Jub|jub jub
Richard
Rabbi Krustofsky|hyman krustofski
Mindy Simmons
Princess Kashmir
Jacques
Karl
Mojo
Laddie
Funzo
Malibu Stacy
Bartman
El Barto
Max Power
Sarcastic Man|sarcastic clerk|raphael
Very Tall Man|ian
Doug
Benjamin
Gary
Colin
Russ Cargill
Julio
Grady
Greta Wolfcastle|greta
Alex Whitney
Samantha Stanky
Becky
Amber Simpson|amber
Rachel Jordan
Mr. Bergstrom|mr bergstrom
Leon Kompowsky
Dr. J. Loren Pryor|dr pryor
Ms. Albright|mrs. albright
Coach Krupt
Mrs. Pommelhorst|brunella pommelhorst
Smilin' Joe Fission|smilin joe fission
Tom
Pepi
Mr. Costington|mr costington
Chester J. Lampwick|chester lampwick
Don Vittorio DiMaggio|don vittorio
Frankie the Squealer
Molloy
Llewellyn Sinclair
Brad Goodman
Freddy Quimby
Jay Sherman
Shelbyville Manhattan|shelbyville
The Leader|the leader of the movementarians
Hollis Hurlbut
Lucius Sweet
Adil Hoxha|adil
Evan Conover
""", ['Name a character from The Simpsons'], POP)
simple('toystory', """
Woody
Buzz Lightyear|buzz
Jessie
Rex
Mr. Potato Head|potato head
Slinky Dog|slinky
Hamm
Bo Peep
Andy
Sid
Bullseye
Forky
Lotso|lots o huggin bear
Mrs. Potato Head
The Aliens|aliens|little green men
Zurg|emperor zurg
Stinky Pete|the prospector|prospector
Barbie
Ken
Wheezy
Sarge|army men|green army men
Andy's mom|andys mom|mrs davis
Scud
Big Baby
Etch|etch a sketch
Lenny
Bo Peep's sheep|sheep|billy goat and gruff
Buster
Babyface|baby face|spider baby
Chuckles
Combat Carl|carl
Mrs. Nesbitt|mrs nesbit
Giggle McDimples|giggle|officer giggle mcdimples
The Bensons|benson|bensons|the dummies
Chatter Telephone|telephone|chatter phone
The Monkey|monkey|cymbal monkey
Stretch
Hannah
Mr. Spell
Rocky Gibraltar
Tour Guide Barbie
Bonnie
Duke Caboom
Gabby Gabby
Ducky
Bunny
Mr. Pricklepants|pricklepants
Trixie
Buttercup
Dolly
Al|al mcwhiggin
RC
Molly
Chunk
Twitch
Sparks
Bookworm
Peas-in-a-Pod|peas in a pod|peas
Totoro
Daisy
Emily
Geri the Cleaner|the cleaner|geri
Mr. Shark
Snake
Robot
Troll
Roly Poly Clown
Legs
Hand-in-the-Box|hand in the box
Harmony
Margaret
Dragon the cat
Karen Beverly|knifey
Utility Belt Buzz
Jingle Joe
Rockmobile
Old Timer
Melephant Brooks
Chairol Burnett
Bitey White
Carl Reineroceros
""", ['Name a character from the Toy Story movies'], POP)
simple('fellowship', "Frodo|frodo baggins\nGandalf\nAragorn|strider\nLegolas\nSam|samwise|samwise gamgee\nGimli\nMerry\nPippin\nBoromir", ['Name a member of the Fellowship of the Ring'], POP)
simple('boyband', """
Justin Timberlake|justin
Nick Carter|nick
Lance Bass|lance
Joey Fatone|joey
AJ McLean|aj
JC Chasez|jc
Brian Littrell|brian
Kevin Richardson|kevin
Howie Dorough|howie|howie d
Chris Kirkpatrick|chris
""", ['Name a member of NSYNC or the Backstreet Boys'], POP)
simple('villain', """
Scar
Ursula
Maleficent
Jafar
Cruella de Vil|cruella|cruella deville
Gaston
Captain Hook|hook|captain
The Evil Queen|evil queen|the queen
Hades
Mother Gothel|gothel
Hans|prince hans
Dr. Facilier|facilier|shadow man
Yzma
Shere Khan
Lady Tremaine|wicked stepmother|stepmother|evil stepmother
Queen of Hearts
Frollo|judge frollo|judge claude frollo|claude frollo
Shan Yu
Governor Ratcliffe|ratcliffe
Clayton
Oogie Boogie
Kaa
Sid
Emperor Zurg|zurg
Stinky Pete|the prospector|prospector
Mr. Waternoose|waternoose|henry waternoose
Chick Hicks
Charles Muntz|muntz
The Hyenas (Shenzi, Banzai and Ed)|hyenas|shenzi|banzai|the hyenas
Flotsam and Jetsam|flotsam|jetsam
Iago
Kronk
LeFou
Pain and Panic
The stepsisters (Anastasia and Drizella)|stepsisters|anastasia|drizella|ugly stepsisters|anastasia and drizella|evil stepsisters
Lucifer
Sheriff of Nottingham
Captain Barbossa|barbossa
Davy Jones
Winifred Sanderson|sanderson sisters|winifred
Duke of Weselton|weselton
Darla
Anxiety
King Magnifico|magnifico
Screenslaver|evelyn deavor
Jackson Storm
Chef Skinner|skinner
AUTO
Si and Am|siamese cats
Madame Medusa
Syndrome
Lotso
Randall
Tamatoa
Te Ka
King Candy|turbo|king
Bellwether
Madam Mim
Prince John
Edgar
Stromboli
Chernabog
The Horned King|horned king
Ratigan|professor ratigan|professor
Hopper
Ernesto de la Cruz|ernesto
Dr. Hamsterviel|hamsterviel
Captain Gantu|gantu
Sir Hiss
Honest John|foulfellow
The Coachman|coachman
Monstro
The Ringmaster|ringmaster
Percival McLeach|mcleach
Amos Slade
Fidget
Sykes|bill sykes
Monsieur D'Arque|d'arque
Zira
Sabor
Commander Rourke|rourke|lyle rourke
Helga Sinclair
Long John Silver|john silver
Scroop
Alameda Slim
Bowler Hat Guy|goob|dor-15
Dr. Calico
The Stabbington Brothers|stabbington brothers
Yokai|professor callaghan|callaghan
Kakamora
Namaari
The Druun|druun
Nalo
Gabby Gabby
Miles Axlerod|axlerod|sir miles axlerod
Professor Z
Mor'du|mordu
Johnny Worthington
Dean Hardscrabble|hardscrabble
Jangles the Clown|jangles
Thunderclap
Bomb Voyage
The Underminer|underminer
Ercole Visconti|ercole
Judge Doom
Aunt Sarah
Man|the hunter|the hunter in bambi
Kron
Morgana
Sa'luk|saluk
Abis Mal
Mozenrath
Mirage
Forte|maestro forte
Mr. Smee|smee
Horace and Jasper|jasper and horace|jasper|horace
Diablo|maleficent's raven|diaval
Benson|bensons
Al|al mcwhiggin|al of al's toy barn
Scud
Thumper
Molt
Alpha
The Barracuda|barracuda
The Anglerfish|anglerfish
Terry|terry soul
Razoul
Hayabusa
The Bear
Nessus
The Titans|titans
The Hydra|hydra
The Fates|fates
Cerberus
Cyclops
The Firebird|firebird
Pete|peg-leg pete|peg leg pete
The Headless Horseman|headless horseman
Brom Bones
Mr. Winkie|winkie
The Weasels|weasels
Willie the Giant|willie
The Big Bad Wolf|big bad wolf
Foxy Loxy
The Walrus|walrus and the carpenter
King Runeard|runeard
Ratigan's cat|felicia
Sykes's dogs|roscoe and desoto|roscoe|desoto
Cy-Bug|cy-bugs|cybugs
Arthur|arthur the virus
Double Dan
Mr. Yama|yama
Duke Weaselton|weaselton
Doug|doug ramses
""", ['Name a Disney or Pixar villain'], POP)
simple('videogame', """
Mario|super mario|super mario bros
Call of Duty|cod
Pokemon
Zelda|legend of zelda|the legend of zelda
Minecraft
Fortnite
Grand Theft Auto|gta
Halo
Madden|football|madden nfl
FIFA|ea fc|soccer
Sonic|sonic the hedgehog
Super Smash Bros|smash bros|smash
Mario Kart
Tetris
Pac-Man|pacman
The Sims|sims
Roblox
Animal Crossing
Final Fantasy
Donkey Kong
Street Fighter
Mortal Kombat
Resident Evil
Assassin's Creed|assassins creed
God of War
The Elder Scrolls|elder scrolls|skyrim
Fallout
World of Warcraft|warcraft|wow
League of Legends|league
Overwatch
Kirby
Metroid
Tomb Raider
Crash Bandicoot|crash
Spyro
Guitar Hero
Rock Band
Wii Sports
NBA 2K|2k|basketball
Need for Speed
Gran Turismo
Forza
Destiny
Apex Legends|apex
Valorant
Counter-Strike|counter strike|cs go
Red Dead Redemption|red dead
The Last of Us|last of us
Uncharted
Metal Gear|metal gear solid
Mega Man|megaman
Diablo
Borderlands
BioShock
Mass Effect
Dark Souls
Elden Ring
The Witcher|witcher
Battlefield
Just Dance
Angry Birds
Candy Crush
Among Us
Rocket League
Splatoon
Star Fox
Kingdom Hearts
Tony Hawk's Pro Skater|tony hawk
Mario Party
Luigi's Mansion|luigis mansion
Wii Fit
Mario Tennis|tennis|virtua tennis|top spin
EA Sports NHL|nhl|hockey|nhl 94
Chess (online or on the computer)|chess|checkers|chess com
Pinball (3D Pinball Space Cadet)|pinball|space cadet pinball|3d pinball
Nintendogs
Pong
Asteroids
Dig Dug
Ms. Pac-Man|ms pac man
Contra
Castlevania
Punch-Out!!|punch out|mike tysons punch out
Banjo-Kazooie|banjo kazooie
Ratchet & Clank|ratchet and clank
RuneScape
Club Penguin
StarCraft
Age of Empires
RollerCoaster Tycoon|roller coaster tycoon
Half-Life|half life
Left 4 Dead
Terraria
Fall Guys
PUBG|playerunknowns battlegrounds
Rainbow Six|rainbow six siege
Far Cry
Hitman
Cyberpunk 2077|cyberpunk
Baldur's Gate|baldurs gate
Hogwarts Legacy
Spider-Man|marvels spider-man
Batman: Arkham|arkham|batman arkham|batman
Lego Star Wars|lego games|lego
Star Wars Battlefront|battlefront
Five Nights at Freddy's|fnaf|five nights at freddys
Horizon Zero Dawn|horizon
Ghost of Tsushima
Cuphead
Jackbox|jackbox party pack
MLB The Show|the show|baseball
NCAA Football|college football 25|ea college football
WWE 2K|wwe
Tiger Woods PGA Tour|tiger woods golf|pga tour
Plants vs. Zombies|plants vs zombies|pvz
Clash of Clans
Temple Run
Subway Surfers
Fruit Ninja
Flappy Bird
Wordle
Words with Friends
Solitaire
Minesweeper
Snake
Where in the World Is Carmen Sandiego?|carmen sandiego
Tekken
Doom
Portal
Gears of War
Dance Dance Revolution|ddr
GoldenEye|goldeneye 007
The Oregon Trail|oregon trail
SimCity
Civilization|civ
Stardew Valley
Space Invaders
Frogger
Galaga
Duck Hunt
Pikmin
Fire Emblem
Persona
Dragon Quest
Chrono Trigger
EarthBound
Excitebike
Paperboy
Centipede
Q*bert|qbert
Pitfall
Rampage
Double Dragon
Bomberman
Rayman
Jak and Daxter
Sly Cooper
Brain Age
Cooking Mama
Neopets
MapleStory
Dota|dota 2
Hearthstone
Command & Conquer|command and conquer
Zoo Tycoon
Spore
Team Fortress|tf2
Garry's Mod|gmod|garrys mod
Subnautica
No Man's Sky|no mans sky
Ghost Recon
Splinter Cell
Watch Dogs
Max Payne
L.A. Noire|la noire
Bully
Saints Row
Mafia
Dragon Age
Injustice
Knights of the Old Republic|kotor
Jedi: Fallen Order|fallen order
Titanfall
Dead Space
Silent Hill
Alan Wake
Bloodborne
Sekiro
Death Stranding
Life Is Strange
Undertale
Celeste
Hollow Knight
Hades
Stray
It Takes Two
Overcooked
Monster Hunter
Soulcalibur|soul calibur
Virtua Fighter
Skate
SSX
Burnout
F-Zero|f zero
Twisted Metal
Crazy Taxi
Cruis'n USA|cruisn usa|cruisn
Daytona USA
Time Crisis
House of the Dead
Big Buck Hunter
Golden Tee
Defender
Joust
Dragon's Lair|dragons lair
Myst
Zork
Math Blaster
Reader Rabbit
Number Munchers
Lemmings
Worms
Clash Royale
Genshin Impact
Palworld
Helldivers
Black Myth: Wukong|wukong
Astro Bot
Balatro
Lethal Company
Phasmophobia
Dead by Daylight
Rust
ARK
DayZ
Escape from Tarkov|tarkov
Sea of Thieves
Starfield
Path of Exile
Guild Wars
EverQuest
Ultima
Second Life
Toontown
Poptropica
Happy Wheels
Slither.io|slither io
Agar.io|agario
Geometry Dash
Cookie Clicker
2048
Crossy Road
Doodle Jump
Cut the Rope
Bejeweled
Peggle
Zuma
Diner Dash
FarmVille
Draw Something
Trivia Crack
""", ['Name a video game or video game series'], POP)
simple('acc', """
Duke
North Carolina|unc|carolina
Virginia|uva
Virginia Tech|vt|va tech
Clemson
Florida State|fsu
Miami
Notre Dame
NC State|north carolina state
Louisville
Georgia Tech
Wake Forest|wake
Syracuse
Pittsburgh|pitt
Boston College|bc
Stanford
Cal|california|berkeley
SMU
""", ['Name a school in the ACC'], SP)
simple('sec', """
Alabama|bama
Georgia|uga
LSU
Florida
Tennessee
Texas
Auburn
Texas A&M|texas a and m|a&m
Oklahoma
Ole Miss|mississippi
Kentucky
Arkansas
South Carolina
Missouri|mizzou
Mississippi State
Vanderbilt|vandy
""", ['Name a school in the SEC'], SP)
simple('bigten', """
Ohio State|osu
Michigan
Penn State
Michigan State
Wisconsin
USC|southern cal|southern california
Oregon
Iowa
Nebraska
UCLA
Washington
Minnesota
Illinois
Indiana
Purdue
Maryland
Northwestern
Rutgers
""", ['Name a school in the Big Ten'], SP)
simple('ballsport', """
Soccer
Basketball
Football
Baseball
Tennis
Golf
Volleyball
Softball
Bowling
Rugby
Cricket
Ping pong|table tennis
Lacrosse
Pool|billiards
Pickleball
Racquetball
Kickball
Dodgeball
Water polo
Field hockey
Handball
Squash
Polo
Bocce
Croquet
Tetherball
Four square
Wiffle ball
Mini golf|miniature golf|putt putt|putt-putt
Beer pong
Pinball
Flag football
T-ball|tee ball|tball
Catch|playing catch
Paintball
Marbles
Gaga ball|gaga
Wall ball|wallball
Hacky sack|footbag
Quidditch|quadball
Roulette
Australian rules football|aussie rules|afl|australian football
Indoor soccer
Beach soccer
Stickball
Lawn bowling|bowls
Padel
Keep away|monkey in the middle
Jacks
Bingo
Pachinko
Topgolf
Skee-Ball|skeeball
Foosball
Spikeball
Beach volleyball
Jai alai
Netball
Snooker
Futsal
Hurling
Gaelic football
Rounders
Petanque|boules
Candlepin bowling|candlepin
Duckpin bowling|duckpin
Platform tennis|paddle tennis
Paddleball
Sepak takraw
Teqball
Footvolley
Footgolf
Slamball
Floorball
Bandy
Broomball
Shinty
Camogie
Korfball
Goalball
Boccia
Fistball
Newcomb ball|newcomb
Basque pelota|pelota
Fives
Real tennis|court tennis
Rackets|racquets
Polocrosse
Cycle ball
Stoopball
Punchball
Kin-Ball|kin ball
Bossaball
Baseball5
Pesapallo
Cuju
Kemari
Calcio storico
Ulama
""", ['Name a sport or game played with a ball'], SP)
simple('airline', """
Delta
American|american airlines
United
Southwest
JetBlue|jet blue
Spirit
Alaska|alaska airlines
Frontier
British Airways
Emirates
Lufthansa
Air France
Hawaiian|hawaiian airlines
Allegiant
Qatar Airways|qatar
Air Canada
Virgin Atlantic|virgin
Qantas
Singapore Airlines
KLM
Ryanair
Turkish Airlines
Japan Airlines|jal
Cathay Pacific
Etihad
Aer Lingus
Iberia
Aeromexico
Korean Air
Avianca
LATAM
Copa
easyJet
Icelandair
TAP Air Portugal|tap
Air New Zealand
WestJet
Sun Country
Breeze
Avelo
Piedmont
Northwest|northwest airlines
Eastern|eastern airlines
AirTran|air tran
Virgin America
America West
El Al
Air India
Pan Am
TWA
Continental
US Airways
Volaris
Viva Aerobus|viva
Porter
Air Transat
Flair
JSX|jsx
Norse Atlantic|norse
Condor
SAS|scandinavian airlines
Finnair
Swiss|swiss air|swissair
Austrian Airlines|austrian
Brussels Airlines
LOT Polish Airlines|lot|lot polish
ITA Airways (Alitalia)|alitalia|ita airways|ita
Vueling
Wizz Air|wizz
Norwegian|norwegian air
Aeroflot
Air China
China Eastern
China Southern
Hainan Airlines|hainan
EVA Air|eva
China Airlines
ANA (All Nippon)|ana|all nippon airways|all nippon
Asiana
Thai Airways
Malaysia Airlines
Garuda Indonesia|garuda
Philippine Airlines
Vietnam Airlines
AirAsia|air asia
IndiGo
Saudia
Gulf Air
Royal Jordanian
EgyptAir|egypt air
Ethiopian Airlines|ethiopian
Kenya Airways
South African Airways
Royal Air Maroc
Jetstar
Virgin Australia
Fiji Airways
Caribbean Airlines
Bahamasair
Silver Airways
Cape Air
SkyWest
Mesa
Republic Airways|republic
Envoy
PSA Airlines|psa
Braniff
ValuJet
Midwest Express|midwest airlines
Independence Air
People Express
Tower Air
ATA|ata airlines
Aloha Airlines|aloha
Hooters Air
Song
Arkia
Israir
Gol
Azul
Aerolíneas Argentinas|aerolineas argentinas
Play|wow air
Kuwait Airways
Oman Air
flydubai|fly dubai
Air Arabia
SpiceJet|spicejet
Vistara
Jet Airways
Kingfisher|kingfisher airlines
PIA|pakistan international airlines
SriLankan|srilankan airlines
Lion Air
Cebu Pacific
VietJet|vietjet air
Scoot
Air Tahiti Nui
Western|western airlines
National|national airlines
Ozark
Midway|midway airlines
Ted
Skybus
Kiwi|kiwi international
Laker|laker airways
British Caledonian
BOAC
British Midland|bmi
Monarch
Thomas Cook|thomas cook airlines
Flybe
Jet2|jet2.com
TUI|tui airways|thomson
Eurowings
Germanwings
Air Berlin
Transavia
Volotea
Air Europa
Aegean|aegean airlines
Olympic|olympic air|olympic airways
Air Malta
Air Serbia|jat
Croatia Airlines
Czech Airlines|csa
Tarom
Airbaltic|air baltic
Ukraine International|uia
Belavia
S7|s7 airlines
Pegasus|pegasus airlines
SunExpress|sunexpress
Middle East Airlines|mea
Iran Air
Iraqi Airways
Air Astana
Uzbekistan Airways
Azerbaijan Airlines|azal
Air Mauritius
Air Seychelles
Rwandair
Arik Air
Air Peace
TAAG|taag angola
Air Algérie|air algerie
Tunisair
Cubana
Air Jamaica
LIAT
Cayman Airways
Sunwing
Canadian Airlines|canadian
CP Air|canadian pacific
Wardair
Canada 3000
Lynx|lynx air
Swoop
Interjet
Mexicana
TACA
Varig
VASP
TAM
Viasa
Conviasa
Sky Airline|sky
JetSmart|jetsmart
Wingo
Flybondi
Boliviana de Aviación|boa
Endeavor|delta connection
Horizon Air|horizon
Expressjet
Comair
Atlantic Southeast|asa
Pinnacle
Great Lakes|great lakes airlines
Ravn|ravn alaska
PenAir|penair
Mokulele
FedEx|fedex express
UPS|ups airlines
Atlas Air
Cargolux
Flying Tigers|flying tiger line
Air America
Jetsgo
Zoom Airlines|zoom
Tigerair|tiger airways
Nok Air
Bangkok Airways
Batik Air
Citilink
Peach|peach aviation
Zipair|zipair
Skymark
Jeju Air
Jin Air
T'way|tway
Spring Airlines
Shenzhen Airlines
Sichuan Airlines
XiamenAir|xiamen airlines
Hong Kong Airlines
Dragonair|cathay dragon
HK Express
Air Macau
Royal Brunei
Druk Air
Nepal Airlines
Air Niugini
Air Vanuatu
Ansett|ansett australia
Rex|regional express
Bonza
""", ['Name an airline'], MIX)
simple('social', """
Instagram|insta|ig
TikTok
Facebook
X|twitter
Snapchat
YouTube
LinkedIn
Reddit
Pinterest
WhatsApp
Threads
Discord
Tumblr
BeReal
Twitch
GroupMe
Musical.ly|musically
AIM|aol instant messenger
Lemon8
Parler
4chan
Weibo
Omegle
Xanga
LiveJournal
Houseparty
Signal
Telegram
Myspace
Vine
WeChat
Bluesky
Nextdoor
Messenger|facebook messenger
Truth Social
Clubhouse
Friendster
Google+|google plus
Flickr
Quora
Yik Yak
Kik
Strava
Letterboxd
Goodreads
Mastodon
Periscope
Viber
Line
KakaoTalk
Slack
Skype
RedNote|xiaohongshu
Douyin
QQ
VK|vkontakte
Orkut
Bebo
Kick
Rumble
Gab
Gettr
Digg
StumbleUpon
Foursquare
DeviantArt
Imgur
9GAG
Dubsmash
Triller
Marco Polo
Whisper
Ask.fm|ask fm
Formspring
Chatroulette
MSN Messenger|msn
ICQ
Classmates.com|classmates
Meetup
Vero
Ello
Path
Locket
Fizz
Sidechat
""", ['Name a social media app or site'], MIX)
simple('streaming', """
Netflix
Hulu
Disney+|disney plus
Max|hbo max|hbo
Prime Video|amazon prime|prime|amazon prime video|amazon|video
Apple TV+|apple tv|apple tv plus
Peacock
Paramount+|paramount plus|paramount
YouTube TV|youtube
ESPN+|espn plus|espn
Tubi
Spotify
Twitch
Apple Music
Pandora
Pluto TV|pluto
Discovery+|discovery plus
Sling TV|sling
The Roku Channel|roku
Crunchyroll
Fubo|fubotv
Starz
Showtime
Fire TV|fire stick|firestick|amazon fire
Fox Nation
Fox One
Samsung TV Plus
Redbox
YouTube Kids
PBS Kids
SoundCloud
Deezer
Kick
Rumble
Vimeo
Facebook Watch
RedZone|nfl redzone
MLS Season Pass
F1 TV
Xfinity Stream|xfinity
Spectrum TV|spectrum
PlayStation Vue
Libby
TuneIn
Napster|rhapsody
Vix
Popcornflix
ALLBLK|umc
Zeus Network|zeus
Lifetime Movie Club
History Vault
Google Play Music
CNN+|cnn plus
DC Universe
Mixer
Rooster Teeth
FloSports|flo sports
Bally Sports+|bally sports|fanduel sports network
Vidgo
Screambox
Kocowa
ChaiFlicks
Zee5
SonyLIV
Now TV|sky go
Binge
Kayo
CBC Gem
Canal+|canal plus
AMC+|amc plus
BritBox
Shudder
Philo
Freevee
Quibi
Vudu|fandango at home
Crackle
BET+|bet plus
MGM+|mgm plus|epix
Hallmark+|hallmark movies now|hallmark
PBS Passport|pbs
NFL Sunday Ticket|sunday ticket|nfl plus|nfl+
NBA League Pass|league pass
MLB.TV|mlb tv
DirecTV Stream|directv
DAZN|dazn
UFC Fight Pass|fight pass
WWE Network
SiriusXM|sirius
Audible
iHeartRadio|iheart
Amazon Music
YouTube Music
Tidal
Plex
Xumo
Kanopy
Hoopla
Mubi
Criterion Channel|criterion
Curiosity Stream|curiositystream
Acorn TV|acorn
Sundance Now
Funimation
HIDIVE|hidive
Viki|rakuten viki
Dropout
Nebula
Pure Flix|pureflix
Angel Studios|angel
Frndly TV|frndly
Noggin
Boomerang
Gaia
CBS All Access
HBO Go|hbo now
Seeso
Go90
BBC iPlayer|iplayer
ITVX|itvx
Crave
Stan
Hotstar|disney+ hotstar
Audiomack
Last.fm|last fm
Grooveshark
Qobuz
Wondery+|wondery
Willow
Big Ten Plus|b1g+
ACC Network Extra|accnx
Monumental Sports Network|monumental
Hi-YAH!|hi yah
iQIYI
VRV
Hayu
Pantaya
Globoplay
Viaplay
RaiPlay
SkyShowtime
Showmax
Tencent Video
Youku
Tving
Coupang Play
Viu
Justin.tv|justin tv
FilmStruck
""", ['Name a streaming service'], MIX)
simple('clothing', """
Nike
Adidas
Gap
Levi's|levis
H&M|h and m
Zara
Under Armour
Lululemon|lulu
Old Navy
Ralph Lauren|polo
Gucci
American Eagle
Patagonia
The North Face|north face
Calvin Klein
Tommy Hilfiger|tommy
Abercrombie & Fitch|abercrombie
Hollister
Louis Vuitton
Champion
Vans
Puma
Supreme
J.Crew|j crew
Banana Republic
Uniqlo
Carhartt
Columbia
Vineyard Vines
Hanes
Jordan|air jordan
Gymshark
Alo|alo yoga
Aerie
Pink
Fashion Nova
Timberland
UGG|uggs
Crocs
Birkenstock
Dr. Martens|doc martens
Vuori
Fabletics
Fila
Asics
Skechers
Forever 21
Express
Aeropostale
Burberry
Prada
Chanel
Versace
Dior
Balenciaga
Armani
Hugo Boss|boss
Lacoste
Wrangler
Dickies
Brooks Brothers
Anthropologie
Urban Outfitters
Free People
Madewell
Athleta
Reebok
New Balance
Converse
Guess
Fruit of the Loom
Shein
L.L.Bean|ll bean
Eddie Bauer
Michael Kors
Coach
Skims
Victoria's Secret|victorias secret
ASOS|asos
Mango
Primark
Everlane
Aritzia
PacSun
Quiksilver
Billabong
Roxy
Hurley
Volcom
O'Neill|oneill
Stüssy|stussy
Sperry
Yeezy
Off-White|off white
Fear of God|essentials
Bape|a bathing ape
Canada Goose
Moncler
Arc'teryx|arcteryx
Lands' End|lands end
Duluth Trading|duluth
Orvis
Barbour
Southern Tide
Peter Millar
Tommy Bahama
Lilly Pulitzer|lilly
Kate Spade
Tory Burch
Bonobos
Chubbies
TravisMathew|travis mathew
UNTUCKit|untuckit
Ann Taylor|loft
Talbots
Chico's|chicos
Torrid
Lane Bryant
Carter's|carters
OshKosh B'gosh|oshkosh
Gymboree
Cat & Jack|cat and jack
Goodfellow
Kirkland Signature|kirkland
Faded Glory
Arizona
Lee
Lucky Brand
True Religion
7 For All Mankind|seven for all mankind
Diesel
Rock Revival
Miss Me
Ariat
Stetson
Jockey
Gildan
Comfort Colors
Russell Athletic|russell
Starter
Mitchell & Ness|mitchell and ness
Nautica
Izod
Perry Ellis
Van Heusen
Dockers
Haggar
Kenneth Cole
DKNY|donna karan
Vera Wang
Marc Jacobs
Tom Ford
Yves Saint Laurent|ysl|saint laurent
Givenchy
Fendi
Valentino
Dolce & Gabbana|dolce and gabbana
Hermès|hermes
Bottega Veneta
Alexander McQueen
Juicy Couture|juicy
Ed Hardy
Von Dutch
Baby Phat
Rocawear
Sean John
FUBU|fubu
Ecko|ecko unltd
South Pole|southpole
Phat Farm
JNCO|jnco
No Fear
Big Dogs
Coogi
Members Only
Jordache
Esprit
Benetton|united colors of benetton
Savage X Fenty|savage fenty
Spanx
Good American
Bombas
Tommy John
Smartwool
prAna|prana
Cotopaxi
Fjällräven|fjallraven
Helly Hansen
Spyder
Burton
""", ['Name a clothing brand'], MIX)
simple('tool', """
Hammer
Screwdriver
Wrench
Pliers
Tape measure|measuring tape
Drill
Saw|hand saw
Level
Utility knife|box cutter
Allen wrench|hex key|allen key
Socket wrench|ratchet|socket set
Chisel
Crowbar|pry bar
Sandpaper
Clamp
Stud finder
Wire cutters
Vise grips|locking pliers
Mallet
File
Hacksaw
Needle-nose pliers|needle nose
Flashlight
Pencil|carpenter pencil|marker|sharpie
Safety glasses|goggles
Work gloves|gloves
Electrical tape|tape
Glue|super glue|wood glue|gorilla glue
Nuts and bolts|bolts|nuts|washers
Scissors
Paintbrush|paint brush
Painter's tape|painters tape|masking tape
Wall anchors|drywall anchors|anchors
Wire nuts|wire connectors
Batteries
Extension cord
Razor blades|razor blade
Nails|nail
Screws|screw
Duct tape
Putty knife
Staple gun
Caulk gun
Pipe wrench
Adjustable wrench|crescent wrench
Wire strippers
Tin snips
Bolt cutters
Multimeter
Zip ties
Square|speed square
WD-40|wd40
Chalk line
Torque wrench
Drill bits
Channel locks|channellock|tongue and groove pliers
Torx bits|torx|star bit
Nut driver
Impact driver
Jigsaw
Rotary tool|dremel
Sander
Awl
Nail set|punch|center punch
Nail puller|cats paw
Hand plane|plane|planer|block plane
Rasp
Coping saw
Hole saw
Calipers
Plumb bob
Voltage tester|circuit tester
Soldering iron|solder
Heat gun
Glue gun|hot glue gun
Rivet gun
Grease gun
Oil can|3 in 1 oil|oil
Plumber's tape|teflon tape|plumbers tape|thread seal tape
Pipe cutter
Basin wrench
Wire brush
Scraper|razor scraper
Trowel
Spackle|joint compound
Shims
Nail gun|brad nailer
Magnetic pickup tool|magnet
Headlamp
Knee pads
Tool belt
Bungee cord
Rope|twine|string
Hose clamp
Fuses
Electrical wire|wire
Epoxy|jb weld
Threadlocker|loctite
Tap and die
Feeler gauge
Phillips screwdriver|phillips head|phillips
Box wrench|combination wrench|open-end wrench|box-end wrench
Breaker Bar
Extension|socket extension
Precision screwdrivers|jeweler's screwdriver|jewelers screwdrivers
Multi-bit screwdriver|6-in-1
Outlet tester
Fish tape
Strap wrench
Oil filter wrench
Ruler|straightedge
Protractor
Scribe
Inspection mirror
Tweezers
Keyhole saw|drywall saw|jab saw
Back saw|miter saw|miter box
Japanese saw|pull saw
Bow saw
Circular saw|skilsaw
Reciprocating saw|sawzall
Oscillating tool|multi-tool|multitool
Grinder|angle grinder
Spokeshave
Drawknife
Cold Chisel
Crimper|crimping tool
Pop rivets|rivets
Cotter pins|cotter pin
O-rings|o rings
Hooks|picture hangers|picture hanging kit
Wood filler|putty
Sanding sponge
Steel wool
Rags|rag|shop towels
Grease
Silicone|caulk|sealant
Liquid Nails|construction adhesive
Gorilla Tape
Dust mask|respirator|mask
Ear plugs|ear protection|earmuffs|hearing protection
Work light|trouble light|drop light
Charger|battery charger
Torpedo Level
Laser level
Line level
Angle finder|bevel|sliding bevel|t-bevel
Contour gauge
Marking Gauge
Taping knife|drywall knife|joint knife
Grout Float
Glass Cutter
Linoleum Knife
Staple Remover|staple puller
Tack hammer
Ball-peen hammer|ball peen hammer
Claw hammer
Sledgehammer|sledge|mini sledge
Dead blow hammer|dead blow
Framing hammer
Hatchet
Wedge
Screw extractor|easy out
Reamer
Deburring tool
Countersink|countersink bit
Spade bit|paddle bit
Forstner bit
Masonry bit
Step bit|unibit
Auger bit
Driver bits|screwdriver bits|bit set
Bit holder|bit extension
Chuck key
Vise
Hand drill|brace|brace and bit|eggbeater drill
Push drill|yankee screwdriver
Gimlet
Bradawl
Slip-joint Pliers|slip joint pliers
Lineman's pliers|linemans pliers
Snap ring pliers
End nippers|nippers|end cutters
Fencing pliers
Bent-nose Pliers
Hemostats|hemostat|forceps
Pick set|picks|hook and pick set
Sharpening Stone|whetstone
Pocket knife|knife|jackknife
Leatherman
Swiss Army knife
Spare Keys|keys
Padlock|lock
Manual|instruction manual|owner's manual
Spare parts|spare fuses|fuse
Band-Aids|bandages|first aid kit
Tool tray|tray|organizer|parts organizer
Bubble Level|spirit level
""", ["Name something you'd find in a toolbox"], MIX)
simple('appliance', """
Refrigerator|fridge
Oven
Microwave
Dishwasher
Stove|range|stovetop
Toaster
Blender
Coffee maker|coffee pot|coffee machine
Air fryer
Freezer
Mixer|stand mixer|kitchenaid
Slow cooker|crock pot|crockpot
Indoor grill|george foreman grill|electric grill|foreman grill|george foreman
Coffee grinder|grinder
Electric skillet|electric frying pan
Sandwich maker|sandwich press
Hot plate|induction burner|burner|plate
Grill|gas grill|bbq grill
Instant Pot|pressure cooker|instant
Toaster oven
Food processor
Kettle|electric kettle
Waffle maker|waffle iron
Rice cooker
Garbage disposal|disposal
Juicer
Griddle
Hand mixer
Espresso machine|espresso
Deep fryer
Bread maker
Panini press
Can opener
Cooktop
Convection oven
Mini fridge
Chest freezer|deep freezer|deep freeze
Nespresso
Vitamix
NutriBullet|magic bullet
Ninja|ninja foodi
Water filter|brita|water purifier
Induction cooktop|induction
Electric wok
Multi-cooker|multicooker
Meat grinder
Spice grinder
Kitchen scale|food scale
Knife sharpener|electric knife sharpener
Electric corkscrew|wine opener
Milkshake maker|milkshake machine
Slushie machine|slushy machine|slush machine
Cotton candy machine
Turkey fryer
Warming tray|buffet server
Food chopper|mini chopper|chopper
Citrus juicer
Beverage fridge|drink fridge
Countertop oven
Broiler
Pizzelle maker|pizzelle iron
Omelet maker
Hot pot|electric hot pot
Raclette grill
Soft serve machine
Baby food maker
Mug warmer
Electric composter|lomi|food recycler
Salad Shooter
Countertop dishwasher
Smart display|echo show
Ice maker
Range hood|vent hood|hood
Wine fridge
Keurig
Dehydrator
Popcorn maker
Trash compactor
Water dispenser|water cooler
SodaStream|soda maker
Egg cooker
Electric knife|carving knife|knife
Meat slicer|deli slicer
Vacuum sealer|foodsaver
Sous vide|immersion circulator
Milk frother|frother
Ice cream maker
Pizza oven|ooni
Pasta maker
Warming drawer|food warmer|chafing dish|drawer
Smoker|pellet grill|traeger
Fondue pot|fondue
Quesadilla maker
Chocolate fountain
Snow cone machine|shaved ice maker
Margarita machine|margaritaville
Kegerator
Roaster oven|roaster
Rotisserie|showtime rotisserie
Yogurt maker
Hot dog roller
Donut maker|mini donut maker
Crepe maker
Steam oven
Food steamer|steamer|vegetable steamer
Bottle warmer|baby bottle warmer|bottle sterilizer
Iced tea maker|tea maker
Percolator
Cold brew maker
Thermomix
Immersion blender
S'mores maker|smores maker
Dough proofer|proofing box
Noodle maker
Soy milk maker
Nut milk maker
Cocktail machine|bartesian
Coffee roaster
Sausage stuffer
Electric jar opener|jar opener
Plate warmer
Heat lamp
Microwave drawer
Instant hot water dispenser
Salamander
Veg-O-Matic
""", ['Name a kitchen appliance'], MIX)
simple('bird', """
Eagle|bald eagle
Robin
Cardinal
Blue jay|bluejay
Owl
Hawk
Crow
Pigeon
Sparrow
Duck
Goose
Swan
Parrot
Penguin
Flamingo
Hummingbird
Woodpecker
Seagull|gull
Turkey
Chicken
Ostrich
Peacock
Pelican
Falcon
Raven
Dove
Blackbird|red-winged blackbird|red winged blackbird
Grackle
Lark|meadowlark
Thrush
Warbler
Whippoorwill|whip-poor-will
Sandpiper
Dodo
Cockatiel
Lovebird
Buzzard
Kestrel
Grouse
Partridge
Finch
Canary
Parakeet|budgie
Oriole
Bluebird
Mockingbird
Vulture
Heron
Crane
Stork
Emu
Toucan
Macaw
Cockatoo
Quail
Pheasant
Puffin
Albatross
Kiwi
Wren
Chickadee
Starling
Swallow
Magpie
Kingfisher
Osprey
Condor
Egret
Ibis
Loon
Roadrunner
Nightingale
Goldfinch
Cuckoo
Kookaburra
Cassowary
Nuthatch
Titmouse|tufted titmouse
Junco
Cedar waxwing|waxwing
Catbird
Killdeer
Plover
Tern
Cormorant
Gannet
Blue-footed booby|booby
Frigatebird
Petrel
Ptarmigan
Guinea fowl
African grey parrot|african grey
Kea
Kakapo
Rhea
Hornbill
Hoopoe
Quetzal
Lyrebird
Bowerbird
Shoebill
Spoonbill
Kite
Harrier
Nighthawk
Swift
Purple martin|martin
Indigo bunting|bunting
Grosbeak
Scarlet tanager|tanager
Towhee
Flicker
Sapsucker
Mynah|myna
Wagtail
Coot
Grebe
Bittern
Anhinga
Oystercatcher
Avocet
Curlew
Snipe
Woodcock
Auk
Murre
Skua
Shearwater
Rail
Moorhen
Prairie chicken
Merlin
Goshawk
Sparrowhawk
Golden eagle
Harpy eagle
Snowy owl
Barn owl
Great horned owl
Barred owl
Screech owl
Burrowing owl
Skimmer
Guillemot
Stilt
Godwit
Wood duck
Teal
Pintail
Canvasback
Merganser
Bufflehead
Eider
Wigeon
Shoveler
Snow goose
Trumpeter swan
Black swan
Mandarin Duck
Muscovy|muscovy duck
Vireo
Flycatcher
Phoebe|eastern phoebe
Kingbird
Thrasher|brown thrasher
Shrike
Cowbird
Bobolink
Pipit
Dipper
Kinglet
Gnatcatcher
Creeper|brown creeper
Nightjar
Potoo
Trogon
Motmot
Bee-eater|bee eater
Roller
Bird-of-paradise|bird of paradise
Galah
Lorikeet|rainbow lorikeet
Lory
Conure|sun conure
Amazon parrot
Rosella
Zebra Finch
Java sparrow
Bulbul
Weaver|weaverbird
Sunbird
Honeyeater
Fairywren|fairy wren|superb fairywren
Currawong
Drongo
Oxpecker
Secretary bird|secretarybird
Marabou|marabou stork
Hamerkop
Turaco
Francolin
Bustard|kori bustard
Crowned Crane|grey crowned crane
Lammergeier|bearded vulture
Griffon vulture|griffon
King vulture
Andean condor
Caracara|crested caracara
Tinamou
Hoatzin
Jacana
Sunbittern
Trumpeter
Curassow
Guan
Chachalaca
Cock-of-the-rock|cock of the rock
Manakin
Cotinga
Ovenbird
Hornero
Toucanet
Aracari
Barbet
Jacamar
Hyacinth Macaw
Blue-and-gold macaw|blue and gold macaw
Spix's Macaw
Passenger pigeon
Great auk
Carolina parakeet
Ivory-billed woodpecker|ivory billed woodpecker
Moa
Elephant bird
Archaeopteryx
Nene|hawaiian goose
I'iwi|iiwi
Apapane
Tui
Fantail
Pukeko
Takahe
Weka
Kaka
Morepork|ruru
Bellbird
European Robin
Blue tit
Great tit
Chaffinch
Bullfinch
Greenfinch
Goldcrest
Dunnock
Jackdaw
Rook
Jay|eurasian jay
Chough
Lapwing
Turnstone
Dunlin
Sanderling
Ruff
Corncrake
Capercaillie
Red kite
Marsh Harrier
Tawny owl
Little owl
Eagle owl|eurasian eagle-owl
Song Thrush
Fieldfare
Redwing
Wheatear
Stonechat
Redstart
Wryneck
Golden oriole
White stork
Black stork
Greater Flamingo
Gyrfalcon
Saker Falcon|saker
Steller's sea eagle|stellers sea eagle
White-tailed eagle|sea eagle
Wedge-tailed eagle
Philippine eagle|monkey-eating eagle
Martial Eagle
Fish eagle|african fish eagle
Bateleur
Harris's hawk|harris hawk
Cooper's hawk|coopers hawk
Sharp-shinned hawk
Red-shouldered hawk
Broad-winged hawk
Swainson's hawk
Ferruginous hawk
Rough-legged hawk
Northern harrier
Mississippi kite
Swallow-tailed kite
Limpkin
Wood stork
Reddish Egret
Snowy egret
Great egret
Cattle egret
Green heron
Night heron|black-crowned night heron
Little Blue Heron
White ibis
Glossy ibis
Scarlet ibis
Brown pelican
White pelican
Laughing gull
Herring gull
Ring-billed gull
Kittiwake
Least Tern
Piping Plover
Willet
Yellowlegs
Dowitcher
Whimbrel
Phalarope
Steller's jay|stellers jay
Scrub jay|scrub-jay
Gray jay|canada jay|whiskey jack
Clark's nutcracker|nutcracker
Black-billed magpie
Western tanager
Lazuli bunting
Mountain bluebird
Western meadowlark
Lark bunting
Cactus wren
Gambel's quail|california quail
Phainopepla
Verdin
Pyrrhuloxia
Bushtit
Varied Thrush
Hermit thrush
Veery
American Redstart
Yellow-rumped Warbler
Prothonotary warbler
Common Yellowthroat|yellowthroat
Chat|yellow-breasted chat
Rusty Blackbird
Evening grosbeak
Pine siskin|siskin
Redpoll
Crossbill
Purple finch
Snow bunting
Horned lark
Lapland longspur|longspur
Cliff Swallow
Tree swallow
Bank swallow
Anna's Hummingbird|annas hummingbird
Rufous hummingbird
Bee hummingbird
Calliope hummingbird
Sword-billed Hummingbird
Sage Grouse|greater sage-grouse
Spruce grouse
Sharp-tailed grouse
Chukar
Gray partridge|hungarian partridge
Jungle fowl|junglefowl|red junglefowl
Rhode Island Red
Leghorn
Plymouth Rock|barred rock
Orpington|buff orpington
Silkie
Bantam
Wyandotte
Brahma
Australorp
Cornish
Pekin duck|pekin
Runner duck|indian runner
Embden
Homing pigeon|carrier pigeon|racing pigeon
Wood pigeon|woodpigeon
Collared dove|eurasian collared dove
Turtle dove
White-winged Dove
Ground dove
Band-tailed pigeon
Victoria crowned pigeon|crowned pigeon
Nicobar pigeon
Fruit dove
King penguin
Adélie penguin|adelie penguin|adelie
Gentoo penguin|gentoo
Chinstrap penguin|chinstrap
Macaroni penguin
Rockhopper penguin|rockhopper
Little penguin|fairy penguin|blue penguin
African penguin|jackass penguin
Galápagos penguin|galapagos penguin
Magellanic penguin
Humboldt penguin
Wandering albatross
Laysan albatross
Atlantic puffin
Tufted puffin
Razorbill
Dovekie|little auk
Storm petrel
Fulmar
Northern gannet
Red-footed Booby
Magnificent frigatebird
Tropicbird
Great Northern Diver
Pied-billed Grebe
Western grebe
Great crested grebe
King Eider
Harlequin duck
Long-tailed duck|oldsquaw
Goldeneye
Scaup
Redhead
Ring-necked duck
Ruddy duck
Gadwall
Black duck|american black duck
Whistling duck
Shelduck
Barnacle goose
Brant|brent goose
Greylag|greylag goose
Bar-headed goose
Egyptian goose
Cape Barren Goose
Whooper swan
Black-necked Swan
""", ['Name a bird'], MIX)
simple('sea', """
Shark
Dolphin
Whale
Octopus
Sea turtle|turtle
Jellyfish
Fish|fishes
Crab
Lobster
Starfish|sea star
Seal
Squid
Clownfish
Seahorse
Stingray
Sea lion
Orca|killer whale
Shrimp
Eel
Tuna
Salmon
Swordfish
Manatee
Sea otter|otter
Walrus
Oyster
Clam
Great white shark|great white
Hammerhead shark|hammerhead
Whale shark
Blue whale
Humpback whale|humpback
Sperm whale
Penguin|penguins
Plankton
Cod
Flounder
Halibut
Mackerel
Sardine|sardines
Anchovy|anchovies
Grouper
Red snapper|snapper
Mahi-mahi|mahi mahi
Sea bass|bass
Moray eel|moray
Blue tang|dory
Angelfish
Sailfish
Flying fish
Hermit crab
Horseshoe crab
Sea snake
Sea slug|nudibranch
Conch
Sand dollar
Giant squid
Sea sponge|sponge
Barnacle|barnacles
Tiger shark
Bull shark
Sea urchin|urchin
Coral
Manta ray
Barracuda
Narwhal
Beluga
Pufferfish|blowfish
Anglerfish
Marlin
Sea cucumber
Sea anemone|anemone
Krill
Scallop
Mussel
Cuttlefish
Lionfish
Porpoise
Nautilus
Dugong
Mako shark|mako
Nurse shark
Lemon shark
Reef shark
Thresher shark
Goblin shark
Basking shark
Greenland shark
Sawfish
Stonefish
Triggerfish
Parrotfish
Wrasse
Tarpon
Bonefish
Wahoo
Bluefish
Striped bass|rockfish
Pollock
Haddock
Herring
Sole
Monkfish
Oarfish
Coelacanth
Hagfish
Lamprey
Remora
Pilot fish
Sunfish (mola mola)|sunfish|mola mola|ocean sunfish
Blobfish
Seadragon|leafy seadragon|sea dragon
Pipefish
King crab
Blue crab
Prawn|prawns
Abalone
Colossal squid
Portuguese man o' war|man o war|man of war|portuguese man of war
Giant isopod|isopod
Tube worm
Fur seal
Elephant seal
Leopard seal
Harbor seal
Monk seal
Marine iguana
Leatherback turtle|leatherback
Loggerhead turtle|loggerhead
Hawksbill turtle|hawksbill
Gray whale
Right whale
Fin whale
Minke whale
Bowhead whale
Pilot whale
Bottlenose dolphin
Spinner dolphin
Vaquita
Snail|sea snail
Dungeness crab
Snow crab
Fiddler crab
Spider Crab|japanese spider crab
Mantis shrimp
Tang
Butterflyfish
Surgeonfish
Goby
Blenny
Moorish idol
Damselfish
Skate
Electric ray|torpedo ray
Guitarfish
Blue shark
Whitetip|oceanic whitetip
Leopard shark
Zebra shark
Wobbegong
Angel shark
Megamouth
Cookiecutter shark|cookie cutter shark
Frilled shark
Dogfish|spiny dogfish
Porbeagle
Sei whale
Beaked whale
False Killer Whale
Common Dolphin
Risso's dolphin
Harp seal
Gray seal|grey seal
Weddell seal
Ringed Seal
Steller sea lion
California sea lion
Saltwater crocodile
Green sea turtle|green turtle
Kemp's ridley|ridley
Box jellyfish|sea wasp
Moon jellyfish|moon jelly
Lion's mane jellyfish|lions mane
Comb jelly|ctenophore
Sea nettle
Siphonophore
Sea pen
Sea fan|gorgonian
Brain coral
Staghorn coral|elkhorn coral
Fire coral
Bristle worm|fireworm
Christmas tree worm
Feather duster worm
Bobbit worm
Ribbon worm
Flatworm
Sea spider
Amphipod
Copepod
Brittle star
Feather star|crinoid|sea lily
Sea Pig
Sea hare
Sea angel
Sea butterfly
Limpet
Whelk
Periwinkle
Cowrie|cowry
Cone snail
Murex
Giant clam
Geoduck
Quahog
Razor clam
Cockle
Chiton
Argonaut|paper nautilus
Blue-ringed octopus|blue ringed octopus
Giant Pacific octopus
Mimic octopus
Dumbo octopus
Vampire squid
Humboldt squid
Bobtail squid
Firefly squid
Lanternfish
Viperfish
Gulper eel|pelican eel
Fangtooth
Dragonfish
Hatchetfish
Barreleye
Tripod fish
Snailfish
Grenadier|rattail
Orange roughy
Chilean sea bass|patagonian toothfish
Wolffish|wolf eel
Scorpionfish
Sea robin|gurnard
Frogfish
Batfish
Toadfish
Lumpfish|lumpsucker
Cobia
Amberjack
Yellowtail
Pompano
Permit
Jack|jack crevalle|trevally|giant trevally
Bonito
Skipjack
Albacore
Yellowfin tuna|yellowfin|ahi
King mackerel|kingfish
Redfish|red drum
Black drum
Sheepshead
Tautog|blackfish
Porgy|scup
Croaker
Weakfish|sea trout|spotted seatrout
Snook
Tripletail
Hogfish
Tilefish
Hake
Whiting
Ling|lingcod
Turbot
Plaice
John Dory
Sea bream|bream
Mullet
Smelt
Capelin
Menhaden|bunker
Shad
Sprat
Pilchard
Garfish|needlefish
Halfbeak|ballyhoo
Sand lance|sand eel
Conger eel|conger
Garden eel
Ribbon eel
Sturgeon
Salmon shark
Chimaera|ghost shark|ratfish
Opah|moonfish
Escolar
Cutlassfish|ribbonfish
Squirrelfish
Soldierfish
Cardinalfish
Hawkfish
Anthias
Basslet|royal gramma
Dottyback
Jawfish
Mandarinfish|mandarin dragonet
Boxfish|cowfish
Trunkfish
Filefish
Porcupinefish
Humphead wrasse|napoleon wrasse|maori wrasse
Cleaner wrasse
Cleaner shrimp
Pistol shrimp|snapping shrimp
Harlequin shrimp
Ghost Shrimp
Spiny lobster|rock lobster
Slipper lobster
Squat lobster
Langoustine|norway lobster
Stone crab
Decorator crab
Pom-pom crab|boxer crab
Arrow crab
Sally Lightfoot crab|sally lightfoot
Ghost crab
Mole crab|sand crab|sand flea
Yeti crab
Porcelain Crab
Brine Shrimp
""", ['Name an animal that lives in the ocean'], MIX)
simple('language', """
English
Spanish
French
Chinese|mandarin
German
Italian
Japanese
Portuguese
Russian
Arabic
Hindi
Korean
Latin
Greek
Dutch
Hebrew
Swedish
Polish
Turkish
Vietnamese
Thai
Tagalog|filipino
Swahili
Bengali
Urdu
Persian|farsi
Punjabi
Irish|gaelic
Norwegian
Danish
Finnish
Hungarian
Czech
Romanian
Ukrainian
Indonesian
Cantonese
Tamil
Icelandic
Welsh
Croatian
Serbian
Bulgarian
Afrikaans
Zulu
Hawaiian
Navajo
Yiddish
Esperanto
Sign language|american sign language|asl
Basque
Catalan
Amharic
Yoruba
Nepali
Mongolian
Quechua
Maltese
Malay
Burmese
Khmer|cambodian
Lao
Hmong
Tibetan
Sinhala|sinhalese
Telugu
Marathi
Gujarati
Kannada
Malayalam
Pashto
Dari
Kurdish
Armenian
Georgian
Azerbaijani|azeri
Kazakh
Uzbek
Albanian
Macedonian
Slovak
Slovenian
Bosnian
Lithuanian
Latvian
Estonian
Belarusian
Luxembourgish
Flemish
Scottish Gaelic|scots gaelic
Breton
Galician
Frisian
Faroese
Sami
Inuktitut
Cherokee
Cree
Ojibwe
Lakota|sioux
Hopi
Apache
Nahuatl|aztec
Mayan|maya
Guarani
Aymara
Haitian Creole|creole
Papiamento
Jamaican Patois|patois
Samoan
Tongan
Maori
Fijian
Tahitian
Malagasy
Somali
Hausa
Igbo
Xhosa
Shona
Wolof
Twi|akan
Oromo
Tigrinya
Berber|tamazight
Aramaic
Sanskrit
Old English|anglo saxon
Coptic
Sumerian
Klingon
Elvish|sindarin|quenya
Dothraki
Na'vi|navi
Pig Latin
Ladino
Taiwanese|hokkien
Javanese
Cebuano|bisaya
Uyghur
Tatar
Chechen
""", ['Name a language'], MIX)
simple('gem', """
Diamond
Ruby
Emerald
Sapphire
Pearl
Opal
Amethyst
Topaz
Jade
Garnet
Turquoise
Aquamarine
Onyx
Quartz|rose quartz
Cubic zirconia|cz
Crystal|crystals
Moissanite
Kryptonite
The Hope Diamond|hope diamond
Amber
Peridot
Citrine
Tanzanite
Moonstone
Tourmaline
Lapis lazuli|lapis
Obsidian
Agate
Black diamond
Pink diamond
Blue topaz
Black pearl
Fire opal|black opal
Lab diamond|lab-grown diamond|lab grown diamond
Infinity Stones|infinity stone
Heart of the Ocean
Swarovski crystal|swarovski
Koh-i-Noor|kohinoor
Pink Panther diamond|pink panther
Cat's eye|cats eye
Star sapphire
Watermelon tourmaline
Moldavite
Goldstone
Opalite
Jadeite
Nephrite
Azurite
Calcite
Celestite
Serpentine
Unakite
Sardonyx
Chrysoberyl
Petrified wood
Moss agate
Blue lace agate
Snowflake obsidian
Rhodolite
Chrysocolla
Lepidolite
Herkimer diamond
Rutilated quartz
Green amethyst|prasiolite
Marcasite
Lodestone|magnetite
Apache tear
Dalmatian jasper|dalmatian stone
Hawk's eye|hawks eye|blue tiger eye
Ruby zoisite|zoisite|anyolite
Jasper
Alexandrite
Morganite
Malachite
Tiger's eye|tigers eye
Zircon
Spinel
Bloodstone
Carnelian
Sunstone
Labradorite
Aventurine
Chalcedony
Chrysoprase
Kunzite
Iolite
Beryl
Jet
Coral
Mother of pearl|abalone
Hematite
Pyrite|fools gold|gold
Fluorite
Rhodonite
Rhodochrosite
Sodalite
Amazonite
Howlite
Selenite
Smoky quartz
Tsavorite
Ametrine
Larimar
Sugilite
Charoite
Ammolite
Benitoite
Painite
Red beryl|bixbite
Padparadscha
Zultanite
Diopside|chrome diopside
Apatite
Kyanite
Prehnite
Sphene
Demantoid
Heliodor
Rhinestone
Cullinan diamond|cullinan
Star of India
Arkenstone
Paraiba tourmaline|paraiba
Spessartite|mandarin garnet
Hessonite
Uvarovite
Goshenite
Dioptase
Variscite
Dumortierite
Thulite
Pietersite
Seraphinite
Larvikite
Shungite
""", ['Name a gemstone'], MIX)
simple('natpark', """
Yellowstone
Yosemite
Grand Canyon
Zion
Great Smoky Mountains|smoky mountains|smokies|great smokies
Glacier
Rocky Mountain|rocky mountains
Acadia
Arches
Joshua Tree
Shenandoah
Everglades
Olympic
Grand Teton|tetons|grand tetons
Bryce Canyon|bryce
Denali
Sequoia
Death Valley
Badlands
Redwood|redwoods
Mount Rainier|rainier
Crater Lake
Big Bend
Canyonlands
Capitol Reef
Hawaii Volcanoes|volcanoes
Haleakala
Carlsbad Caverns
Mammoth Cave
Hot Springs
Petrified Forest
Saguaro
Great Sand Dunes
Mesa Verde
Kings Canyon
Lassen Volcanic|lassen
Channel Islands
Pinnacles
Glacier Bay
Kenai Fjords
Katmai
Biscayne
Dry Tortugas
Congaree
Cuyahoga Valley
Indiana Dunes
Isle Royale
Voyageurs
Theodore Roosevelt
Wind Cave
Great Basin
Guadalupe Mountains
Black Canyon of the Gunnison|black canyon
North Cascades
Gateway Arch
New River Gorge
White Sands
Virgin Islands
Gates of the Arctic
Lake Clark
Wrangell-St. Elias|wrangell st elias|wrangell
Kobuk Valley
American Samoa
""", ['Name a US national park'], MIX)

# ── More kinds of Closest question ──
XY = {'Home Alone': [1990], 'Elf': [2003], 'The Grinch': [1966, 2000, 2018], 'A Christmas Story': [1983], "It's a Wonderful Life": [1946],
      'The Polar Express': [2004], "National Lampoon's Christmas Vacation": [1989], 'Die Hard': [1988], 'Rudolph the Red-Nosed Reindeer': [1964],
      'The Santa Clause': [1994], 'Miracle on 34th Street': [1947, 1994], 'Love Actually': [2003], 'A Charlie Brown Christmas': [1965],
      'Frosty the Snowman': [1969], 'The Nightmare Before Christmas': [1993], 'Home Alone 2': [1992], 'White Christmas': [1954],
      'Jingle All the Way': [1996], 'The Holiday': [2006], 'Four Christmases': [2008], 'Bad Santa': [2003], 'Scrooged': [1988],
      'The Muppet Christmas Carol': [1992], 'Fred Claus': [2007], 'Klaus': [2019], 'The Christmas Chronicles': [2018], 'Arthur Christmas': [2011],
      'Jack Frost': [1998], 'Christmas with the Kranks': [2004], 'Deck the Halls': [2006], 'The Family Stone': [2005], 'Gremlins': [1984],
      "Santa Claus Is Comin' to Town": [1970], 'The Year Without a Santa Claus': [1974], 'Last Christmas': [2019], 'Spirited': [2022],
      'Violent Night': [2022], 'Red One': [2024], 'Office Christmas Party': [2016], 'The Family Man': [2000], 'Holiday Inn': [1942],
      'Trading Places': [1983], 'Prancer': [1989], 'Ernest Saves Christmas': [1988], 'Noelle': [2019], 'Happiest Season': [2020],
      'This Christmas': [2007], 'Almost Christmas': [2016], 'The Night Before': [2015], 'The Best Man Holiday': [2013],
      'A Bad Moms Christmas': [2017], "Daddy's Home 2": [2017], 'Surviving Christmas': [2004], 'Unaccompanied Minors': [2006]}
XI = _idx('xmasmovie'); assert all(k in XI for k in XY), [k for k in XY if k not in XI]
for t in [1950, 1975, 1998, 2012]:
    closest(f'Name a Christmas movie released closest to {t}', POP, 'k-xmas', 'xmasmovie', t, str(t), {XI[k]: v for k, v in XY.items()}, fmt_yr, 'abs', 20)

WS = {'Phillies': [1980, 2008], 'Dodgers': [1981, 1988, 2020, 2024, 2025], 'Cardinals': [1982, 2006, 2011], 'Orioles': [1983], 'Tigers': [1984],
      'Royals': [1985, 2015], 'Mets': [1986], 'Twins': [1987, 1991], 'Athletics': [1989], 'Reds': [1990], 'Blue Jays': [1992, 1993],
      'Braves': [1995, 2021], 'Yankees': [1996, 1998, 1999, 2000, 2009], 'Marlins': [1997, 2003], 'Diamondbacks': [2001], 'Angels': [2002],
      'Red Sox': [2004, 2007, 2013, 2018], 'White Sox': [2005], 'Giants': [2010, 2012, 2014], 'Cubs': [2016], 'Astros': [2017, 2022],
      'Nationals': [2019], 'Rangers': [2023]}
assert sorted(y for v in WS.values() for y in v) == [y for y in range(1980, 2026) if y != 1994]
MLBI = {t['nick']: i for i, t in enumerate(MLB)}
for t in [1984, 2001, 2016]:
    closest(f'Name an MLB team that won the World Series closest to {t} (1980 or later)', SP, 'k-wsyear', 'mlb', t, str(t), {MLBI[k]: v for k, v in WS.items()}, fmt_yr, 'abs', 12)

def numlist(ds, text, cat):
    rows = [l.split(';') for l in text.strip().split('\n')]
    add_ds(ds, [(r[0].split('|')[0], r[0].split('|')[1:]) for r in rows])
    return {i: [float(x) for x in r[1].split(',')] for i, r in enumerate(rows)}
TV = numlist('tvshow', """
Friends;1994
The Office|office;2005
Game of Thrones|got;2011
Breaking Bad;2008
Stranger Things;2016
The Simpsons|simpsons;1989
Seinfeld;1989
Grey's Anatomy|greys anatomy;2005
The Sopranos|sopranos;1999
Survivor;2000
American Idol;2002
The Bachelor|bachelor;2002
Saturday Night Live|snl;1975
South Park;1997
Family Guy;1999
Lost;2004
How I Met Your Mother|himym;2005
The Big Bang Theory|big bang theory;2007
Modern Family;2009
Parks and Recreation|parks and rec;2009
The Walking Dead|walking dead;2010
Cheers;1982
The Fresh Prince of Bel-Air|fresh prince;1990
Full House;1987
Boy Meets World;1993
SpongeBob SquarePants|spongebob;1999
Gilmore Girls;2000
Gossip Girl;2007
One Tree Hill;2003
The O.C.|the oc|oc;2003
Scrubs;2001
30 Rock;2006
Arrested Development;2003
It's Always Sunny in Philadelphia|always sunny|its always sunny;2005
New Girl;2011
Brooklyn Nine-Nine|brooklyn 99|brooklyn nine nine;2013
Schitt's Creek|schitts creek;2015
Ted Lasso;2020
Succession;2018
The Mandalorian|mandalorian;2019
Squid Game;2021
Yellowstone;2018
Suits;2011
House;2004
ER;1994
The West Wing|west wing;1999
Sex and the City;1998
Dexter;2006
Glee;2009
Jersey Shore;2009
Keeping Up with the Kardashians|kardashians;2007
Mad Men;2007
The Wire|wire;2002
Law & Order|law and order;1990
The X-Files|x files;1993
Buffy the Vampire Slayer|buffy;1997
Dawson's Creek|dawsons creek;1998
That '70s Show|that 70s show;1998
Everybody Loves Raymond;1996
Frasier;1993
Will & Grace|will and grace;1998
24;2001
Prison Break;2005
Desperate Housewives;2004
Entourage;2004
Community;2009
The Crown|crown;2016
This Is Us;2016
Ozark;2017
The Bear|bear;2022
Wednesday;2022
Bridgerton;2020
The White Lotus|white lotus;2021
Euphoria;2019
Rugrats;1991
Saved by the Bell;1989
M*A*S*H|mash;1972
The Golden Girls|golden girls;1985
Home Improvement;1991
The Fresh Beat? ;0
""".replace("The Fresh Beat? ;0\n", ""), POP)
for t in [1988, 1996, 2003, 2010, 2018]:
    closest(f'Name a hit TV show that premiered closest to {t}', POP, 'k-tvyear', 'tvshow', t, str(t), TV, fmt_yr, 'abs', 15)
TECH = numlist('tech', """
Apple;1976
Google;1998
Amazon;1994
Facebook|meta;2004
Microsoft;1975
Netflix;1997
Tesla;2003
Twitter|x;2006
YouTube;2005
Instagram;2010
Uber;2009
Snapchat|snap;2011
TikTok;2016
Spotify;2006
Airbnb;2008
PayPal;1998
eBay;1995
LinkedIn;2002
Reddit;2005
Pinterest;2010
WhatsApp;2009
Zoom;2011
Tinder;2012
Venmo;2009
Wikipedia;2001
IBM;1911
Intel;1968
Nvidia;1993
Yahoo;1994
Dell;1984
Oracle;1977
Adobe;1982
Samsung;1938
Sony;1946
Nintendo;1889
OpenAI;2015
Dropbox;2007
Twitch;2011
Discord;2015
Lyft;2012
DoorDash;2013
Etsy;2005
Shopify;2006
Salesforce;1999
Zillow;2006
Myspace;2003
AOL|america online;1985
HP|hewlett packard|hewlett-packard;1939
Atari;1972
Slack;2013
SpaceX;2002
Robinhood;2013
Square|block;2009
Stripe;2010
Hulu;2007
Roku;2002
GoPro;2002
Fitbit;2007
Groupon;2008
Yelp;2004
""", MIX)
for t in [1980, 1996, 2004, 2012]:
    closest(f'Name a tech company or app founded closest to {t}', MIX, 'k-tech', 'tech', t, str(t), TECH, fmt_yr, 'abs', 15)
TEAMSZ = numlist('teamsize', """
Basketball;5
Baseball;9
Soccer;11
Football|american football;11
Hockey|ice hockey;6
Volleyball;6
Beach volleyball;2
Water polo;7
Rugby|rugby union;15
Lacrosse;10
Cricket;11
Softball;9
Ultimate Frisbee|ultimate|frisbee;7
Polo;4
Curling;4
Doubles tennis|tennis doubles;2
Handball|team handball;7
Field hockey;11
Netball;7
Rugby sevens|sevens;7
Australian rules football|aussie rules|australian football;18
Quidditch|quadball;7
Tug of war;8
""", SP)
for t, s in [(3, '3'), (8, '8'), (13, '13')]:
    closest(f'Name a team sport with closest to {s} players per side in play at once', SP, 'k-teamsize', 'teamsize', t, f'{s} players', TEAMSZ,
            lambda v: f'{int(v)} players', 'abs', 8)
LAND = numlist('landmark', """
Statue of Liberty;305
Eiffel Tower;1083
Empire State Building|empire state;1454
Burj Khalifa;2717
Washington Monument;555
Big Ben;316
Leaning Tower of Pisa|tower of pisa|leaning tower;186
Great Pyramid of Giza|great pyramid|pyramids|pyramid of giza|the pyramids;455
Gateway Arch|st louis arch|the arch;630
Space Needle;605
One World Trade Center|freedom tower|world trade center;1776
Willis Tower|sears tower;1451
CN Tower;1815
Golden Gate Bridge;746
Hoover Dam;726
Taj Mahal;240
Christ the Redeemer;125
US Capitol|capitol|the capitol|capitol building;288
Chrysler Building;1046
Colosseum|coliseum;157
Arc de Triomphe;164
Sydney Opera House;213
London Eye;443
Taipei 101;1667
Petronas Towers;1483
Shanghai Tower;2073
Brooklyn Bridge;276
Lincoln Memorial;99
Mount Rushmore|rushmore;60
The Strat|stratosphere|stratosphere tower;1149
""", MIX)
for t, s in [(150, '150 feet'), (300, '300 feet'), (600, '600 feet'), (1500, '1,500 feet')]:
    closest(f'Name a famous landmark or building about {s} tall (closest wins)', MIX, 'k-landmark', 'landmark', t, s, LAND, lambda v: f'about {v:,.0f} ft', 'ratio', 3)
MONEY = numlist('money', """
George Washington|washington;0.25,1
Abraham Lincoln|lincoln|abe lincoln;0.01,5
Benjamin Franklin|franklin|ben franklin;100
Andrew Jackson|jackson;20
Alexander Hamilton|hamilton;10
Thomas Jefferson|jefferson;0.05,2
Ulysses S. Grant|grant|ulysses grant;50
Franklin D. Roosevelt|fdr|roosevelt|franklin roosevelt;0.10
John F. Kennedy|kennedy|jfk;0.50
Sacagawea;1
Susan B. Anthony|susan b anthony|anthony;1
""", MIX)
def fmt_usd(v): return f'{int(round(v*100))} cents' if v < 1 else f'${int(v)}'
for t, s in [(0.15, '15 cents'), (30, '$30')]:
    closest(f'Name a person pictured on US money whose coin or bill is worth closest to {s}', MIX, 'k-money', 'money', t, s, MONEY, fmt_usd, 'ratio', 4)
import datetime
def doy(m, d): return datetime.date(2026, m, d).timetuple().tm_yday
HOL_TXT = """
Christmas|christmas day;12,25
Halloween;10,31
Independence Day|fourth of july|4th of july|july 4th|july 4|july fourth;7,4
Thanksgiving;11,26
Valentine's Day|valentines|valentines day;2,14
New Year's Day|new years|new years day;1,1
St. Patrick's Day|st patricks|st pattys day|st paddys day|st patricks day;3,17
Easter;4,5
Memorial Day;5,25
Labor Day;9,7
New Year's Eve|new years eve|nye;12,31
Mother's Day|mothers day;5,10
Father's Day|fathers day;6,21
Christmas Eve;12,24
Veterans Day;11,11
Martin Luther King Jr. Day|mlk day|mlk|martin luther king day;1,19
Presidents' Day|presidents day;2,16
Cinco de Mayo;5,5
Juneteenth;6,19
Groundhog Day;2,2
April Fools' Day|april fools|april fools day;4,1
Earth Day;4,22
Columbus Day|indigenous peoples day;10,12
Flag Day;6,14
Black Friday;11,27
Boxing Day;12,26
Pi Day;3,14
Tax Day;4,15
Super Bowl Sunday|super bowl;2,8
Mardi Gras|fat tuesday;2,17
"""
hrows = [l.split(';') for l in HOL_TXT.strip().split('\n')]
add_ds('holiday', [(r[0].split('|')[0], r[0].split('|')[1:]) for r in hrows])
HOL = {i: [doy(*map(int, r[1].split(',')))] for i, r in enumerate(hrows)}
def fmt_doy(v): return (datetime.date(2026, 1, 1) + datetime.timedelta(days=int(v) - 1)).strftime('%b %-d')
for m, d, s in [(3, 1, 'March 1'), (6, 1, 'June 1'), (8, 15, 'August 15'), (10, 15, 'October 15'), (12, 5, 'December 5')]:
    closest(f'Name a holiday or occasion that falls closest to {s} (2026 dates)', MIX, 'k-holiday', 'holiday', doy(m, d), s, HOL, fmt_doy, 'abs', 75)
simple_h = rare('Name a holiday or annual occasion on the US calendar', MIX, 'holiday', 'holiday', range(len(hrows)))
