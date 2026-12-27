def S(t):
    return [x.strip() for x in t.replace('\n', ' ').split(';') if x.strip()]

SPEC = {
 'appetizer': [('Garlic parmesan fries', S("""Loaded fries|loaded cheese fries; Pretzel bites; Spring rolls; Summer rolls; Bao buns|bao|pork buns; Fried shrimp|popcorn shrimp; Shrimp tempura|tempura;
    Peel-and-eat shrimp|peel and eat shrimp; Tuna tartare|tuna tartar; Crudites|veggie tray|vegetable tray|crudité|veggies and dip; Cheese plate|cheese board; Fondue|cheese fondue; Pretzels;
    Bar nuts|mixed nuts|nuts; Chips and dip|chips and onion dip; Tzatziki|pita and tzatziki; Falafel; Spanakopita; Taquitos|flautas; Fried ravioli|toasted ravioli; Garlic knots; Breadsticks|bread sticks;
    Cheesy bread|cheese bread; Fried okra; Catfish bites|catfish nuggets; French onion soup; Chili|cup of chili; Wedge salad; Caesar salad; Waffle fries; Curly fries; Truffle fries; Cheese fries;
    Fried green beans; Southwest egg rolls|southwestern egg rolls; Avocado egg rolls; Dim sum; Miso soup; Sushi roll|california roll|sushi; Sashimi; Poke|poke bowl|tuna poke; Kimchi;
    Chicken skewers|kebabs|kabobs|skewers; Burrata; Caprese salad|caprese; Smoked salmon|lox; Crostini; Cheese ball; Riblets|rib tips; Pork belly bites|pork belly; Popcorn chicken;
    Potato chips|chips|house chips|kettle chips; Pita chips; Beer nuts; Goldfish crackers|goldfish""")),
               ('Side salad', S("""Oysters Rockefeller; Steak tartare|beef tartare; Beef carpaccio|carpaccio; Bone marrow|roasted bone marrow; Foie gras; Pate|pâté|chicken liver pate; Blini and caviar|caviar;
    Saganaki|flaming cheese; Dolmas|stuffed grape leaves|dolmades; Baba ghanoush|baba ganoush; Patatas bravas; Croquettes|croquetas; Gambas al ajillo|garlic shrimp; Queso fundido; Armadillo eggs;
    Boudin balls; Gator bites|alligator bites|fried alligator; Frog legs; Disco fries; Totchos|loaded tots; Avocado fries; Lumpia; Shumai|siu mai; Takoyaki; Karaage|japanese fried chicken; Yakitori;
    Tuna tataki; Shrimp toast; Cheese straws; Sausage balls; Ham biscuits|country ham biscuits; Candied bacon|millionaire's bacon; Tapenade; Prosciutto and melon; Smoked fish dip|fish dip|salmon dip;
    Onion straws; Seaweed salad"""))],
 'rideship': [('FlixBus', S("""Amazon Flex; Walmart+ delivery|walmart delivery|walmart plus|walmart; FreshDirect|fresh direct; Peapod; HelloFresh|hello fresh; Blue Apron; Home Chef; Factor|factor meals;
    1-800-Flowers|1800flowers|1 800 flowers; FTD; Edible Arrangements; Insomnia Cookies; Purolator; Canada Post; Royal Mail; TNT; Estes Express|estes; Old Dominion Freight Line|old dominion|odfl;
    XPO|xpo logistics; J.B. Hunt|jb hunt; Schneider|schneider trucking; Swift Transportation|swift trucking; Brink's|brinks; Pony Express; Airborne Express|airborne;
    College Hunks Hauling Junk|college hunks; North American Van Lines; Bekins; Advantage Rent A Car|advantage; Europcar; Rent-A-Wreck|rent a wreck; Car2Go|car2go|share now; Outdoorsy; RVshare|rv share;
    Cruise America; SuperShuttle|super shuttle; Groome Transportation|groome; Careem; Gojek; BlaBlaCar|bla bla car; Nuro; Starship delivery robots|starship; Zipline; Divvy; Capital Bikeshare;
    RVA Bike Share; BoltBus|bolt bus; OurBus; Vamoose; Virginia Breeze; Coach USA; Eurostar; Via Rail; Deliveroo; Just Eat|just eat takeaway; SkipTheDishes|skip the dishes; Foodpanda; Zomato; Swiggy;
    Rappi; Glovo; Slice|slice pizza app; EatStreet; Delivery.com; Hotwire; Trivago; Skyscanner; Thrive Market; Weee!|weee; Minibar Delivery|minibar""")),
              ('Bite Squad', S("""Teleflora; ProFlowers; Shari's Berries|sharis berries; EveryPlate; ButcherBox|butcher box; Misfits Market|imperfect foods; Deutsche Post; Aramex; SF Express; Werner|werner enterprises;
    Saia; R+L Carriers|r and l carriers|r&l carriers; ABF Freight|abf; C.H. Robinson|ch robinson; Landstar; Yellow Freight|yrc; Loomis; GardaWorld|garda; uShip; GoShare; Lugg; Bellhop|bellhops; Junk King;
    Wheaton Van Lines|wheaton; Ace Rent A Car|ace; E-Z Rent-A-Car|ez rent a car; El Monte RV|el monte; Gett; Juno; Sidecar; Fasten; Empower; HopSkipDrive; GoGoGrandparent; Carey Limousine|carey;
    inDrive|indriver; Cabify; Yandex Go|yandex taxi; Free Now|freenow|mytaxi; May Mobility; Motional; Helbiz; Bluebikes; BCycle|b-cycle; Jefferson Lines; Delivery Hero; Wolt; Getir; Gorillas; Chowbus;
    Fantuan; HungryPanda|hungry panda; Eat24; OrderUp; BeyondMenu; Mercato; Agoda; CheapOair; Trip.com"""))],
}
