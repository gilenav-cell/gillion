import re,json,glob,sys
def L(t):
    ls=[x.strip() for x in t.replace("\n",";").split(";") if x.strip()]
    ls=[l for l in ls if not l.endswith(" is wrong")]
    seen=set(); out=[]
    for l in ls:
        k=l.split("|")[0].lower()
        if k in seen: continue
        seen.add(k); out.append(l)
    return "\n".join(out)
blocks=[]; qs=[]
allsrc="".join(open(f,encoding='utf-8').read() for f in glob.glob('*.py'))
def add(q,cat,ds,ok,bad):
    assert q not in allsrc, ('QUESTION EXISTS', q)
    assert ("'"+ds+"'") not in allsrc, ds
    okl=L(ok); badl=L(bad)
    okn={l.split("|")[0].lower() for l in okl.split("\n")}
    badl="\n".join(l for l in badl.split("\n") if l.split("|")[0].lower() not in okn)
    assert '"""' not in okl+badl
    blocks.append("\n_rare_turn(%r, %s, %r, \"\"\"\n%s\n\"\"\", \"\"\"\n%s\n\"\"\")\n"%(q,cat,ds,okl,badl)); qs.append(q)

add("Name a movie that came out in the 2000s (2000 through 2009)","POP","d_2000smovies","""
Avatar; The Dark Knight|dark knight; Gladiator; Finding Nemo; Shrek; Mean Girls; The Hangover|hangover; Superbad; Twilight; Iron Man; Spider-Man|spiderman|spider man; Elf; The Notebook|notebook;
Pirates of the Caribbean: The Curse of the Black Pearl|pirates of the caribbean|curse of the black pearl; The Lord of the Rings: The Fellowship of the Ring|lord of the rings|fellowship of the ring|lotr;
Harry Potter and the Sorcerer's Stone|harry potter|sorcerers stone; Napoleon Dynamite; Anchorman|anchorman the legend of ron burgundy; Step Brothers; Wedding Crashers; The Incredibles|incredibles; Up; WALL-E|wall-e|walle;
Ratatouille; Cars; Monsters, Inc.|monsters inc; Kung Fu Panda; Madagascar; Ice Age; Lilo & Stitch|lilo and stitch; Cast Away|castaway; Remember the Titans; Meet the Parents; Ocean's Eleven|oceans eleven|oceans 11;
Legally Blonde; Zoolander; The Fast and the Furious|fast and the furious|fast and furious; The 40-Year-Old Virgin|40 year old virgin; Knocked Up; Juno; Training Day; A Beautiful Mind|beautiful mind; Memento;
The Bourne Identity|bourne identity; Catch Me If You Can; Chicago; 8 Mile; Minority Report; Signs; My Big Fat Greek Wedding; Kill Bill|kill bill volume 1; School of Rock; Love Actually; Bruce Almighty; Old School;
Dodgeball|dodgeball a true underdog story; The Passion of the Christ|passion of the christ; Million Dollar Baby; Eternal Sunshine of the Spotless Mind|eternal sunshine; Shrek 2; Spider-Man 2|spiderman 2; National Treasure;
Batman Begins; Brokeback Mountain; Hitch; Mr. & Mrs. Smith|mr and mrs smith; War of the Worlds; Charlie and the Chocolate Factory; King Kong; The Chronicles of Narnia|narnia|the lion the witch and the wardrobe;
The Departed|departed; Casino Royale; Borat; Talladega Nights; The Devil Wears Prada|devil wears prada; Little Miss Sunshine; 300; Happy Feet; Night at the Museum; Click; The Da Vinci Code|da vinci code;
The Pursuit of Happyness|pursuit of happyness|pursuit of happiness; Transformers; No Country for Old Men; There Will Be Blood; I Am Legend; Bee Movie; The Simpsons Movie|simpsons movie; Enchanted; Hairspray;
Slumdog Millionaire; Mamma Mia!|mamma mia; Taken; Tropic Thunder; Pineapple Express; Forgetting Sarah Marshall; Gran Torino; The Curious Case of Benjamin Button|benjamin button; Hancock; Inglourious Basterds|inglorious bastards|inglourious basterds;
The Blind Side|blind side; District 9; Star Trek; Zombieland; Paranormal Activity; The Hurt Locker|hurt locker; Coraline; (500) Days of Summer|500 days of summer; Erin Brockovich; Traffic; X-Men|x men; Scary Movie;
Bring It On; Miss Congeniality; Coyote Ugly; Almost Famous; Crouching Tiger, Hidden Dragon|crouching tiger hidden dragon|crouching tiger; O Brother, Where Art Thou?|o brother where art thou; The Patriot|patriot;
The Perfect Storm|perfect storm; Gone in 60 Seconds|gone in sixty seconds; How the Grinch Stole Christmas|the grinch|grinch; The Emperor's New Groove|emperors new groove; Chicken Run; Pearl Harbor; Moulin Rouge!|moulin rouge;
Bridget Jones's Diary|bridget jones diary|bridget jones; The Princess Diaries|princess diaries; Spy Kids; Black Hawk Down; Super Troopers; The Royal Tenenbaums|royal tenenbaums; Amelie; Spirited Away; Donnie Darko;
Attack of the Clones|star wars attack of the clones; Revenge of the Sith|star wars revenge of the sith; Gangs of New York; The Pianist|pianist; The Ring|ring; 28 Days Later; Saw; Final Destination;
The Polar Express|polar express; Troy; The Day After Tomorrow|day after tomorrow; I, Robot|i robot; Collateral; Ray; The Aviator|aviator; Sideways; Garden State; White Chicks; 50 First Dates; 13 Going on 30;
A Cinderella Story|cinderella story; Freaky Friday; Holes; Cheaper by the Dozen; Finding Neverland; Crash; Walk the Line; Sin City; V for Vendetta; Pride & Prejudice|pride and prejudice; The Longest Yard|longest yard;
The Prestige|prestige; Pan's Labyrinth|pans labyrinth; Blood Diamond; Children of Men; Step Up; She's the Man|shes the man; Nacho Libre; Accepted; Rocky Balboa; Dreamgirls; Superman Returns; The Bourne Ultimatum|bourne ultimatum;
Zodiac; Atonement; American Gangster; Hot Fuzz; Shaun of the Dead; Disturbia; Alvin and the Chipmunks; Cloverfield; Marley & Me|marley and me; Role Models; Yes Man; Wanted; Bolt; Sex and the City; New Moon|twilight new moon;
The Princess and the Frog|princess and the frog; 2012; Sherlock Holmes; Watchmen; Angels & Demons|angels and demons; The Proposal|proposal; Up in the Air; Fantastic Mr. Fox|fantastic mr fox; The Lord of the Rings: The Return of the King|return of the king;
The Lord of the Rings: The Two Towers|two towers|the two towers; Harry Potter and the Goblet of Fire|goblet of fire; Harry Potter and the Prisoner of Azkaban|prisoner of azkaban; The Matrix Reloaded|matrix reloaded;
Bad Boys II|bad boys 2; Mystic River; Lost in Translation; Monsters vs. Aliens|monsters vs aliens; High School Musical 3|high school musical 3 senior year; Hannah Montana: The Movie|hannah montana the movie|hannah montana movie;
The Bucket List|bucket list; Grown-ish is wrong; Big Fish; Seabiscuit; Friday Night Lights; Coach Carter; Miracle; Glory Road; Invincible; We Are Marshall; The Rookie|rookie; Radio; Varsity Blues is wrong; Blades of Glory; Semi-Pro|semi pro; Kicking & Screaming|kicking and screaming
""","""
Titanic; The Matrix|matrix; Inception; Toy Story; The Avengers|avengers; Jurassic Park; Forrest Gump; Pulp Fiction; The Shawshank Redemption|shawshank redemption|shawshank; The Lion King|lion king; Frozen;
Star Wars; The Godfather|godfather; Back to the Future; Toy Story 3; The Social Network|social network; Bridesmaids; Fight Club; The Sixth Sense|sixth sense; American Pie; Office Space; Home Alone; Black Panther;
Barbie; Oppenheimer; Top Gun; Interstellar; The Hunger Games|hunger games; Despicable Me; Tangled; Varsity Blues; Saving Private Ryan; Avengers: Endgame|endgame; Jaws; E.T.|et; Ghostbusters
""")

