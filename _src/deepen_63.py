def S(t):
    return [x.strip() for x in t.replace('\n', ' ').split(';') if x.strip()]

SPEC = {
 'simpsons': [('@simpsons', S("""Homer Simpson|homer; Marge Simpson|marge; Bart Simpson|bart; Lisa Simpson|lisa; Maggie Simpson|maggie; Grampa Simpson|abe simpson|abraham simpson|grandpa simpson|grampa; Santa's Little Helper|santas little helper; Snowball II|snowball;
    Ned Flanders|flanders; Rod Flanders|rod; Todd Flanders|todd; Maude Flanders|maude; Mr. Burns|montgomery burns|c. montgomery burns|burns; Waylon Smithers|smithers; Moe Szyslak|moe; Barney Gumble|barney; Lenny Leonard|lenny; Carl Carlson|carl;
    Krusty the Clown|krusty; Sideshow Bob|bob terwilliger; Sideshow Mel; Milhouse Van Houten|milhouse; Nelson Muntz|nelson; Ralph Wiggum|ralph; Chief Wiggum|clancy wiggum|wiggum; Apu Nahasapeemapetilon|apu; Principal Skinner|seymour skinner|skinner;
    Edna Krabappel|mrs. krabappel|mrs krabappel; Groundskeeper Willie|willie; Otto Mann|otto; Comic Book Guy|jeff albertson; Dr. Hibbert|julius hibbert|dr hibbert; Dr. Nick|dr. nick riviera|dr nick; Professor Frink|frink; Mayor Quimby|joe quimby|quimby;
    Reverend Lovejoy|timothy lovejoy|lovejoy; Helen Lovejoy; Kent Brockman; Troy McClure; Lionel Hutz; Fat Tony; Snake Jailbird|snake; Cletus Spuckler|cletus|cletus the slack-jawed yokel; Brandine Spuckler|brandine; Patty Bouvier|patty; Selma Bouvier|selma;
    Martin Prince|martin; Jimbo Jones|jimbo; Dolph Starbeam|dolph; Kearney Zzyzwicz|kearney; Sherri and Terri|sherri|terri; Üter Zörker|uter; Wendell Borton|wendell; Database; Lewis; Richard; Janey Powell|janey; Allison Taylor;
    Superintendent Chalmers|chalmers|gary chalmers; Lunchlady Doris|lunch lady doris|lunchlady dora; Miss Hoover|elizabeth hoover; Dewey Largo|mr. largo; Bleeding Gums Murphy|bleeding gums; Hans Moleman|moleman; Disco Stu; Duffman; Bumblebee Man;
    Captain McCallister|the sea captain|sea captain; Squeaky-Voiced Teen|squeaky voiced teen|jeremy freedman; Crazy Cat Lady|eleanor abernathy; Gil Gunderson|old gil|gil; Cookie Kwan; Lindsey Naegle; Rainier Wolfcastle|mcbain; Itchy; Scratchy; Poochie;
    Kang; Kodos; Kirk Van Houten|kirk; Luann Van Houten|luann; Agnes Skinner|agnes; Manjula Nahasapeemapetilon|manjula; Sanjay Nahasapeemapetilon|sanjay; Herman Hermann|herman; Jasper Beardsley|jasper; Old Jewish Man; Rabbi Krustofsky|hyman krustofski;
    Judge Snyder|judge roy snyder; Judge Constance Harm|judge harm; Blue-Haired Lawyer|blue haired lawyer; Lou; Eddie; Drederick Tatum; Legs; Louie; Johnny Tightlips; Arnie Pye; Bill and Marty|bill|marty; Rich Texan|the rich texan; Mr. Teeny|mr teeny;
    Frank Grimes|grimey|frank grimes sr.; Hank Scorpio|scorpio; Lyle Lanley; Herbert Powell|herb powell|herb; Mona Simpson; Ruth Powers; Laura Powers; Mindy Simmons; Lurleen Lumpkin|lurleen; Jessica Lovejoy; Artie Ziff; Roger Meyers Jr.|roger meyers jr;
    Akira; Princess Kashmir; Jacques; Karl; Cecil Terwilliger|cecil; Baby Gerald|gerald samson|gerald; Ling Bouvier|ling; Jub-Jub|jub jub; Stampy; Blinky; Mojo; Pinchy; Plopper|spider-pig|spider pig|harry plopper;
    Laddie; Mr. Sparkle|mr sparkle; Funzo; Malibu Stacy; Radioactive Man; Fallout Boy; Bartman; El Barto; Max Power; Guy Incognito;
    Sarcastic Man|sarcastic clerk|raphael; The Yes Guy|yes guy; Very Tall Man|ian; Doug; Benjamin; Gary; Declan Desmond; Colin; Russ Cargill; Julio; Grady; Shauna Chalmers|shauna; Kumiko Albertson|kumiko;
    Greta Wolfcastle|greta; Alex Whitney; Samantha Stanky; Becky; Amber Simpson|amber; Rachel Jordan; Mrs. Glick|mrs glick; Mr. Bergstrom|mr bergstrom;
    Leon Kompowsky; Hugo Simpson|hugo; Dr. Marvin Monroe|marvin monroe; Dr. J. Loren Pryor|dr pryor; Ms. Albright|mrs. albright; Coach Krupt; Mrs. Pommelhorst|brunella pommelhorst; Birch Barlow;
    Rex Banner; Larry Burns; Smilin' Joe Fission|smilin joe fission; Tom; Pepi; Capital City Goofball|the capital city goofball; Mr. Costington|mr costington; Booberella; Chester J. Lampwick|chester lampwick; Don Vittorio DiMaggio|don vittorio; Frankie the Squealer; Molloy; Llewellyn Sinclair; Brad Goodman; Freddy Quimby; Jay Sherman;
    Jebediah Springfield|hans sprungfeld; Shelbyville Manhattan|shelbyville; The Leader|the leader of the movementarians; Hollis Hurlbut; Lucius Sweet; Adil Hoxha|adil; Evan Conover"""))],
 'southpark': [('@southpark', S("""Eric Cartman|cartman; Stan Marsh|stan; Kyle Broflovski|kyle; Kenny McCormick|kenny; Butters Stotch|butters|leopold stotch|professor chaos; Randy Marsh|randy|lorde; Sharon Marsh|sharon; Shelly Marsh|shelly; Grandpa Marsh|marvin marsh;
    Gerald Broflovski|gerald; Sheila Broflovski|sheila; Ike Broflovski|ike; Liane Cartman|liane|cartman's mom; Stuart McCormick|stuart; Carol McCormick; Karen McCormick|karen; Kevin McCormick; Stephen Stotch|stephen; Linda Stotch|linda;
    Wendy Testaburger|wendy; Bebe Stevens|bebe; Token Black|tolkien black|token|tolkien; Craig Tucker|craig; Tweek Tweak|tweek; Clyde Donovan|clyde; Jimmy Valmer|jimmy; Timmy Burch|timmy; Scott Malkinson; Pip Pirrup|pip; Bradley Biggle|mint-berry crunch;
    Dougie; Kevin Stoley; Jason White|jason; Francis; DogPoo|dogpoo petuski; Damien Thorn|damien; Terrance; Phillip; Scott Tenorman; Heidi Turner|heidi; Red|red mcarthur; Nichole Daniels|nichole; Annie Knitts|annie; Millie Larsen; Lola; Jenny Simons;
    Mr. Garrison|herbert garrison|garrison|mrs. garrison; Mr. Hat|mr hat; Mr. Twig; Mr. Mackey|mackey; Chef|jerome mcelroy; Mr. Slave|mr slave; Principal Victoria; PC Principal|pc principal; Strong Woman|vice principal strong woman; Mr. Adler;
    Ms. Choksondik; Nurse Gollum; Mrs. Crabtree|ms. crabtree|veronica crabtree; Officer Barbrady|barbrady; Sergeant Yates|harrison yates|yates; Mayor McDaniels|mayor; Jimbo Kern|jimbo; Ned Gerblansky|ned; Father Maxi|priest maxi;
    Dr. Mephesto|mephesto|alphonse mephesto; Dr. Doctor; Tuong Lu Kim|city wok guy|mr. kim; Towelie; Mr. Hankey|mr hankey|mr. hankey the christmas poo; Big Gay Al; Jesus; Satan; Saddam Hussein;
    God; Santa Claus|santa; Mr. Kitty|mr kitty; Sparky; Fluffy; Lemmiwinks; The Frog King|frog king; Sparrow Prince; Catatafish|catata fish; ManBearPig|manbearpig; Scuzzlebutt; Starvin' Marvin|starvin marvin; Nathan; Mimsy;
    Al Gore; Kanye West; Michael Jackson|mr. jefferson; Mel Gibson; Barbra Streisand|mecha-streisand|mecha streisand; Robert Smith; Sally Struthers; Kathie Lee Gifford; Paris Hilton; Jennifer Lopez|cartman's hand; Ben Affleck;
    Russell Crowe; Bono; The Coon|coon; Mysterion; Toolshed; The Human Kite|human kite; Mosquito; Tupperware; Fastpass|fast pass; Super Craig; Wonder Tweek; Captain Diabetes; Call Girl; General Disarray;
    Cthulhu; The Goth Kids|goth kids|michael|henrietta biggle|pete|firkle; The Sixth Graders|sixth grader leader; The Underpants Gnomes|underpants gnomes; The Crab People|crab people; The Woodland Critters|woodland critters; The Visitors|aliens|visitors;
    Jakovasaurs|jakov; Marklar; The Super Best Friends|super best friends; Seaman|sea man; Moses; Joseph Smith; Buddha; Krishna; Lao Tzu; Grandma Stotch; Kyle Schwartz|cousin kyle; Darryl Weathers|they took our jobs guy; Skeeter; Member Berries|memberberries|member berries; Caitlyn Jenner; The President|president garrison;
    Pc Babies|the pc babies; Classi; Mr. White|bob white; Thomas; Mickey Mouse; Steve Black|mr. black;
    Linda Black|mrs. black; Richard Tweak|mr. tweak; Mrs. Tweak; Thomas Tucker|mr. tucker; Laura Tucker; Tricia Tucker|ruby tucker; Roger Donovan; Betsy Donovan; Ryan Valmer; Sarah Valmer; Richard Burch; Helen Burch; Mr. Testaburger; Mrs. Testaburger;
    Mr. Stevens; Mrs. Stevens; Nellie McElroy; Thomas McElroy; Jack Tenorman; Chris; Mark Cotswolds; Rebecca Cotswolds; Gregory of Yardale|gregory; Christophe|the mole|ze mole; Baahir Hassan Abdul Hakeem|baahir;
    David Rodriguez|david; Leslie Meyers|leslie; Trent Boyett; Romper Stomper; Josh Myers; Miss Claridge|ms. claridge; Gary Harrison|gary; Kip Drordy; Corey Lanskin; Loogie; Mr. Derp|mr derp; Ms. Ellen|miss ellen;
    Lizzy; Bridon Gueermo|bridon; Mike Makowski|vampire kid mike; Ugly Bob; Celine Dion"""))],
 'familyguy': [('@familyguy', S("""Peter Griffin|peter; Lois Griffin|lois; Meg Griffin|meg; Chris Griffin|chris; Stewie Griffin|stewie; Brian Griffin|brian; Glenn Quagmire|quagmire; Cleveland Brown|cleveland; Joe Swanson|joe; Bonnie Swanson|bonnie; Loretta Brown|loretta;
    Cleveland Brown Jr.|cleveland jr; Donna Tubbs-Brown|donna; Susie Swanson|susie; Kevin Swanson|kevin; Mort Goldman|mort; Muriel Goldman|muriel; Neil Goldman|neil; Herbert|john herbert; Jesse|herbert's dog;
    Tom Tucker; Diane Simmons; Tricia Takanawa; Ollie Williams; Joyce Kinney; Jake Tucker; Mayor Adam West|adam west|mayor west; Mayor Wild West|wild west; Carter Pewterschmidt|carter; Barbara Pewterschmidt|babs pewterschmidt|barbara; Carol Pewterschmidt|carol;
    Patrick Pewterschmidt; Francis Griffin|francis; Thelma Griffin|thelma; Mickey McFinnigan; Karen Griffin; Chip Griffin; Vinny|vinny griffin; Jasper; Rupert; Bertram; Ernie the Giant Chicken|giant chicken|ernie; The Evil Monkey|evil monkey;
    Death; Jesus; God; Greased-up Deaf Guy|greased up deaf guy; Bruce|bruce the performance artist; Jeffrey; Consuela; Seamus|seamus levine; Dr. Hartman|elmer hartman|dr hartman; Opie; Angela; Principal Shepherd|shepherd;
    Connie D'Amico|connie damico|connie; Horace; Jerome; Ida Davis|dan quagmire|ida quagmire; Brenda Quagmire; Jillian Russell|jillian; Olivia Fuller|olivia; Tomik and Bellgarde|tomik|bellgarde; Al Harrington; Buzz Killington;
    Jim Kaplan; James Woods; Kool-Aid Man|kool aid man; Conway Twitty; Phineas and Barnaby|vaudeville guys; Paddy Tanniger; Fouad; Stella; Dylan Flannigan|dylan;
    Jess; Esther; Patty; Doug|doug the pimple; Mr. Weed|jonathan weed; Nate Griffin; Retep; Thaddeus Griffin|thaddeus;
    Penelope; Pawtucket Pat; Bert and Sheila; Preston Lloyd; Maya; Holt Richter; Miss Tammy;
    Frank Sinatra Jr.|frank sinatra jr; Nurse; Judge Dignified Q. Blackman|judge; Stan Thompson; Shamus"""))],
 'sponge': [('@sponge', S("""SpongeBob SquarePants|spongebob; Patrick Star|patrick; Squidward Tentacles|squidward; Mr. Krabs|eugene krabs|mr krabs|krabs; Sandy Cheeks|sandy; Plankton|sheldon plankton|sheldon j. plankton; Karen Plankton|karen; Gary the Snail|gary;
    Mrs. Puff|mrs puff; Pearl Krabs|pearl; Larry the Lobster|larry; Squilliam Fancyson|squilliam; Mermaid Man; Barnacle Boy; The Flying Dutchman|flying dutchman; Patchy the Pirate|patchy; Potty the Parrot|potty; King Neptune|neptune; Man Ray;
    The Dirty Bubble|dirty bubble; Bubble Bass; Bubble Buddy; DoodleBob|doodlebob; Old Man Jenkins; Tom|chocolate guy|the chocolate guy; Fred|my leg guy|my leg; Harold; Nat Peterson|nat; Perch Perkins; Kevin C. Cucumber|kevin the sea cucumber;
    Flats the Flounder|flats; Wormy; Snellie; Mystery the Seahorse|mystery; The Alaskan Bull Worm|alaskan bull worm; The Strangler|tattletale strangler; The Hash-Slinging Slasher|hash slinging slasher; Nosferatu; Painty the Pirate|painty;
    French Narrator|the narrator|narrator; Grandma SquarePants|grandma; Harold SquarePants|spongebob's dad; Margaret SquarePants|spongebob's mom; Stanley S. SquarePants|stanley; BlackJack SquarePants|blackjack; Betsy Krabs|mama krabs; Herb Star; Margie Star;
    Mrs. Tentacles; Princess Mindy|mindy; Dennis; Burger Beard|burger-beard; King Poseidon|poseidon; Sage; Otto; Clem; Grandma Plankton; Spot;
    Jim; Jack M. Crazyfish; Sergeant Sam Roderick|sergeant roderick; Scooter; Don the Whale|don; Craig Mammalton; Jellyfish|the jellyfish;
    King Jellyfish|queen jellyfish; Blue Jellyfish|no name; Dr. Gill Gilliam|doctor gill gilliam; Purple Doctorfish|doctor; Nancy Suzy Fish; Mable; Norma Rechid; Evelyn;
    Ivy; Fish Head|johnny elaine|the realistic fish head; Puffy Fluffy; Rocky; Shelley; Mary; Junior; Baby Billy; Monroe Timmy Rechid|timmy; Sandals; Angry Jack; Triton; Hieronymus Glove|glove; Madame Hagfish; Bubbles the Dolphin|bubbles;
    Nobby|nobby and narlene; Narlene; Slappy Laszlo; Yeti Krab|the yeti krab; Abrasive SpongeBob|abrasive side; Cashina; Smitty Werbenjägermanjensen|smitty werbenjagermanjensen|smitty;
    Cyclops|the cyclops; David Hasselhoff|hasselhoff; The Sea Bear|sea bear; Sea Rhinoceros|sea rhino; The Gorilla|gorilla; Hans|the hand;
    Squidly|squidly the jester; Princess Pearl; Spongetron; Patron; SpongeGar|spongegar; Patar; Squog; Old Man Walker; Tony Fast Jr.|tony fast;
    The Health Inspector|health inspector; Mr. Doodles|mr doodles; Lou"""))],
 'friends': [('@friends', S("""Rachel Green|rachel; Monica Geller|monica; Phoebe Buffay|phoebe|regina phalange; Joey Tribbiani|joey; Chandler Bing|chandler; Ross Geller|ross; Gunther; Janice|janice litman-goralnik|janice hosenstein; Mike Hannigan|mike;
    Richard Burke|richard; Carol Willick|carol; Susan Bunch|susan; Ben Geller|ben; Emma Geller-Green|emma; Jack Geller|jack; Judy Geller|judy; Ursula Buffay|ursula; Frank Buffay Jr.|frank jr; Alice Knight|alice; Emily Waltham|emily; Julie;
    Paolo; Barry Farber|barry; Mindy; Tag Jones|tag; Mark Robinson|mark; Joshua Burgin|joshua; Paul Stevens|paul; Elizabeth Stevens|elizabeth; Charlie Wheeler|charlie; Mona; Chloe|the copy girl; Bonnie; Kathy; Janine Lecroix|janine; Kate Miller|kate;
    Pete Becker|pete; David|david the scientist guy; Estelle Leonard|estelle; Mr. Heckles|heckles; Mr. Treeger|treeger; Ugly Naked Guy; Fun Bobby; Eddie Menuek|eddie; Marcel; The Chick and the Duck|the chick|the duck; Hugsy; Dr. Drake Ramoray|drake ramoray;
    Nora Bing|nora tyler bing; Charles Bing|helena handbasket; Leonard Green|dr. green; Sandra Green; Jill Green|jill; Amy Green|amy; Mr. Tribbiani|joseph tribbiani sr.; Gloria Tribbiani; Gina Tribbiani|gina; Dina Tribbiani|dina; Mary Angela;
    Phoebe Abbott|phoebe sr.; Frank Buffay Sr.; Lily Buffay; Erica; Jack and Erica Bing|jack bing|erica bing; Leslie; Frank Jr. Jr.; Duncan; Roger; Ryan; Gary; Parker; Eric; Rob Donnen;
    Will Colbert|will; Danny; Russ; Dr. Tim Burke|tim burke; Sandy|sandy the nanny; Molly; Gavin Mitchell|gavin; Mr. Zelner|zelner; Joanna; Sophie; Mr. Waltham|stephen waltham;
    Andrea Waltham; Cassie Geller|cousin cassie; Nana; Dr. Leedbetter|donald ledbetter; Dr. Long; Dr. Oberman; Terry; Doug; Bob|toby; Steve|the restaurant owner; Ginger;
    Susie Moss|susie underpants; Tommy|the screamer; Jade; Kim Clozzi|kim; Nancy; Melissa Warburton|melissa; Sergei; Mischa; Margha; Malcolm; Vince; Jason Hurley; Kyle; Whitney; Tim|monica's sous chef; Julio; Alan; Kiki; Joanne;
    Earl; Hoshi|pete's trainer; Hilda; Cecilia Monroe|jessica lockhart; Richard Crosby; Zack; Owen; Precious; Benjamin Hobart|benji; Professor Spafford|spafford; Wendy; Clifford Burnett|cliff;
    Hope; Stu; Carl; Mackenzie; Erin; Kristen Lang|kristen; Katie; Mr. Kaplan; Bitsy Hannigan; Theodore Hannigan; Leonard Hayes"""))],
 'office': [('@office', S("""Michael Scott|michael; Dwight Schrute|dwight; Jim Halpert|jim; Pam Beesly|pam|pam halpert; Ryan Howard|ryan; Andy Bernard|andy|nard dog; Stanley Hudson|stanley; Kevin Malone|kevin; Angela Martin|angela; Oscar Martinez|oscar;
    Phyllis Vance|phyllis|phyllis lapin; Meredith Palmer|meredith; Creed Bratton|creed; Kelly Kapoor|kelly; Toby Flenderson|toby; Darryl Philbin|darryl; Erin Hannon|erin; Jan Levinson|jan; Holly Flax|holly; Karen Filippelli|karen; Roy Anderson|roy;
    David Wallace; Gabe Lewis|gabe; Robert California; Nellie Bertram|nellie; Jo Bennett|jo; Deangelo Vickers|deangelo; Charles Miner; Todd Packer|packer; Bob Vance|bob vance vance refrigeration; Mose Schrute|mose; Pete Miller|plop; Clark Green|dwight jr;
    Cathy Simms|cathy; Val Johnson|val; Nate Nickerson|nate; Hidetoshi Hasagawa|hide; Glenn; Madge; Lonny; Hank Tate|hank; Billy Merchant; Josh Porter; Hannah Smoterich-Barr|hannah; Martin Nash; Tony Gardner; Danny Cordray; Jordan Garfield;
    Senator Robert Lipton|the senator|robert lipton; Carol Stills|carol; Helene Beesly; Katy Moore|katy|the purse girl; Isabel Poreba|isabel; Donna Newton|donna; Jessica; Brian|brian the boom guy; Cece Halpert|cece; Philip Halpert; Astrid Levinson|astrid;
    Sasha Flenderson|sasha; Sprinkles; Bandit; Garbage; Princess Lady; Luke Cooper; Rolf Ahl|rolf; Zeke Schrute; Esther Bruegger|esther; Trevor; Ravi; A.J.|aj; Walter Bernard Sr.;
    Walter Bernard Jr.|walter jr; Ellen Bernard; Justine; Pete Halpert; Tom Halpert; Betsy Halpert; Gerald Halpert; Penny Beesly|penny; William Beesly; Meemaw|mee-maw; Teri Hudson; Cynthia; Melissa Hudson; Stacy;
    Abby; Jake Palmer|jake; Casey Dean; Gil; Matt|matt the warehouse guy; Michael Klump|michael scarn|prison mike|date mike; Recyclops; The Scranton Strangler|scranton strangler|george howard skub;
    Lloyd Gross|goldenface|cherokee jack; Irene; Angelo Grotti|grotti; Deborah Shoshlefski|ben nugent; Brenda Matlowe|brenda; Christian; Julius Erving|dr. j; W.B. Jones; Harry Jannerone; Stephanie; Jack; Justin Spitzer|justin polznik;
    Rachel Wallace; Teddy Wallace; Broccoli Rob; Lefevre|mr. lefevre; Erik Ward; Alan Brand; Dan Gore; Stu; Ronni; Troy Underbridge|troy; Kendall; Sadiq; Chet Montgomery; Merv Bronte; Nick the IT Guy|nick;
    Mark; Concierge Marie|marie; Colin; Fake Stanley; Robert Dunder; Robert Mifflin; Ed Truck; Tom Peets; Devon White|devon"""))],
 'seinfeld': [('@seinfeld', S("""Jerry Seinfeld|jerry; George Costanza|george|art vandelay; Elaine Benes|elaine; Cosmo Kramer|kramer; Newman; Frank Costanza|frank; Estelle Costanza|estelle; Morty Seinfeld|morty; Helen Seinfeld|helen; Uncle Leo|leo;
    Susan Ross|susan; David Puddy|puddy; J. Peterman|jacopo peterman|peterman; George Steinbrenner|steinbrenner; Mr. Pitt|justin pitt; Mr. Lippman|lippman; Jackie Chiles; Kenny Bania|bania; Tim Whatley; The Soup Nazi|soup nazi|yev kassem;
    Babu Bhatt|babu; Mickey Abbott|mickey; Bob Sacamano; Lomez; Jack Klompus|klompus; Crazy Joe Davola|joe davola; Lloyd Braun; Mr. Kruger|kruger; Mr. Wilhelm|wilhelm; Mr. Morgan; Russell Dalrymple|russell; Sue Ellen Mischke|sue ellen;
    Izzy Mandelbaum|mandelbaum; The Maestro|bob cobb|maestro; Poppie; The Drake|drake; The Bubble Boy|bubble boy|donald sanger; The Low Talker|low talker; The Close Talker|aaron|close talker; Jimmy; The Virgin|marla penny|marla; Mulva|dolores;
    Sidra; Keith Hernandez; Joe Mayo; Jake Jarmel; Tony; Rava; Ray; Bob and Cedric|bob|cedric; Sally Weaver; Franklin Delano Romanowski|fdr; Noreen; Dan|the high talker; Gene; Feldman; Slippery Pete; Sid; Darryl; Mr. Bookman|bookman|lt. bookman;
    Marcelino; Mr. Tuttle; Rabbi Kirschbaum|rabbi glickman; Dr. Wexler; Leland; Mr. Thomassoulo|thomassoulo; Mr. Ross|henry ross; Mrs. Ross; Manya; Nana;
    Babs Kramer|babs; Kramer's intern Darin|darin; Alton Benes; Deena; Shelly; Gwen; Lanette; Patty; Jenna; Meryl; Nina; Vanessa; Laura; Naomi; Karen; Ellen; Jodi; Tia Van Camp|tia; Claire|the waitress; Ruthie Cohen|ruthie;
    Larry the Cook|larry; Stan the Caddy|stan; Dr. Reston|reston; Kevin|bizarro jerry; Vargas; Jean-Paul|jean paul;
    Ping; Cheryl; Donald O'Brien|donald; Mel Sanger; Ned Isakoff|ned; Rudy|rudy's antique boutique; Steve Gendason|gendason; Bobby; Father Curtis; Sister Roberta; Ricky; Earl Haffler; Katya; Misha; Fragile Frankie Merman|frankie merman;
    Duncan Meyer; Lola; Alec Berg; Alan; Ada; Mabel Choate; Mrs. Choate; Hal Kitzmiller; Dugan; Eddie Sherman; Peggy; Lou Filerman; Sam; Roy; Dr. Siegel;
    Zach; Tom Pepper; Stu Chermak; The Pigman|pigman; Farfel; Rusty; Little Jerry Seinfeld|little jerry; Golden Boy; Ralph; The Wiz|nobody beats the wiz; H.e. Pennypacker|pennypacker;
    Kel Varnsen; Dr. Martin van Nostrand|van nostrand|dr. van nostrand; Susie; Eric the Clown; The Cable Guy|nick; Mr. Marbles|mr marbles"""))],
}
import json
_A = json.load(open('anchors.json'))
SPEC = {ds: [(_A[ds] if a.startswith('@') else a, l) for a, l in g] for ds, g in SPEC.items()}
