def S(t):
    return [x.strip() for x in t.replace('\n', ' ').split(';') if x.strip()]

SPEC = {
 'martial': [('Greco-Roman wrestling', S("""Pro wrestling|professional wrestling|wwe; Submission grappling|no-gi|no gi|grappling; Catch wrestling; Folkstyle wrestling|collegiate wrestling|folkstyle;
    Bare-knuckle boxing|bare knuckle|bkfc; Slap fighting|power slap; Shotokan; Kenpo|kempo|american kenpo; Wushu; Shaolin kung fu|shaolin; Tang Soo Do; Kyokushin; Sword fighting|swordsmanship;
    Jousting; Lucha libre; Drunken boxing|drunken fist|drunken master; Dutch kickboxing; Combatives|army combatives|mcmap; Sanda|sanshou; Vale tudo""")),
             ('Stick fighting', S("""Kyudo; Iaido; Kenjutsu; Bojutsu; Naginata|naginatajutsu; Baguazhang|bagua; Xing Yi|xingyiquan; Hung Gar; Choy Li Fut; Praying mantis|mantis style; Goju-ryu;
    Taekkyeon; Kuk Sool Won; Ssireum; Shuai jiao; Lethwei; Kun Khmer|pradal serey; Muay Boran; Kalaripayattu; Kushti|pehlwani; Gatka; Glima; Pankration; Luta livre; Systema; Bartitsu;
    HEMA|historical european martial arts|longsword; Singlestick; Canne de combat; Dambe; Laamb|senegalese wrestling; Bokator; Vovinam; Hwa Rang Do; Shorinji Kempo; Shootfighting|shooto;
    Chess boxing|chessboxing; Buhurt|medieval combat; Oil wrestling|yagli gures; Mongolian wrestling|bokh; Schwingen; Kobudo|okinawan kobudo"""))],
 'townbiz': [('Florist', S("""Courthouse; Mall; Diner; Hair salon|salon|beauty salon|hairdresser; Dry cleaner|dry cleaners|cleaners; Donut shop|doughnut shop|dunkin; Chinese restaurant|chinese food;
    Mexican restaurant; Sandwich shop|sub shop|deli; Tire shop; Auto parts store|autozone|oreilly|advance auto|napa; Motel; Urgent care; Playground; Jail; Airport;
    College|community college|university; Credit union; Animal shelter|humane society|pound; YMCA|the y; Skating rink|roller rink|ice rink; Arcade; Toy store;
    Cell phone store|phone store|verizon store; Butcher|butcher shop|meat market; Sporting goods store|gun shop|bait shop; Garden center|plant nursery|greenhouse; Craft store|fabric store|hobby lobby|michaels;
    Mosque; Food bank|food pantry; Dispensary|weed shop; Football field|stadium|high school stadium; Bus station|bus stop|greyhound; Senior center; Spa|day spa|massage; Home improvement store|home depot|lowes;
    Smoke shop|tobacco shop|cigar shop; Strip club; ATM; Parking lot|parking garage""")),
             ('Tanning salon', S("""Body shop|collision center; Junkyard|salvage yard|scrapyard; Bed and breakfast|inn; VFW|american legion|vfw hall; Elks lodge|moose lodge|masonic lodge|lodge;
    Check cashing|payday loans|payday lender; Tax office|h&r block|tax preparer; Accountant|cpa; Title company; Print shop|ups store|fedex; Mattress store; Appliance store; Lumber yard;
    Grain elevator|co-op|silo; Dump|landfill|recycling center|transfer station; Water treatment plant|sewage plant; Radio station; Newspaper office|newspaper; Fairgrounds; Mini golf|putt-putt;
    Drive-in theater|drive-in; Playhouse|community theater; Art gallery; Music store|guitar store; Record store; Comic book store|game store|hobby shop; Bridal shop|tuxedo rental;
    Tailor|alterations|seamstress; Shoe repair|cobbler; Locksmith; Car rental|enterprise; U-Haul|truck rental; Motorcycle shop|harley dealer; Campground|rv park|trailer park|mobile home park;
    Dialysis center; Plasma center|blood bank; Dog groomer|groomer|pet groomer; Kennel|dog boarding|doggy daycare; Dog park; Skate park; Tennis courts; Basketball court; Gun range|shooting range;
    Winery|vineyard; Distillery; Steakhouse; Buffet; BBQ joint|barbecue restaurant|bbq; Taco truck|taqueria|food truck; Waffle House; Chamber of commerce; Visitor center;
    War memorial|veterans memorial|monument|statue; Town square|gazebo|bandstand; Historical society"""))],
 'indian': [('Puri', S("""Butter naan; Cheese naan; Keema naan; Peshwari naan; Chicken curry; Lamb curry; Goat curry; Fish curry; Shrimp curry|prawn curry; Egg curry; Chicken 65; Chicken tikka;
    Seekh kebab; Lamb chops; Madras|chicken madras; Jalfrezi; Kadai chicken|karahi|kadai paneer|kadai; Dal makhani; Dal tadka|tadka dal|yellow dal; Rajma; Aloo matar; Matar paneer|mutter paneer;
    Shahi paneer; Paneer butter masala|paneer makhani; Chili paneer|chilli paneer; Gobi Manchurian; Aloo tikki; Pani puri|golgappa; Bhel puri; Chaat|papdi chaat|samosa chaat; Vada|medu vada;
    Pav bhaji; Uttapam; Sambar; Chole bhature; Kathi roll|kati roll; Kulcha; Chapati; Jeera rice|cumin rice; Pulao|pilau|pilaf; Thali; Mulligatawny; Tamarind chutney; Mint chutney; Mango chutney;
    Achar|indian pickle|pickle; Onion bhaji|bhaji; Halwa|gajar halwa|carrot halwa; Rasgulla; Ladoo|laddu; Saag|saag aloo|saag chicken; Keema|keema matar; Tandoori shrimp; Fish tikka;
    Indian beer|kingfisher|taj mahal beer; Aloo paratha; Tandoori roti""")),
            ('Barfi', S("""Shami kebab; Chettinad; Vada pav; Rasam; Upma; Poha; Bhatura; Lemon rice; Curd rice|yogurt rice; Dhokla; Kachori; Falooda; Paan; Nimbu pani; Thums Up; Mukhwas|fennel seeds|saunf;
    Rumali roti; Appam; Goan fish curry; Xacuti; Dhansak; Pasanda; Bhuna; Dopiaza; Balti; Phaal; Nihari; Haleem; Malai tikka|malai chicken; Hariyali tikka|hariyali chicken; Amritsari fish;
    Mixed grill|tandoori platter; Navratan korma; Dum aloo; Paneer paratha"""))],
 'shoe': [('Basketball shoes', S("""Steel-toe boots|steel toes|steel toe; Golf shoes; Bowling shoes; Ballet shoes|pointe shoes|ballet slippers; Tap shoes; Track spikes|spikes; Skate shoes|vans; High tops;
    Slip-ons; Water shoes; Orthopedic shoes|orthotics; Velcro shoes; Light-up shoes; Heelys; Jellies|jelly shoes; Birkenstocks; Timberlands|timbs; Doc Martens|dr martens|docs;
    Air Force 1s|air force ones|air force 1; Yeezys; Thigh-high boots|thigh highs; Knee-high boots; Ankle boots|booties; Riding boots; Ski boots; Cycling shoes; Wrestling shoes;
    Cross trainers|training shoes; Walking shoes; Nursing shoes|nurse shoes; Non-slip shoes|slip resistant|kitchen shoes; Penny loafers; Kitten heels; Gladiator sandals|gladiators;
    Tevas|chacos|sport sandals; House shoes|bunny slippers; Motorcycle boots|biker boots; Dad shoes|new balance; Hokas; Hey Dudes|hey dude; Toms; Keds; Skechers; Duck boots|bean boots;
    Desert boots|chukkas; Snowboard boots; Climbing shoes; Trail runners|trail shoes; Low tops""")),
          ("D'Orsay", S("""Go-go boots; Moon boots; Waders; Boxing shoes; Barefoot shoes|toe shoes|vibram fivefingers; Diabetic shoes; Saddle shoes; Monk straps; Derby shoes|derbies; Slingbacks;
    Peep-toes|peep toe; Huaraches; Geta|wooden sandals; Creepers; Winklepickers; Elevator shoes|lifts; Pleasers|stripper heels; Jika-tabi|tabi; Mukluks; Galoshes|overshoes; Spats; Jazz shoes;
    Character shoes; Ropers; Engineer boots; Jump boots|paratrooper boots; Jungle boots; Opera pumps; White bucks|bucks; Driving moccasins|driving shoes; Allbirds; Rothys"""))],
 'lunchbox': [('Zingers', S("""Goldfish|goldfish crackers; Cheez-Its|cheez its; Oreos; Chips Ahoy; Teddy Grahams; Animal crackers; Graham crackers; Ritz Bits|ritz crackers|ritz; Pringles; Doritos; Cheetos;
    Fritos; Potato chips|lays|chips; Pretzels; Popcorn; Chex Mix; Veggie Straws; Takis; Flamin' Hot Cheetos|hot cheetos; PB&J|peanut butter and jelly|pbj; Apple slices|apple; Banana; Grapes;
    Baby carrots|carrot sticks|carrots; Ants on a log|celery and peanut butter; Babybel|mini babybel; Yogurt; Trail mix; Slim Jim|beef jerky; Fig Newtons|fig bars; Nilla Wafers; Nutter Butters;
    Keebler cookies|fudge stripes|el fudge; Famous Amos; Little Bites|mini muffins; Airheads; Warheads; Juicy Juice; Z Bar|clif kid|zbar; Pirate's Booty; SunChips; Funyuns; Bugles; Combos""")),
              ('Fruit leather', S("""Nutella & Go; Grandma's cookies; Butterscotch Krimpets|krimpets; Devil Dogs; Ring Dings; Yodels; Funny Bones; Yankee Doodles; Chocodiles; Christmas Tree Cakes;
    Pecan Spinwheels; Banana Twins; Fancy Cakes; Mondo; Kool-Aid Bursts; Tampico; Wonder Ball; 3D Doritos; Planters Cheez Balls|cheese balls|cheez balls; Ecto Cooler; Bug Juice; Pop Rocks;
    Bubble Tape|hubba bubba; Kind bar"""))],
 'transport': [('Monorail', S("""Lyft; Minivan; SUV; Jeep; School bus; Shuttle|shuttle bus; Carpool|carpooling|ride share; Hitchhiking|hitchhike; Roller skates|skates; Electric scooter|e-scooter;
    Go-kart; Speedboat|motorboat; Pontoon boat|pontoon; Cruise ship; Private jet|jet; Space shuttle|spaceship; Light rail; Streetcar|tram; Horse and buggy|buggy; Sleigh; Gondola; Piggyback;
    Mobility scooter|power chair; Shopping cart; Tow truck; Fire truck; Police car; Self-driving car|waymo|robotaxi; Party bus; Double-decker bus; Riding lawn mower|lawn mower|riding mower;
    Side-by-side|utv; Three-wheeler|trike; Ice skates; Crawling; Magic carpet|flying carpet; Teleportation|teleport; Broomstick|broom""")),
               ('Airboat', S("""Vespa; Dune buggy; Pedicab|bike taxi; Stagecoach; Covered wagon; Chariot; Tugboat; Barge; Steamboat|riverboat; Pedal boat|paddle boat; Water taxi; Catamaran; Dinghy; Lifeboat;
    Aircraft carrier; Seaplane|floatplane; Glider; Biplane; Fighter jet; Drone; Paraglider|paramotor; Wingsuit; Funicular; Aerial tram; Maglev; Handcar; Moving walkway|people mover; Crutches;
    Walker; Knee scooter; Stretcher|gurney; Wheelbarrow; Mule; Llama; Oxcart|ox; Reindeer; Ostrich; Yak; Hearse; Hyperloop; Swan boat; Toboggan; Bobsled|luge; Snowcat; Snowshoes; Stilts;
    Penny-farthing; Tandem bike; Recumbent bike; Big Wheel; Power Wheels; Longboard; Onewheel; Garbage truck; Mail truck; Ice cream truck; Forklift"""))],
 'tvchannel': [('C-SPAN', S("""Fox Sports 1|fs1; Fox Sports; ESPNU; ESPNews; SEC Network; Big Ten Network|btn; ACC Network; MLB Network; NBA TV; NHL Network; Tennis Channel; CBS Sports Network;
    NBC Sports|nbcsn; Telemundo; Univision; Fox Business; CNBC; Newsmax; NewsNation; HLN|headline news; BBC|bbc america; TruTV; Paramount Network|spike|spike tv; TV Land; Nick at Nite; Nick Jr.;
    Disney Junior; Disney XD; Boomerang; Adult Swim; Freeform|abc family; Oxygen; OWN|oprah winfrey network; WE tv; ID|investigation discovery; Court TV; CMT; MTV2; GSN|game show network;
    Cinemax; IFC; FXX; Cooking Channel; Magnolia Network|diy network; Science Channel; Smithsonian Channel; Nat Geo Wild; Outdoor Channel; Ion; MeTV; HSN|home shopping network; WGN;
    UPN; The WB|wb; G4; TeenNick; Nicktoons; PBS Kids; Lifetime Movie Network|lmn; Local news|local channel|public access""")),
               ('Bloomberg', S("""Galavision; UniMas; OAN|one america news; Al Jazeera; Sky News; BBC News; Hallmark Movies & Mysteries; Epix|mgm+; The Movie Channel; Sundance|sundancetv; FXM;
    Destination America; Sportsman Channel; MotorTrend|velocity; Viceland; Pop TV; Antenna TV; Cozi TV; Grit; Bounce; Laff; Comet; INSP; RFD-TV; TBN|trinity broadcasting; EWTN; Daystar;
    MyNetworkTV; TechTV; Fuse; Revolt; TV One; BET Her; Logo; Ovation; Reelz; AXS TV; beIN Sports; YES Network; NESN; MSG; MASN; Marquee; Longhorn Network; Pac-12 Network; Olympic Channel;
    Discovery Family|the hub|discovery kids; Universal Kids|sprout; BabyFirst; Toon Disney; Fox Kids; Playboy Channel; TV Guide Channel|prevue channel; The Box"""))],
 'carmodel': [('Bronco', S("""Taurus; Edge; Equinox; Traverse; Blazer; Trailblazer; Colorado; Cruze; Avalon; Yaris; Sequoia; Land Cruiser; HR-V|hrv; Passport; Ridgeline; Versa; Murano; Armada; Frontier;
    Titan; Kona; Palisade; Forte; Sportage; Impreza; WRX|sti; Legacy; Crosstrek; Tiguan; Atlas; Range Rover; Navigator; Town Car; G-Wagon|g-class|g wagon; PT Cruiser; 300|chrysler 300; Compass;
    Renegade; Liberty; Gladiator; Dakota; Journey; Neon; Viper; Supra; Crown Victoria|crown vic; Thunderbird|t-bird; Pinto; Hummer|h2|h3; Firebird|trans am; GTO; El Camino; Chevelle;
    Monte Carlo; Bel Air; Nova; Mini Cooper|cooper; DeLorean|dmc-12; Aventador; Huracan; Model X; Leaf; Bolt; Volt; Maverick; Transit; Sprinter; F-250|f250|super duty|f-350;
    Fiesta; Cavalier; Cobalt; Grand Am; Grand Prix; Celica; Xterra; Eclipse; Lancer|evo; GTI; Mustang Mach-E|mach-e|mach e; Lightning|f-150 lightning; Excursion; Avalanche; S-10|s10;
    Acadia; Terrain; Enclave; Town & Country|town and country; Sebring; Land Rover Defender|defender; Countach; Testarossa; Veyron; Phantom""")),
              ('Fit', S("""Flex; EcoSport; Bronco Sport; Sonic; Spark; Trax; Astro; Canyon; Envoy; LeSabre; Regal; Riviera; Encore; Envision; CTS; Eldorado; DeVille|coupe de ville; XT5; Sunfire; Aztek;
    Bonneville; G6; Cutlass|cutlass supreme; Alero; Dart; Avenger; Stratus; Intrepid; Magnum; Hornet; LeBaron; Voyager; Patriot; Wagoneer|grand wagoneer; MR2; Venza; C-HR|chr; Matrix; Echo;
    Tercel; FJ Cruiser; GR86; bZ4X; Element; Insight; Prelude; S2000; CR-Z|crz; NSX; Integra; RSX; TSX; MDX; RDX; Juke; Kicks; 370Z|350z|400z|nissan z; GT-R|gtr|skyline; Cube; Quest; G35|g37;
    Q50; QX60; QX80; Accent; Veloster; Ioniq|ioniq 5; Santa Cruz; Venue; Rio; Stinger; K5; Seltos; Niro; EV6; EV9; Sedona; Ascent; BRZ; Baja; Mazda3|mazda 3; Mazda6|mazda 6; CX-9|cx9; CX-30|cx30;
    CX-50|cx50; RX-7|rx7; RX-8|rx8; Outlander; Galant; 3000GT; Montero; Touareg; Microbus|vw bus|id buzz; Rabbit; Karmann Ghia; ID.4|id4; A4; A6; Q5; Q7; R8; 3 Series|328i|330i; 5 Series;
    7 Series; M3; X5; X3; Z4; C-Class; E-Class; S-Class; GLE; Cayenne; Macan; Boxster; Cayman; Panamera; Taycan; RX 350|rx350; ES 350|es350; XC90; XC60; Evoque; F-Type; E-Type; Countryman;
    Fiat 500|cinquecento; Giulia; Stelvio; Continental; Aviator; MKZ; Grand Marquis; Cougar; Sable; Diablo; Urus; Murcielago; Gallardo; F40; Enzo; LaFerrari; Chiron; Cullinan; Bentayga;
    Continental GT; DB5; Vantage; Gremlin; Pacer; Yugo; R1T; R1S; Lucid Air"""))],
 'tvchef': [('Robert Irvine', S("""Carla Hall; Sunny Anderson; Jeff Mauro; Katie Lee; Geoffrey Zakarian; Alex Guarnaschelli; Marc Murphy; Scott Conant; Amanda Freitag; Aaron Sanchez; Marcus Samuelsson;
    Maneet Chauhan; Ted Allen; Tom Colicchio; Padma Lakshmi; Michael Symon; Masaharu Morimoto|morimoto; Cat Cora; Duff Goldman; Buddy Valastro|cake boss; Paul Hollywood; Mary Berry; Nigella Lawson;
    Jacques Pepin; Lidia Bastianich; Rick Bayless; Andrew Zimmern; Adam Richman; Sandra Lee; Trisha Yearwood; Valerie Bertinelli; Ayesha Curry; Chrissy Teigen; Molly Yeh; Kardea Brown; Anne Burrell;
    Tyler Florence; Curtis Stone; Rocco DiSpirito; Jose Andres; David Chang; Swedish Chef; Chef Boyardee|hector boiardi; Salt Bae|nusret; Babish|andrew rea|binging with babish; Matty Matheson;
    Snoop Dogg; Antonia Lofaso; Jet Tila; Christina Tosi; Nobu Matsuhisa|nobu; Thomas Keller""")),
            ('Joe Bastianich', S("""Chris Santos; Gail Simmons; Kristen Kish; Richard Blais; Stephanie Izard; Michael Voltaggio; Bryan Voltaggio; Brooke Williamson; Tiffani Faison; Eric Adjepong; Jose Garces;
    Marc Forgione; Nancy Silverton; Dominique Ansel; Prue Leith; Nadiya Hussain; Marco Pierre White; Heston Blumenthal; Rick Stein; Ainsley Harriott; Ming Tsai; Martin Yan;
    Graham Kerr|galloping gourmet; Justin Wilson; Paul Prudhomme; James Beard; Jeff Smith|frugal gourmet; Sara Moulton; Christopher Kimball; Bridget Lancaster; Vivian Howard; Sean Brock;
    Edward Lee; Roy Choi; Samin Nosrat; Massimo Bottura; Grant Achatz; Daniel Boulud; Eric Ripert; Alice Waters; Tiffani Thiessen; Damaris Phillips; Nancy Fuller; Aarti Sequeira;
    Melissa d'Arabian; Todd English; Fabio Viviani; Art Smith; Pat Neely|the neelys|gina neely; Brian Malarkey; Eddie Jackson; Michael Chiarello; Ellie Krieger; Hubert Keller; Susan Feniger;
    Mary Sue Milliken; Joshua Weissman; Nick DiGiovanni; Kenji Lopez-Alt|kenji; Claire Saffitz; Molly Baz; Brad Leone; Sohla El-Waylly|sohla; Alison Roman; Uncle Roger|nigel ng; Rosanna Pansino;
    Chef John|food wishes; Sam the Cooking Guy|sam zien; Kent Rollins; Action Bronson; Selena Gomez; Stanley Tucci; Jon Favreau"""))],
}