add("Name an NBA guard, past or present (point guards and shooting guards)","SP","d_nbaguards","""
Michael Jordan|jordan|mj; Stephen Curry|steph curry|curry|steph; Kobe Bryant|kobe; Magic Johnson|magic; Allen Iverson|iverson|ai; Dwyane Wade|d wade|wade|dwayne wade; James Harden|harden; Kyrie Irving|kyrie;
Russell Westbrook|westbrook; Luka Doncic|luka|doncic; Chris Paul|cp3; Damian Lillard|lillard|dame; Klay Thompson|klay; Shai Gilgeous-Alexander|sga|shai|shai gilgeous alexander; Anthony Edwards|ant|ant edwards;
Derrick Rose|d rose; Steve Nash|nash; Ja Morant|morant|ja; Devin Booker|booker; Donovan Mitchell; Trae Young|trae; Jason Kidd|kidd; John Stockton|stockton; Isiah Thomas; Reggie Miller; Ray Allen; Jerry West;
Oscar Robertson|big o; Pete Maravich|pistol pete|maravich; Gary Payton|payton|the glove; Clyde Drexler|drexler; Penny Hardaway|anfernee hardaway|penny; Vince Carter; Tracy McGrady|t-mac|tmac|mcgrady;
Manu Ginobili|ginobili|manu; Tony Parker; Jalen Brunson|brunson; Tyrese Haliburton|haliburton; Tyrese Maxey|maxey; LaMelo Ball|lamelo; Lonzo Ball|lonzo; De'Aaron Fox|deaaron fox|fox; Zach LaVine|lavine;
Bradley Beal|beal; CJ McCollum|mccollum; Jrue Holiday|holiday; Kyle Lowry|lowry; DeMar DeRozan|derozan; John Wall; Rajon Rondo|rondo; Chauncey Billups|billups; Rip Hamilton|richard hamilton; Baron Davis;
Gilbert Arenas|arenas|agent zero; Stephon Marbury|marbury; Steve Francis; Deron Williams; Kemba Walker|kemba; Isaiah Thomas; Mike Conley|conley; Jeremy Lin|lin; Derek Fisher|fisher; Tim Hardaway; Mitch Richmond;
Joe Dumars|dumars; Mark Price; Kevin Johnson; Muggsy Bogues|muggsy; Spud Webb; Nate Robinson; Jason Williams|white chocolate; Mike Bibby|bibby; Sam Cassell|cassell; Nick Van Exel|van exel; Latrell Sprewell|sprewell;
Michael Redd|redd; Joe Johnson; Jason Terry; Jamal Crawford; Lou Williams; J.R. Smith|jr smith; JJ Redick|redick; Danny Green; Marcus Smart|smart; Fred VanVleet|vanvleet; Dejounte Murray; Jamal Murray;
Darius Garland|garland; Cade Cunningham|cade; Jalen Green; Josh Giddey|giddey; Austin Reaves|reaves; D'Angelo Russell|dangelo russell; Jordan Clarkson|clarkson; Jordan Poole|poole; Tyler Herro|herro;
Desmond Bane|bane; Anfernee Simons|simons; Coby White; Cam Thomas; Derrick White; Alex Caruso|caruso; Patrick Beverley|beverley|pat bev; Seth Curry; Dell Curry; Steve Kerr|kerr; John Paxson|paxson;
B.J. Armstrong|bj armstrong; Ron Harper; Byron Scott; Michael Cooper; Dennis Johnson; Danny Ainge|ainge; Bob Cousy|cousy; Walt Frazier|clyde frazier|frazier; Earl Monroe|earl the pearl; Dave Bing|bing;
Nate Archibald|tiny archibald; George Gervin|gervin|iceman; David Thompson; Sidney Moncrief|moncrief; Maurice Cheeks|mo cheeks; Lenny Wilkens|wilkens; Hal Greer; Sam Jones; Gail Goodrich|goodrich;
Calvin Murphy; World B. Free|world b free; Rod Strickland|strickland; Terry Porter; Kenny Anderson; Kenny Smith|the jet; Avery Johnson; Mahmoud Abdul-Rauf|mahmoud abdul rauf|chris jackson; Allan Houston;
John Starks|starks; Jeff Hornacek|hornacek; Dan Majerle|majerle; Eddie Jones; Jerry Stackhouse|stackhouse; Brandon Roy; Monta Ellis; Tyreke Evans; Brandon Jennings; Jameer Nelson; Raymond Felton|felton;
Devin Harris; Andre Miller; Kirk Hinrich|hinrich; Ben Gordon; Leandro Barbosa|barbosa; Shaun Livingston|livingston; Goran Dragic|dragic; Ricky Rubio|rubio; Victor Oladipo|oladipo; Bronny James|bronny;
Stephon Castle; Reed Sheppard; Tim Hardaway Jr.|tim hardaway jr; Mookie Blaylock|blaylock; Earl Boykins|boykins; Hersey Hawkins; Fat Lever; K.C. Jones|kc jones; O.J. Mayo|oj mayo; Kyle Korver|korver
""","""
LeBron James|lebron; Shaquille O'Neal|shaq|shaquille oneal; Kareem Abdul-Jabbar|kareem; Larry Bird|bird; Tim Duncan|duncan; Kevin Durant|kd|durant; Giannis Antetokounmpo|giannis; Nikola Jokic|jokic;
Joel Embiid|embiid; Wilt Chamberlain|wilt; Bill Russell; Hakeem Olajuwon|hakeem; Charles Barkley|barkley; Karl Malone; Dirk Nowitzki|dirk; Kevin Garnett|garnett|kg; Kawhi Leonard|kawhi; Anthony Davis;
Victor Wembanyama|wemby|wembanyama; Jayson Tatum|tatum; Scottie Pippen|pippen; Dennis Rodman|rodman; Carmelo Anthony|melo|carmelo; Dwight Howard; Yao Ming|yao; Zion Williamson|zion; Julius Erving|dr j|dr. j;
Patrick Ewing|ewing; David Robinson; Draymond Green|draymond
""")

