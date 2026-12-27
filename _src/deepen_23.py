def S(t):
    return [x.strip() for x in t.replace('\n', ' ').split(';') if x.strip()]

SPEC = {
 'tennis': [('Kei Nishikori', S("""Gustavo Kuerten|kuerten|guga; Carlos Moya|moya; Juan Carlos Ferrero|ferrero; Yevgeny Kafelnikov|kafelnikov; Tim Henman|henman; Mark Philippoussis|philippoussis;
    David Nalbandian|nalbandian; Robin Soderling|soderling; Milos Raonic|raonic; Kevin Anderson; Grigor Dimitrov|dimitrov; Matteo Berrettini|berrettini; Andrey Rublev|rublev; Hubert Hurkacz|hurkacz;
    Felix Auger-Aliassime|auger-aliassime|felix auger aliassime|faa; Denis Shapovalov|shapovalov; Alex de Minaur|de minaur|deminaur; Tommy Paul; Sebastian Korda|korda; Lorenzo Musetti|musetti;
    Jack Draper|draper; Reilly Opelka|opelka; Sam Querrey|querrey; Jack Sock; Stan Smith; Fred Perry; Rene Lacoste|lacoste|rené lacoste; Roy Emerson|emerson; Bobby Riggs|riggs;
    Vitas Gerulaitis|gerulaitis; Pancho Gonzales|pancho gonzalez; Jack Kramer|kramer; Pat Cash; Tommy Haas|haas; Fernando Verdasco|verdasco; Feliciano Lopez; Richard Gasquet|gasquet;
    Thomas Muster|muster; Michael Stich|stich; Richard Krajicek|krajicek; Hana Mandlikova|mandlikova; Jana Novotna|novotna; Svetlana Kuznetsova|kuznetsova; Elena Dementieva|dementieva;
    Dinara Safina|safina; Marion Bartoli|bartoli; Samantha Stosur|stosur|sam stosur; Agnieszka Radwanska|radwanska; Karolina Pliskova|pliskova; Barbora Krejcikova|krejcikova;
    Marketa Vondrousova|vondrousova; Belinda Bencic|bencic; Jelena Ostapenko|ostapenko; Sofia Kenin|kenin; Danielle Collins; Amanda Anisimova|anisimova; Emma Navarro|navarro; Jasmine Paolini|paolini;
    Zheng Qinwen|qinwen zheng|zheng; Paula Badosa|badosa; Maria Sakkari|sakkari; Elina Svitolina|svitolina; Mirra Andreeva|andreeva; Leylah Fernandez; Eugenie Bouchard|bouchard|genie bouchard;
    CoCo Vandeweghe|vandeweghe; Mary Joe Fernandez; Zina Garrison|garrison; Pam Shriver|shriver; Virginia Wade; Suzanne Lenglen|lenglen; Helen Wills Moody|helen wills; Maureen Connolly|little mo;
    Sania Mirza|mirza; Leander Paes|paes; Johanna Konta|konta; Cameron Norrie|norrie; Laura Robson|robson; Jamie Murray; Renee Richards; Joao Fonseca|fonseca; Peng Shuai""")),
            ('Amelie Mauresmo', S("""Petr Korda; Gaston Gaudio|gaudio; Sergi Bruguera|bruguera; Albert Costa; Thomas Johansson; Greg Rusedski|rusedski; Nikolay Davydenko|davydenko; Fernando Gonzalez;
    Gilles Simon; Fabio Fognini|fognini; David Goffin|goffin; Diego Schwartzman|schwartzman; Karen Khachanov|khachanov; Jakub Mensik|mensik; Arthur Fils; Ugo Humbert|humbert; Learner Tien|tien;
    MaliVai Washington|malivai washington; Roscoe Tanner; Tony Trabert|trabert; Lew Hoad|hoad; Tony Roche|roche; Manuel Santana; Vijay Amritraj|amritraj; Henri Leconte|leconte; Cedric Pioline|pioline;
    Alex Corretja|corretja; Tommy Robredo|robredo; Roberto Bautista Agut|bautista agut; Pablo Carreno Busta|carreno busta; Ivo Karlovic|karlovic; Ivan Ljubicic|ljubicic; Borna Coric|coric;
    Radek Stepanek|stepanek; Jonas Bjorkman|bjorkman; Magnus Norman; Thomas Enqvist|enqvist; Mikhail Youzhny|youzhny; Marcos Baghdatis|baghdatis; Paradorn Srichaphan|srichaphan; Hyeon Chung;
    Conchita Martinez; Iva Majoli|majoli; Anastasia Myskina|myskina; Vera Zvonareva|zvonareva; Francesca Schiavone|schiavone; Flavia Pennetta|pennetta; Roberta Vinci; Sara Errani|errani;
    Dominika Cibulkova|cibulkova; Karolina Muchova|muchova; Melanie Oudin|oudin; Gigi Fernandez; Chanda Rubin; Taylor Townsend; Bethanie Mattek-Sands|mattek-sands; Kimiko Date|kimiko date-krumm;
    Ai Sugiyama|sugiyama; Maria Bueno; Sue Barker; Rosie Casals|casals; The Woodies (Woodbridge and Woodforde)|woodies|todd woodbridge|mark woodforde; Heather Watson; Kyle Edmund; Jelena Dokic|dokic;
    Thanasi Kokkinakis|kokkinakis; Bernard Tomic|tomic; Alexei Popyrin|popyrin; Ajla Tomljanovic|tomljanovic; Brandon Nakashima|nakashima; Jenson Brooksby|brooksby; Chris Eubanks|eubanks;
    Alex Michelsen|michelsen; Tennys Sandgren|sandgren; Vince Spadea|spadea; Jan-Michael Gambill|gambill; Justin Gimelstob|gimelstob; Taylor Dent; Brad Gilbert; Aaron Krickstein|krickstein"""))],
 'comedian': [('Russell Peters', S("""Jay Leno|leno; David Letterman|letterman; Jimmy Fallon|fallon; Jimmy Kimmel|kimmel; Johnny Carson|carson; Jon Stewart; Seth Meyers; Bill Maher|maher; Howie Mandel|mandel;
    Kevin James; Rob Schneider; David Spade|spade; Mike Myers; Dana Carvey|carvey; Martin Short; Dan Aykroyd|aykroyd; John Belushi|belushi; Gilda Radner|radner; Phil Hartman|hartman; Kristen Wiig|wiig;
    Maya Rudolph; Amy Poehler|poehler; Melissa McCarthy; Kate McKinnon|mckinnon; Tracy Morgan; Kenan Thompson|kenan; Andy Samberg|samberg; Jason Sudeikis|sudeikis; Bill Hader|hader; Seth Rogen|rogen;
    Jonah Hill; Steve Carell|carell; Ben Stiller|stiller; Jack Black; Sacha Baron Cohen|borat|ali g; Mel Brooks; Woody Allen; Gene Wilder|wilder; Carol Burnett|burnett; Phyllis Diller|diller;
    Roseanne Barr|roseanne; Rosie O'Donnell|rosie odonnell|rosie; Margaret Cho|cho; Lily Tomlin|tomlin; Mo'Nique|monique; Whitney Cummings; Tig Notaro|notaro|tig; Hannah Gadsby|gadsby; Ken Jeong|jeong;
    Cheech and Chong|cheech marin|tommy chong|cheech & chong|cheech; D.L. Hughley|dl hughley|hughley; Mike Epps|epps; Chris Tucker; Damon Wayans; Marlon Wayans; Arsenio Hall|arsenio; Sinbad;
    Michael Che; Colin Jost|jost; Jim Jefferies|jefferies; Bill Hicks|hicks; Lenny Bruce; Bob Newhart|newhart; Jonathan Winters; Milton Berle|berle; Jack Benny; George Burns;
    Groucho Marx|groucho|marx brothers|the marx brothers; Charlie Chaplin|chaplin; Buster Keaton|keaton; Abbott and Costello|bud abbott|lou costello; Laurel and Hardy|stan laurel|oliver hardy;
    The Three Stooges|three stooges|moe larry and curly|3 stooges; Jackie Gleason|gleason; Dick Van Dyke; Andy Kaufman|kaufman; Steven Wright; Pauly Shore; Carrot Top; Gallagher;
    Weird Al Yankovic|weird al; Larry David; Tim Conway|conway; Don Knotts|knotts; Denis Leary|leary|dennis leary; Dave Attell|attell; Jeff Ross; Brian Regan|regan;
    Key and Peele|keegan-michael key|jordan peele|key & peele|peele; John Oliver; James Corden|corden; Russell Brand; Rowan Atkinson|mr bean|atkinson; John Cleese|cleese|monty python;
    Billy Connolly|connolly; Michael McIntyre|mcintyre; Catherine O'Hara|catherine ohara; Eugene Levy; Wayne Brady; Colin Mochrie|mochrie; Nick Offerman|offerman; Craig Robinson; Rob Riggle|riggle;
    Ed Helms|helms; Leslie Nielsen; Bowen Yang; Marcello Hernandez; Leanne Morgan; Ronny Chieng|chieng; Jimmy O. Yang|jimmy o yang; Fortune Feimster|feimster; Josh Johnson; Tim Dillon;
    Tony Hinchcliffe|hinchcliffe; Druski; Nick Cannon; Michael Blackson|blackson; Eric Andre; Nathan Fielder|fielder; Tim Robinson; Quinta Brunson|brunson; Ayo Edebiri|edebiri;
    Stavros Halkias|stavvy|stavros; Jim Breuer|breuer; Jim Norton; Joey Diaz; Ari Shaffir|shaffir; Bobby Lee; Andrew Santino|santino; Chris D'Elia|chris delia|d'elia; Ralph Barbosa|barbosa;
    Jeff Arcuri|arcuri; Dusty Slay; Heather McMahan|mcmahan; Hannah Berner|berner; Sam Morril|morril; Ms. Pat|ms pat; Deon Cole; Jerrod Carmichael; Hannibal Buress|buress|hannibal; Roy Wood Jr.|roy wood jr;
    Lil Rel Howery|lil rel; Eddie Griffin""")),
              ('Marc Maron', S("""Moms Mabley|mabley; Dick Gregory; Flip Wilson; Paul Mooney|mooney; Robin Harris; Mort Sahl|sahl; Sid Caesar; Red Skelton|skelton; Danny Kaye; Steve Allen; Emo Philips;
    Bobcat Goldthwait|bobcat|goldthwait; Yakov Smirnoff|yakov|smirnoff; Elayne Boosler|boosler; Richard Lewis; Dom DeLuise|deluise; Henny Youngman|youngman; Shecky Greene|shecky; Buddy Hackett|hackett;
    Alan King; Jackie Mason; Robert Klein; David Brenner|brenner; Freddie Prinze|prinze; George Wallace; Louie Anderson; Colin Quinn; Lisa Lampanelli|lampanelli; Greg Giraldo|giraldo;
    Nick Swardson|swardson; Kyle Kinane|kinane; Bill Bellamy|bellamy; Aries Spears; Sheryl Underwood; Luenell; Nicole Byer|byer; Sam Jay; Doug Stanhope|stanhope; Maria Bamford|bamford;
    Kathleen Madigan|madigan; Paula Poundstone|poundstone; Rita Rudner|rudner; Janeane Garofalo|garofalo; Natasha Leggero|leggero; Michelle Buteau|buteau; Atsuko Okatsuka|atsuko;
    Anjelah Johnson; Cristela Alonzo|cristela; Felipe Esparza|esparza; Paul Rodriguez; John Leguizamo|leguizamo; Tommy Davidson; David Alan Grier; Keenen Ivory Wayans; Corey Holcomb|holcomb;
    Dan Soder|soder; Brendan Schaub|schaub; Neal Brennan; Bryan Callen|callen; Joe Pera|pera; John Early; Kate Berlant|berlant; Megan Stalter|stalter; Julio Torres; Matteo Lane; Sheng Wang;
    Joel Kim Booster; Aparna Nancherla|nancherla; Mo Amer; Ramy Youssef|ramy; Maz Jobrani|jobrani; Vir Das; Mae Martin; Tim Minchin|minchin; Rhys Darby|darby;
    Flight of the Conchords|jemaine clement|bret mckenzie; Jack Whitehall|whitehall; Peter Kay; Russell Howard; James Acaster|acaster; Kevin Bridges; Frankie Boyle; Dara O Briain|dara o'briain|dara ó briain;
    Dylan Moran; Sarah Millican|millican; Romesh Ranganathan|romesh; David Mitchell; Karl Pilkington|pilkington; Graham Norton; Eric Idle; Michael Palin|palin; Stephen Fry; Dave Foley|kids in the hall;
    Ryan Stiles|stiles; Greg Proops|proops; Rob Corddry|corddry; Dan Cummins; William Montgomery; Kam Patterson; Trevor Wallace; Lil Duval|duval; DC Young Fly; Karlous Miller; Kountry Wayne;
    Desi Banks; Tim Heidecker|heidecker; Conner O'Malley|conner omalley; Patti Harrison; Sarah Sherman; Craig Ferguson; Dennis Miller; Paul Reiser|reiser; Jon Lovitz|lovitz; Molly Shannon;
    Fred Armisen|armisen; Harvey Korman|korman; Michael Richards"""))],
}
