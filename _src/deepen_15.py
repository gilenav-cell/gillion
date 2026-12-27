def S(t):
    return [x.strip() for x in t.replace('\n', ' ').split(';') if x.strip()]

SPEC = {
 'southpark': [('Damien', S("""Towelie; Mr. Hankey|mr hankey the christmas poo; ManBearPig; PC Principal; Tweek|tweek tweak; Craig|craig tucker; Jimmy|jimmy valmer; Timmy|timmy burch; Scott Tenorman;
    Lemmiwinks; Mr. Slave; Big Gay Al; Satan; Jesus; Saddam Hussein; Professor Chaos; Mysterion; The Coon|coon; City Wok guy|tuong lu kim|mr kim|lu kim; Starvin' Marvin|starvin marvin; Al Gore;
    Member Berries|memberberries; Officer Barbrady|barbrady; Mayor McDaniels|the mayor; Jimbo|jimbo kern; Ned|ned gerblanski; Ike|ike broflovski; Shelley|shelly marsh; Mr. Hat;
    Terrance and Phillip|terrance|phillip; Goth kids|goth kid; Underpants Gnomes|gnomes; Crab People; Randy|randy marsh; Chef; Mr. Garrison|garrison|mrs garrison; Wendy|wendy testaburger;
    Tolkien|token|token black|tolkien black; Clyde|clyde donovan; Bebe|bebe stevens; Mr. Mackey|mackey; Sharon|sharon marsh; Sheila|sheila broflovski; Gerald|gerald broflovski;
    Liane Cartman|cartman's mom|mrs cartman; Grandpa Marsh|marvin marsh; Principal Victoria; Strong Woman; God; Santa|santa claus; Scott Malkinson; Heidi Turner|heidi; Karen McCormick|karen;
    Stuart McCormick|kenny's dad; Stephen Stotch|butters' dad|mr stotch; Linda Stotch; Father Maxi; Sgt. Yates|sergeant yates; Mr. Kitty; Sparky; AWESOM-O|awesomo; Captain Hindsight;
    Mint-Berry Crunch|mintberry crunch; General Disarray|dougie; Kanye West|kanye; Tom Cruise; Mel Gibson; Michael Jackson|mr jefferson; Mecha-Streisand|barbra streisand; Woodland Critters;
    Cthulhu; Sexual Harassment Panda; Loch Ness Monster|tree fiddy; Jakovasaurs|jakovasaur; Nathan; Mimsy; Kevin Stoley; Red|rebecca tucker; Nichole|nichole daniels; Ms. Choksondik;
    Nurse Gollum; Mr. Tweak|richard tweak; Skeeter; Darryl Weathers; Ms. Crabtree|bus driver; Kyle Schwartz|cousin kyle; Trent Boyett; Gregory; The Mole|christophe|ze mole""")),
               ('Clyde Frog', S("""Dogpoo|dog poo; Jason; Annie|annie knitts; Tricia Tucker; Kevin McCormick; Carol McCormick|kenny's mom; Detective Harris; Fluffy; Mr. Twig; Mitch Conner; Cupid Me;
    Rumpertumskin; Peter Panda; Bat Dad; Thad Jarvis; Thomas Tucker|craig's dad; Laura Tucker; Steve Black|token's dad; Dr. Doctor; Miss Claridge; Mr. Derp; Mr. Adler; Mark Cotswolds;
    Bridon Gueermo; Gary Harrison; Lola; Esther; Millie; Bradley Biggle; Francis; Wing; Farmer Denkins|denkins; Pete Melman; Mike Makowski; Larry Feegan; Ugly Bob; Cornwallis; Cousin Elvin;
    Uncle Howard; Marklar; Gobbles; Chinpokomon; Henrietta|henrietta biggle; Firkle; Pete Thelman; Baahir|bahir; Jenny Simons; Sally Turner|powder; Mrs. Tweak; Dr. Mephesto's Kevin"""))],
 'travelbrand': [('Eagle Creek', S("""Norwegian|norwegian cruise line|ncl; Disney Cruise Line|disney cruise; Princess|princess cruises; Celebrity|celebrity cruises; Holland America; MSC|msc cruises;
    Viking|viking cruises; Cunard; Virgin Voyages; Booking.com|booking; Priceline; Kayak; Travelocity; Orbitz; Hotels.com; Tripadvisor|trip advisor; Airbnb; Vrbo; Hotwire; Trivago;
    Google Flights; Skyscanner; Hopper; CheapOair|cheap o air; Samsonite; Tumi; Away; Rimowa; American Tourister; Travelpro; Briggs & Riley|briggs and riley; Delsey; Monos; Calpak; Beis;
    Victorinox|swiss army; Swiss Gear|swissgear; Costco Travel; AAA|aaa travel|triple a; Viator; Trip.com; Agoda; Cheapflights; Momondo; HomeAway; Lonely Planet; Rick Steves; Expedia Cruises;
    Vera Bradley; Kenneth Cole Reaction|kenneth cole; Ricardo|ricardo beverly hills; Rockland; Coolife; Amazon Basics; Capital One Travel; Chase Travel; Amex Travel; Travelzoo; Turo;
    Margaritaville at Sea|margaritaville; Costa|costa cruises; Seabourn; Silversea; Oceania|oceania cruises; Regent Seven Seas|regent; Windstar; Azamara; Hurtigruten;
    American Cruise Lines; Lindblad|lindblad expeditions""")),
                 ('Hipmunk', S("""AmaWaterways; Uniworld; Avalon Waterways; Tauck; Ponant; Crystal Cruises; Celestyal; Marella; AIDA; TUI; Star Clippers; UnCruise; American Queen; Pullmantur;
    Explora Journeys; Paul Gauguin Cruises|paul gauguin; Quark Expeditions|quark; Atlas Ocean Voyages; Fred. Olsen|fred olsen; P&O|p and o; GetYourGuide|get your guide; Kiwi.com|kiwi; eDreams;
    Lastminute.com|lastminute; Hostelworld; Couchsurfing; Rome2Rio; FlightAware; SeatGuru; The Points Guy; Fodor's|fodors; Frommer's|frommers; Atlas Obscura; Roadtrippers; Hipcamp; Sonder; Vacasa;
    Rocketmiles; Secret Flying; Liberty Travel; Apple Vacations; Funjet; CheapTickets; OneTravel; StudentUniverse; STA Travel; Flight Centre; Webjet; MakeMyTrip; Ctrip; Despegar; Omio;
    Trainline; Wanderu; Rentalcars.com|rentalcars; HotelTonight|hotel tonight; Hartmann; Globe-Trotter; Bric's|brics; Antler; Skyway; it luggage; Heys; Lojel; Nomatic; Peak Design; Tortuga;
    Cotopaxi; Bellroy; Paravel; Arlo Skye; Carl Friedrik; Horizn Studios; Zero Halliburton|halliburton; Pelican; Level8; Kipling; Lipault; Mandarina Duck; Timbuk2; Thule; Solgaard;
    Traveler's Choice|travelers choice; Olympia"""))],
 'bridge': [('Ravenel Bridge', S("""London Bridge; Tower Bridge; Panama Canal; Suez Canal; Erie Canal; Chunnel|channel tunnel|eurotunnel; Lincoln Tunnel; Holland Tunnel; George Washington Bridge|gw bridge|gwb;
    Verrazzano Bridge|verrazzano-narrows bridge|verrazano; Bay Bridge|san francisco-oakland bay bridge; Mackinac Bridge|mackinac|big mac; Chesapeake Bay Bridge-Tunnel|cbbt|chesapeake bay bridge tunnel;
    Chesapeake Bay Bridge; Seven Mile Bridge; Sunshine Skyway|skyway bridge; Tappan Zee Bridge|tappan zee|mario cuomo bridge; Manhattan Bridge; Williamsburg Bridge; Queensboro Bridge|59th street bridge;
    Key Bridge|francis scott key bridge; Hampton Roads Bridge-Tunnel|hrbt|hampton roads bridge tunnel; Monitor-Merrimac|monitor merrimac bridge tunnel; Rialto Bridge|rialto; Bridge of Sighs;
    Ponte Vecchio; Sydney Harbour Bridge|sydney harbor bridge; Three Gorges Dam|three gorges; Aswan Dam|aswan; Grand Coulee Dam|grand coulee; Glen Canyon Dam|glen canyon; Big Dig;
    Tacoma Narrows Bridge|tacoma narrows|galloping gertie; Lake Pontchartrain Causeway|pontchartrain causeway; Edmund Pettus Bridge|edmund pettus|selma bridge; New River Gorge Bridge|new river gorge;
    Royal Gorge Bridge|royal gorge; Bixby Bridge|bixby creek bridge; Coronado Bridge; Zakim Bridge|zakim; Ben Franklin Bridge|benjamin franklin bridge; Walt Whitman Bridge;
    Delaware Memorial Bridge; Ambassador Bridge; Rainbow Bridge; Peace Bridge; Confederation Bridge; Lions Gate Bridge|lions gate; Charles Bridge; Pont Neuf; Millau Viaduct; Westminster Bridge;
    Millennium Bridge; Grand Canal; Love Canal; Intracoastal Waterway|intracoastal; C&O Canal|chesapeake and ohio canal; Cape Cod Canal; Soo Locks; Welland Canal; Eisenhower Tunnel;
    Fort McHenry Tunnel; Baltimore Harbor Tunnel|harbor tunnel; Ted Williams Tunnel; Detroit-Windsor Tunnel; Gotthard Tunnel|gotthard base tunnel; Mont Blanc Tunnel; Bosphorus Bridge;
    Oroville Dam; Shasta Dam; Bonneville Dam; Itaipu Dam|itaipu; Woodrow Wilson Bridge|wilson bridge; Arlington Memorial Bridge|memorial bridge; James River Bridge; Throgs Neck Bridge|throgs neck;
    Whitestone Bridge; Triborough Bridge|rfk bridge|triborough""")),
            ('Corinth Canal', S("""Akashi Kaikyo Bridge|akashi kaikyo; Oresund Bridge|oresund; Vasco da Gama Bridge; 25 de Abril Bridge; Chain Bridge; Stari Most|mostar bridge; Forth Bridge;
    Clifton Suspension Bridge; Iron Bridge; Menai Bridge; Humber Bridge; Gordie Howe Bridge; Blue Water Bridge; Capilano Suspension Bridge|capilano; Vincent Thomas Bridge;
    Richmond-San Rafael Bridge; Carquinez Bridge; Astoria-Megler Bridge; St. Johns Bridge; Deception Pass Bridge|deception pass; Longfellow Bridge; Newport Bridge|pell bridge; Bourne Bridge;
    Sagamore Bridge; Bayonne Bridge; Goethals Bridge; Outerbridge Crossing; Pulaski Skyway; Kosciuszko Bridge; Hell Gate Bridge|hell gate; High Bridge; Roebling Bridge; Eads Bridge;
    Chain of Rocks Bridge; Hernando de Soto Bridge; Huey P. Long Bridge; Crescent City Connection; Talmadge Bridge; Sidney Lanier Bridge; Dames Point Bridge; Bridge of Lions;
    Rickenbacker Causeway; Rideau Canal; Dismal Swamp Canal; Canal du Midi; Manchester Ship Canal; Kariba Dam; Tarbela Dam; Grand Ethiopian Renaissance Dam|gerd; Vajont Dam; Teton Dam;
    South Fork Dam|johnstown dam; St. Francis Dam; Norris Dam; Fontana Dam; Wilson Dam; Fort Peck Dam; Garrison Dam; Roosevelt Dam; Parker Dam; Davis Dam; Folsom Dam;
    O'Shaughnessy Dam|hetch hetchy; Sumner Tunnel; Callahan Tunnel; Caldecott Tunnel; Zion-Mount Carmel Tunnel|zion tunnel; Seikan Tunnel; Laerdal Tunnel; Simplon Tunnel; Blackwall Tunnel;
    Thames Tunnel; Hoosac Tunnel; Moffat Tunnel; Squirrel Hill Tunnel; Fort Pitt Tunnel; Liberty Tunnel; Big Walker Mountain Tunnel; East River Mountain Tunnel; Cumberland Gap Tunnel;
    Anton Anderson Memorial Tunnel|whittier tunnel; Cu Chi tunnels|cu chi"""))],
 'prison': [('Terre Haute', S("""Sing Sing; San Quentin; Folsom|folsom prison; Attica; Leavenworth; Guantanamo Bay|gitmo|guantanamo; Azkaban; Arkham Asylum|arkham; ADX Florence|supermax|florence;
    Angola|louisiana state penitentiary; Pelican Bay; Joliet; Eastern State Penitentiary|eastern state; Fox River; Litchfield; Oz|oswald state; Tower of London; The Bastille|bastille;
    Robben Island; Devil's Island; Chateau d'If; Abu Ghraib; Hanoi Hilton; Stalag 13|stalag 17|stalag; Colditz; The Gulag|gulag; Cook County Jail|cook county; Mayberry jail|mayberry;
    Shutter Island|ashecliffe; Camp Green Lake; Springfield Penitentiary; Cold Mountain Penitentiary|the green mile|green mile; Newgate; Parchman|mississippi state penitentiary;
    Huntsville|walls unit; Stateville; Marion; Mansfield Reformatory|ohio state reformatory|mansfield; Moundsville|west virginia penitentiary; Brushy Mountain;
    Clinton Correctional|dannemora|clinton; Auburn; Tent City; Red Onion|red onion state prison; CECOT; Evin Prison|evin; Lubyanka; Spandau; Blackgate; Belle Reve; The Raft|raft;
    Phantom Zone; Impel Down; Sona; Iron Heights; Twin Towers jail|men's central jail|la county jail; MDC Brooklyn|metropolitan detention center; Butner; Otisville; Chino; Soledad;
    Corcoran; Lompoc; Monopoly jail|jail in monopoly|go to jail""")),
            ('Wentworth', S("""Marshalsea; Fleet Prison; The Clink|clink; Wormwood Scrubs; Pentonville; Belmarsh; Strangeways; Dartmoor; Kilmainham Gaol|kilmainham; Crumlin Road Gaol|crumlin road;
    The Maze|long kesh|maze prison; Landsberg; Port Arthur; Fremantle Prison|fremantle; Pentridge; Old Melbourne Gaol; Kingston Penitentiary|kingston pen; Don Jail; Millhaven; Carandiru;
    La Sante; Black Dolphin; Butyrka; Bang Kwang|bangkok hilton; Tadmor; Sednaya; Bilibid; Terminal Island; Allenwood; Fort Dix; Raiford|florida state prison; Menard; Pontiac;
    Green Haven; Bedford Hills; Elmira; Graterford; Holmesburg; Walla Walla|washington state penitentiary; McNeil Island; Deer Lodge; Yuma Territorial Prison|yuma; Wallens Ridge;
    Mecklenburg; Virginia State Penitentiary; Lorton; Stryker's Island|strykers island; The Vault; Takron-Galtos; Butcher Bay; Fiorina 161; The Kyln|kyln; Nurmengard; Stockton;
    HMP Slade|slade prison"""))],
 'cleaning': [('Air Wick', S("""Mr. Clean|mr clean; Windex; Dawn; Febreze; Gain; Downy; OxiClean|oxi clean; Pine-Sol|pine sol; Swiffer; Cascade; Palmolive; Ajax; Comet; Arm & Hammer|arm and hammer;
    Persil; Purex; Snuggle; Bounce; Shout; Resolve; Scrubbing Bubbles; Formula 409|409; Fantastik; Simple Green; Method; Mrs. Meyer's|mrs meyers|meyers; Seventh Generation; Pledge;
    Murphy Oil Soap|murphy's oil soap|murphys; Bona; Soft Scrub; Bar Keepers Friend|barkeepers friend; Bon Ami; CLR; Drano; Liquid-Plumr|liquid plumber|liquid plumr; Easy-Off|easy off;
    Brillo; S.O.S|sos pads|sos; Scotch-Brite|scotch brite; O-Cedar|o cedar; Fabuloso; Borax|20 mule team; Woolite; Dreft; Cheer; Wisk; Finish; Jet-Dry|jet dry; Magic Eraser;
    Scrub Daddy; The Pink Stuff|pink stuff; Kaboom; Tilex; Spic and Span; Goo Gone; Lime-A-Way|lime away; Zep; Spray 'n Wash|spray n wash; Bounty; Brawny; Dyson; Shark; Roomba|irobot;
    Hoover; Libman; Renuzit; Suavitel; Zote; Fels-Naptha|fels naptha; Ariel; Foca; Clorox 2; Old English; Weiman; Mop & Glo|mop and glo; Endust; Armor All; Microban; Odoban;
    Affresh; Lemi Shine; Dr. Bronner's|dr bronners; Honest Company|honest; Babyganics; Blueland; Dropps""")),
              ('ECOS', S("""Lestoil; X-14; Ivory Snow; Surf; Xtra; Final Touch; Cling Free; Static Guard; Niagara|niagara starch; Faultless; Carbona; Zout; Grandma's Secret; Tru Earth; Branch Basics; Puracy;
    Better Life; Biokleen; Electrasol; Glisten; Pinalen; Mistolin; Mean Green; Krud Kutter; Greased Lightning; Calgon; Rejuvenate; Wright's|wrights silver cream; Brasso; Tarn-X|tarnx;
    Scott's Liquid Gold|liquid gold; Guardsman; Turtle Wax; Meguiar's|meguiars; Sprayway; Glass Plus; Invisible Glass; Vanish; Harpic; Domestos; Dettol; 2000 Flushes; Ty-D-Bol|tidy bowl;
    Sani-Flush; The Works; Iron Out; Whink; Rid-X|ridx; Green Gobbler"""))],
}