add("Name a famous guitarist (lead, rhythm or acoustic - not a drummer or a bass player)","'Music'","d_guitarists","""
Jimi Hendrix|hendrix; Eric Clapton|clapton; Eddie Van Halen|van halen|evh; Jimmy Page|page; Slash; Keith Richards|richards; Carlos Santana|santana; B.B. King|bb king; Prince; Chuck Berry; Stevie Ray Vaughan|srv|stevie ray vaughn;
John Mayer|mayer; Kurt Cobain|cobain; Brian May; George Harrison|harrison; Angus Young|angus; David Gilmour|gilmour; The Edge|edge; Jeff Beck|beck; Pete Townshend|townshend; Tony Iommi|iommi; Jerry Garcia|garcia;
Randy Rhoads|rhoads; Duane Allman; Les Paul; John Lennon|lennon; Bruce Springsteen|springsteen; Tom Petty|petty; Neil Young; Jack White; Tom Morello|morello; Kirk Hammett|hammett; James Hetfield|hetfield;
Joe Perry; Dimebag Darrell|dimebag; Buddy Guy; Robert Johnson; Muddy Waters; Chet Atkins|atkins; Joe Satriani|satriani; Steve Vai|vai; Yngwie Malmsteen|yngwie|malmsteen; John Frusciante|frusciante; Ace Frehley|frehley;
Mark Knopfler|knopfler; Billy Gibbons|gibbons; Keith Urban; Brad Paisley|paisley; Vince Gill; Willie Nelson; Bo Diddley; Buddy Holly; Link Wray; Dick Dale; Ritchie Blackmore|blackmore; Ronnie Wood|ron wood;
Peter Frampton|frampton; Joe Walsh|walsh; Don Felder|felder; Lindsey Buckingham|buckingham; Peter Green; Rory Gallagher; Gary Moore; Johnny Marr|marr; Noel Gallagher; Jonny Greenwood|greenwood;
Billie Joe Armstrong|billie joe; Tom DeLonge|delonge; Dave Navarro|navarro; Mike McCready|mccready; Jerry Cantrell|cantrell; Kim Thayil|thayil; Billy Corgan|corgan; St. Vincent|st vincent|annie clark;
Bonnie Raitt|raitt; Joan Jett; Nancy Wilson; Sister Rosetta Tharpe|rosetta tharpe; H.E.R.|her; Gary Clark Jr.|gary clark jr; Joe Bonamassa|bonamassa; Derek Trucks|trucks; Warren Haynes|haynes; Dickey Betts|betts;
Zakk Wylde|wylde; Dave Mustaine|mustaine; Synyster Gates; Nuno Bettencourt|nuno; Richie Sambora|sambora; Mick Mars; Steve Howe; Robert Fripp|fripp; Alex Lifeson|lifeson; Steve Lukather|lukather; Neal Schon|schon;
Ted Nugent|nugent; Frank Zappa|zappa; Robby Krieger|krieger; John Fogerty|fogerty; Albert King; Freddie King; T-Bone Walker|t bone walker; John Lee Hooker|hooker; Django Reinhardt|django; Wes Montgomery;
George Benson|benson; Pat Metheny|metheny; Andres Segovia|segovia; Tommy Emmanuel; Tim Henson; Ed Sheeran|sheeran; Nile Rodgers; Johnny Ramone; Steve Jones; Joe Strummer|strummer; Izzy Stradlin|izzy;
Malcolm Young; Glenn Tipton|tipton; K.K. Downing|kk downing; Adrian Smith; Dave Murray; Kerry King; Scott Ian; Trey Anastasio|trey|anastasio; John Petrucci|petrucci; Eric Johnson; Lita Ford; Orianthi;
Brian Setzer|setzer; Chris Stapleton|stapleton; Billy Strings; Marcus King; Mick Taylor; Bob Dylan|dylan; Johnny Cash|cash; Taylor Swift; Elvis Presley|elvis; Paul Simon; James Taylor; Dave Matthews; Jason Mraz is wrong;
Lenny Kravitz|kravitz; Mike Campbell; Elliot Easton; Rick Nielsen|nielsen; Tom Scholz|scholz; Mick Ronson|ronson; Steve Cropper|cropper; Scotty Moore; Carl Perkins; Duane Eddy; Roy Clark; Glen Campbell; Jerry Reed;
Merle Travis; Doc Watson; Tony Rice; Bonnie Raitt twice is wrong; Susan Tedeschi|tedeschi; Kenny Wayne Shepherd; Jonny Lang; Robert Cray|cray; Kaki King; Mdou Moctar; Tosin Abasi|abasi; Polyphia is wrong; Wolfgang Van Halen|wolfgang
""","""
Ringo Starr|ringo; Neil Peart|peart; John Bonham|bonham; Keith Moon; Dave Grohl|grohl; Phil Collins; Travis Barker|barker; Lars Ulrich|lars; Questlove; Tommy Lee; Paul McCartney|mccartney; Flea; Freddie Mercury;
Mick Jagger|jagger; Elton John; Billy Joel; Stevie Wonder; Bono; Axl Rose|axl; Robert Plant|plant; Ozzy Osbourne|ozzy; Geddy Lee|geddy; Sting; Charlie Watts|watts; Ginger Baker; Sheila E.|sheila e; Les Claypool|claypool;
John Entwistle|entwistle; Gene Simmons; Roger Taylor; Alex Van Halen
""")

