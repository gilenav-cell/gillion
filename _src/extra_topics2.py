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
Romaine|romaine lettuce
Iceberg lettuce|iceberg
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
Garlic scapes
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
Beet greens
Red cabbage|purple cabbage
Savoy cabbage
Red onion
Sweet Onion|vidalia onion|vidalia
Pearl onion|pearl onions
Plantain|plantains
Burdock|gobo
Bitter melon
Pattypan squash|pattypan
Delicata squash|delicata
Kabocha
Sorrel
Purslane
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
Honey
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
Sausage Crumbles
Cinnamon sugar|cinnamon
Cheese Crust
Bacon Ranch|chicken bacon ranch
Cheese curds
Strawberries
Chicken sausage
Sweet potato
Carrots
Peas
Roasted garlic
Garlic butter|butter
Sesame seeds
Vodka sauce
Vegan cheese|dairy-free cheese
Garlic Confit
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
Banana
Gyro meat|gyro
Taco meat|taco toppings
Hot dog|hot dogs
Lettuce|shredded lettuce
Turkey|turkey pepperoni
Tofu
Peach
Mango
Roasted red peppers
Green olives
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
Pomegranate
Cashews
Chili oil|calabrian chili oil
Andouille
Linguiça|linguica
Butter chicken
Pico De Gallo
Elote|street corn
Pierogi|pierogies
Thyme
Fig jam
Mascarpone
Stracciatella
Scamorza|smoked mozzarella
Fontina
Gruyere
Monterey Jack
Cotija
Everything bagel seasoning
Vegan pepperoni|plant-based sausage|beyond sausage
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
Halloumi
Oaxaca Cheese
Raclette
Muenster
Seitan
Turkey sausage
Cup and char pepperoni|cup pepperoni|old world pepperoni
Fennel sausage
Hot sausage|spicy sausage
Sweet sausage
Breaded chicken|chicken cutlet|chicken parm
Eggplant parm|breaded eggplant
Quail Egg
Hard-boiled egg|boiled egg
Pickled onions|pickled red onions
Pickled Peppers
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
Sherbet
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
Parfait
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
Fried ice cream
Cherries jubilee
Elephant ear|fried dough
Monkey bread
Chocolate cream pie|chocolate pie
Chocolate-dipped pretzels|chocolate covered pretzels
Chocolate fountain
Chocolate fondue|fondue
Chocolate chip cookies|chocolate chip cookie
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
Tartufo
Sfogliatelle
Biscotti
Grasshopper pie
Shoofly pie
Hummingbird cake
Watergate salad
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
Snickerdoodles|snickerdoodle
Cookie cake|pizookie
Dessert pizza|fruit pizza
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
Fried eggs|fried egg|sunny side up|over easy
Poached eggs|poached egg
Hard-boiled eggs|boiled egg|hard boiled egg|soft boiled egg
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
Eggo|eggo waffles|frozen waffles
Country ham
Turkey bacon
Melon|cantaloupe
Cottage cheese
Protein shake|protein bar|granola bar
Cold pizza|leftover pizza
Apple fritter|fritter
Sticky buns|sticky bun|monkey bread
Egg in a hole|toad in the hole|egg in a basket
Blintzes|blintz
Smoothie bowl
Matzo brei
Toast with peanut butter|peanut butter toast
Sausage biscuit
Toast Soldiers|eggs and soldiers|dippy eggs
French toast casserole|baked french toast
French toast sticks
Fruit salad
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
Silver dollar pancakes
Blueberry pancakes
Chocolate chip pancakes
Belgian waffle|belgian waffles
Pigs in a blanket
Chicken biscuit
Chorizo and eggs|chorizo
Tamales
Baked beans
Bubble and squeak
Kedgeree
Crumpets|crumpet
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
Dijon|dijon mustard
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
Alfredo|alfredo sauce
Chipotle mayo
Spicy mayo|sriracha mayo
Salsa golf|salsa rosada|mayoketchup|mayo ketchup
Salsa verde|green salsa
Chick-fil-A sauce|chick fil a sauce
Yum yum sauce
Remoulade
Fry sauce
Russian dressing
French dressing
Green goddess
Catalina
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
Raita
Tamarind sauce|tamarind chutney
Mint chutney|mint sauce
Achar|indian pickle
Ssamjang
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
Frank Jr. Jr.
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
Richard
Rabbi Krustofsky|hyman krustofski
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
Mindy Simmons
Princess Kashmir
Jacques
Karl
Jub-Jub|jub jub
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
Aunt Sarah
Man|the hunter|the hunter in bambi
Johnny Worthington
Dean Hardscrabble|hardscrabble
Jangles the Clown|jangles
Thunderclap
Bomb Voyage
The Underminer|underminer
Ercole Visconti|ercole
Judge Doom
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
Pokemon
Minecraft
Zelda|legend of zelda|the legend of zelda
Fortnite
Mario|super mario|super mario bros
Grand Theft Auto|gta
Sonic|sonic the hedgehog
Roblox
Tetris
Pac-Man|pacman
Call of Duty|cod
God of War
Fallout
Resident Evil
FIFA|ea fc|soccer
Halo
World of Warcraft|warcraft|wow
The Elder Scrolls|elder scrolls|skyrim
League of Legends|league
Tomb Raider
Assassin's Creed|assassins creed
Madden|football|madden nfl
Red Dead Redemption|red dead
Mario Kart
Kirby
Street Fighter
Final Fantasy
Mortal Kombat
The Witcher|witcher
Elden Ring
Uncharted
The Last of Us|last of us
Donkey Kong
Counter-Strike|counter strike|cs go
Gran Turismo
Spyro
Valorant
Battlefield
Mega Man|megaman
Forza
Metal Gear|metal gear solid
Castlevania
Dark Souls
The Sims|sims
Borderlands
Star Fox
Cyberpunk 2077|cyberpunk
Half-Life|half life
Destiny
Among Us
PUBG|playerunknowns battlegrounds
Kingdom Hearts
Apex Legends|apex
Wii Sports
Diablo
Overwatch
BioShock
Ghost of Tsushima
Batman: Arkham|arkham|batman arkham|batman
Hogwarts Legacy
Terraria
Pong
Just Dance
Rocket League
Spider-Man|marvels spider-man
Crash Bandicoot|crash
Wordle
Horizon Zero Dawn|horizon
Super Smash Bros|smash bros|smash
Animal Crossing
Angry Birds
RuneScape
Candy Crush
GoldenEye|goldeneye 007
Ms. Pac-Man|ms pac man
Luigi's Mansion|luigis mansion
Rainbow Six|rainbow six siege
Five Nights at Freddy's|fnaf|five nights at freddys
Mass Effect
Doom
Metroid
Cuphead
Flappy Bird
Club Penguin
Subway Surfers
Stardew Valley
Fire Emblem
Left 4 Dead
Chrono Trigger
Portal
EarthBound
Solitaire
Tony Hawk's Pro Skater|tony hawk
Need for Speed
Baldur's Gate|baldurs gate
Hitman
Minesweeper
Snake
Garry's Mod|gmod|garrys mod
L.A. Noire|la noire
Civilization|civ
Rock Band
Bully
Team Fortress|tf2
Banjo-Kazooie|banjo kazooie
StarCraft
Splinter Cell
No Man's Sky|no mans sky
Gears of War
Death Stranding
Bloodborne
Plants vs. Zombies|plants vs zombies|pvz
Undertale
Jak and Daxter
Guitar Hero
Asteroids
Hollow Knight
The Oregon Trail|oregon trail
Alan Wake
Rayman
Ratchet & Clank|ratchet and clank
Silent Hill
Fall Guys
Mafia
Knights of the Old Republic|kotor
Far Cry
Jedi: Fallen Order|fallen order
The Walking Dead|walking dead|telltales the walking dead
Grand Theft Auto: San Andreas|grand theft auto san andreas|gta san andreas|san andreas
Grand Theft Auto IV|gta iv|gta 4
It Takes Two
Sekiro
Grand Theft Auto: Vice City|grand theft auto vice city|gta vice city|vice city
Clair Obscur: Expedition 33|clair obscur expedition 33|expedition 33|clair obscur
Resident Evil Requiem
Grand Theft Auto III|gta iii|gta 3
Max Payne
Tekken 3
Disco Elysium
Sly Cooper
Ocarina of Time|zelda ocarina of time
Clash of Clans
Call of Duty 4: Modern Warfare|call of duty 4 modern warfare|call of duty 4
Pokemon Red and Blue|pokemon red|pokemon blue|red and blue
Pokémon Yellow|pokemon yellow
Free Fire|garena free fire
Ghost of Yotei
Final Fantasy VII Remake
Kingdom Come: Deliverance II|kingdom come deliverance ii|kingdom come deliverance 2
Persona 5 Royal
Dragon Quest
Yakuza|like a dragon
Doki Doki Literature Club!|doki doki literature club
The Last of Us Part II|last of us part ii|last of us 2
Final Fantasy VII Rebirth
Assassin's Creed Shadows|assassins creed shadows
EA Sports NHL|nhl|hockey|nhl 94
Splatoon
Detroit: Become Human|detroit become human
Breath of the Wild|zelda breath of the wild|botw
Ghost Recon
Deltarune
Assassin's Creed IV: Black Flag|assassins creed iv black flag|black flag
Hades
Mafia: The Old Country|mafia the old country
Punch-Out!!|punch out|mike tysons punch out
Outer Wilds
Life Is Strange
Resident Evil Village
Control
God of War Ragnarok|ragnarok
Call of Duty: Modern Warfare 2|call of duty modern warfare 2|modern warfare 2|mw2
Pokémon Legends: Z-A|pokemon legends z a|pokemon legends za|legends z a
Marvel's Spider-Man 2|marvels spider man 2|spider man 2
Twisted Metal
Tears of the Kingdom|totk
Poppy Playtime
Chess (online or on the computer)|chess|checkers|chess com
Lego Star Wars|lego games|lego
Twilight Princess
God of War (2018)|god of war 2018
Resident Evil 7: Biohazard|resident evil 7 biohazard|resident evil 7
Final Fantasy XVI|final fantasy 16
Uncharted 4: A Thief's End|uncharted 4 a thiefs end|uncharted 4
Alan Wake 2
Indiana Jones and the Great Circle|indiana jones
Silent Hill f
Nier: Automata|nier automata|nier
Call of Duty: Black Ops 6|call of duty black ops 6
Hollow Knight: Silksong|hollow knight silksong|silksong
The Quarry|quarry
Marvel Rivals
Euro Truck Simulator 2|euro truck simulator
Need for Speed: Most Wanted|need for speed most wanted|most wanted
Sleeping Dogs
Resident Evil – Code: Veronica|resident evil code veronica|code veronica
Contra
Stellar Blade
Call of Duty: Modern Warfare 3|call of duty modern warfare 3|modern warfare 3|mw3
Pokemon Scarlet and Violet|scarlet and violet
Half-Life 2|half life 2
Super Mario Galaxy|mario galaxy
Celeste
Split Fiction
Battlefield 6
Mortal Kombat 1
NCAA Football|college football 25|ea college football
Final Fantasy X|final fantasy 10
RollerCoaster Tycoon|roller coaster tycoon
Fable
Total War
Red Dead Revolver
Genshin Impact
Nintendogs
Fallout: New Vegas|fallout new vegas|new vegas
Halo: Combat Evolved|halo combat evolved
Dig Dug
Zenless Zone Zero
Call of Duty: Black Ops II|call of duty black ops ii|black ops 2
Resident Evil 4
Assassin's Creed Odyssey|assassins creed odyssey
Concord
The Binding of Isaac|binding of isaac
Super Mario 64|mario 64
Manhunt
Metro Exodus
Team Fortress 2
The Wind Waker|wind waker
Assassin's Creed Valhalla|assassins creed valhalla
A Link to the Past|link to the past
Days Gone
Black Myth: Wukong|wukong
Metal Gear Solid V: The Phantom Pain|metal gear solid v the phantom pain|metal gear solid v|phantom pain
Metal Gear Solid 2: Sons of Liberty|metal gear solid 2 sons of liberty|metal gear solid 2
The Elder Scrolls IV: Oblivion|elder scrolls iv oblivion|oblivion
Doom: The Dark Ages|doom the dark ages|dark ages
WWE 2K|wwe
Resident Evil 2
Max Payne 3
Call of Duty: World at War|call of duty world at war|world at war
Persona 3
Metaphor: ReFantazio|metaphor refantazio|metaphor
Majora's Mask|majoras mask
Final Fantasy XV|final fantasy 15
Resident Evil 6
Tekken
Heavy Rain
The Stanley Parable|stanley parable
Frogger
Stray
The Elder Scrolls III: Morrowind|elder scrolls iii morrowind|morrowind
Medal of Honor
BeamNG.drive|beamng drive|beamng
Dragon Age
Tomb Raider (2013)|tomb raider 2013
Pinball (3D Pinball Space Cadet)|pinball|space cadet pinball|3d pinball
Metro 2033
Super Smash Bros. Ultimate|super smash bros ultimate|smash ultimate
Honkai: Star Rail|honkai star rail
Super Mario Odyssey|mario odyssey
Metal Gear Solid 3: Snake Eater|metal gear solid 3 snake eater|snake eater
Mario Kart World
Persona 4 Golden
Subnautica
Persona 4
Warhammer 40,000: Space Marine 2|warhammer 40 000 space marine 2|space marine 2
Super Mario Bros. 2|super mario bros 2|mario 2
Age of Empires
Mobile Legends: Bang Bang|mobile legends
Horizon Forbidden West
MLB The Show|the show|baseball
God of War III|god of war 3
Silent Hill 2
Alien: Isolation|alien isolation
BioShock Infinite
Assassin's Creed Origins|assassins creed origins
Ace Combat
Soma
Donkey Kong Bananza|bananza
Halo Infinite
Pokémon Emerald|pokemon emerald
Resident Evil 5
Middle-earth: Shadow of Mordor|middle earth shadow of mordor|shadow of mordor
Hades II|hades 2
Pokemon Go
Tomodachi Life
Suicide Squad: Kill the Justice League|suicide squad kill the justice league|suicide squad
Wolfenstein 3D
Lies of P
Assassin's Creed II|assassins creed ii|assassins creed 2
What Remains of Edith Finch|edith finch
Xenoblade Chronicles|xenoblade
Final Fantasy XII|final fantasy 12
The Sims 4
Dota|dota 2
Pokémon Ruby and Sapphire|pokemon ruby and sapphire|pokemon ruby|pokemon sapphire
Gran Turismo 7
Outlast
Skyward Sword
Wii Fit
Street Fighter 6
Batman: Arkham Origins|batman arkham origins|arkham origins
Wuthering Waves
Dead by Daylight
Echoes of Wisdom
Super Mario Bros. Wonder|super mario bros wonder|mario wonder|super mario wonder
Call of Duty: WWII|call of duty wwii|call of duty ww2
Pokémon Diamond and Pearl|pokemon diamond and pearl|pokemon diamond|pokemon pearl
Q*bert|qbert
Midnight Club
Elden Ring Nightreign|nightreign
Wolfenstein: The New Order|wolfenstein the new order|new order
Pokémon Gold and Silver|pokemon gold and silver|pokemon gold|pokemon silver
Pokémon Black and White|pokemon black and white|pokemon black|pokemon white
Pro Evolution Soccer|pes|efootball
Tekken 8
Starfield
Geometry Dash
Mafia II|mafia 2
Pokemon Legends: Arceus|pokemon legends arceus|legends arceus
Metroid Prime 4|metroid prime 4 beyond
Animal Crossing: New Horizons|animal crossing new horizons|new horizons
Final Fantasy XIII|final fantasy 13
Metal Gear Rising: Revengeance|metal gear rising revengeance|metal gear rising
Middle-earth: Shadow of War|middle earth shadow of war|shadow of war
Pokémon X and Y|pokemon x and y|pokemon x|pokemon y
Beyond: Two Souls|beyond two souls
Final Fantasy IX|final fantasy 9
Kingdom Hearts III|kingdom hearts 3
Diablo IV|diablo 4
MapleStory
Deus Ex
Watch Dogs
Galaga
Saints Row
Friday Night Funkin'|friday night funkin
Prey
Final Fantasy VIII|final fantasy 8
Pokemon Sword and Shield|sword and shield
Injustice
Little Nightmares
Spore
Shadow of the Tomb Raider
Warframe
God of War II|god of war 2
Rise of the Tomb Raider
The Simpsons: Hit & Run|simpsons hit and run
Balatro
Mario Kart 8|mario kart 8 deluxe
Unreal Tournament
Warcraft III
Call of Duty: Ghosts|call of duty ghosts
Final Fantasy XI|final fantasy 11
Duck Hunt
Star Wars Outlaws
Okami
Prince of Persia: The Sands of Time|prince of persia the sands of time|sands of time|prince of persia
Fire Emblem: Three Houses|fire emblem three houses|three houses
Wolfenstein II: The New Colossus|wolfenstein ii the new colossus|new colossus
Firewatch
Doom Eternal
Ultimate Spider-Man|ultimate spider man
Uncharted: The Lost Legacy|uncharted the lost legacy|lost legacy
Doom (2016)|doom 2016
Yandere Simulator
Far Cry 5
Inside
Infamous
SimCity
Final Fantasy Tactics
Halo 3
Return of the Obra Dinn
Parasite Eve
Dead Space
Neopets
Mario Party
Ultrakill
Mortal Kombat 11
Spider-Man: Miles Morales|spider man miles morales|miles morales
A Way Out
Fallout 76
Pokémon Sun and Moon|pokemon sun and moon|pokemon sun|pokemon moon
Street Fighter IV|street fighter 4
Omori
Uncharted: Drake's Fortune|uncharted drakes fortune|drakes fortune
Human: Fall Flat|human fall flat
Brawl Stars
Halo 2
Super Mario Bros. 3|super mario bros 3|mario 3|super mario 3
Resident Evil 3
Far Cry 3
EVE Online
Sonic Adventure 2
The Wolf Among Us|wolf among us
Marvel vs. Capcom|marvel vs capcom
Mario Tennis|tennis|virtua tennis|top spin
Xenogears
Persona 3 Reload
Halo: Reach|halo reach
13 Sentinels: Aegis Rim|13 sentinels aegis rim|13 sentinels
Path of Exile 2
Quantum Break
S.T.A.L.K.E.R. 2: Heart of Chornobyl|stalker 2 heart of chornobyl|stalker 2|stalker
Def Jam: Fight for NY|def jam fight for ny|def jam
Project Zomboid
Peak
NBA 2K|2k|basketball
Call of Duty: Advanced Warfare|call of duty advanced warfare|advanced warfare
Left 4 Dead 2
Half-Life: Alyx
Papers, Please|papers please
Octopath Traveler
Forza Horizon 5
Outer Worlds
Valheim
Minecraft: Story Mode|minecraft story mode
Arc Raiders
Monkey Island|the secret of monkey island
Need for Speed: Underground 2|need for speed underground 2
Worms
Hotline Miami
Atomic Heart
South of Midnight
Jackbox|jackbox party pack
Battlefield 1
Dark Souls III|dark souls 3
Metal Gear Solid: Peace Walker|metal gear solid peace walker|peace walker
Hello Neighbor
Divinity: Original Sin 2|divinity original sin 2|divinity
Crisis Core: Final Fantasy VII|crisis core final fantasy vii|crisis core
Ico
Age of Empires II
Legacy of Kain|soul reaver
Vampire Survivors
Metroid Prime
Zork
Ratchet & Clank: Rift Apart|ratchet and clank rift apart|rift apart
Infamous Second Son
A Plague Tale: Innocence|a plague tale innocence|a plague tale
The Last of Us Part I|last of us part i|last of us part 1
Game & Watch|game and watch
Dark Souls II|dark souls 2
Escape from Tarkov|tarkov
Dante's Inferno|dantes inferno
Slay the Spire
Cyberpunk 2077: Phantom Liberty|cyberpunk 2077 phantom liberty|phantom liberty
Jet Set Radio
Halo 5: Guardians|halo 5 guardians|halo 5
Cities: Skylines|cities skylines
Pokémon Platinum|pokemon platinum
Pokémon Mystery Dungeon|pokemon mystery dungeon
Super Mario Sunshine|mario sunshine
Uncharted 2: Among Thieves|uncharted 2 among thieves|uncharted 2
Metro: Last Light|metro last light
Final Fantasy XIV|final fantasy 14
Duke Nukem 3D
Super Smash Bros. Melee|super smash bros melee|melee
Midnight Club 3: Dub Edition|midnight club 3 dub edition|midnight club 3
Bayonetta
Devil May Cry 5
The Evil Within|evil within
Hearthstone
Planescape: Torment|planescape torment
Kingdom Hearts II|kingdom hearts 2
Dragon Age: Origins|dragon age origins
Dead Island 2
MultiVersus
Dwarf Fortress
Silent Hill 3
Dragon Age: Inquisition|dragon age inquisition
Gotham Knights
War Thunder
Monster Hunter Wilds
Devil May Cry
Skylanders
Dead Cells
Watch Dogs 2
A Link Between Worlds|link between worlds
Factorio
Let's Go Pikachu|lets go pikachu|pokemon lets go|lets go eevee
Ghost Recon Wildlands|wildlands
Zelda II: The Adventure of Link|zelda ii the adventure of link|zelda 2|adventure of link
The Warriors|warriors
Amnesia: The Dark Descent|amnesia the dark descent|amnesia
Second Life
Katamari Damacy|katamari
Dragon Quest XI|dragon quest 11
The Division|division
Hitman: Blood Money|hitman blood money|blood money
Prototype
Oracle of Seasons|oracle of ages
Red Alert|command & conquer: red alert
007: Nightfire|007 nightfire|nightfire
Metroid Dread
Wizardry
Marvel's Avengers|marvels avengers|avengers
Palworld
Duke Nukem Forever|duke nukem
Scarface: The World Is Yours|scarface the world is yours|scarface
Doom II
The Minish Cap|minish cap
Sifu
Star Wars: The Force Unleashed|star wars the force unleashed|force unleashed
Deathloop
Xenoblade Chronicles 3
Tom Clancy's The Division 2|tom clancys the division 2|division 2
Lemmings
Civilization VI
The Witness|witness
.hack|hack
FIFA 23
Pokémon Crystal|pokemon crystal
Uncharted 3: Drake's Deception|uncharted 3 drakes deception|uncharted 3
Marvel's Guardians of the Galaxy|marvels guardians of the galaxy|guardians of the galaxy
Fire Emblem Awakening|awakening
Helldivers
Where in the World Is Carmen Sandiego?|carmen sandiego
Monopoly Go!|monopoly go
Sonic Frontiers
Hellblade|senuas sacrifice|hellblade senuas sacrifice
Journey
Virtua Fighter
Guilty Gear
Yoshi's Island|yoshis island|yoshi
Super Meat Boy
Ultima
Wolfenstein
Black & White|black and white
Untitled Goose Game
A Plague Tale: Requiem|a plague tale requiem
Mortal Kombat X
ARK
Star Wars Battlefront|battlefront
Braid
The Getaway|getaway
Returnal
Phasmophobia
Halo 4
Titanfall 2
Deus Ex: Human Revolution|deus ex human revolution|human revolution
Halo 3: ODST|halo 3 odst|odst
Grim Fandango
Mario & Luigi|mario and luigi|superstar saga
Need for Speed: Underground|need for speed underground|nfs underground
Pikmin
Blasphemous
WWE SmackDown! Here Comes the Pain|wwe smackdown here comes the pain|here comes the pain
Lego Marvel Super Heroes
Star Wars Battlefront II|battlefront 2|battlefront ii
The Outer Worlds 2|outer worlds 2
Baldi's Basics|baldis basics
Cookie Clicker
RimWorld
Super Mario Galaxy 2
Command & Conquer|command and conquer
Assetto Corsa
Pitfall
Halo: The Master Chief Collection|halo the master chief collection|master chief collection
Super Mario RPG|mario rpg
Injustice 2
Fruit Ninja
Xenosaga
Diablo II
Night in the Woods
Pentiment
God of War: Chains of Olympus|god of war chains of olympus|chains of olympus
Gears 5
BioShock 2
Thief: The Dark Project
Kerbal Space Program
Ori and the Blind Forest|ori
Super Mario Land
Asura's Wrath|asuras wrath
Limbo
Marvel: Ultimate Alliance|marvel ultimate alliance
Monopoly
Dishonored 2
Dragon Ball: Sparking! Zero|dragon ball sparking zero|sparking zero
Warhammer 40,000: Dawn of War|dawn of war
Double Dragon
Castlevania: Lords of Shadow|castlevania lords of shadow|lords of shadow
The Elder Scrolls Online|elder scrolls online
Avowed
Kirby and the Forgotten Land
Crash Bandicoot 4: It's About Time|crash bandicoot 4 its about time|crash 4
Rec Room
Pillars of Eternity
Burnout
Rayman Legends
Darksiders
Super Mario 3D World|3d world
Elite Dangerous
Star Ocean
NiGHTS into Dreams|nights into dreams
Star Fox 64
Super Smash Bros. Brawl|super smash bros brawl|brawl
The Witcher 2: Assassins of Kings|witcher 2 assassins of kings|witcher 2
New Super Mario Bros.|new super mario bros
The Callisto Protocol|callisto protocol
Tekken 7
Shadow the Hedgehog
Dragon's Dogma 2|dragons dogma 2
The Dark Pictures Anthology: Man of Medan|dark pictures anthology man of medan|man of medan
Serious Sam
Dragon Quest VIII|dragon quest 8
Baldur's Gate II
Warcraft II
The Godfather|godfather
Might and Magic
Tiger Woods PGA Tour|tiger woods golf|pga tour
Diablo III|diablo 3
Phantasy Star Online|phantasy star online 2
Borderlands 2
Grounded
Fire Emblem Engage
Chrono Cross
Sons of the Forest
Rust
Inscryption
Suikoden
Rayman Origins
Battlefield 3
Crysis
Psychonauts
Hi-Fi Rush|hi fi rush
Gears of War 3
Fable II|fable 2
Deus Ex: Mankind Divided|deus ex mankind divided|mankind divided
Dredge
Black
R.E.P.O.|repo
Super Metroid
Killer Instinct
Tales of Arise
WWE 2K25
Fallout 2
Rampage
Bendy and the Ink Machine
Monster Hunter: World|monster hunter world
Little Nightmares II
Guitar Hero III: Legends of Rock|guitar hero iii legends of rock|guitar hero 3
Lords of the Fallen
Dragon's Crown|dragons crown
Burnout Paradise
Mass Effect 3
Xenoblade Chronicles 2
Fable III|fable 3
Lego Star Wars: The Skywalker Saga|lego star wars the skywalker saga|skywalker saga
Disgaea
Unreal
Four Swords|four swords adventures
Mass Effect 2
Phantom Hourglass
The Last Guardian|last guardian
Sonic Mania
Battlefield 4
The Forest|forest
DayZ
Friday the 13th: The Game|friday the 13th the game|friday the 13th
Stellaris
Delta Force
Ninja Gaiden
Ni no Kuni
Sniper Elite
Ninja Gaiden 4
Black Desert Online|black desert
Dead Rising
Breakout
Centipede
Battlefield 2042
Lost Odyssey
Saints Row: The Third|saints row the third
Blue Dragon
Cave Story
Prince of Persia: Warrior Within|prince of persia warrior within|warrior within
Demon's Souls|demons souls
Dying Light 2
The Crew|crew
Ridge Racer
Driver
Warhammer 40,000: Darktide|warhammer 40 000 darktide|darktide
The Finals|finals
Gravity Rush
Shovel Knight
House of the Dead
Final Fight
Saints Row 2
Paperboy
Quake II
Legend of Dragoon
Driver: San Francisco|driver san francisco
Dave the Diver
Shenmue
Outlast 2
Papa's Pizzeria
Dino Crisis
New World
EverQuest
Pokémon Colosseum|pokemon colosseum
Age of Mythology
Sea of Thieves
The Long Dark
Devil May Cry 3: Dante's Awakening|devil may cry 3 dantes awakening|devil may cry 3
Vagrant Story
E.T. the Extra-Terrestrial|e.t.
Soulcalibur II|soulcalibur 2|soul calibur 2
Rage
Nioh
7 Days to Die
Grounded 2
True Crime: Streets of LA|true crime streets of la|true crime
Spirit Tracks
Hunt: Showdown|hunt showdown
Sonic Heroes
Burnout 3: Takedown|burnout 3 takedown|burnout 3
Lego Batman
Forspoken
Batman: The Telltale Series|batman the telltale series|batman telltale
Wipeout
Lego City Undercover
Gears of War 2
Jet Set Radio Future
Path of Exile
The Order: 1886|order 1886
The Lost Levels|lost levels|super mario bros the lost levels
Splatoon 3
Advance Wars
Schedule I|schedule 1
Ryse: Son of Rome|ryse son of rome|ryse
Kirby's Dream Land|kirbys dream land
Dead Space 2
New Super Mario Bros. U|new super mario bros u
Breath of Fire
Skies of Arcadia
Thief
Pizza Tower
From Russia with Love
Overcooked
Siren
Gauntlet
Psychonauts 2
Riven
The Orange Box|orange box
Crazy Taxi
Just Cause
Sea of Stars
Shin Megami Tensei
Kena: Bridge of Spirits|kena bridge of spirits|kena
Spyro Reignited Trilogy|spyro reignited
Dragon Ball Z: Budokai Tenkaichi|dragon ball z budokai tenkaichi|budokai tenkaichi
Call of Duty: Mobile|call of duty mobile
Diddy Kong Racing
Rise of the Ronin
Lethal Company
Monster Hunter Rise
Astro's Playroom|astros playroom
Farming Simulator
Out Run|outrun
Redfall
Myst
Quake III Arena
Donkey Kong 64
Once Human
Super Mario All-Stars|super mario all stars|mario all stars
Gran Turismo 4
Enter the Matrix
OneShot
Life Is Strange 2
Ultima Online
The Sims 3
Sonic Generations
Dragon Ball FighterZ
Dark Cloud
Medal of Honor: Frontline|medal of honor frontline|frontline
The Talos Principle|talos principle
Tunic
Link's Awakening|links awakening
Tenchu
Words with Friends
Theme Park
Quake
Goat Simulator
Soulcalibur|soul calibur
Metroid Fusion
Naruto: Ultimate Ninja Storm|naruto ultimate ninja storm|naruto
Mario Kart Wii
Star Fox Adventures
Borderlands 3
Wii Sports Resort
Old School RuneScape
Luigi's Mansion: Dark Moon|luigis mansion dark moon|dark moon
Pikmin 4
Satisfactory
New Super Mario Bros. Wii|new super mario bros wii
Paper Mario
Darkest Dungeon
Heavenly Sword
Space Invaders
Remnant II|remnant 2
Crash Team Racing|ctr
Crash Bandicoot N. Sane Trilogy|crash bandicoot n sane trilogy|n sane trilogy
Vampyr
Frostpunk
Luigi's Mansion 3|luigis mansion 3
SCP – Containment Breach|scp containment breach
Donkey Kong Country Returns
Life Is Strange: True Colors|life is strange true colors|true colors
Bomberman
Crash Bandicoot: Warped|crash bandicoot warped|crash bandicoot 3|warped
XCOM: Enemy Unknown|xcom enemy unknown
Shadow of the Colossus
XCOM 2|xcom
Kirby's Return to Dream Land|kirbys return to dream land
This War of Mine
Excitebike
Jak II|jak 2
Croc: Legend of the Gobbos|croc legend of the gobbos|croc
Oddworld|oddworld abes oddysee
Tony Hawk's Pro Skater 3|tony hawks pro skater 3
Odin Sphere
Nintendo Switch Sports|switch sports
StarCraft II
Civilization V
WarioWare|wario ware
Battlefield: Bad Company 2|battlefield bad company 2|bad company 2
Day of the Tentacle
Brothers: A Tale of Two Sons|brothers a tale of two sons
Tri Force Heroes
LittleBigPlanet|little big planet
PlayStation All-Stars Battle Royale|playstation all stars battle royale|playstation all stars
Jak 3
WWE SmackDown vs. Raw|wwe smackdown vs raw|smackdown vs raw
Star Wars: Dark Forces|dark forces
Wasteland
Smite
Fahrenheit|indigo prophecy
Ghostwire: Tokyo|ghostwire tokyo
Shinobi
Earthworm Jim
Ratchet & Clank: Up Your Arsenal|ratchet and clank up your arsenal|up your arsenal
Star Wars: Republic Commando|star wars republic commando|republic commando
Dragon's Lair|dragons lair
Carmageddon
Resistance|resistance fall of man
Deep Rock Galactic
Ori and the Will of the Wisps
Star Fox Zero
Clock Tower
Fez
Shining Force
Clash Royale
World War Z
Dr. Mario|dr mario
Just Cause 3
Astral Chain
Space Channel 5
Grim Dawn
Bastion
Sunset Overdrive
Mario Kart 64
The Evil Within 2|evil within 2
NBA Live
Castle Crashers
To the Moon
Wo Long: Fallen Dynasty|wo long fallen dynasty|wo long
Brothers in Arms
Minecraft Dungeons
Risk of Rain 2
Skate
Noita
Tomb Raider II|tomb raider 2
Conker: Live & Reloaded|conker live and reloaded|conker
Wario Land
SimCity 2000
Dirt
Mercenaries: Playground of Destruction|mercenaries playground of destruction|mercenaries
Temple Run
Dance Dance Revolution|ddr
Viva Pinata
Jade Empire
Kirby Super Star
Ape Escape
Neverwinter Nights
Fireboy and Watergirl
Animal Crossing: New Leaf|animal crossing new leaf|new leaf
Uncharted: Golden Abyss|uncharted golden abyss|golden abyss
Gran Turismo 3: A-Spec|gran turismo 3 a spec|gran turismo 3
Slender: The Eight Pages|slender
Super Mario Party|super mario party jamboree|jamboree
Super Mario Maker|mario maker
Fatal Frame
Valkyria Chronicles
Wild Arms
Enshrouded
Donkey Kong Country 2|diddys kong quest
Syphon Filter
Adventure
SpongeBob SquarePants: Battle for Bikini Bottom|spongebob squarepants battle for bikini bottom|battle for bikini bottom|spongebob
Heart of Darkness
Conan Exiles
Golden Sun
Yooka-Laylee|yooka laylee
Pokemon Stadium
2048
American Truck Simulator
Kid Icarus: Uprising|kid icarus uprising
Rome: Total War
Monster Hunter
Painkiller
The Lord of the Rings: The Return of the King|lord of the rings the return of the king|return of the king
Seaman
Don't Starve|dont starve
Don't Starve Together
Metroid: Other M|metroid other m|other m
Diablo II: Resurrected|diablo ii resurrected|diablo 2
Vanquish
Def Jam Vendetta
Anno 1800|anno
Donkey Kong Country
Halo Wars
SnowRunner
Titanfall
Star Wars: Squadrons|star wars squadrons
Double Dash|mario kart double dash
Ecco the Dolphin
Metroid: Zero Mission|metroid zero mission|zero mission
World of Tanks
Dead Rising 2
Bowser's Fury|bowsers fury
FTL: Faster Than Light|ftl
Mega Man X
Ghosts 'n Goblins|ghosts n goblins
Tony Hawk's Underground|tony hawks underground
Alien Hominid
Golden Axe
ToeJam & Earl|toejam and earl
Habbo Hotel|habbo
Arkanoid
Ghostbusters: The Video Game|ghostbusters the video game|ghostbusters
Descent
Her Story
Quiplash
Resistance 2
Spelunky
Gorilla Tag
Populous
Donkey Kong Country: Tropical Freeze|donkey kong country tropical freeze|tropical freeze
Commandos
Super Mario 3D Land
Dishonored
Astro Bot
Brawlhalla
Toy Story 2: Buzz Lightyear to the Rescue|toy story 2 buzz lightyear to the rescue|toy story 2
DC Universe Online
Immortals Fenyx Rising
Super Mario 3D All-Stars|super mario 3d all stars
Killzone
The Lord of the Rings: The Two Towers|lord of the rings the two towers|two towers
Pokemon Unite
Transport Tycoon
Poptropica
Kentucky Route Zero
Dear Esther
VRChat
Call of Juarez
Daytona USA
Rez
Rez Infinite
F-Zero GX|f zero gx
Wing Commander
Albion Online
Worms Armageddon
Gone Home
Animal Well
Phantasy Star
X-Men Legends|x men legends
Mega Man Legends
Bust-a-Move|bust a move
Blinx
Bulletstorm
Persona
Hearts of Iron
A Hat in Time
Galaxian
Darksiders II
Guitar Hero II|guitar hero 2
Spiritfarer
Crackdown
Bloons Tower Defense|bloons td|bloons
Sin & Punishment|sin and punishment
Neon White
Tera
Dark Cloud 2
Armored Core
Um Jammer Lammy
Manor Lords
Gris
Tales from the Borderlands
Halo Wars 2
Splatoon 2
Just Cause 2
Monument Valley
Content Warning
Driver 2
Planet Zoo
Gex
Microsoft Flight Simulator|flight simulator
Jedi Knight|star wars jedi knight: jedi academy|jedi academy|jedi outcast
Rainbow Six Vegas
Unravel Two
Brain Age
F1|f1 25|f1 24
Primal Rage
System Shock
Back 4 Blood
TimeSplitters 2
Driveclub
Mario Kart Tour
Test Drive Unlimited
Daxter
SOCOM
F-Zero|f zero
Zuma
Flow
Pokkén Tournament|pokken tournament|pokken
Tell Me Why
Mario vs. Donkey Kong|mario vs donkey kong
Banjo-Kazooie: Nuts & Bolts|banjo kazooie nuts and bolts|nuts and bolts
Royal Match
Suikoden II
Twisted Metal: Black|twisted metal black
Everybody's Gone to the Rapture|everybodys gone to the rapture
Total Annihilation
Kirby Star Allies
Ninja Gaiden II|ninja gaiden 2
Stronghold
Kingdom Rush
Gran Turismo Sport
Spyro 2: Ripto's Rage!|spyro 2 riptos rage|spyro 2|riptos rage
Slither.io|slither io
Perfect Dark Zero|perfect dark
Dead or Alive
UFC|ea sports ufc
Remnant: From the Ashes|remnant from the ashes
Remnant
Raid: Shadow Legends|raid shadow legends
Lego Indiana Jones
Bubble Bobble
Hyper Light Drifter
A Short Hike
Metal Slug
LittleBigPlanet 2
Syndicate
Yoshi's Story|yoshis story
Wii Play
Kirby 64|kirby 64 the crystal shards
Area 51
Mortal Shell
NBA Jam
Zoo Tycoon
Animal Crossing: Wild World|animal crossing wild world|wild world
Super Mario World|mario world
Oxenfree
Nioh 2
Dying Light
Detective Pikachu
Theme Hospital
Transistor
Rogue Galaxy
Dreams
Pac-Man World|pac man world
Kid Icarus
The Matrix: Path of Neo|matrix path of neo|path of neo
Captain Toad: Treasure Tracker|captain toad treasure tracker|captain toad
Cooking Mama
Overcooked 2
Rise of Nations
Kirby's Epic Yarn|kirbys epic yarn|epic yarn
Rival Schools
1942
Plants vs. Zombies 2
Killzone 2
The Wonderful 101|wonderful 101
Green Hell
Dead or Alive 3
Kameo
Katana Zero
SimCity 4
Pokémon Ranger|pokemon ranger
SSX 3
R-Type
Munch's Oddysee|munchs oddysee|oddworld munchs oddysee
Pyre
Defender
Comix Zone
XDefiant
LocoRoco
Core Keeper
Too Human
Skate 3
Red Faction
Subnautica: Below Zero|below zero
Pokemon Snap
Vigilante 8
Haze
Wario World
Streets of Rage
Patapon
Sly 2: Band of Thieves|sly 2 band of thieves|sly 2
Tempest
FIFA Street
Tetris Effect
Superhot
Brotato
Scooby-Doo! Night of 100 Frights|scooby doo night of 100 frights|night of 100 frights
Red Faction: Guerrilla|red faction guerrilla
Missile Command
EA Sports UFC 5|ufc 5
Donkey Kong Jr.|donkey kong jr
Picross
Into the Breach
Gravity Rush 2
Code Vein
QWOP
Yoshi's Woolly World|yoshis woolly world|woolly world
Warhammer: Vermintide 2|warhammer vermintide 2|vermintide 2|vermintide
Miitopia
Wrecking Crew
Vib-Ribbon|vib ribbon
F-Zero X|f zero x
Paladins
Gang Beasts
Greedfall
Astro Bot Rescue Mission
Mario Strikers|super mario strikers
Shadow Hearts
Wario Land 4
TimeSplitters
Coin Master
Enter the Gungeon
Alex Kidd
Chained Echoes
Fire Emblem Heroes
Raft
Madden NFL 25|madden 25
Twisted Metal 2
iRacing
Lego Fortnite
MX vs. ATV|mx vs atv
Ice Climber|ice climbers
Folklore
Torchlight
The Bard's Tale
Panzer Dragoon
Township
SkiFree
Knack
Flower
State of Decay 2
Steel Battalion
Star Wars: Empire at War|empire at war
Yoshi's Crafted World|yoshis crafted world
Abzu
Europa Universalis
Tony Hawk's Pro Skater 1 + 2|tony hawks pro skater 1 2
The Incredibles|incredibles
Destroy All Humans!|destroy all humans
Disney Infinity
Kirby Air Ride|kirby air riders
Rock Band 2
Happy Wheels
Kingdom Come: Deliverance|kingdom come deliverance
Cruis'n USA|cruisn usa|cruisn
Beat Saber
Planet Coaster
Kirby: Planet Robobot|kirby planet robobot|planet robobot
Train Sim World
Donkey Konga
Minecraft Legends
Super Mario Run
SSX
Space Quest
Samba de Amigo
NBA 2K25
Pole Position
The Unfinished Swan|unfinished swan
MediEvil
Otogi: Myth of Demons|otogi myth of demons|otogi
Crusader Kings
Supreme Commander
Crackdown 3
Grandia
Pocket Camp
Sam & Max
Star Wars: Bounty Hunter|star wars bounty hunter
Wreckfest
Joust
FarmVille
Observer
Tomba
Hot Shots Golf|everybodys golf
V Rising
Toontown
Fight Night Round 3
Virtua Cop
Crimson Skies: High Road to Revenge|crimson skies high road to revenge|crimson skies
We Love Katamari
Reader Rabbit
World of Warships
Mario Paint
Arms
Jurassic World Evolution
Agar.io|agario
Gradius
Donkey Kong Jungle Beat|jungle beat
1080 Snowboarding|1080
Bushido Blade
Pharaoh
Dead Island
Tropico
Unravel
Chibi-Robo|chibi robo
Sega Rally
Trackmania
Gitaroo Man
Ring Fit Adventure|ring fit
Dragon Quest Builders 2
Cocoon
Soul Sacrifice
Pandemonium
Crossy Road
Combat
PowerWash Simulator
Panzer Dragoon Orta
FreeSpace 2
Trials
Time Crisis
Jurassic World Evolution 2
Company of Heroes
State of Decay
SimAnt
Two Point Hospital
Fight Night
Mario Golf
Lost Ark
Crackdown 2
Neverwinter
Brute Force
Bugs Bunny: Lost in Time|bugs bunny lost in time
Hay Day
Super Princess Peach|princess peach showtime|princess peach
Zeus: Master of Olympus|zeus master of olympus
Finding Nemo
Zombie Army
Rhythm Heaven
Against the Storm
Wii Party
Buzz!|buzz
SingStar
Dragon Ball Xenoverse|xenoverse
Wonder Boy
Jumping Flash
King's Quest
Star Tropics|startropics
Scarlet Nexus
Nintendo Land
F-Zero 99|f zero 99
MotorStorm
MechAssault
Unpacking
Dragon Quest Builders
Project Gotham Racing|pgr
NFL 2K5|espn nfl 2k5
Road Rash
SimTower
Wipeout HD
ChuChu Rocket!|chuchu rocket
Bloody Roar
Puyo Puyo Tetris
MAG
Stranded Deep
Vectorman
Golden Tee
ModNation Racers
Balloon Fight
Onimusha
Ninety-Nine Nights|ninety nine nights|99 nights
Style Savvy
WarioWare: Smooth Moves|warioware smooth moves|smooth moves
Mister Mosquito
Tron
Mario Superstar Baseball|mario super sluggers
TIE Fighter|star wars: tie fighter
Timberborn
Caesar III|caesar 3
Viewfinder
The Surge|surge
Big Buck Hunter
Pilotwings
DJ Hero
Riders Republic
Sackboy|sackboy a big adventure
Hey You, Pikachu!|hey you pikachu
NBA 2K11
Math Blaster
Prison Architect
Project Gotham Racing 2
Diner Dash
Drill Dozer
Doodle Jump
Nintendo Labo|labo
Warhawk
SimEarth
Snipperclips
Lumines
Phantom Dust
Bejeweled
Guild Wars
Tobal No. 1|tobal no 1|tobal
Salt and Sanctuary
Dragon Ball Z: Budokai|dragon ball z budokai|budokai
Oxygen Not Included
Kinect Adventures
Madden NFL 2004|madden 2004
ReCore
Wild Gunman
Fuzion Frenzy
Altered Beast
Intelligent Qube|iq intelligent qube
Keep Talking and Nobody Explodes
MechWarrior
Number Munchers
Gardenscapes
Lawn Mowing Simulator
Harry Potter: Quidditch World Cup|harry potter quidditch world cup|quidditch world cup
Homescapes
Clubhouse Games|51 worldwide games
Fancy Pants Adventures|fancy pants
Tearaway
River Raid
Starhawk
PaRappa the Rapper
Empire Earth
Lair
Splitgate
Link's Crossbow Training|links crossbow training
Custom Robo
X-Wing|star wars: x-wing
Freedom Wars
EyeToy: Play|eyetoy play|eyetoy
Pokémon Pinball|pokemon pinball
House Flipper
Lego Harry Potter
MVP Baseball
Killzone: Mercenary|killzone mercenary
Dyson Sphere Program
Wii Music
Line Rider
Skate 2
ATV Offroad Fury
Child of Eden
James Bond 007: Everything or Nothing|james bond 007 everything or nothing|everything or nothing
1-2-Switch|1 2 switch
Draw Something
You Don't Know Jack
Puppeteer
Biomutant
Rime
Spelunky 2
Homeworld
Hogan's Alley|hogans alley
Blade & Sorcery|blade and sorcery
Granny
Stuntman
Bust a Groove
Knockout City
Kula World|roll away
Boneworks
Rogue Legacy
UFC Undisputed
Mat Hoffman's Pro BMX|mat hoffmans pro bmx|mat hoffman
Cut the Rope
Klonoa
Loop Hero
Dance Central
Clu Clu Land
Concrete Genie
Mr. Driller|mr driller
Steep
Hyper Scape
Moving Out
Dragon's Dogma|dragons dogma
Fossil Fighters
Kinect Sports
Star Wars: Rogue Squadron|rogue squadron
Dave Mirra Freestyle BMX|dave mirra
Banished
Darkstalkers
Frequency
Wave Race|wave race 64
Echochrome
Liero
Amplitude
Two Point Campus
Job Simulator
Pushmo
Desperados
Devil Dice
Kingdom Under Fire
N
Jet Moto
Art Academy
Star Wars: The Old Republic|the old republic|swtor
Tabletop Simulator
The Legendary Starfy|legendary starfy|starfy
Peggle
Lemonade Stand
NBA Street
Urban Champion
Amped
The Settlers
Alto's Adventure
Railroad Tycoon
Icewind Dale
Project Cars
NFL Blitz
Dungeon Keeper
Trove
Mach Rider
Mole Mania
Cool Boarders
Rallisport Challenge
The Sims 2
PC Building Simulator
Big Brain Academy
Humanity
I Expect You to Die
Thumper
Parkitect
Trivia Crack
Soldat
MLB Slugfest
Heroes of Might and Magic|heroes of might and magic iii
NHL Hitz
Desktop Tower Defense
Boxboy
NFL Street
Knockout Kings
Session
Hot Shots Tennis
Tony Hawk's Pro Skater 2|tony hawks pro skater 2
Until Dawn
Gyromite
Burger Time|burgertime
Destruction Derby
Harry Potter and the Sorcerer's Stone|harry potter and the sorcerers stone|harry potter
Car Mechanic Simulator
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
Gol
Azul
Aerolíneas Argentinas|aerolineas argentinas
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
Play|wow air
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
Kuwait Airways
Oman Air
flydubai|fly dubai
Air Arabia
EgyptAir|egypt air
Ethiopian Airlines|ethiopian
Kenya Airways
South African Airways
Royal Air Maroc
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
Jetstar
Virgin Australia
Fiji Airways
Air Tahiti Nui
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
Western|western airlines
National|national airlines
Ozark
ValuJet
Midwest Express|midwest airlines
Independence Air
People Express
Tower Air
ATA|ata airlines
Midway|midway airlines
Aloha Airlines|aloha
Hooters Air
Song
Ted
Arkia
Israir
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
Phillips screwdriver|phillips head|phillips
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
Box wrench|combination wrench|open-end wrench|box-end wrench
Breaker Bar
Extension|socket extension
Precision screwdrivers|jeweler's screwdriver|jewelers screwdrivers
Multi-bit screwdriver|6-in-1
Voltage tester|circuit tester
Outlet tester
Fish tape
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
Turkey
Pigeon
Owl
Chicken
Hummingbird
Penguin
Parrot
Duck
Peacock
Crow
Blue jay|bluejay
Dodo
Dove
Robin
Eagle|bald eagle
Flamingo
Cardinal
Ostrich
Swan
Seagull|gull
Goose
Emu
Falcon
Osprey
Raven
Kiwi
Puffin
Albatross
Vulture
Cassowary
Pelican
Woodpecker
Hawk
Magpie
Roadrunner
Heron
Cockatiel
Condor
Quail
Kestrel
Shoebill
Toucan
Kakapo
Kingfisher
Cockatoo
Cormorant
Blackbird|red-winged blackbird|red winged blackbird
Cuckoo
Loon
Merlin
Finch
Secretary bird|secretarybird
Crane
Thrush
Macaw
Kookaburra
Swallow
Stork
Rhea
Grouse
Starling
Guinea fowl
Pheasant
Golden eagle
Lovebird
Parakeet|budgie
Mockingbird
Hoopoe
Harpy eagle
Nightingale
Black swan
Bird-of-paradise|bird of paradise
Whippoorwill|whip-poor-will
Ibis
Wren
African grey parrot|african grey
Blue-footed booby|booby
Partridge
Great horned owl
Sandpiper
Bluebird
Egret
Barred owl
Kea
Lark|meadowlark
Frigatebird
Hornbill
Swift
Barn owl
Snowy owl
Kite
Auk
Gannet
Killdeer
Nightjar
Mynah|myna
Quetzal
Lammergeier|bearded vulture
Tern
Lyrebird
Shrike
Cedar waxwing|waxwing
Burrowing owl
Moa
Passenger pigeon
Andean condor
Plover
Buzzard
Anhinga
Teal
Archaeopteryx
Purple martin|martin
Great auk
Snipe
Toucanet
Grebe
Nuthatch
Bowerbird
Skua
Harrier
Mandarin Duck
Rail
Petrel
Spix's Macaw
Elephant bird
Chickadee
Sparrow
Phoebe|eastern phoebe
Woodcock
Trumpeter
Coot
Catbird
Hoatzin
Spoonbill
Potoo
Trumpeter swan
European Robin
Curlew
Galah
Great tit
Carolina parakeet
Moorhen
Rook
Indigo bunting|bunting
Nighthawk
Hyacinth Macaw
Wood duck
Warbler
Snow goose
Jackdaw
Junco
Cooper's hawk|coopers hawk
Griffon vulture|griffon
Guillemot
White-tailed eagle|sea eagle
Creeper|brown creeper
Eagle owl|eurasian eagle-owl
Ptarmigan
Ivory-billed woodpecker|ivory billed woodpecker
Wagtail
Philippine eagle|monkey-eating eagle
Blue-and-gold macaw|blue and gold macaw
Bittern
Tawny owl
Red kite
Grackle
Bufflehead
Steller's sea eagle|stellers sea eagle
Oystercatcher
Conure|sun conure
Jay|eurasian jay
Screech owl
Tinamou
Bee-eater|bee eater
Great egret
Takahe
Nene|hawaiian goose
Gyrfalcon
Bustard|kori bustard
Sunbird
Shearwater
Brahma
Bulbul
White stork
Wedge-tailed eagle
Oxpecker
Swallow-tailed kite
Thrasher|brown thrasher
Cowbird
Martial Eagle
Hamerkop
Scarlet tanager|tanager
Blue tit
Little owl
Canary
Goldeneye
Eider
Titmouse|tufted titmouse
Steller's jay|stellers jay
Fish eagle|african fish eagle
Zebra Finch
Avocet
Crowned Crane|grey crowned crane
King vulture
Currawong
Turaco
Pukeko
Chough
Plymouth Rock|barred rock
Red-shouldered hawk
Greater Flamingo
Chaffinch
Amazon parrot
Redhead
Trogon
Oriole
Harris's hawk|harris hawk
Homing pigeon|carrier pigeon|racing pigeon
Fieldfare
Goldcrest
Goldfinch
Black-billed magpie
Ruff
Prairie chicken
Caracara|crested caracara
Godwit
Tui
Cock-of-the-rock|cock of the rock
Java sparrow
Sparrowhawk
Silkie
Bobolink
Atlantic puffin
Honeyeater
Scarlet ibis
Bee hummingbird
Barbet
Ovenbird
Mississippi kite
Dipper
Marabou|marabou stork
Brown pelican
Flicker
Rosella
Drongo
Green heron
Lorikeet|rainbow lorikeet
Dunnock
Lory
Little penguin|fairy penguin|blue penguin
Sapsucker
Grosbeak
Pipit
Saker Falcon|saker
Gray jay|canada jay|whiskey jack
Goshawk
Merganser
Murre
Adélie penguin|adelie penguin|adelie
Weka
Great Northern Diver
Corncrake
Towhee
Song Thrush
Morepork|ruru
African penguin|jackass penguin
Canvasback
Wigeon
Cattle egret
Nicobar pigeon
Motmot
Gentoo penguin|gentoo
Muscovy|muscovy duck
Wandering albatross
King penguin
Golden oriole
Rhode Island Red
Chachalaca
Sharp-shinned hawk
Leghorn
Runner duck|indian runner
Chukar
Razorbill
Sunbittern
Northern harrier
Vireo
Redwing
Sanderling
Jungle fowl|junglefowl|red junglefowl
Rufous hummingbird
Lapwing
Kinglet
Stilt
Fairywren|fairy wren|superb fairywren
Piping Plover
Bateleur
Anna's Hummingbird|annas hummingbird
Bantam
Cotinga
Skimmer
Kingbird
Wood stork
Glossy ibis
Ferruginous hawk
Snowy egret
Black stork
I'iwi|iiwi
Shoveler
Broad-winged hawk
Barnacle goose
Curassow
Aracari
Northern gannet
Flycatcher
Pintail
Macaroni penguin
Fantail
Gnatcatcher
Galápagos penguin|galapagos penguin
Capercaillie
Dunlin
Laughing gull
Francolin
Roller
Limpkin
Greylag|greylag goose
Jacana
Rough-legged hawk
Tufted puffin
Egyptian goose
Orpington|buff orpington
Kittiwake
Weaver|weaverbird
Swainson's hawk
Manakin
Guan
Wryneck
Night heron|black-crowned night heron
Western meadowlark
Greenfinch
Magnificent frigatebird
Mountain bluebird
Chinstrap penguin|chinstrap
Magellanic penguin
Apapane
Gambel's quail|california quail
Pine siskin|siskin
Humboldt penguin
Rockhopper penguin|rockhopper
Wyandotte
Little Blue Heron
Australorp
Great crested grebe
Jacamar
Hornero
Redpoll
Marsh Harrier
Gray partridge|hungarian partridge
Clark's nutcracker|nutcracker
Bellbird
Victoria crowned pigeon|crowned pigeon
Purple finch
Turnstone
Western tanager
Chat|yellow-breasted chat
Bank swallow
Whooper swan
Bullfinch
Ring-billed gull
Brant|brent goose
Verdin
Kaka
Hermit thrush
Red-footed Booby
Pyrrhuloxia
Phalarope
Wheatear
Reddish Egret
Yellow-rumped Warbler
Snow bunting
Cactus wren
Bar-headed goose
White-winged Dove
Scrub jay|scrub-jay
Calliope hummingbird
Embden
Willet
Laysan albatross
Spruce grouse
Dovekie|little auk
Lark bunting
Ground dove
Stonechat
Redstart
Horned lark
Varied Thrush
Fulmar
Tree swallow
Black duck|american black duck
Collared dove|eurasian collared dove
Bushtit
Cliff Swallow
Herring gull
Crossbill
Lazuli bunting
Least Tern
American Redstart
Harlequin duck
Gadwall
Sharp-tailed grouse
Long-tailed duck|oldsquaw
Storm petrel
Prothonotary warbler
Yellowlegs
Band-tailed pigeon
Evening grosbeak
Phainopepla
White ibis
Ruddy duck
Dowitcher
Cape Barren Goose
White pelican
Common Yellowthroat|yellowthroat
Sword-billed Hummingbird
Veery
Whimbrel
King Eider
Pied-billed Grebe
Tropicbird
Sage Grouse|greater sage-grouse
Rusty Blackbird
Lapland longspur|longspur
Whistling duck
Fruit dove
Black-necked Swan
Ring-necked duck
Pekin duck|pekin
Cornish
Western grebe
Turtle dove
Wood pigeon|woodpigeon
Shelduck
Scaup
""", ['Name a bird'], MIX)
simple('sea', """
Shark
Octopus
Fish|fishes
Jellyfish
Orca|killer whale
Dolphin
Seal
Great white shark|great white
Sperm whale
Blue whale
Whale
Whale shark
Manatee
Seahorse
Penguin|penguins
Walrus
Lobster
Humpback whale|humpback
Sea lion
Salmon
Giant squid
Stingray
Squid
Eel
Starfish|sea star
Horseshoe crab
Cod
Sea otter|otter
Tuna
Crab
Narwhal
Mahi-mahi|mahi mahi
Barnacle|barnacles
Hammerhead shark|hammerhead
Bull shark
Oyster
Anglerfish
Swordfish
Greenland shark
Sea sponge|sponge
Shrimp
Clownfish
Sea turtle|turtle
Tiger shark
Lionfish
Sea urchin|urchin
Mackerel
Cuttlefish
Halibut
Dugong
Barracuda
Scallop
Basking shark
Sardine|sardines
Nautilus
Coelacanth
Manta ray
Coral
Grouper
Plankton
Sea cucumber
Moray eel|moray
Hermit crab
Anchovy|anchovies
Porpoise
Pufferfish|blowfish
Clam
Sand dollar
Portuguese man o' war|man o war|man of war|portuguese man of war
Sea anemone|anemone
Colossal squid
Snail|sea snail
Krill
Mantis shrimp
Oarfish
Conch
Lamprey
Flying fish
Flounder
Leopard seal
Goblin shark
Mussel
Lemon shark
Thresher shark
Sea snake
Saltwater crocodile
Marlin
Hagfish
Sailfish
Abalone
Nurse shark
Haddock
Vaquita
Remora
Sea bass|bass
Elephant seal
Herring
Stonefish
Pollock
Wahoo
Bowhead whale
Monkfish
Leatherback turtle|leatherback
Siphonophore
Box jellyfish|sea wasp
False Killer Whale
Sea slug|nudibranch
Sawfish
Prawn|prawns
Blue-ringed octopus|blue ringed octopus
King crab
Triggerfish
Mako shark|mako
Fin whale
Parrotfish
Harbor seal
Megamouth
Cookiecutter shark|cookie cutter shark
Comb jelly|ctenophore
Pilot whale
Striped bass|rockfish
Bottlenose dolphin
Giant isopod|isopod
Sole
Bluefish
Loggerhead turtle|loggerhead
Tarpon
Dungeness crab
Lion's mane jellyfish|lions mane
Green sea turtle|green turtle
Salmon shark
Minke whale
Geoduck
Gray whale
Hawksbill turtle|hawksbill
Giant Pacific octopus
Right whale
Blobfish
Wrasse
Blue shark
Cone snail
Copepod
Feather star|crinoid|sea lily
Sea spider
Flatworm
Pipefish
Steller sea lion
Red snapper|snapper
Fur seal
Marine iguana
Porbeagle
Beaked whale
Fiddler crab
Sturgeon
Bobbit worm
Moon jellyfish|moon jelly
Gray seal|grey seal
Chiton
Electric ray|torpedo ray
Bonefish
Frilled shark
Angelfish
Cowrie|cowry
Humboldt squid
Pilot fish
Harp seal
Moorish idol
Whelk
Amphipod
Chilean sea bass|patagonian toothfish
Wobbegong
Bristle worm|fireworm
Butterflyfish
Snow crab
Sei whale
Leopard shark
California sea lion
Surgeonfish
Monk seal
Pilchard
Risso's dolphin
Reef shark
Blue tang|dory
Guitarfish
Vampire squid
Ringed Seal
Beluga
Skate
Sunfish (mola mola)|sunfish|mola mola|ocean sunfish
Hake
Goby
Zebra shark
Limpet
Common Dolphin
Giant clam
Angel shark
Weddell seal
Damselfish
Spider Crab|japanese spider crab
Yellowfin tuna|yellowfin|ahi
Sea angel
Grenadier|rattail
Brittle star
Dumbo octopus
Barreleye
Turbot
Spinner dolphin
Kemp's ridley|ridley
Bonito
Tang
Blue crab
Skipjack
Seadragon|leafy seadragon|sea dragon
John Dory
Tube worm
Shad
Blenny
Chimaera|ghost shark|ratfish
Quahog
Ribbon worm
Sea pen
Orange roughy
Argonaut|paper nautilus
Lanternfish
Pompano
Amberjack
Albacore
Pistol shrimp|snapping shrimp
Frogfish
Mimic octopus
Sea hare
Cobia
Ling|lingcod
Scorpionfish
Fire coral
Dogfish|spiny dogfish
Snailfish
Sea butterfly
King mackerel|kingfish
Murex
Squirrelfish
Yellowtail
Sea fan|gorgonian
Christmas tree worm
Brain coral
Viperfish
Sea nettle
Opah|moonfish
Staghorn coral|elkhorn coral
Whitetip|oceanic whitetip
Brine Shrimp
Escolar
Spiny lobster|rock lobster
Garfish|needlefish
Bobtail squid
Firefly squid
Razor clam
Wolffish|wolf eel
Sprat
Feather duster worm
Jack|jack crevalle|trevally|giant trevally
Capelin
Sea robin|gurnard
Langoustine|norway lobster
Sea bream|bream
Fangtooth
Periwinkle
Croaker
Sea Pig
Plaice
Tilefish
Redfish|red drum
Cleaner wrasse
Humphead wrasse|napoleon wrasse|maori wrasse
Lumpfish|lumpsucker
Conger eel|conger
Menhaden|bunker
Black drum
Hogfish
Tautog|blackfish
Permit
Porcupinefish
Toadfish
Cockle
Slipper lobster
Dragonfish
Gulper eel|pelican eel
Porcelain Crab
Garden eel
Squat lobster
Ribbon eel
Ghost crab
Tripod fish
Weakfish|sea trout|spotted seatrout
Hatchetfish
Batfish
Sand lance|sand eel
Sally Lightfoot crab|sally lightfoot
Boxfish|cowfish
Cutlassfish|ribbonfish
Trunkfish
Sheepshead
Halfbeak|ballyhoo
Snook
Cleaner shrimp
Filefish
Mullet
Whiting
Porgy|scup
Tripletail
Cardinalfish
Decorator crab
Harlequin shrimp
Smelt
Jawfish
Anthias
Yeti crab
Hawkfish
Dottyback
Mole crab|sand crab|sand flea
Pom-pom crab|boxer crab
Soldierfish
Mandarinfish|mandarin dragonet
Arrow crab
Basslet|royal gramma
Ghost Shrimp
Stone crab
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
Grand Canyon
Yosemite
Denali
Acadia
Great Smoky Mountains|smoky mountains|smokies|great smokies
Glacier
Zion
Death Valley
Mount Rainier|rainier
Everglades
Joshua Tree
Crater Lake
Grand Teton|tetons|grand tetons
Sequoia
Arches
Badlands
Mammoth Cave
Olympic
Bryce Canyon|bryce
Shenandoah
Channel Islands
Redwood|redwoods
Saguaro
Rocky Mountain|rocky mountains
Theodore Roosevelt
Big Bend
Mesa Verde
Carlsbad Caverns
Gateway Arch
American Samoa
Petrified Forest
Dry Tortugas
Great Sand Dunes
Great Basin
Kings Canyon
Hawaii Volcanoes|volcanoes
Capitol Reef
Canyonlands
Lassen Volcanic|lassen
Isle Royale
Virgin Islands
Pinnacles
Hot Springs
Haleakala
Indiana Dunes
Katmai
Cuyahoga Valley
White Sands
Congaree
Glacier Bay
New River Gorge
Black Canyon of the Gunnison|black canyon
Biscayne
Kenai Fjords
North Cascades
Wind Cave
Voyageurs
Wrangell-St. Elias|wrangell st elias|wrangell
Guadalupe Mountains
Gates of the Arctic
Lake Clark
Kobuk Valley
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
Battlestar Galactica;2004
Veronica Mars;2004
The Good Place|good place;2016
Atlanta;2016
Barry;2018
Mr. Robot|mr robot;2015
Killing Eve;2018
Hannah Montana;2006
Wizards of Waverly Place;2007
Drake & Josh|drake and josh;2004
That's So Raven|thats so raven;2003
Knight Rider;1982
ALF;1986
Heroes;2006
Sherlock;2010
Never Have I Ever;2020
Sex Education;2019
The Umbrella Academy|umbrella academy;2019
Felicity;1998
Twin Peaks;1990
Deadwood;2004
The Leftovers|leftovers;2014
Avatar: The Last Airbender|avatar the last airbender|avatar;2005
Gilligan's Island|gilligans island;1964
Star Trek|star trek the original series;1966
Derry Girls;2018
Narcos;2015
Chappelle's Show|chappelles show;2003
Fleabag;2016
Lizzie McGuire;2001
Freaks and Geeks;1999
Firefly;2002
Insecure;2016
Friday Night Lights;2006
Six Feet Under;2001
Boardwalk Empire;2010
Fringe;2008
Chuck;2007
Alias;2001
The Brady Bunch|brady bunch;1969
The Twilight Zone|twilight zone;1959
Miami Vice;1984
Martin;1992
Living Single;1993
The Marvelous Mrs. Maisel|marvelous mrs maisel|mrs maisel;2017
Jane the Virgin;2014
Girls;2012
Better Call Saul;2015
Downton Abbey;2010
Peaky Blinders;2013
House of Cards;2013
The Americans|americans;2013
Silicon Valley;2014
I Love Lucy;1951
The Nanny|nanny;1993
Justified;2010
Cobra Kai;2018
The Handmaid's Tale|handmaids tale;2017
Veep;2012
Orange Is the New Black|oitnb;2013
Sons of Anarchy;2008
True Blood;2008
Pretty Little Liars;2010
Star Trek: The Next Generation|star trek the next generation|tng;1987
Family Ties;1982
Scandal;2012
The Good Wife|good wife;2009
The Cosby Show|cosby show;1984
Homeland;2011
The Vampire Diaries|vampire diaries;2009
Charmed;1998
Monk;2002
Castle;2009
Family Matters;1989
Roseanne;1988
Beverly Hills, 90210|beverly hills 90210|90210;1990
Smallville;2001
Happy Days;1974
Married... with Children|married with children;1987
Shameless;2011
Bones;2005
Two and a Half Men;2003
Supernatural;2005
Gunsmoke;1955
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
Electronic Arts|ea;1982
Compaq;1982
Cisco;1984
BlackBerry|research in motion|rim;1984
Activision;1979
Garmin;1989
Blizzard|blizzard entertainment;1991
Craigslist;1995
Expedia;1996
Napster;1999
Pandora;2000
Tripadvisor|trip advisor;2000
Skype;2003
Android;2003
Palantir;2003
Flickr;2004
Vimeo;2004
Grubhub;2004
Kayak;2004
Waze;2006
Tumblr;2007
GitHub;2008
Duolingo;2011
Instacart;2012
Coinbase;2012
Peloton;2012
Bumble;2014
Anthropic;2021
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
