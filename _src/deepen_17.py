def S(t):
    return [x.strip() for x in t.replace('\n', ' ').split(';') if x.strip()]

SPEC = {
 'icecream': [('Red velvet', S("""Chocolate chip; Fudge ripple|fudge swirl; Caramel swirl|caramel; Banana; Peach; Cherry; Blueberry; Raspberry; Lemon; Mango; Coconut; Pumpkin|pumpkin pie;
    Peppermint|candy cane|peppermint stick; Eggnog; Butterscotch; Toffee|heath bar|english toffee; Brownie|chocolate fudge brownie|fudge brownie; Chunky Monkey; Phish Food; Half Baked; Superman;
    Bubblegum|bubble gum; Cotton candy; Rainbow sherbet; Orange sherbet; Green tea|matcha; Cinnamon; Cheesecake|strawberry cheesecake; Key lime pie|key lime; Banana split; Cake batter; Mocha;
    Espresso; Dark chocolate; White chocolate; Peanut butter; Chocolate peanut butter; Snickers; M&M; Butterfinger; Watermelon; Grape; Blackberry; Sweet cream; Malt|malted milk|chocolate malt;
    Maple walnut; Black cherry; Almond|chocolate almond; Tiramisu; Gingerbread; Mississippi mud; Death by chocolate; Americone Dream; Tonight Dough; Chubby Hubby; Honey; Lavender|honey lavender;
    Cookie butter|biscoff; Churro; Horchata; Ube; Thin mint|girl scout cookie; Maple bacon|bacon; Vanilla bean; Dulce de leche; Pralines and cream|praline pecan; Strawberry shortcake""")),
              ('Lime sherbet', S("""Blue moon; Spumoni; Tutti frutti; Red bean; Taro; Black sesame; Earl Grey; Chai; Cereal milk; Bear claw; Tin roof; Stracciatella; Fior di latte; Gianduja; Amarena;
    Daiquiri ice; Jamoca|jamoca almond fudge; Gold Medal Ribbon; Butter brickle; Grape-Nut|grapenut; Black walnut; Teaberry; Huckleberry; Marionberry; Passion fruit; Guava; Lychee; Avocado;
    Sweet corn; Olive oil; Bourbon|whiskey; Guinness|stout; Brown butter; Playdough; Kulfi; Saffron; Cardamom; Thai tea; Jackfruit; Licorice|black licorice"""))],
 'otc': [('Visine', S("""Aleve; Motrin; Bayer|aspirin|bayer aspirin; Excedrin; Pepto-Bismol|pepto; Tums; NyQuil; DayQuil; Mucinex; Robitussin; Sudafed; Claritin; Zyrtec; Allegra; Flonase; Imodium; Dramamine;
    Neosporin; Cortizone|cortizone 10|hydrocortisone; Rolaids; Alka-Seltzer|alka seltzer; Zantac; Pepcid; Prilosec; Nexium; Miralax; Dulcolax; Ex-Lax|ex lax; Metamucil; Gas-X|gas x; Beano; Anbesol;
    Chloraseptic; Halls; Ricola; Cepacol; Vicks|vicks vaporub|vaporub; Theraflu; Emergen-C|emergen c; Airborne; Zicam; Cold-Eeze; Afrin; Nasacort; Unisom; ZzzQuil; Melatonin; Midol; Pamprin;
    Monistat; Vagisil; Azo; Preparation H; Icy Hot; Bengay; Biofreeze; Salonpas; Aspercreme; Voltaren; Tiger Balm; Bactine; Band-Aid|band aid; Hydrogen peroxide|peroxide; Rubbing alcohol;
    Calamine lotion|calamine|caladryl; Gold Bond; Lotrimin; Lamisil; Tinactin; A+D ointment|a and d; Aquaphor; Vaseline; Carmex; ChapStick|chap stick; Blistex; Abreva; Debrox; Systane;
    Clear Eyes; Benefiber; Colace; Milk of Magnesia|phillips milk of magnesia; Mylanta; Maalox; Gaviscon; Prevacid; Tagamet; Nicorette; NicoDerm|nicotine patch; Rogaine; Plan B; Narcan;
    Delsym; Dimetapp; Children's Tylenol; Pedialyte; Zarbee's|zarbees; Centrum; Flintstones vitamins|flintstones; Vitamin C; Zinc; Epsom salt; Witch hazel; Listerine; Dr. Scholl's|dr scholls;
    Selsun Blue; Nizoral; Breathe Right|nasal strips; Saline spray|ocean spray|simply saline; Tucks; Blue-Emu|blue emu; Mederma; Polident; Fixodent; Tylenol PM; Advil PM""")),
         ('Desitin', S("""Goody's|goodys powder; BC Powder; Stanback; Anacin; Bufferin; Ecotrin; Percogesic; Sominex; Nytol; NoDoz; Vivarin; Dexatrim; Chlor-Trimeton; Tavist; Drixoral; Actifed; NasalCrom;
    Sucrets; Fisherman's Friend|fishermans friend; Luden's|ludens; Kank-A; Zilactin; Gly-Oxide; Peroxyl; Auro-Dri; Murine; Opcon-A; Zaditor; Pataday; Alaway; Naphcon-A; ThermaCare;
    Absorbine Jr.|absorbine; Mineral Ice; Capzasin; Zostrix; Mentholatum; Ivarest; Tecnu; Solarcaine; Dermoplast; New-Skin|liquid bandage; Emetrol; Nauzene; Zegerid; Xyzal; Alavert; Kaopectate;
    Senokot; Bonine; Primatene Mist|primatene; Bronkaid; Coricidin; Triaminic; Mylicon; Hyland's|hylands; Oscillococcinum|boiron; Sambucol; Doan's|doans; Anusol; Citrucel; Similasan; Rohto;
    Little Remedies; Efferdent; Orabase; Biotene; Desenex; Cortaid; Eucerin"""))],
 'chips': [('Santitas', S("""Pringles; Ruffles; Fritos; Tostitos; SunChips|sun chips; Funyuns; Cape Cod; Kettle Brand|kettle chips|kettle; Utz; Wise; Herr's|herrs; Takis; Popchips; Stacy's|stacys pita chips;
    Bugles; Combos; Chex Mix; Gardetto's|gardettos; Munchies; Smartfood; Pirate's Booty|pirates booty; SkinnyPop|skinny pop; Boom Chicka Pop|boomchickapop; Orville Redenbacher's|orville redenbacher;
    Pop Secret; Cracker Jack; Goldfish; Cheez-It|cheez its; Ritz; Triscuit; Wheat Thins; Snyder's|snyders of hanover; Rold Gold; Dot's Pretzels|dots; Zapp's|zapps; Miss Vickie's|miss vickies;
    Terra; PopCorners; Veggie Straws|sensible portions; Harvest Snaps; Late July; Garden of Eatin'; On the Border; Siete; Sabritas; Chester's|chesters; Corn Nuts; Planters; Munchos; Lance; Tom's;
    Pepperidge Farm; Club crackers|club; Town House; Saltines|premium saltines; Quaker rice cakes|rice cakes; Pretzel Crisps|snack factory; Lay's Stax|stax; Trader Joe's|trader joes;
    Kirkland; Great Value; Act II; Andy Capp's|andy capps hot fries; Hippeas; Beanitos; Food Should Taste Good; Boulder Canyon; Deep River; Good Health; Blue Diamond; David|david sunflower seeds;
    Wonderful Pistachios; Jays; Golden Flake; Grippo's|grippos; Old Dutch; Better Made; Tim's Cascade|tims; Martin's|martins; Route 11|route 11 chips""")),
           ('Mister Bee', S("""Bachman; Mikesell's|mikesells; Xochitl; Calidad; Juanita's|juanitas; El Milagro; Barcel; Rancheritos; Churrumais; Baken-Ets; Mac's|macs pork rinds; Tato Skins; O'Boisies;
    Chicken in a Biskit; Better Cheddars; Sociables; Zesta; Carr's|carrs; Mary's Gone Crackers; Simple Mills; Good Thins; Lundberg; Charles Chips; Middleswarth; Gibble's|gibbles; Wachusett;
    Humpty Dumpty; Hawaiian Kettle Style|hawaiian chips; Maui Style; Lesser Evil; Pipcorn; Walkers; Tayto; Smith's|smiths; Calbee; Jagabee; Koikeya; Want Want; Jack 'n Jill|jack n jill;
    Piattos; Chippy; Oishi; Kurkure; Haldiram's|haldirams; Bamba; Bissli; Osem"""))],
 'insurance': [('Elephant', S("""Allstate; Liberty Mutual; Farmers; Nationwide; USAA; Travelers; Aflac; MetLife; Prudential; New York Life; Northwestern Mutual; MassMutual;
    Blue Cross Blue Shield|blue cross|bcbs|anthem blue cross; Aetna; Cigna; UnitedHealthcare|united healthcare|united health; Humana; Kaiser Permanente|kaiser; Anthem; Erie Insurance|erie;
    The General|general; Esurance; Safeco; AAA|triple a; Amica; The Hartford|hartford; Chubb; AIG; Lloyd's of London|lloyds; Mutual of Omaha; Colonial Penn; Lincoln Financial; John Hancock;
    Guardian Life|guardian; Principal Financial|principal; Transamerica; Pacific Life; Allianz; AXA; Zurich; Berkshire Hathaway; Lemonade; Molina; Ambetter|centene; Tricare; Delta Dental; VSP;
    Globe Life; Gerber Life; American Family|amfam; Auto-Owners|auto owners; Kemper; Mercury Insurance|mercury; 21st Century; Direct Auto|direct general; Dairyland; National General; Hagerty;
    Genworth; Assurant; Asurion; Trupanion; Healthy Paws; Primerica; Thrivent; Physicians Mutual; Bankers Life; Colonial Life; Sun Life; Unum; Sentara|sentara health plans; Oscar Health;
    WellCare; Medicare; Medicaid; AARP; SelectQuote; Policygenius; Root Insurance; Hippo Insurance; Shelter Insurance; Country Financial; Plymouth Rock; NJM; Citizens Property Insurance;
    Foremost; Bristol West; Infinity Insurance; Grange Insurance|grange""")),
               ('Optima', S("""Auto Club Group; Arbella; MAPFRE; Tower Hill; Alfa Insurance|alfa; Tennessee Farmers; Rockingham Insurance|rockingham; Northern Neck Insurance|northern neck; Penn National;
    Donegal; Encompass; Horace Mann; SquareTrade; Embrace Pet Insurance; Fetch|petplan; Figo; Jewelers Mutual; Ethos; Haven Life; Bestow; Banner Life; Protective Life; Knights of Columbus;
    WoodmenLife|woodmen of the world; Modern Woodmen; American Income Life; Liberty National; Washington National; Ameritas; Securian; Symetra; Brighthouse Financial|brighthouse; Equitable;
    Voya; Manulife; Aviva; Legal & General; Admiral; Direct Line; Churchill; Tokio Marine; Ping An; Munich Re; Swiss Re; Hiscox; Clearcover; Metromile; Stillwater; American Modern; Cincinnati Insurance;
    Utica National; CSAA; Wawanesa; Pemco; Sentry Insurance; Acuity Insurance; West Bend; Frankenmuth; Highmark; Premera; Regence; Florida Blue; Horizon Blue Cross|horizon; Excellus; EmblemHealth;
    Healthfirst; Fidelis Care|fidelis; Harvard Pilgrim; Tufts Health Plan; Priority Health; Medica; HealthPartners; SelectHealth; Geisinger; UPMC Health Plan|upmc; Health Net; Amerigroup;
    Virginia Premier"""))],
 'disneyride': [('Mickey & Minnie\'s Runaway Railway', S("""It's a Small World|small world; Splash Mountain; Big Thunder Mountain|big thunder mountain railroad|thunder mountain; Jungle Cruise; Dumbo|dumbo the flying elephant;
    Peter Pan's Flight|peter pan; Mad Tea Party|teacups|tea cups; Matterhorn|matterhorn bobsleds; Indiana Jones Adventure|indiana jones; Star Tours; Tower of Terror|twilight zone tower of terror;
    Rock 'n' Roller Coaster|rockin roller coaster|rock n roller coaster; Expedition Everest|everest; Kilimanjaro Safaris|safari; Flight of Passage|avatar flight of passage|avatar; Na'vi River Journey;
    Soarin'|soarin|soaring; Test Track; Spaceship Earth|epcot ball; Mission: Space|mission space; Frozen Ever After|frozen; Living with the Land; The Seas with Nemo & Friends|nemo;
    Journey into Imagination|figment; Guardians of the Galaxy: Cosmic Rewind|cosmic rewind|guardians of the galaxy; Remy's Ratatouille Adventure|ratatouille; Rise of the Resistance;
    Millennium Falcon: Smugglers Run|smugglers run|millennium falcon; Slinky Dog Dash|slinky dog; Toy Story Mania|toy story midway mania; Seven Dwarfs Mine Train|mine train;
    Tron Lightcycle Run|tron; Tiana's Bayou Adventure|tianas; Buzz Lightyear's Space Ranger Spin|buzz lightyear|astro blasters; Astro Orbiter; PeopleMover|people mover; Carousel of Progress;
    Monsters Inc. Laugh Floor|laugh floor; Enchanted Tiki Room|tiki room; Country Bear Jamboree|country bears; Hall of Presidents; Tom Sawyer Island; Swiss Family Treehouse;
    Magic Carpets of Aladdin|magic carpets; Walt Disney World Railroad|disneyland railroad|train; Carousel|prince charming regal carrousel|king arthur carrousel;
    The Many Adventures of Winnie the Pooh|winnie the pooh; Under the Sea: Journey of the Little Mermaid|little mermaid; The Barnstormer|barnstormer; Mr. Toad's Wild Ride|mr toad;
    Snow White's Enchanted Wish|snow white's scary adventures|snow white; Autopia|tomorrowland speedway|speedway; Finding Nemo Submarine Voyage|submarine voyage|submarines; Monorail; Skyliner;
    Radiator Springs Racers|cars ride; Incredicoaster|california screamin; Grizzly River Run; Guardians of the Galaxy: Mission Breakout|mission breakout; Web Slingers; Mickey's PhilharMagic|philharmagic;
    Muppet Vision 3D|muppets; Fantasmic; Dinosaur|countdown to extinction; It's Tough to Be a Bug; Festival of the Lion King; Turtle Talk with Crush|turtle talk; Liberty Square Riverboat|riverboat;
    Mark Twain Riverboat; Pinocchio's Daring Journey; Alice in Wonderland; Casey Jr. Circus Train|casey jr; Storybook Land Canal Boats|storybook land; Roger Rabbit's Car Toon Spin|roger rabbit;
    Gran Fiesta Tour|three caballeros; Journey of Water; Zootopia: Hot Pursuit|zootopia""")),
                ('Sorcerers of the Magic Kingdom', S("""Pixar Pal-A-Round|mickey's fun wheel; Mater's Junkyard Jamboree; Luigi's Rollickin' Roadsters; Goofy's Sky School; Silly Symphony Swings; Jumpin' Jellyfish;
    Golden Zephyr; Monsters Inc. Mike & Sulley to the Rescue; Great Movie Ride; Backlot Tour|studio backlot tour; Honey I Shrunk the Audience; Captain EO; Horizons; World of Motion; Body Wars;
    Maelstrom; Universe of Energy|ellen's energy adventure; Stitch's Great Escape|alien encounter; 20,000 Leagues Under the Sea|20000 leagues; Skyway; If You Had Wings; Mission to Mars;
    America Sings; Adventure Thru Inner Space; Rocket Rods; Primeval Whirl; TriceraTop Spin; Finding Nemo: The Big Blue and Beyond|finding nemo the musical; Maharajah Jungle Trek;
    Gorilla Falls Exploration Trail|gorilla falls; Wildlife Express Train; Impressions de France; Reflections of China; The American Adventure|american adventure; Awesome Planet;
    Lightning McQueen's Racing Academy; Enchanted Tales with Belle; Davy Crockett's Explorer Canoes|explorer canoes; Sailing Ship Columbia; Tarzan's Treehouse|adventureland treehouse;
    Gadget's Go Coaster|chip n dale's gadget coaster; Great Moments with Mr. Lincoln; Mystic Manor; Journey to the Center of the Earth; Pooh's Hunny Hunt; Crush's Coaster; Big Grizzly Mountain;
    Phantom Manor; Sindbad's Storybook Voyage; Rapunzel's Lantern Festival; Summit Plummet; Crush 'n' Gusher"""))],
 'fictdog': [('Shiloh', S("""Bluey; Bingo; Dug; Slinky Dog|slinky; Max; Duke; Pongo; Perdita; Copper; Dodger; Nana; Zero; Sparky; Chance; Shadow; Milo; Frank the Pug|frank; Buddy; Fang; Fluffy; White Fang;
    Buck; Fido; Spot; Rover; Courage the Cowardly Dog|courage; Scrappy-Doo|scrappy doo|scrappy; Droopy; Huckleberry Hound; Astro; Muttley; Underdog; McGruff|mcgruff the crime dog;
    Bullseye|target dog; Taco Bell Chihuahua|taco bell dog; Comet; Jake the Dog|jake; Mr. Peabody|peabody; Gromit; Snowy; Dogbert; Marmaduke; Sandy; PAW Patrol|paw patrol pups; Chase; Marshall;
    Skye; Rubble; Martha; Biscuit; Enzo; Bailey; Bella; Skip; Togo; Daisy; Brandy; Stella; Lucky; Tiger; Rex; Cerberus; Lady; Tramp; Bolt; Balto; Hachi|hachiko; Hooch; Cujo; Wishbone;
    Brian Griffin|brian; Santa's Little Helper; Odie; Blue; Pluto; Goofy; Toto; Lassie; Beethoven; Old Yeller; Air Bud; Marley; Benji; Rin Tin Tin; Petey; Einstein""")),
             ('Itchy', S("""Mr. Peanutbutter|mr peanutbutter; Hong Kong Phooey; The Poky Little Puppy|poky little puppy|pokey little puppy; Old Dan and Little Ann|old dan|little ann;
    Walter the Farting Dog; Hank the Cowdog; Dogmeat; Amaterasu; Verdell; Copernicus; Nanook; Asta; Sprocket; Rowlf|rowlf the dog; Barkley; Dynomutt; Augie Doggie; Deputy Dawg; Spuds MacKenzie;
    Nipper; Dreyfuss; Porkchop; Spunky; Seymour; Ladybird; Krypto|krypto the superdog; Ace the Bat-Hound|ace; Lockjaw; Cheddar; Paul Anka; Wilfred; Baxter; Bruiser|bruiser woods; Puffy;
    Jerry Lee; Sounder; Ribsy; Mudge; McDuff; Kipper; Dog Man; K.K. Slider|kk slider; Isabelle; Duck Hunt dog; Percy; Little Brother; Scamp; Jock; Trusty; Gidget; Argos"""))],
}