add("Name a reality competition show where contestants are voted off, cut or eliminated","POP","d_realitycomp","""
Survivor; The Bachelor|bachelor; American Idol; The Voice|voice; Dancing with the Stars|dwts; Big Brother; The Amazing Race|amazing race; The Bachelorette|bachelorette; America's Got Talent|americas got talent|agt;
Top Chef; Hell's Kitchen|hells kitchen; MasterChef|master chef; The Masked Singer|masked singer; RuPaul's Drag Race|rupauls drag race|drag race; Project Runway; America's Next Top Model|americas next top model|antm;
The Apprentice|apprentice; Love Island; Love Is Blind; The Challenge|challenge; The Traitors|traitors; Squid Game: The Challenge|squid game the challenge; Fear Factor; The Biggest Loser|biggest loser;
So You Think You Can Dance|sytycd; The X Factor|x factor; Bachelor in Paradise; Too Hot to Handle; The Circle|circle; Chopped; The Great British Bake Off|great british bake off|great british baking show|bake off;
American Ninja Warrior|ninja warrior; Wipeout; Beast Games; Cupcake Wars; Iron Chef|iron chef america; Beat Bobby Flay; Nailed It!|nailed it; Is It Cake?|is it cake; Lego Masters; Tough as Nails; Alone; The Mole|mole;
Temptation Island; Are You the One?|are you the one; Flavor of Love; Rock of Love; I Love New York; Joe Millionaire; Average Joe; Beauty and the Geek; Paradise Hotel; Perfect Match; FBoy Island|fboy island; Ink Master;
Face Off; Forged in Fire; Blown Away; Making the Cut; Next in Fashion; Top Shot; Last Comic Standing; Star Search; America's Best Dance Crew|americas best dance crew|abdc; World of Dance; Making the Band;
Nashville Star; The Sing-Off|sing off|the sing off; Celebrity Apprentice|the celebrity apprentice; Celebrity Big Brother; I'm a Celebrity... Get Me Out of Here!|im a celebrity get me out of here|im a celebrity;
Special Forces: World's Toughest Test|special forces; Claim to Fame; Kid Nation; Rock the Block; Design Star|hgtv design star; Worst Cooks in America|worst cooks; Guy's Grocery Games|guys grocery games|triple g;
Tournament of Champions; Food Network Star|the next food network star; Halloween Baking Championship; Holiday Baking Championship; Kids Baking Championship; MasterChef Junior|masterchef jr; Next Level Chef;
The Great American Baking Show|great american baking show; Crime Scene Kitchen; BBQ Brawl; Chopped Junior; Cutthroat Kitchen; Deal or No Deal Island; Physical: 100|physical 100; The Devil's Plan|devils plan;
Rhythm + Flow|rhythm and flow; Building the Band; Strictly Come Dancing|strictly; Britain's Got Talent|britains got talent|bgt; Pop Idol; The Golden Bachelor|golden bachelor; The Golden Bachelorette|golden bachelorette;
Road Rules; Endurance; The Titan Games|titan games; Eco-Challenge|eco challenge; Race to Survive: Alaska|race to survive alaska|race to survive; Snake in the Grass; Hunted; Stars on Mars; Holey Moley; Floor Is Lava|the floor is lava;
Skating with the Stars; The Glass House|glass house; Rock Star: INXS|rock star inxs|rock star; Lip Sync Battle; Dancing on Ice; The Great Pottery Throw Down|pottery throw down; Glow Up; The Big Flower Fight|big flower fight;
School of Chocolate; Baking Impossible; Sugar Rush; Zumbo's Just Desserts|zumbos just desserts; The Final Table|final table; Barbecue Showdown|american barbecue showdown; Pressure Cooker; The Trust|the trust a game of greed;
Million Dollar Secret; The Anonymous; House of Villains; The Summit|summit; Got to Dance is wrong; Battlebots is wrong; Dance 100; Baddies is wrong; Got Talent is wrong; American Gladiators is wrong; Destination X; The Hunt for the Champion is wrong; 99 to Beat
""","""
Keeping Up with the Kardashians|kardashians|the kardashians; The Real Housewives|real housewives; Jersey Shore; The Real World|real world; Jeopardy!|jeopardy; Wheel of Fortune; Family Feud; The Price Is Right|price is right;
Shark Tank; Deadliest Catch; Pawn Stars; Duck Dynasty; Cops; 90 Day Fiance|90 day fiancé; Married at First Sight; Vanderpump Rules; Below Deck; Teen Mom; The Osbournes|osbournes; Queer Eye; Selling Sunset; Storage Wars;
Dance Moms; Naked and Afraid; Love on the Spectrum; The Simple Life|simple life; American Gladiators; Who Wants to Be a Millionaire|millionaire; Deal or No Deal; Say Yes to the Dress; Hoarders
""")

