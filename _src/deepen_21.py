def S(t):
    return [x.strip() for x in t.replace('\n', ' ').split(';') if x.strip()]

SPEC = {
 'composer': [('Purcell', S("""Carl Orff|orff; Tomaso Albinoni|albinoni; Luigi Boccherini|boccherini; Christoph Willibald Gluck|gluck; Carl Maria von Weber|von weber; Franz Lehar|lehar|lehár;
    Engelbert Humperdinck|humperdinck; Max Bruch|bruch; Cesar Franck|franck|césar franck; Leo Delibes|delibes; Jules Massenet|massenet; Ottorino Respighi|respighi; Pietro Mascagni|mascagni;
    Ruggero Leoncavallo|leoncavallo; Manuel de Falla|de falla|falla; Isaac Albeniz|albeniz|albéniz; Joaquin Rodrigo|rodrigo; Heitor Villa-Lobos|villa-lobos|villa lobos; Astor Piazzolla|piazzolla;
    Leos Janacek|janacek|janáček; Carl Nielsen|nielsen; Alexander Scriabin|scriabin; Aram Khachaturian|khachaturian; Mikhail Glinka|glinka; Paul Dukas|dukas; Francis Poulenc|poulenc;
    Olivier Messiaen|messiaen; Paul Hindemith|hindemith; Alban Berg; Anton Webern|webern; Kurt Weill|weill; William Byrd; Thomas Tallis|tallis; Palestrina|giovanni palestrina;
    Jean-Baptiste Lully|lully; Jean-Philippe Rameau|rameau; Francois Couperin|couperin; Dieterich Buxtehude|buxtehude; C.P.E. Bach|cpe bach|carl philipp emanuel bach; Muzio Clementi|clementi;
    Carl Czerny|czerny; Fanny Mendelssohn|fanny hensel; Amy Beach; Stephen Foster; George M. Cohan|cohan; Jerome Kern|kern; Harold Arlen|arlen; Hoagy Carmichael|carmichael;
    Frederick Loewe|loewe|lerner and loewe; Burt Bacharach|bacharach; Marvin Hamlisch|hamlisch; John Kander|kander|kander and ebb; Jule Styne|styne; Frank Loesser|loesser; Meredith Willson;
    Stephen Schwartz; Claude-Michel Schonberg|schonberg|claude-michel schönberg; Arthur Sullivan (Gilbert and Sullivan)|gilbert and sullivan|arthur sullivan|sullivan; John Barry; Elmer Bernstein;
    Maurice Jarre|jarre; Nino Rota|rota; Max Steiner|steiner; Erich Wolfgang Korngold|korngold; Alfred Newman; Thomas Newman; Alexandre Desplat|desplat; Hildur Gudnadottir|hildur guðnadóttir|hildur;
    Trent Reznor|reznor|trent reznor and atticus ross; Jonny Greenwood|greenwood; Rachel Portman|portman; Carter Burwell|burwell; James Newton Howard; John Powell; Ramin Djawadi|djawadi;
    Mark Mothersbaugh|mothersbaugh; Vangelis; Giorgio Moroder|moroder; Lalo Schifrin|schifrin; Bill Conti|conti; Michael Kamen|kamen; Marc Shaiman|shaiman; Justin Hurwitz|hurwitz;
    Nicholas Britell|britell; Terence Blanchard|blanchard; Quincy Jones; Vince Guaraldi|guaraldi; Max Richter; Ludovico Einaudi|einaudi; Eric Whitacre|whitacre; John Adams; John Rutter|rutter;
    Gorecki|henryk gorecki|górecki; Krzysztof Penderecki|penderecki; Gyorgy Ligeti|ligeti|györgy ligeti; Karlheinz Stockhausen|stockhausen; Pierre Boulez|boulez; Tan Dun; William Grant Still;
    Nadia Boulanger|boulanger; W.C. Handy|wc handy; Billy Strayhorn|strayhorn; Antonio Carlos Jobim|jobim; Ryuichi Sakamoto|sakamoto; Yann Tiersen|tiersen; Johann Johannsson|jóhann jóhannsson|johannsson;
    Patrick Doyle; Clint Mansell|mansell; Angelo Badalamenti|badalamenti; John Carpenter; Sherman Brothers|richard sherman|robert sherman|the sherman brothers; Robert Lopez|kristen anderson-lopez|the lopezes|bobby lopez;
    Pasek and Paul|benj pasek|justin paul; Jason Robert Brown; Jeanine Tesori|tesori; Jonathan Larson|larson; Jerry Herman; Charles Strouse|strouse; Jerry Bock; Percy Grainger|grainger;
    Frederick Delius|delius; William Walton; Leroy Anderson; Edgard Varese|varese|varèse; Alberto Ginastera|ginastera; Chevalier de Saint-Georges|joseph bologne|chevalier|saint-georges""")),
              ('Florence Price', S("""Josquin des Prez|josquin; Guillaume de Machaut|machaut; Heinrich Schutz|schutz|schütz; John Field; Johann Nepomuk Hummel|hummel; Leopold Mozart; Michael Haydn;
    Francisco Tarrega|tarrega|tárrega; Enrique Granados|granados; Franz von Suppe|suppe|von suppé; Alexander Glazunov|glazunov; Darius Milhaud|milhaud; Edward MacDowell|macdowell;
    Samuel Coleridge-Taylor|coleridge-taylor; Lili Boulanger; Ethel Smyth|smyth; Barbara Strozzi|strozzi; Ferde Grofe|grofe|grofé; Virgil Thomson; Elliott Carter; Milton Babbitt|babbitt;
    George Crumb|crumb; Lou Harrison; Henry Cowell|cowell; Harry Partch|partch; Morton Feldman|feldman; Iannis Xenakis|xenakis; Terry Riley; John Tavener|tavener; Toru Takemitsu|takemitsu;
    Karl Jenkins; Morten Lauridsen|lauridsen; Michael Tippett|tippett; Gerald Finzi|finzi; Hubert Parry|parry; Malcolm Arnold; Miklos Rozsa|rozsa|rózsa; Dimitri Tiomkin|tiomkin;
    Basil Poledouris|poledouris; Harry Gregson-Williams|gregson-williams; Bear McCreary|mccreary; David Arnold; Brian Tyler; Henry Jackman|jackman; Lorne Balfe|balfe;
    Junkie XL (Tom Holkenborg)|junkie xl|tom holkenborg|holkenborg; Steve Jablonsky|jablonsky; Shirley Walker; Germaine Franco; Mike Post; Jeremy Soule|soule; Yoko Shimomura|shimomura;
    Martin O'Donnell|marty odonnell|martin odonnell; Toby Fox; Tom Kitt; Cy Coleman; Mitch Leigh; Galt MacDermot|macdermot"""))],
 'comicstrip': [('Krazy Kat', S("""Ripley's Believe It or Not!|ripleys believe it or not|believe it or not|ripleys; Love Is...|love is; Buck Rogers; Terry and the Pirates; Steve Canyon; Mandrake the Magician|mandrake;
    Alley Oop; Mutt and Jeff; Bringing Up Father|jiggs and maggie|maggie and jiggs; Little Nemo in Slumberland|little nemo; The Yellow Kid|yellow kid|hogan's alley; Buster Brown; Joe Palooka|palooka;
    Hazel; Sad Sack; Zippy the Pinhead|zippy; Outland; Kudzu; Tank McNamara; Gil Thorp; Frazz; Monty|robotman; Adam@Home|adam at home|adam; Tundra; The Argyle Sweater|argyle sweater; Pooch Cafe|pooch café;
    Liberty Meadows; Red and Rover; Heart of the City; Agnes; Candorville; Prickly City; Pluggers; One Big Happy; Fred Basset; Maxine; Brewster Rockit: Space Guy!|brewster rockit; Overboard;
    Grand Avenue; Breaking Cat News; Mafalda; Modesty Blaise""")),
                ("Sarah's Scribbles", S("""Smokey Stover; Moon Mullins; Winnie Winkle; Dondi; Kerry Drake; Rip Kirby; Mary Perkins, On Stage|mary perkins on stage|on stage; The Heart of Juliet Jones|heart of juliet jones|juliet jones;
    Miss Peach; Short Ribs; Eek & Meek|eek and meek; Priscilla's Pop|priscillas pop; Freckles and His Friends|freckles; Out Our Way; Our Boarding House|major hoople; Captain Easy|wash tubbs;
    The Little King|little king; Tiger; Redeye; Motley's Crew|motleys crew; John Darling; Herb and Jamaal; Wee Pals; Kevin and Kell; Safe Havens; On the Fastrack; Nest Heads; The Middletons|middletons;
    Big Top; Cleats; Soup to Nutz; Edge City; Between Friends; Buckles; Citizen Dog; Belvedere; Howard Huge; Mister Boffo|mr boffo; The Piranha Club|piranha club; Crock; Ballard Street;
    Real Life Adventures; Reality Check; Rubes; Strange Brew; Loose Parts; Free Range; Moderately Confused; Six Chix; Brevity; F Minus; WuMo; Off the Mark; In the Bleachers; The Fusco Brothers|fusco brothers;
    Bound and Gagged; Pardon My Planet; Reply All; Thatababy; Dog Eat Doug; Scary Gary; The Duplex|duplex; The Buckets|buckets; Working It Out; Tom the Dancing Bug; The K Chronicles|k chronicles;
    Ernie Pook's Comeek|ernie pooks comeek; Dykes to Watch Out For; Sylvia; Mama's Boyz|mamas boyz; Where I'm Coming From|where im coming from; The Perishers|perishers; They'll Do It Every Time|theyll do it every time;
    Grin and Bear It; The Dinette Set|dinette set; Animal Crackers; Dark Side of the Horse"""))],
 'sneaker': [('Topo', S("""Yeezy; Keds; Lacoste; Fred Perry; Quiksilver|quicksilver; Billabong; Rip Curl|ripcurl; Hurley; Volcom; Burton; O'Neill|oneill; Roxy; Airwalk; Supra; Helly Hansen; Spyder; Rossignol;
    Mountain Hardwear; Black Diamond; La Sportiva|sportiva; Cotopaxi; Smartwool; Danner; prAna|prana; Kuhl|kühl; Nobull|no bull; Rogue|rogue fitness; TYR; Arena; Pearl Izumi; Rapha; Louisville Slugger;
    Marucci; DeMarini; Franklin|franklin sports; FootJoy|foot joy; Ping; Cobra|cobra golf; TravisMathew|travis mathew; Peter Millar; Tracksmith; Big Baller Brand|bbb; Ewing Athletics|ewing; Hummel; Joma;
    Slazenger; Dunlop; Canterbury; '47 Brand|47 brand|47; Shock Doctor; Schutt; Title Boxing|title; Cleto Reyes; PF Flyers; Tretorn; Superga; Gola; Karhu; Inov-8|inov8; Oboz; Scarpa; Lowa; Vasque; Hi-Tec|hi tec;
    Peak; 361 Degrees|361; Xtep; Zella; All in Motion; C9|c9 champion; Danskin; Capezio; Body Glove; 2XU""")),
             ('Mitchell & Ness', S("""Admiral; Macron; Castore; Errea|erreà; Uhlsport; Kelme; Sergio Tacchini|tacchini; Tecnifibre; Volkl|völkl; Atomic; K2; Nordica; Descente; Obermeyer; RVCA; Emerica; Lakai; DVS;
    Vision Street Wear|vision; Newton|newton running; Outdoor Research; Icebreaker; Janji; Oiselle; Zoot; Dolfin; Roka; Orca; Castelli; Giro; Sidi; Xenith; McDavid; Maverik; Brine; Cascade; Gilbert;
    Mikasa; Molten; Tachikara; Gray-Nicolls|gray nicolls; Kookaburra; Srixon; G/Fore|g fore|gfore; Malbon; Johnnie-O|johnnie o; Bolle|bollé; Ringside; Fairtex; Twins Special|twins; Bad Boy; RDX; Sanabul;
    Shoyoroll; Tatami|tatami fightwear; Fuji|fuji sports; Cliff Keen; Rudis; Born Primitive; Alphalete; YoungLA|young la; NVGTN; Ryderwear; Ten Thousand; Public Rec; Beyond Yoga; Carbon38;
    Girlfriend Collective; Lorna Jane; Bandier; Onzie; Athletic Works; Bloch; Jolyn; Pro-Keds|pro keds; Etonic; Starbury; Way of Wade; Rigorer; Augusta Sportswear|augusta; Badger|badger sport; Holloway"""))],
}
