def S(t):
    return [x.strip() for x in t.replace('\n', ' ').split(';') if x.strip()]

SPEC = {
 'billionaire': [('MacKenzie Scott', S("""Warren Buffett|buffett; Mark Zuckerberg|zuckerberg|zuck; Donald Trump|trump; Oprah Winfrey|oprah; Michael Bloomberg|bloomberg; Larry Ellison; Larry Page; Sergey Brin;
    Steve Ballmer; Mark Cuban; Richard Branson; Jay-Z|jay z; Rihanna; Taylor Swift; Kim Kardashian; Michael Jordan; LeBron James|lebron; Tiger Woods; Magic Johnson; George Lucas;
    Steven Spielberg|spielberg; Tyler Perry; Peter Thiel; Jack Dorsey; Steve Jobs; Tim Cook; Jensen Huang; Sam Altman; Michael Dell; Phil Knight; Sam Walton; Jim Walton; Alice Walton;
    Charles Koch|koch brothers|david koch; George Soros|soros; Carlos Slim; Bernard Arnault; Mukesh Ambani; Jack Ma; Rupert Murdoch; Ted Turner; Howard Hughes; John D. Rockefeller|rockefeller;
    Andrew Carnegie|carnegie; Cornelius Vanderbilt|vanderbilt; J.P. Morgan|jp morgan; Henry Ford; J. Paul Getty|getty; Ross Perot; Sheldon Adelson; Steve Wynn; Carl Icahn; Ray Dalio;
    Ken Griffin; Jamie Dimon; Charles Schwab; Jerry Jones; Robert Kraft; Stan Kroenke; Dan Snyder; Josh Harris; Paul Allen; Laurene Powell Jobs; Sara Blakely; Kanye West|ye;
    Paul McCartney; Bruce Springsteen; Selena Gomez; Jerry Seinfeld; Roger Federer; Arnold Schwarzenegger; Vince McMahon; Sheryl Sandberg; Evan Spiegel; Travis Kalanick; Brian Chesky;
    Reed Hastings; Marc Benioff; Eric Schmidt; Reid Hoffman; Marc Andreessen; Howard Schultz; Ralph Lauren; Giorgio Armani; J.B. Pritzker|jb pritzker|pritzker; Elizabeth Holmes; Winklevoss twins|winklevoss;
    Bill Ackman; Steve Cohen; David Geffen; Barry Diller; Tom Steyer; Vivek Ramaswamy; Michael Rubin; Tilman Fertitta; Shad Khan; Arthur Blank; Woody Johnson; Jacqueline Mars|mars family;
    Roman Abramovich; Aristotle Onassis|onassis; William Randolph Hearst|hearst; John Jacob Astor|astor; Peter Jackson; James Cameron; Sundar Pichai; Miriam Adelson; Ted Leonsis""")),
                 ('Les Wexner', S("""Rob Walton; Julia Koch; Eduardo Saverin; Dustin Moskovitz; Vinod Khosla; John Doerr; Masayoshi Son; Li Ka-shing; Gautam Adani; Amancio Ortega;
    Francoise Bettencourt Meyers; John Mars; Gina Rinehart; Abigail Johnson; Ingvar Kamprad; Alisher Usmanov; Oleg Deripaska; Mikhail Prokhorov; Prince Alwaleed|alwaleed bin talal;
    Sultan of Brunei; Aliko Dangote; Mohamed Al-Fayed|al fayed; Leland Stanford; Andrew Mellon|mellon; Henry Clay Frick|frick; Barron Hilton; Penny Pritzker; Sumner Redstone; John Malone;
    James Dolan; Micky Arison; Leon Black; Stephen Schwarzman; Henry Kravis; David Rubenstein; Jim Simons; George Kaiser; Harold Hamm; Leon Cooperman; David Tepper; Paul Tudor Jones;
    Stanley Druckenmiller; John Paulson; Dan Gilbert; Tom Gores; Mat Ishbia; Joe Tsai; Jimmy Haslam; Terry Pegula; Clark Hunt; Mark Walter; John Henry; Bill Koch; Miuccia Prada; Tory Burch;
    Diane Hendricks; Meg Whitman; Changpeng Zhao|cz; Brian Armstrong; Michael Saylor; Palmer Luckey; Alex Karp; Doug Burgum; Steve Bisciotti"""))],
 'italian': [('Aglio e olio', S("""Chicken marsala; Chicken piccata; Chicken cacciatore; Chicken francese; Veal parmesan|veal parm; Shrimp scampi; Linguine with clams|linguine alle vongole|spaghetti alle vongole;
    Penne alla vodka|vodka pasta|penne vodka; Baked ziti; Manicotti; Stuffed shells; Tortellini; Cannelloni; Sausage and peppers; Meatball sub|meatball sandwich; Italian sub|italian hoagie;
    Garlic bread; Focaccia; Antipasto|antipasti; Calamari|fried calamari; Arancini|rice balls; Italian wedding soup|wedding soup; Pasta e fagioli|pasta fagioli|pasta fazool; Zuppa toscana; Polenta;
    Osso buco; Braciole; Porchetta; Saltimbocca; Carpaccio; Panini; Stromboli; Calzone; Cannoli; Gelato; Panna cotta; Biscotti; Zeppole; Affogato; Panettone; Italian ice; Spumoni; Tartufo;
    Pizzelle; Frittata; Burrata; Caponata; Panzanella; Fritto misto; Cioppino; Muffuletta; Veal Milanese|chicken milanese|milanese; Bistecca alla Fiorentina|florentine steak;
    Pasta alla Norma; Pasta alla gricia|gricia; Timpano|timballo; Margherita pizza|pizza margherita; Sicilian pizza; Meatballs|polpette; Mozzarella sticks; Fried ravioli|toasted ravioli;
    Eggplant rollatini|rollatini; Chicken Alfredo; Pasta salad; Caesar salad; Minestrone; Bruschetta; Caprese salad|caprese; Tiramisu; Risotto; Gnocchi; Carbonara; Bolognese|ragu;
    Cacio e pepe; Amatriciana; Puttanesca; Pesto pasta|pasta al pesto; Ravioli; Lasagna; Chicken parmesan|chicken parm; Eggplant parmesan|eggplant parm; Fettuccine Alfredo|alfredo""")),
             ('Farinata', S("""Prosciutto e melone|prosciutto and melon; Ribollita; Stracciatella soup; Cotoletta; Vitello tonnato; Bagna cauda; Panzerotti; Zabaglione|zabaione; Pandoro; Sfogliatelle;
    Struffoli; Cassata; Torrone; Semifreddo; Granita; Orecchiette with broccoli rabe|orecchiette con cime di rapa; Pappardelle al cinghiale|wild boar ragu; Tagliatelle al ragu;
    Trofie al pesto; Agnolotti; Tortellini in brodo; Pizzoccheri; Canederli; Risotto alla Milanese; Risi e bisi; Suppli; Frico; Piadina; Erbazzone; Panelle; Sfincione; Pasta con le sarde;
    Involtini; Baccala; Acqua pazza; Cacciucco; Brodetto; Trippa|trippa alla romana; Lampredotto; Coda alla vaccinara; Abbacchio; Carciofi alla giudia|fried artichokes;
    Fiori di zucca|fried zucchini blossoms|zucchini flowers; Peperonata; Insalata di mare; Mozzarella in carrozza; Crostini; Pappa al pomodoro; Acquacotta; Brasato al Barolo|brasato;
    Bollito misto; Cotechino con lenticchie; Polpettone; Spiedini; Arrosticini; Sartu; Gatto di patate; Torta pasqualina; Pizza rustica|easter pie; Pizza fritta; Tramezzini; Bomboloni;
    Maritozzi|maritozzo; Crostata; Torta caprese; Torta della nonna; Baba al rum|baba; Pastiera; Cantucci; Ricciarelli; Panforte; Baci di dama; Bonet; Zuppa inglese; Sbrisolona;
    Castagnaccio; Chiacchiere|crostoli; Seadas"""))],
 'furniture': [('Bunk bed', S("""Bed; Dresser; Desk; Nightstand|bedside table; Bookshelf|bookcase; Coffee table; Recliner|la-z-boy|lazy boy; Loveseat; Ottoman; Armchair; Dining table|dining room table;
    End table|side table; TV stand; Cabinet; Wardrobe; Armoire; Bench; Stool; Bar stool|barstool; Rocking chair; Futon; Sectional; Crib; Vanity; Chest|trunk; Hope chest|cedar chest;
    Sideboard|buffet; China cabinet; Curio cabinet; Credenza; Console table; Entertainment center; Filing cabinet|file cabinet; Bean bag|bean bag chair; Chaise lounge|chaise; Hammock;
    Porch swing; Adirondack chair; Picnic table; Lawn chair; Folding chair; Folding table|card table; High chair; Murphy bed; Canopy bed; Four-poster bed|four poster; Waterbed; Loft bed;
    Sofa bed|sleeper sofa|pull-out couch|pullout couch; Headboard; Mattress; Box spring; Bed frame; Cot; Air mattress; Chest of drawers; Standing desk; Office chair|desk chair; Gaming chair;
    Workbench; Kitchen island|island; Bar cart; Wine rack; Coat rack; Shoe rack; Mirror; Grandfather clock; Piano bench; Pool table; Ping pong table; Foosball table; Massage chair; Glider;
    Wingback chair; Footstool; Step stool; Patio set|patio furniture; Changing table; Bassinet; Toy chest|toy box; Trundle bed; Sleigh bed; Platform bed; Computer desk; Shelf|shelves|shelving unit;
    Kitchen table; Dining chairs|dining chair; Swivel chair; Papasan chair|papasan; Settee; Storage bench; Window seat; Medicine cabinet; Lectern|podium; Locker""")),
               ('Throne', S("""Divan; Highboy; Lowboy; Tallboy; Secretary desk|secretary; Rolltop desk|roll top desk; Writing desk; Drafting table; Baker's rack|bakers rack; Pie safe; Hoosier cabinet;
    Breakfast nook; Banquette; Hat stand; Hall tree; Umbrella stand; Magazine rack; Plant stand; Etagere; Room divider|folding screen; Poker table; Lift chair; Club chair; Barcalounger;
    Eames chair|eames lounge chair; Director's chair|directors chair; Butterfly chair; Egg chair; Barrel chair; Slipper chair; Windsor chair; Ladder-back chair|ladderback; Bergere; Fauteuil;
    Chesterfield; Davenport; Camelback sofa; Tuxedo sofa; Fainting couch; Recamier; Tete-a-tete; Pouf; Hassock; Nesting tables; Drop-leaf table|drop leaf; Gateleg table; Pedestal table;
    Trestle table; Farmhouse table; Pub table; Bistro set; Tea cart; Washstand; Commode; Chifforobe; Semainier; Lingerie chest; Gun cabinet; Jewelry armoire; Blanket chest; Steamer trunk;
    Barrister bookcase; Cube organizer; Media console; Display case; Trophy case; Mudroom bench; Garden bench; Sun lounger"""))],
 'proglang': [('Nim', S("""C++|cpp|c plus plus; C#|c sharp|csharp; Ruby; PHP; Swift; Kotlin; Go|golang; Rust; TypeScript; SQL; HTML; CSS; MATLAB; Perl; Scala; Haskell; Lua; Dart; Objective-C|objective c;
    Visual Basic|vb|vb.net; BASIC; Fortran; COBOL; Pascal; Assembly|assembly language|assembler; Lisp; Scheme; Prolog; Erlang; Elixir; Clojure; F#|f sharp|fsharp; OCaml; Julia; Groovy;
    Bash|shell|shell script; PowerShell; Scratch; Zig; Ada; ALGOL; APL; Smalltalk; Delphi; ActionScript; CoffeeScript; Elm; Racket; Forth; Tcl; AWK; VBA; Solidity; Verilog; VHDL; SAS;
    Mathematica|wolfram|wolfram language; Octave; Hack; AppleScript; Processing; GDScript; WebAssembly|wasm; LaTeX|tex; XML; JSON; YAML; Markdown; GraphQL; PL/SQL|plsql; QBasic|qbasic;
    TI-BASIC|ti basic; Turbo Pascal; Brainfuck; Mojo; Carbon; Common Lisp; ColdFusion; JScript; AutoHotkey; Stata; ABAP; Apex; LabVIEW""")),
              ('RPG', S("""Simula; PL/I|pl1; JCL; Haxe; Eiffel; Idris; Agda; Coq|rocq; Lean; PureScript; ReasonML|reason; Standard ML|sml; Miranda; Emacs Lisp|elisp; AutoLISP; HyperTalk; GLSL; HLSL;
    PostScript; XSLT; Regex|regular expressions; T-SQL|tsql; Cypher; Datalog; Odin; Gleam; Pony; Chapel; Ballerina; Raku; MoonScript; Squirrel; Pike; Rexx; MUMPS; Befunge; Malbolge;
    Whitespace; Piet; INTERCAL; ArnoldC; Rockstar; Karel; Blockly; App Inventor; Snap!|snap; GW-BASIC; Object Pascal; Modula-2|modula; Oberon; CLU; BCPL; SNOBOL; Icon; COMAL; Plankalkul;
    FLOW-MATIC; Autocode; JOVIAL; NewtonScript; Dylan; Self; Lingo; LiveScript; Vala; Ceylon; Fantom; Nemerle; Mercury; Factor; Rebol; Wren; Janet; Fennel"""))],
}
