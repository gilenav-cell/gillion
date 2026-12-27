def S(t):
    return [x.strip() for x in t.replace('\n', ' ').split(';') if x.strip()]

SPEC = {
 'nut': [('Acorn', S("""Buckeye|horse chestnut; Lug nut; Wing nut; Hex nut; Palm nut""")),
         ('Heartnut', S("""Mongongo nut|mongongo; Paradise nut|sapucaia; Karuka; Yeheb nut|yeheb; Bambara groundnut|bambara; Breadnut|maya nut|ramon nut; Hican; Bitternut|bitternut hickory;
    Mockernut; Nangai nut|canarium nut; Okari nut; Oyster nut; Souari nut; Gabon nut|coula; Earthnut|pignut; Red walnut"""))],
 'pitch': [('Spitball', S("""Wild pitch; Four-seam fastball|four seamer|four seam|4 seam; Slow curve|slow curveball""")),
           ('Pitchout', S("""Fosh; Emery ball|scuffball; Shine ball; Death ball; Hesitation pitch; Quick pitch; Drop ball|dropball; Knuckle change"""))],
 'fbpos': [('Fullback', S("""Free safety; Strong safety; Middle linebacker|mike linebacker; Outside linebacker; Nose tackle|nose guard; Halfback; Tailback; Slot receiver|slot; Punt returner;
    Edge rusher|edge; Left tackle|right tackle""")),
           ('Gunner', S("""H-back; Split end; Flanker; Wingback; Dimeback|dime back; Upback|personal protector; Jammer; Kickoff specialist"""))],
 'trackfield': [('Cross country', S("""100-yard dash|100 yard dash|hundred yard dash; 3,000 meters|3000 meters|3000m|3k""")),
                ('Wheelchair racing', S("""50 km race walk|50k race walk; 55 meters|55m|55 meter dash; 500 meters|500m; 4x1600 relay|4xmile relay|4x mile; Swedish relay; Standing high jump;
    Standing triple jump; Club throw; Octathlon"""))],
 'punct': [('Bullet point', S("""Minus sign|minus; Check mark|checkmark; Upside-down question mark|inverted question mark|upside down question mark; Pound sterling sign|british pound sign|pound symbol;
    Registered trademark symbol|registered symbol|registered sign; Plus-minus sign|plus or minus|plus minus; Not equal sign|does not equal|not equals; Square root sign|radical sign|square root;
    Yen sign|yen""")),
           ('Infinity sign', S("""Upside-down exclamation point|inverted exclamation point|upside down exclamation point; Approximately equal sign|approximately sign|almost equal; Dagger|obelisk;
    Double dagger; Guillemets; Cedilla; Circumflex; Macron; Prime symbol|prime mark; Numero sign; Per mille sign|per mille; Lozenge; Asterism; Manicule|index symbol; Ditto mark|ditto;
    Therefore sign|therefore; Shekel sign|shekel; Rupee sign|rupee; Won sign"""))],
 'beefcut': [('Sirloin tip', S("""Top sirloin; Tenderloin|beef tenderloin; Top round; Bottom round; Eye of round|eye round; Plate ribs|dino ribs""")),
             ('Ball tip', S("""Club steak; Flanken|flanken ribs; Short loin; Shoulder clod|clod; Mock tender; Teres major|petite tender; Spider steak|oyster steak; Baseball steak|baseball cut;
    Seven-bone roast|7-bone roast|seven bone; Cross rib roast|cross rib; Kidney; Tendon; Silverside; Topside; Navel; Knuckle"""))],
 'greys': [('Shane Ross', S("""Jo Wilson; Maggie Pierce; Amelia Shepherd; Andrew DeLuca; Stephanie Edwards; Ben Warren; Nathan Riggs; Tom Koracick; Atticus Lincoln|link; Levi Schmitt|glasses;
    Winston Ndugu; Catherine Fox|catherine avery; Ellis Grey; Denny Duquette; Zola; Teddy Altman; Addison Montgomery; Preston Burke; Erica Hahn; Cormac Hayes|mcwidow; Nick Marsh;
    Carina DeLuca; Heather Brooks; Penny Blake; Nico Kim; Taryn Helm; Thatcher Grey; Adele Webber; Henry Burton; Sadie Harris; Megan Hunt; Nicole Herman; Eliza Minnick; Simone Griffith;
    Lucas Adams; Mika Yasuda; Jules Millin; Blue Kwan|benson kwan""")),
           ('Harriet Kepner-Avery', S("""Reed Adamson; Charles Percy; Gary Clark; Nurse Olivia|olivia harper; Nurse Tyler|tyler christian; Bokhee; Rebecca Pope|ava; Finn Dandridge; Dylan Young;
    Hannah Davies; Mary Portman; Sydney Heron; Colin Marlow; Harper Avery; Robert Stark; Lucy Fields; Eli Lloyd; Carolyn Shepherd; Carlos Torres; Matthew Taylor; Paul Stadler; Alana Cahill;
    Isaac Cross; Sam Bello; Vik Roy; Marie Cerone; Betty Nelson|brittany dickinson; Leo Hunt; Allison Hunt; Scout Lincoln|scout; Luna Ashton|luna; Kai Bartley; Michael Lin; David Hamilton;
    Lauren Boswell; Jimmy Evans; Evelyn Hunt; Barbara Robbins; Casey Parker; Dahlia Qadri; Zander Perez; Susan Grey; Louise O'Malley"""))],
 'agency': [('Census Bureau', S("""Space Force; National Guard; US Marshals|marshals service|u.s. marshals; Border Patrol; ICE|immigration and customs enforcement; Secret Service;
    Social Security Administration|social security|ssa; Medicare|cms|medicaid; USDA|department of agriculture|agriculture; Veterans Affairs|va|veterans administration;
    HUD|housing and urban development; Federal Reserve|the fed; FDIC; FCC; FTC|federal trade commission; SEC|securities and exchange commission; FAA; NTSB; OSHA; NIH|national institutes of health;
    NOAA; National Park Service|park service|nps; Forest Service|us forest service; Army Corps of Engineers|corps of engineers; DARPA; Amtrak; Smithsonian; Library of Congress; US Mint|the mint;
    Patent Office|uspto|patent and trademark office; CFPB|consumer financial protection bureau; EEOC; USAID; NCIS; Capitol Police; AmeriCorps; Surgeon General; NSF|national science foundation;
    Small Business Administration|sba; Customs and Border Protection|cbp|customs; Department of Energy|energy department; Department of Education|education department;
    Department of Transportation|dot|transportation department; Department of Labor|labor department; Department of Commerce|commerce department; Department of the Interior|interior department;
    Health and Human Services|hhs; Fish and Wildlife Service|fish and wildlife; Bureau of Land Management|blm; Bureau of Prisons|federal bureau of prisons; National Archives;
    Nuclear Regulatory Commission|nrc; Army Reserve|reserves; Air National Guard; Merchant Marine""")),
            ('Selective Service', S("""National Geospatial-Intelligence Agency|nga; National Reconnaissance Office|nro; Defense Intelligence Agency|dia; Director of National Intelligence|odni|dni;
    CISA|cybersecurity and infrastructure security agency; Postal Inspection Service|postal inspectors; Federal Protective Service; Public Health Service; Bureau of Labor Statistics|bls;
    NIST|national institute of standards and technology; Bureau of Indian Affairs|bia; Indian Health Service; Bureau of Reclamation; US Geological Survey|usgs; Bureau of Engraving and Printing;
    Copyright Office; FERC|federal energy regulatory commission; NLRB|national labor relations board; Federal Housing Administration|fha; Consumer Product Safety Commission|cpsc; NHTSA;
    Office of Management and Budget|omb; Joint Chiefs of Staff|joint chiefs; National Security Council|nsc; Tennessee Valley Authority|tva; Export-Import Bank|ex-im bank;
    National Endowment for the Arts|nea; Federal Election Commission|fec; CFTC|commodity futures trading commission; FinCEN; Defense Logistics Agency; Missile Defense Agency; Civil Air Patrol;
    Park Police|us park police; Voice of America; Railroad Retirement Board; Office of Personnel Management|opm; General Services Administration|gsa; Pension Benefit Guaranty Corporation|pbgc"""))],
 'babygear': [('Sleep sack', S("""Car seat; Bottles|baby bottles; Wipes|baby wipes; Pacifier|binky; Onesies|onesie; High chair|highchair; Bassinet; Blankets|baby blanket|blanket; Baby monitor|monitor;
    Diaper bag; Changing table; Swing|baby swing; Bouncer|bouncy seat; Pack 'n Play|pack and play|playpen|playard; Breast pump|pump; Bibs|bib; Burp cloths|burp rags|burp cloth; Rattle;
    Teether|teething ring|teething toys; Mobile; Rocking chair|glider|rocker; Baby carrier|carrier|babybjorn|ergobaby; Swaddle|swaddles; Diaper cream|butt paste|desitin|rash cream;
    Thermometer; Nail clippers; Nasal aspirator|snot sucker|nosefrida|bulb syringe; Humidifier; Night light|nightlight; Sound machine|white noise machine; Bottle warmer; Sterilizer|bottle sterilizer;
    Nursing pillow|boppy; Baby bathtub|baby tub|bath tub; Baby shampoo|baby wash|shampoo; Baby lotion|lotion; Hooded towel|towels; Washcloths; Hats|baby hat; Mittens|scratch mittens;
    Baby gate|gate; Outlet covers|baby proofing|babyproofing|cabinet locks; Walker; Jumper|jumperoo|doorway jumper|johnny jump up; Play mat|activity gym|play gym; Toys; Books|board books;
    Stuffed animal|teddy bear|lovey; Diaper pail|diaper genie; Crib mattress|mattress; Crib sheets|sheets; Dresser; Hamper; Sippy cup; Bottle brush; Drying rack; Clothes|baby clothes;
    Pajamas|sleepers|footie pajamas; Baby shoes|shoes|booties; Laundry detergent|dreft; Changing pad; Cloth diapers; Jogging stroller; Baby book|memory book; Nursing bra; Minivan|bigger car;
    Baby oil; Vaseline|aquaphor; Hairbrush|baby brush|comb; First aid kit; Infant Tylenol|tylenol; Baby wrap|sling; Exersaucer|activity center; Bumbo|floor seat; Baby food maker""")),
              ('Wagon', S("""Wipe warmer; Moses basket; Co-sleeper|bedside sleeper; DockATot|baby lounger; SNOO; Owlet|sock monitor; Pacifier clip; Bandana bibs; Snowsuit|bunting; Swim diapers;
    Nursing pads; Nipple cream|lanolin; Milk storage bags|breast milk bags; Diaper caddy; Stroller organizer; Stroller rain cover|rain cover; Travel crib; Double stroller; Car seat base;
    Car seat mirror|car mirror; Car window shade|sun shade; Blackout curtains; Closet dividers; Baby hangers|hangers; Bath seat; Bath toys|rubber duck; Baby scale; Medicine syringe|medicine dropper;
    Saline drops; Cradle cap brush; Baby sunscreen|sunscreen; Stroller bug net|mosquito net; Sun hat; Sophie the Giraffe; Formula pitcher|formula dispenser|baby brezza; Bottle nipples;
    Vitamin D drops; Gripe water; College fund|savings account; Booster seat; Potty|potty chair|training potty; Training pants|pull-ups"""))],
 'italy': [('Trento', S("""Corleone; Taormina; Syracuse|siracusa; Messina; Portofino; San Gimignano; Rimini; Salerno; Livorno; Brescia; Bellagio; Murano; Maranello; Cagliari; Matera; Cortina d'Ampezzo|cortina;
    Ravello; Orvieto; Montepulciano; Tivoli; Ferrara; Mantua|mantova; Cremona; La Spezia; Sanremo|san remo; Arezzo; Vicenza; Treviso; Udine; Reggio Calabria; Brindisi; Taranto; Ischia; Burano;
    Herculaneum|ercolano; Caserta; Agrigento; Trapani; Marsala; Cefalu; Alberobello; Monza; Pavia; Asti; Alba; Aosta; Ancona; Pescara; Rapallo; Stresa; Sirmione; Cortona; Montalcino; Volterra;
    Spoleto; Viterbo; Civitavecchia; Ostia; Anzio""")),
           ('Vernazza', S("""Sassari; Olbia; Alghero; Ostuni; Otranto; Gallipoli; Foggia; L'Aquila|laquila; Urbino; Pesaro; Varese; Monterosso|monterosso al mare; Riomaggiore; Manarola; Corniglia;
    Prato; Pistoia; Frascati; Procida; Benevento; Avellino; Potenza; Cosenza; Catanzaro; Tropea; Ragusa; Noto; Modica; Belluno; Merano; Courmayeur; Novara; Alessandria; Cuneo; Piacenza;
    Reggio Emilia; Imola; Rovigo; Chioggia; Bassano del Grappa; Pordenone; Gorizia; Aquileia; Grosseto; Massa; Carrara; Savona; Imperia; Ventimiglia; Desenzano|desenzano del garda;
    Riva del Garda; Lecco; Sondrio; Bormio; Livigno; Terni; Foligno; Gubbio; Todi; Rieti; Frosinone; Cassino; Gaeta; Campobasso; Chieti; Teramo; Ascoli Piceno; Macerata; Loreto; Barletta; Trani;
    Monopoli; Polignano a Mare; Crotone; Enna; Caltanissetta; Nuoro; Oristano; Savoca"""))],
 'explorer': [('Scott Kelly', S("""Sacagawea; Daniel Boone; Ferdinand Magellan|magellan; Marco Polo; Vasco da Gama; Hernan Cortes|cortez|cortes; Ponce de Leon; Francisco Pizarro|pizarro; Hernando de Soto|de soto;
    James Cook|captain cook; Francis Drake|sir francis drake; Henry Hudson; Amerigo Vespucci|vespucci; Jacques Cartier|cartier; Samuel de Champlain|champlain; Leif Erikson|leif ericson;
    Erik the Red; Ernest Shackleton|shackleton; Roald Amundsen|amundsen; Robert Peary|peary; Edmund Hillary|sir edmund hillary; Tenzing Norgay; David Livingstone|dr livingstone;
    Jacques Cousteau|cousteau; Amelia Earhart; Charles Lindbergh|lindbergh; Yuri Gagarin|gagarin; John Glenn; Alan Shepard; Sally Ride; Michael Collins; Jim Lovell; Buzz Aldrin;
    Mae Jemison; Christa McAuliffe; John Smith|captain john smith; Walter Raleigh|sir walter raleigh; Zebulon Pike|pike; Kit Carson; Davy Crockett; Vasco Nunez de Balboa|balboa;
    Francisco Coronado|coronado; John Cabot|cabot; La Salle; Jacques Marquette|father marquette|marquette; Louis Jolliet|joliet|jolliet; Richard Byrd|admiral byrd; Matthew Henson;
    Robert Falcon Scott|captain scott; Charles Darwin|darwin; Zheng He; Ibn Battuta; Gus Grissom; Gene Cernan; Pete Conrad; William Shatner|shatner; Jeff Bezos|bezos; Richard Branson|branson;
    Sunita Williams|suni williams; Valentina Tereshkova|tereshkova; Thor Heyerdahl; Robert Ballard; John Wesley Powell""")),
              ('Butch Wilmore', S("""John C. Fremont|fremont; Jim Bridger; Jedediah Smith; Henry Morton Stanley|stanley; Mungo Park; Richard Francis Burton; John Hanning Speke|speke;
    Bartolomeu Dias|bartholomew diaz|dias; Prince Henry the Navigator|henry the navigator; Pedro Cabral|cabral; Giovanni da Verrazzano|verrazzano; Martin Frobisher|frobisher; William Baffin|baffin;
    Vitus Bering|bering; Abel Tasman|tasman; George Vancouver|vancouver; Alexander Mackenzie|mackenzie; Cabeza de Vaca; Juan Rodriguez Cabrillo|cabrillo; Frederick Cook; Fridtjof Nansen|nansen;
    Douglas Mawson|mawson; John Franklin|sir john franklin; George Mallory|mallory; Reinhold Messner|messner; Alexander von Humboldt|humboldt; Percy Fawcett; Hiram Bingham; Gertrude Bell;
    Freya Stark; Nellie Bly; Isabella Bird; Mary Kingsley; Burke and Wills; Jacques Piccard|piccard; Don Walsh; James Cameron; Sylvia Earle; Victor Vescovo; Steve Fossett; Ed White; Alan Bean;
    Harrison Schmitt; Jack Swigert; Fred Haise; Wally Schirra; Gordon Cooper; Scott Carpenter; Deke Slayton; Frank Borman; Bill Anders; John Young; Charlie Duke; Edgar Mitchell;
    Guion Bluford; Judith Resnik; Ronald McNair; Eileen Collins; Kathryn Sullivan; Shannon Lucid; Story Musgrave; Alexei Leonov|leonov; Yang Liwei; Ilan Ramon; Eytan Stibbe; Christina Koch;
    Jessica Meir; Victor Glover; Reid Wiseman; Jeremy Hansen; Frank Rubio; Doug Hurley; Bob Behnken; Jared Isaacman"""))],
}