add("Name something people eat or drink at breakfast","FOOD","d_breakfast","""
Eggs|egg|scrambled eggs|fried eggs|fried egg|scrambled egg; Bacon; Pancakes|pancake|flapjacks|hotcakes; Cereal; Coffee; Waffles|waffle; Toast; Orange juice|oj|juice; Sausage|sausage links|sausage patty|breakfast sausage;
Oatmeal|oats; Bagel|bagels|bagel with cream cheese; French toast; Yogurt|yoghurt; Hash browns|hashbrowns|hash brown; Milk; Muffin|muffins|blueberry muffin; Donut|doughnut|donuts|doughnuts; Fruit|fresh fruit|berries;
Banana; Tea|hot tea; Omelet|omelette; Biscuits and gravy|biscuits & gravy|sausage gravy; Biscuit|biscuits; Grits; Breakfast burrito; Breakfast sandwich|egg mcmuffin|mcmuffin|egg sandwich|bacon egg and cheese;
Croissant; English muffin; Granola; Smoothie; Ham; Avocado toast; Pop-Tarts|pop tarts|pop tart; Cinnamon roll|cinnamon rolls|cinnamon bun; Home fries|breakfast potatoes|fried potatoes; Eggs Benedict|eggs benny;
Quiche; Frittata; Crepes|crepe; Parfait|yogurt parfait; Lox|bagel and lox|smoked salmon; Steak and eggs; Chicken and waffles; Corned beef hash|hash; Scrapple; Pork roll|taylor ham; Canadian bacon; Turkey bacon;
Grapefruit; Apple juice; Cranberry juice; Tomato juice|v8; Hot chocolate|cocoa|hot cocoa; Chocolate milk; Protein shake; Mimosa|mimosas; Bloody Mary; Toaster Strudel|toaster strudels; Eggo waffles|eggo|eggos;
Cream of Wheat|farina; Granola bar|breakfast bar; Breakfast pizza; Huevos rancheros; Chilaquiles; Breakfast tacos|breakfast taco; Migas; Shakshuka; Congee; Beignets|beignet; Danish|cheese danish; Scone|scones;
Coffee cake; Banana bread; Jam or jelly|toast with jam|jam|jelly; Peanut butter toast|peanut butter; Cottage cheese; Hard-boiled egg|hard boiled egg|boiled egg|hard boiled eggs; Poached egg|poached eggs;
Overnight oats; Chia pudding; Acai bowl|açaí bowl; Muesli; Kolache|kolaches; Spam; Chorizo|chorizo and eggs; Country ham; Chicken fried steak|country fried steak; Dutch baby; Blintzes|blintz; Latkes|potato pancakes;
Johnnycakes|johnny cakes|hoecakes; Crumpets|crumpet; Baked beans|beans on toast; Black pudding; Kippers; Porridge; Miso soup; Cold pizza|leftover pizza; Energy drink|red bull; Water; Espresso; Latte; Cappuccino;
Iced coffee|cold brew; Chai|chai latte; Butter; Syrup|maple syrup; Cream cheese; Tater tots; Strawberries; Blueberries; Apple; Melon|cantaloupe; Toast soldiers is wrong; Egg whites; Egg bites; Breakfast casserole;
Monkey bread; Sticky buns|sticky bun; French toast sticks; Pigs in a blanket; Kielbasa; Liver mush is wrong; Fried apples; Cheese grits is wrong; Rice; Tamales; Pan dulce|conchas; Churros; Empanadas is wrong; Arepas|arepa; Tortilla espanola is wrong; Bubble and squeak
""","""
Spaghetti; Burger|hamburger|cheeseburger; Hot dog; Tacos|taco; Salad; Soup; Sushi; Lasagna; Fried chicken; French fries|fries; Ice cream; Beer; Wine; Soda|coke|pop; Chili; Pot roast; Mac and cheese|macaroni and cheese;
Nachos; Ribs; Meatloaf; Chicken nuggets; Popcorn; Cake; Steak; Turkey; Mashed potatoes; Pizza; Sandwich; Whiskey; Candy
""")
out="\n# ---- Day %s ----"%sys.argv[1]+"".join(blocks)
assert " is wrong" not in out
open('extra_topics84.py','a',encoding='utf-8').write(out)
c=json.load(open('daily_curated.json',encoding='utf-8')); assert not c[sys.argv[1]]['r'][0] in qs; c[sys.argv[1]]['r']=qs; assert len(qs)==5
json.dump(c,open('daily_curated.json','w',encoding='utf-8'),ensure_ascii=False)
b=int(re.search(r'var BUILD = (\d+),',open('index.html').read()).group(1)); s=open('index.html').read()
open('index.html','w').write(s.replace('var BUILD = %d,'%b,'var BUILD = %d,'%(b+1)).replace('?v=%d"'%b,'?v=%d"'%(b+1))); open('version.json','w').write('{"v": %d}\n'%(b+1)); print("build",b+1)
