def S(t):
    return [x.strip() for x in t.replace('\n', ' ').split(';') if x.strip()]

SPEC = {
 'snl': [('Ben Stiller', S("""Julia Louis-Dreyfus|julia louis dreyfus; Billy Crystal; Martin Short; Christopher Guest; Joe Piscopo; Jane Curtin; Laraine Newman; Garrett Morris; Al Franken; Rob Schneider;
    Tim Meadows; Colin Jost; Michael Che; Pete Davidson; Leslie Jones; Cecily Strong; Aidy Bryant; Bobby Moynihan; Taran Killam; Vanessa Bayer; Jay Pharoah; Kyle Mooney; Beck Bennett; Mikey Day;
    Heidi Gardner; Chloe Fineman; Bowen Yang; Ego Nwodim; Marcello Hernandez; Sarah Sherman; Jenny Slate; Damon Wayans; Janeane Garofalo; Joan Cusack; Jan Hooks; Victoria Jackson; Jim Breuer;
    Colin Quinn; Will Forte; Horatio Sanz; Rachel Dratch; Chris Parnell; Rob Riggle; Casey Wilson; Nasim Pedrad; Tim Robinson; Jim Belushi; Gilbert Gottfried; Harry Shearer; Laurie Metcalf;
    Julia Sweeney; David Koechner; Jay Mohr; Chris Elliott; Abby Elliott; Michael McKean; Randy Quaid; Anthony Michael Hall; Nora Dunn; Mark McKinney; James Austin Johnson; Chris Redd;
    Melissa Villasenor; Alex Moffat; Sasheer Zamata; Finesse Mitchell; Kate McKinnon; Kenan Thompson; Andy Samberg; Jimmy Fallon; Seth Meyers; Bill Hader; Fred Armisen; Jason Sudeikis;
    Maya Rudolph; Tracy Morgan; Molly Shannon; Cheri Oteri; Chris Kattan; Ana Gasteyer; Darrell Hammond; Norm Macdonald; Kevin Nealon; Jon Lovitz; Dennis Miller; Phil Hartman; Dana Carvey;
    Mike Myers; David Spade; Chris Rock; Chris Farley; Tina Fey; Amy Poehler; Kristen Wiig; Bill Murray; Dan Aykroyd; John Belushi; Chevy Chase; Gilda Radner""")),
         ('Andrew Dismukes', S("""Devon Walker; Michael Longfellow; Molly Kearney; Chloe Troast; Ashley Padilla; Emil Wakim; Jane Wickline; Ben Marshall; Tommy Brennan; Jeremy Culhane; Kam Patterson;
    Veronika Slowikowska; Michaela Watkins; Paul Brittain; Brooks Wheelan; John Milhiser; Noel Wells; Mike O'Brien; Jon Rudnitsky; Luke Null; Lauren Holt; Aristotle Athari; Jerry Minor;
    Dean Edwards; Jeff Richards; Ellen Cleghorne; Melanie Hutsell; Siobhan Fallon; Beth Cahill; Laura Kightlinger; Morwenna Banks; Fred Wolf; Nancy Walls|nancy carell; Mary Gross;
    Tim Kazurinsky; Brad Hall; Gary Kroeger; Robin Duke; Tony Rosato; Brian Doyle-Murray; Christine Ebersole; Charles Rocket; Denny Dillon; Gail Matthius; Ann Risley; Rich Hall;
    Pamela Stephenson; Terry Sweeney; Danitra Vance; Don Novello|father guido sarducci; Paul Shaffer; Tom Davis; Peter Aykroyd; George Coe; Michael O'Donoghue; Tom Schiller; Yvonne Hudson;
    Matthew Laurance; Patrick Weathers; Dan Vitale; A. Whitney Brown"""))],
 'wedding': [('Wedding favors', S("""Throwing rice|rice|bubbles|confetti|birdseed; Wedding arch|arch|arbor; Buffet; Appetizers|hors d'oeuvres|hors doeuvres; Dance floor; Wedding singer|singer;
    Slow dance|slow dancing; Grandparents|grandma|grandpa; Limo|limousine; Selfies|selfie; Group photos|family photos|family pictures; Corsage; Caterer|catering; Barn; Vineyard|winery;
    Beach wedding|beach; Ballroom|banquet hall; Courthouse|city hall; Garden; Suit|suits; Bow tie|tie|ties; Bridesmaid dresses; High heels|heels; Receiving line; Head table|sweetheart table;
    Kippah|yarmulke|yarmulkes; Chairs|tables|tablecloths; Bouquet toss|tossing the bouquet; Cutting the cake|cake cutting; Exchanging rings|exchange of rings; Saying "I do"|i do|i dos;
    Tissues|handkerchief; Bubbly|sparkling cider""")),
             ('Pews', S("""Aisle runner; Place cards|escort cards|name cards; Signature cocktail; Ice sculpture; Chocolate fountain; Donut wall|cupcakes|cupcake tower; Groom's cake|grooms cake; Bustle;
    Processional|recessional; Canon in D|pachelbel's canon|pachelbel; Organist|organ; Bagpipes|bagpiper; Mariachi band|mariachi; The Chicken Dance|chicken dance; Anniversary dance; Shoe game;
    Sand ceremony|unity sand; Handfasting; Jumping the broom; Tea ceremony; Ketubah; Seven blessings|sheva brachot; Bedeken|veiling ceremony; Tisch; Yichud; Circling the groom|seven circles;
    Henna|mehndi; Baraat; Wedding lasso|lazo; Wedding coins|arras; Wedding crowns|stefana; Saber arch|sword arch; Dog ring bearer|dog of honor; Plus-ones|plus one; Singles table; Card box;
    Trolley|shuttle bus|party bus; Valet|valet parking; Coat check; Disposable cameras; Drone; Last dance; Communion|mass; Elvis impersonator|elvis; Pocket square; Cufflinks; Cummerbund;
    Suspenders; Sixpence in the shoe|sixpence|penny in the shoe; Parasols|fans; Flip-flop basket|flip flops; Memorial table|empty chair; Witnesses; Florist"""))],
 'dino': [('Acrocanthosaurus', S("""Stegosaurus; Brontosaurus; Brachiosaurus; Pterodactyl|pterodactylus; Diplodocus; Ankylosaurus; Spinosaurus; Allosaurus; Apatosaurus; Iguanodon; Parasaurolophus;
    Dilophosaurus; Gallimimus; Compsognathus|compy; Pachycephalosaurus; Mosasaurus|mosasaur; Plesiosaurus|plesiosaur; Archaeopteryx; Giganotosaurus; Carnotaurus; Utahraptor; Deinonychus;
    Oviraptor; Protoceratops; Styracosaurus; Edmontosaurus; Maiasaura; Corythosaurus; Lambeosaurus; Baryonyx; Suchomimus; Therizinosaurus; Argentinosaurus; Titanosaurus|titanosaur;
    Dreadnoughtus; Patagotitan; Supersaurus; Camarasaurus; Mamenchisaurus; Megalosaurus; Albertosaurus; Gorgosaurus; Daspletosaurus; Tarbosaurus; Troodon; Microraptor; Coelophysis;
    Plateosaurus; Herrerasaurus; Eoraptor; Kentrosaurus; Euoplocephalus; Nodosaurus; Pentaceratops; Chasmosaurus; Centrosaurus; Pachyrhinosaurus; Torosaurus; Psittacosaurus; Hadrosaurus;
    Amargasaurus; Saltasaurus; Alamosaurus; Sauroposeidon; Giraffatitan; Barosaurus; Dimetrodon; Pteranodon; Quetzalcoatlus; Rhamphorhynchus; Dimorphodon; Elasmosaurus; Ichthyosaurus|ichthyosaur;
    Liopleurodon; Kronosaurus; Sarcosuchus; Deinosuchus; Majungasaurus; Cryolophosaurus; Dromaeosaurus; Yutyrannus; Nanotyrannus; Struthiomimus; Ornithomimus; Deinocheirus; Stygimoloch;
    Dracorex; Zuul; Sinosauropteryx; Gigantoraptor""")),
          ('Tanystropheus', S("""Polacanthus; Einiosaurus; Hypsilophodon; Dryosaurus; Camptosaurus; Ouranosaurus; Saurolophus; Shantungosaurus; Nigersaurus; Cetiosaurus; Postosuchus; Mapusaurus;
    Tyrannotitan; Rajasaurus; Abelisaurus; Rugops; Monolophosaurus; Yangchuanosaurus; Sinraptor; Torvosaurus; Saurophaganax; Deltadromeus; Megaraptor; Australovenator; Neovenator;
    Concavenator; Irritator; Ichthyovenator; Saurornitholestes; Atrociraptor; Pyroraptor; Dakotaraptor; Austroraptor; Buitreraptor; Sinornithosaurus; Caudipteryx; Anchiornis; Dilong; Guanlong;
    Lythronax; Teratophoneus; Alioramus; Qianzhousaurus; Citipati; Anzu; Pelecanimimus; Mononykus; Shuvuuia; Alvarezsaurus; Nothronychus; Beipiaosaurus; Segnosaurus; Erlikosaurus;
    Scelidosaurus; Scutellosaurus; Huayangosaurus; Tuojiangosaurus; Wuerhosaurus; Miragaia; Gastonia; Sauropelta; Edmontonia; Borealopelta; Pinacosaurus; Saichania; Minmi; Stegoceras;
    Leptoceratops; Zuniceratops; Kosmoceratops; Diabloceratops; Nasutoceratops; Sinoceratops; Medusaceratops; Anchiceratops; Arrhinoceratops; Thescelosaurus; Leaellynasaura; Muttaburrasaurus;
    Tenontosaurus; Brachylophosaurus; Gryposaurus; Kritosaurus; Prosaurolophus; Olorotitan; Tsintaosaurus; Charonosaurus; Hypacrosaurus; Massospondylus; Anchisaurus; Riojasaurus;
    Melanorosaurus; Vulcanodon; Shunosaurus; Omeisaurus; Jobaria; Europasaurus; Brontomerus; Futalognkosaurus; Puertasaurus; Paralititan; Rapetosaurus; Isisaurus; Opisthocoelicaudia;
    Nemegtosaurus; Dicraeosaurus; Brachytrachelopan; Bajadasaurus; Rebbachisaurus; Limaysaurus; Haplocanthosaurus; Hatzegopteryx; Tapejara; Tupandactylus; Dsungaripterus; Pterodaustro;
    Anhanguera; Ornithocheirus; Nyctosaurus; Thalassodromeus; Jeholopterus; Shonisaurus; Ophthalmosaurus; Temnodontosaurus; Nothosaurus; Placodus; Henodus; Pliosaurus; Styxosaurus;
    Thalassomedon; Globidens; Prognathodon; Platecarpus; Clidastes; Archelon; Desmatosuchus; Rutiodon"""))],
}
