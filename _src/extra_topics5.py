# Final assembly: the daily bank.
# Each mode has 8 lanes. A round takes one question from each lane, so every round has the same spread of subjects.
# Every slot is one subject (one list of answers), used once per cycle. A slot may hold several questions about its
# subject; a later cycle asks the next one. No list of answers appears in more than one slot anywhere in the game.
QI = {}
for _i, _p in enumerate(PROMPTS):
    QI.setdefault((_p['m'], _p['q']), _i)
def slot(mode, item):
    qs_ = [item] if isinstance(item, str) else list(item)
    out = []
    for q in qs_:
        assert (mode, q) in QI, 'missing prompt: ' + q
        out.append(QI[(mode, q)])
    assert len(out) == len(set(out))
    return out
def fam(prefix, order=None):
    """All Closest questions whose text starts with prefix (in build order), optionally starting with the given ones."""
    qs_ = [p['q'] for p in PROMPTS if p['m'] == 'c' and p['q'].startswith(prefix)]
    assert qs_, prefix
    head = [q for q in (order or []) if q in qs_]
    assert len(head) == len(order or []), (prefix, order)
    return head + [q for q in qs_ if q not in head]

RARE_LANES = [
 # screen characters and legends
 ['Name a character from Game of Thrones', 'Name a character from Stranger Things', 'Name a character from Seinfeld', 'Name a character from Parks and Recreation',
  'Name a DC Comics hero', 'Name a famous horror movie villain or monster', 'Name a mythical creature', 'Name a Looney Tunes character', 'Name a character from the Shrek movies',
  'Name a character from The Office (US)', 'Name a character from Friends', 'Name a character from Harry Potter', 'Name a character from The Simpsons', 'Name a Star Wars character',
  'Name a character from SpongeBob SquarePants', 'Name a member of the Fellowship of the Ring', 'Name a Disney princess (Elsa and Anna count)', 'Name a Greek god or goddess (Titans count)',
  # day 3 (appended; rows above stay as they are)
  'Name a Marvel hero (movies and comics both count)', 'Name a character from The Muppets or Sesame Street', 'Name a Disney or Pixar villain', 'Name a famous dog from a movie, TV show, cartoon or book', 'Name a character from Breaking Bad or Better Call Saul', 'Name a character from the Toy Story movies', "Name one of Snow White's seven dwarfs or one of Santa's reindeer", 'Name a famous fictional robot, android or talking computer', 'Name a character from The Hunger Games (books or movies, the prequel counts)'],
 # food and drink
 ['Name a kind of cookie', 'Name a Mexican food', 'Name a Thanksgiving food', 'Name a coffee drink', 'Name a dish from a Chinese takeout menu', 'Name a kind of nut', 'Name a cocktail',
  'Name a kind of bread', 'Name a cut of beef or steak',
  'Name a fruit', 'Name a type of cheese', 'Name a type of pasta', 'Name a vegetable', 'Name a pizza topping', 'Name a kind of sandwich', 'Name an ice cream flavor', 'Name an herb or spice', 'Name a kind of soup',
  # day 3 (appended; rows above stay as they are)
  'Name a breakfast food', 'Name a type of wine (a grape or a style)', "Name a food you'd find at a backyard cookout or barbecue", 'Name a dessert', 'Name something on the menu at a sushi or Japanese restaurant', 'Name a potato dish or a way potatoes are served', 'Name a condiment or sauce', 'Name a Southern or soul food dish', 'Name a kind of sausage, deli meat or cured meat'],
 # places and travel
 ['Name a river', 'Name an island', 'Name a famous lake', 'Name a currency (the money used in some country)', 'Name an ocean or a sea', 'Name a desert',
  'Name a borough or neighborhood in New York City', 'Name a famous street or road (real or fictional)', 'Name a theme park or amusement park',
  'Name a Canadian province or territory', 'Name a major airport (the name, city or code)', 'Name a landform (a natural feature like a valley)', 'Name a ski resort',
  'Name a national capital city in Europe', 'Name a city or town in Virginia', 'Name a US national park', 'Name a language', 'Name an airline',
  # day 3 (appended; rows above stay as they are)
  'Name a US state capital', 'Name a Las Vegas hotel or casino (past or present)', 'Name a way to get from place to place (a vehicle or other mode of transportation)', 'Name a beach town on the US East Coast (Maine to the Florida Keys)', 'Name a city or town in Italy', "Name a business or public place found in almost any American town", 'Name a landmark, monument or museum in or right around Washington, DC', 'Name a kind of home or place people live in', 'Name a famous bridge, tunnel, dam or canal'],
 # famous people
 ['Name a rapper', 'Name a country music artist', 'Name a rock band', 'Name a famous composer', 'Name a famous painter', 'Name a pro wrestler (WWE, WCW or AEW)',
  'Name a TV talk show host (daytime or late night)', 'Name a Saturday Night Live cast member (past or present)', 'Name a famous scientist or inventor',
  'Name an actor who has played James Bond or Batman in a movie', 'Name a famous comedian', 'Name a celebrity chef or TV cook', 'Name a famous author or poet', 'Name a famous tennis player',
  'Name a famous boxer or MMA fighter', 'Name a member of the British royal family (past or present)', 'Name a famous movie director', 'Name a member of NSYNC or the Backstreet Boys',
  # day 3 (appended; rows above stay as they are)
  'Name a solo pop star (not a rapper, a band or a country act)', 'Name an NFL quarterback (past or present)', 'Name a First Lady of the United States', 'Name a famous billionaire (real people, living or dead)', 'Name a famous Olympic athlete (Summer or Winter Games)', 'Name a famous person or character named Chris or Christopher', 'Name a Kardashian or Jenner (partners, exes and kids count)', 'Name a famous real-life explorer or astronaut', 'Name a famous golfer (men or women, any era)'],
 # sports, games and play
 ['Name a position on a football team', 'Name a sport in the Winter Olympics', 'Name a toy or gadget that was big in the 1990s', 'Name a character from the Super Mario games',
  'Name one of the original 151 Pokemon', 'Name an exercise you would do at the gym (strength or bodyweight)', 'Name a martial art or combat sport',
  "Name a playground game or kids' party game", 'Name a party game or drinking game for adults',
  'Name a ride or game at a carnival or county fair', 'Name a golf term (a shot, a score, a club or part of the course)', 'Name a college football bowl game', 'Name a type of pitch in baseball',
  'Name an NBA team', 'Name a school in the ACC', 'Name a poker hand', 'Name a suspect, weapon or room from the board game Clue', 'Name a dance or dance style',
  # day 3 (appended; rows above stay as they are)
  'Name a board game', 'Name a famous stadium, arena, ballpark or racetrack', 'Name a video game or video game series', 'Name a piece of sports equipment or gear', 'Name a card game', 'Name a major sporting event or championship (like the World Series)', 'Name a college sports team nickname (what the teams are called, not the school)', 'Name a sport or game played with a ball', 'Name a water sport or something fun to do on or in the water'],
 # titles: movies, shows, books, songs
 ['Name a movie starring Tom Hanks (voice roles count)', 'Name a reality TV show', 'Name a TV game show', 'Name a Broadway musical', 'Name a picture book for young kids',
  'Name a novel or play that gets assigned in school (no Shakespeare)', 'Name a song by the Beatles', 'Name a podcast', 'Name a sports movie',
  'Name a nursery rhyme or song for little kids', 'Name a newspaper comic strip', 'Name a TV show for toddlers and preschoolers', 'Name a ride or attraction at a Disney park', 'Name a romantic comedy',
  'Name a Pixar movie', 'Name a play by Shakespeare', 'Name a Christmas movie', 'Name a Nickelodeon show from the 1990s or 2000s',
  # day 3 (appended; rows above stay as they are)
  'Name a Netflix original series or movie', 'Name a Christmas song or carol', 'Name a movie that won Best Picture at the Oscars (1972 or later, plus a few classics)', 'Name a song from a Disney or Pixar movie', 'Name a famous book series (for kids, teens or adults)', 'Name a movie starring Adam Sandler', 'Name a movie franchise (a series with at least two films)', 'Name a TV sitcom (any era, cartoons count)', 'Name an animated movie that is NOT from Disney or Pixar'],
 # brands and things you buy
 ['Name a grocery store chain', 'Name a store or stand you would find in a shopping mall', 'Name a brand of chips or crunchy snacks', 'Name a magazine', 'Name a TV channel or network',
  'Name a product made by Apple', 'Name a car model (the model, not the brand)', 'Name a brand of beer', 'Name a sportswear or athletic shoe brand',
  'Name a hotel chain or hotel brand', 'Name a makeup, skincare or grooming brand', 'Name a brand of cleaning or laundry product', 'Name a luxury or designer brand', 'Name an insurance company',
  'Name a candy or candy bar', 'Name a fast food chain', 'Name a soda', 'Name a breakfast cereal',
  # day 3 (appended; rows above stay as they are)
  'Name a car brand', 'Name a brand mascot or advertising character', 'Name a brand of liquor (whiskey, vodka, rum, tequila, gin and the rest)', 'Name a social media app or site', 'Name a sit-down chain restaurant (the kind with a server)', 'Name a bank, credit card company or payment app', 'Name a gas station or convenience store chain', 'Name an over-the-counter medicine or drugstore remedy brand', 'Name an electronics or computer brand'],
 # nature and everyday things
 ['Name a piece of furniture', 'Name a font', 'Name a school supply', 'Name a type of weather', 'Name a breed or type of cat', 'Name a programming language',
  'Name a US federal agency, department or military branch', 'Name a kitchen utensil or hand tool (nothing you plug in)', 'Name an item of clothing',
  'Name a bird', 'Name an insect', 'Name an animal that lives in the ocean', 'Name a dinosaur (famous prehistoric reptiles count)', 'Name a gemstone', 'Name a color', 'Name a flower',
  'Name a kind of tree', "Name something you'd find in a toolbox",
  # day 3 (appended; rows above stay as they are)
  'Name a room or space in a house', 'Name a bone in the human body', 'Name a hairstyle or haircut', 'Name a kind of doctor or other health care specialist', 'Name a reptile or amphibian', 'Name a punctuation mark or keyboard symbol (not a letter or a number)', 'Name something you buy or need for a new baby (gear and supplies, not food)', 'Name a slang word for money', 'Name a kitchen appliance'],
]
_RM = 'Name a major US city about %s miles from Richmond, Virginia, in a straight line (closest wins)'
_C30 = 'Name one of the 30 biggest US cities with a population closest to %s (city limits, 2020 Census)'
CLOSE_LANES = [
 # geography
 [["Name a big US city whose original area code is closest to 500", _RM % '500', 'Name a major US city that sits closest to 40 degrees north latitude', _RM % '1,000',
   'Name a major US city that sits closest to 100 degrees west longitude', _C30 % '1 million', _RM % '250', _C30 % '2.5 million', _RM % '2,000', _C30 % '700,000'],
  ['Name the US state that comes closest to 25th in alphabetical order', 'Name a US state with electoral votes closest to 10', 'Name a US state with a population closest to 6 million',
   'Name a US state with an area closest to 55,000 square miles', "Name a US state whose name has closest to 13 letters (spaces don't count)", 'Name a US state with electoral votes closest to 20',
   'Name a US state with a population closest to 3 million', 'Name a US state with an area closest to 100,000 square miles', 'Name a US state with electoral votes closest to 5',
   'Name a US state with a population closest to 13 million', 'Name a US state with an area closest to 25,000 square miles', 'Name a US state with electoral votes closest to 15'],
  ['Name a country that shares a land border with closest to 7 other countries', 'Name a country with a population closest to 50 million',
   "Name a country whose name has closest to 15 letters (spaces don't count)", 'Name a country with an area closest to 500,000 km² (about California plus Maine)',
   'Name a country with a population closest to 10 million', 'Name a country with an area closest to 100,000 km² (about Virginia)', 'Name a country with a population closest to 100 million',
   'Name a country with a population closest to 5 million', 'Name a country with an area closest to 1 million km²', 'Name a country with a population closest to 20 million',
   'Name a country with an area closest to 250,000 km² (about Oregon)', 'Name a country with a population closest to 30 million'],
  ['Name the continent with a land area closest to 20 million km²', 'Name the continent with a population closest to 1 billion people',
   'Name the continent with a land area closest to 40 million km²', 'Name the continent with a population closest to 50 million people'],
  fam('Name a famous mountain about', ['Name a famous mountain about 14,000 feet high (closest wins)', 'Name a famous mountain about 20,000 feet high (closest wins)']),
  fam('Name a famous landmark or building about', ['Name a famous landmark or building about 600 feet tall (closest wins)', 'Name a famous landmark or building about 300 feet tall (closest wins)',
                                                  'Name a famous landmark or building about 1,500 feet tall (closest wins)'])],
 # sports
 [fam('Name a pro league or series whose regular season'), fam('Name the UFC weight class'), fam('Name a standard running race distance'),
  fam('Name a famous athlete whose jersey number', ['Name a famous athlete whose jersey number is closest to 50', 'Name a famous athlete whose jersey number is closest to 20',
                                                   'Name a famous athlete whose jersey number is closest to 75']),
  ['Name an NFL team with closest to 3 Super Bowl wins (through the February 2025 game)', 'Name an NFL team with closest to 5 Super Bowl wins (through the February 2025 game)'],
  ['Name a team sport with closest to 8 players per side in play at once', 'Name a sport whose regulation game clock is closest to 45 minutes',
   'Name a team sport with closest to 3 players per side in play at once', 'Name a team sport with closest to 13 players per side in play at once']],
 # one "what year" question per round, each on a different subject
 [fam('Name a famous event in history'), fam('Name a video game console'),
  fam('Name a city that hosted a Summer Olympics', ['Name a city that hosted a Summer Olympics closest to 1970', 'Name a city that hosted a Summer Olympics closest to 1930',
                                                   'Name a city that hosted a Summer Olympics closest to 1990']),
  fam('Name a tech company or app founded', ['Name a tech company or app founded closest to 2004', 'Name a tech company or app founded closest to 1996']),
  fam('Name a war the United States was part of', ['Name a war the United States was part of that ended closest to 1900', 'Name a war the United States was part of that ended closest to 1930']),
  fam('Name a Taylor Swift studio album', ['Name a Taylor Swift studio album first released closest to 2015', 'Name a Taylor Swift studio album first released closest to 2011'])],
 # science and nature
 [fam('Name an animal whose pregnancy'), fam('Name something the adult human body'), fam('Name a unit of length'),
  fam('Name an animal with closest to'),      # teeth. 27 Dec: took the place of the atomic-number question, retired after the family tired of it
  ['Name the planet with closest to 20 known moons', 'Name the planet whose trip around the Sun takes closest to 20 Earth years',
   'Name the planet with a diameter closest to 6,000 km (Earth is about 12,700 km)', 'Name the planet whose trip around the Sun takes closest to 2 Earth years',
   'Name the planet that sits closest to 10 times as far from the Sun as Earth does', 'Name the planet with a diameter closest to 50,000 km (Earth is about 12,700 km)',
   'Name the planet whose trip around the Sun takes closest to 100 Earth years', 'Name the planet that sits closest to half as far from the Sun as Earth does'],
  fam('Name a flat shape with closest to', ['Name a flat shape with closest to 7 sides'])],
 # pop culture and games
 [fam('Name a game with a number of pieces'), fam('Name a famous movie with a running time'), fam('Name a well-known song with a number in its title'),
  fam('Name a classic Monopoly property', ['Name a classic Monopoly property with a price closest to $230', 'Name a classic Monopoly property with a price closest to $130',
                                          'Name a classic Monopoly property with a price closest to $340']),
  fam('Name a letter whose Scrabble tile', ['Name a letter whose Scrabble tile is worth closest to 5 points']),
  fam('Name a finished hit TV show that ran', ['Name a finished hit TV show that ran for closest to 7 seasons'])],
 # dates and milestones
 [fam('Name something with a well-known minimum age'), fam('Name the gift from "The Twelve Days of Christmas"'), fam('Name the traditional wedding anniversary gift'),
  fam('Name a holiday or occasion that falls', ['Name a holiday or occasion that falls closest to June 1 (2026 dates)']),
  fam('Name the zodiac sign whose season starts'),
  fam('Name a famous building, monument or project that took')],      # build time. 27 Dec: took the place of the president-number question, retired too
 # money, words and everyday numbers
 [fam('Name a kind of alcohol or liquor'), fam('Name a US coin or bill'), fam('Name a word that stands for an exact number'), fam('Name the Roman numeral letter'),
  fam('Name a test or game where the highest possible score'), fam('Name a string instrument')],
 # mixed bag
 [fam('Name a pepper or hot sauce'), fam('Name a drink container or cup size'), fam('Name a scoring play in any sport'), fam('Name something in American government'),
  fam('Name the Greek letter that comes closest'), fam('Name something with a well-known temperature')],
]
# 26 Dec, on request: every Closest question that exists was opened the same day. Rows 6 to 11 ask the earlier subjects
# again with a different number (each lane shifted along, so the rounds are new mixes). ENCORE tells the game which rows
# these are, so it can say so. Brand-new subjects never go here: they get rounds of their own after these rows.
def _again(item):
    qs_ = [item] if isinstance(item, str) else list(item)
    assert len(qs_) >= 2, qs_
    return qs_[1:] + qs_[:1]
# 27 Dec: Gil's rule is now one subject, one question, ever. Each repeat slot is being replaced by a brand-new subject, a batch at a time:
# _FRESH[(lane, r)] is the new subject for repeat row r of that lane (it replaces the second asking of base subject (r + lane) % 6).
# When all 48 are filled, nothing is asked twice (node lockcheck.js says how many are left).
_FRESH = {
    (0, 0): fam('Name a city that sits closest to'), (1, 0): fam('Name a retired NBA player who scored'), (2, 0): fam('Name a famous discovery or find'),
    (3, 0): fam('Name an animal that typically has closest to'), (4, 0): fam('Name a movie that made closest to'), (5, 0): fam('Name an empire, era, dynasty or war'),
    (6, 0): fam('Name something that spins at closest to'), (7, 0): fam('Name an animal that sleeps closest to'),
    (0, 1): fam('Name a lake that covers closest to'), (1, 1): fam('Name a retired athlete who played closest to'), (2, 1): fam('Name a wild animal with closest to'),
    (3, 1): fam('Name something that sounds, hums, flickers or broadcasts'), (4, 1): fam('Name a video game that has sold closest to'), (5, 1): fam('Name a city founded closest to'),
    (6, 1): fam('Name a currency (or its country) where one US dollar buys'), (7, 1): fam('Name a person, job or way of putting out words'),
    (0, 2): fam('Name a desert that covers closest to'), (1, 2): fam('Name a retired boxer who finished with'), (2, 2): fam('Name a tower, monument or famous staircase'),
    (3, 2): fam('Name a part of the human body that is closest to'), (4, 2): fam('Name a LEGO set with closest to'), (5, 2): fam('Name a company, store, brand or product that is gone now'),
    (6, 2): fam('Name a famous diamond, gem or ring'), (7, 2): fam('Name a vehicle that gets closest to'),
    (0, 3): fam('Name a flag with closest to'), (1, 3): fam('Name a retired NFL quarterback who threw'), (2, 3): fam('Name a musician or group with closest to'),
    (3, 3): fam('Name an animal or thing with closest to'), (4, 3): fam('Name a TV show with closest to'), (5, 3): fam('Name a book of the Bible with closest to'),
    (6, 3): fam('Name a language (or writing system) whose alphabet'), (7, 3): fam('Name an airport that handles closest to'),
    (0, 4): fam('Name a city whose subway or metro has'), (2, 4): fam('Name a singer or band who had released closest to'), (3, 4): fam('Name an animal (or kind of person) whose heart beats'),
    (4, 4): fam('Name an actor with closest to'), (5, 4): fam('Name a gadget, instrument or other thing with closest to'), (6, 4): fam('Name a poem or kind of poem with closest to'),
    (7, 4): fam('Name something with holes in it that has closest to'),
    (0, 5): fam('Name a canal that is closest to'), (1, 5): fam('Name a city or metro area with closest to'), (2, 5): fam('Name a retired pitcher who won closest to'),
    (3, 5): fam('Name an animal (or person) that can hold its breath'), (4, 5): fam('Name a book series with closest to'), (5, 5): fam('Name a building (real or fictional) with closest to'),
    (6, 5): fam('Name a car or other vehicle with closest to'), (7, 5): fam('Name a US state that borders closest to'),
}
_BASE = [list(l) for l in CLOSE_LANES]
for _li, _lane in enumerate(_BASE):
    for _r in range(6):
        CLOSE_LANES[_li].append(_FRESH.get((_li, _r)) or _again(_lane[(_r + _li) % 6]))
ENCORE = {'c': [6, 12]}
# Brand-new Closest subjects, a round at a time (one subject per lane), added after the repeat rows.
_NEWC = [
 [fam('Name a famous city outside the US'), fam('Name a famous measurement in sports'), fam('Name a famous hurricane'), fam('Name a common liquid with a typical pH'),
  fam('Name a famous band or group with closest to'), fam('Name a famous person born closest to'), fam('Name a food or drink serving with closest to'), fam('Name a unit or span of time')], [fam('Name a compass direction'), fam('Name an MLB team that won the World Series'), fam('Name a huge hit song'), fam('Name a metric prefix'),
  fam('Name a famous address'), fam('Name a generation'), fam('Name a brand or product with a number'), fam('Name a number in another language')],
 [fam('Name something in the sky or in space'), fam('Name a Heisman Trophy winner'), fam('Name what a constitutional amendment did'), fam('Name a drink (or pill)'),
  fam('Name something famous that comes with a set number'), fam('Name the Chinese zodiac animal'), fam('Name a standard measurement around the house'), fam('Name a tax form')], [fam('Name a famous race, trail, road or route'), fam('Name an NBA Finals MVP'), fam('Name a famous invention'), fam('Name a sound that is typically'),
  fam('Name a Super Bowl halftime show performer'), fam('Name a special short phone number'), fam('Name something that weighs closest to'), fam('Name something whose top speed')], [fam('Name a famous earthquake'), fam('Name a retired baseball player who hit'), fam('Name a famous food, drink or menu item first sold'), fam('Name a space mission or milestone'),
  fam('Name a famous family (TV, movie, book or real)'), fam('Name a monarch or ruler who reigned'), fam('Name something that holds closest to'), fam('Name something known for a percentage')], [fam('Name a US city or town that gets closest to'), fam('Name a famous sports record, streak or milestone'), fam('Name something that comes around on a regular schedule'),
  fam('Name a roller coaster, drop ride or Ferris wheel'), fam('Name a fictional character whose age'), fam('Name a baby or kid milestone'),
  fam('Name a store or restaurant chain with closest to'), fam('Name the NATO phonetic alphabet word')], [fam('Name a college or university with closest to'), fam('Name a famous athlete who was drafted'), fam('Name someone famous for doing something big'),
  fam('Name something around the house, the car or the medicine cabinet'), fam('Name a famous book, speech or other piece of writing'),
  fam('Name an event, holiday, trip or stretch of time'), fam('Name something with an area (or floor space)'), fam('Name a vehicle, boat, plane or ride that carries')], [fam('Name a famously long or hard-to-spell word'), fam('Name something that is timed in seconds'), fam('Name a king, queen, pope, sequel or anything else'),
  fam('Name a health or human-body number'), fam('Name a TV broadcast or event watched by'), fam('Name a school, degree or training program'),
  fam('Name something with odds closest to'), fam('Name a famous world record')], [fam('Name a country that became independent'), fam('Name a league, tournament, race or contest'), fam('Name a famous movie released'),
  fam('Name something from the deep past'), fam('Name a famous person who has been married'), fam('Name a job whose typical US pay'),
  fam('Name something sold or packed in a standard count'), fam('Name something (a disc, a gadget, a game, a file)')],
 [fam('Name a river that is closest to'), fam('Name a tennis player or golfer'), fam('Name a famous landmark, building or bridge that was finished'),
  fam('Name an animal whose typical adult weight'), fam('Name a famous toy, board game or fad'), fam("Name a city where the clocks on New Year's Day"),
  fam('Name a famous purchase, sale, contract, prize or price tag'), fam('Name a ball (from any sport')], [fam('Name an island with an area closest to'), fam('Name a famous athlete who had won closest to'), fam('Name a US state that became a state'),
  fam('Name a star, nebula, galaxy'), fam('Name a famous video game that first came out'), fam('Name a famous person from history or pop culture (no longer living)'),
  fam('Name a famous novel (or any famous storybook)'), fam('Name a famous cartoon, comic or storybook character')],
 [fam('Name a city or town that sits closest to'), fam('Name a famous coach or manager who has won closest to'), fam('Name a major sporting event, championship or tournament'),
  fam('Name a gem, metal, mineral or other material'), fam('Name a famous album released closest to'), fam('Name a US national park that covers closest to'),
  fam('Name a musical that opened on Broadway closest to'), fam('Name a language with closest to')],
 [fam('Name a famous bridge or tunnel'), fam('Name a team from the NBA, MLB or NHL'), fam('Name a car or truck model'),
  fam('Name a bird, bat, bug, plane'), fam('Name a famous song that runs closest to'), fam('Name a famous painting, sculpture, photograph'),
  fam('Name a US city or town whose ZIP code'), fam('Name a tree, flower, crop or other plant')],
 [fam('Name a famous waterfall that drops'), fam('Name a stadium, arena, racetrack or theater'), fam('Name a newspaper, magazine, or TV or radio network'),
  fam('Name a dinosaur that grew'), fam('Name one of the original 151'), fam('Name a movie series with closest to'),
  fam('Name a movie, show, game or book set in the future'), fam('Name something with a pressure closest to')],
 [fam('Name a US state with closest to'), fam('Name a racetrack (for cars, horses'), fam('Name a college or university founded'),
  fam('Name something that uses (or puts out)'), fam('Name a TV show that first aired'), fam('Name a kind of animal or plant'),
  fam('Name a place, attraction or event that draws'), fam('Name a planet, moon or anything else in our solar system')],
 [fam('Name a US state whose highest point'), fam('Name a retired NHL player who scored'), fam('Name a composer who wrote closest to'), fam('Name a creature (real or mythical) or thing with closest to'),
  fam('Name a "Saturday Night Live" cast member'), fam('Name a famous author who wrote closest to'), fam('Name a card or tile game where each player'), fam('Name a country whose international calling code')],
 [fam('Name a country that covers closest to'), fam("Name a country that hosted the men's soccer World Cup"), fam('Name a Supreme Court justice'), fam('Name a city (US or world) where it rains'),
  fam('Name a Marvel Cinematic Universe movie'), fam('Name a retired NFL running back'), fam('Name a movie that won the Best Picture Oscar'), fam('Name an alliance or union of countries')],
 [fam('Name a US state capital with'), fam('Name a team that won the Super Bowl'), fam('Name a country that won closest to'), fam('Name a dog breed whose'),
  fam('Name a James Bond movie that was closest to'), fam('Name a band or group that got together'), fam('Name a number or code people use'), fam('Name a car or motorcycle company')],
 [fam('Name an ocean, sea, gulf or bay'), fam('Name a retired NBA player who grabbed'), fam('Name a person or group that won the Nobel Peace Prize'), fam('Name a volcano whose famous eruption'),
  fam('Name a Walt Disney Animation Studios movie'), fam('Name a horse that won the Kentucky Derby'), fam('Name a US state capital whose name has'), fam('Name a singer or band with closest to')],
 [fam('Name a mountain range that stretches'), fam('Name a tennis player who spent'), fam('Name an elected or appointed office'), fam('Name a living animal that grows'),
  fam('Name a movie that cost closest to'), fam('Name a restaurant chain that got its start'), fam('Name the tarot card'), fam('Name a country or island group made up of')],
 [fam('Name a US national park that became'), fam('Name a retired NFL receiver or tight end'), fam('Name a sport that was invented'), fam('Name a US city or place where the average July'),
  fam('Name a famous album with closest to'), fam('Name a programming language'), fam('Name a road or place with a posted speed limit'), fam('Name the golf club')],
 [fam('Name a country that keeps closest to'), fam('Name a Formula 1 driver'), fam('Name a country that joined the European Union'), fam('Name a storm rating or official wind term'),
  fam('Name a movie with a number in its title'), fam('Name a Shakespeare play written'), fam('Name a solid shape or a ball'), fam('Name a US state that is home to')],
 [fam('Name a country that joined NATO'), fam('Name a golfer who won'), fam('Name a famous document, treaty'), fam('Name an animal or plant with closest'),
  fam('Name a TV show with a number'), fam('Name a Broadway musical whose'), fam('Name a game or sport that is played'), fam('Name a version of')],
 [fam('Name a theme park'), fam('Name an NFL team that has played'), fam('Name a US government agency'), fam('Name the blood type'),
  fam('Name a book with a number'), fam('Name a sport that handed out'), fam('Name the birthstone'), fam('Name a team that won the Stanley Cup')],
 [fam('Name an Interstate'), fam('Name a team that won the NBA'), fam('Name a famous battle'), fam('Name an aircraft'),
  fam('Name the "American Idol"'), fam('Name a book that is closest'), fam('Name a city that hosted a Winter'), fam('Name a man who won')],
 [fam('Name a Star Wars movie or TV'), fam('Name a school that won'), fam('Name a US president who was'), fam('Name a ball, puck'),
  fam('Name a Pok\u00e9mon whose'), fam('Name a country that won the soccer'), fam('Name a famous US Supreme'), fam('Name an NFL team that played its very')],
 [fam('Name a Christmas song or carol that was'), fam('Name the player who was NFL MVP'), fam('Name a coastal US state'), fam('Name an actress who won the Best'),
  fam('Name a sport whose full game'), fam('Name a store chain, clothing'), fam('Name a college football program'), fam('Name a European soccer club that has')],
 [fam('Name a company that went public (first'), fam('Name a late-night TV host who launched'), fam('Name a US state where closest to'), fam('Name a Beatles studio album'),
  fam('Name a famous real ship or boat'), fam('Name the act that won the Best New'), fam('Name a last name that ranks'), fam('Name a country where women won the right')],
 [fam('Name a man People magazine'), fam('Name the player taken with the No. 1'), fam('Name a king or queen of England'), fam('Name the color of the pool ball'),
  fam('Name a show that won the Emmy'), fam('Name the player on the cover'), fam('Name someone picked as Time'), fam('Name an actor who won the Best Actor')],
 [fam('Name a vehicle or other thing that rolls'), fam('Name a pro team (NFL, NBA, MLB or NHL) that moved'), fam('Name a band, singer or rapper with a number'), fam('Name the major-party nominee'),
  fam('Name the golf term for taking'), fam('Name an act inducted'), fam('Name the letter that ranks'), fam('Name one of Santa')],
 [fam('Name the school grade or class year'), fam('Name someone who hosted the Oscars'), fam('Name a kind of army unit'), fam('Name a leader of a country other'),
  fam('Name a movie that won the Oscar for Best Animated'), fam('Name a country that has hosted closest to'), fam('Name an airline that was founded'), fam('Name a Roman emperor whose reign')],
 [fam('Name a hit TV show that aired its final'), fam('Name a kind of sports team, squad'), fam('Name a Disney theme park ride'), fam('Name a US state whose name would score'),
  fam('Name a famous athlete who played a final'), fam('Name a game show or reality competition whose'), fam('Name a woman who won the Wimbledon'), fam('Name a city that hosted a world')],
 [fam('Name a dance craze'), fam('Name an athlete who has won closest to'), fam('Name a word or phrase that a major dictionary'), fam('Name a baby name that ranked'),
  fam('Name a sitcom or comedy that won'), fam('Name a golfer with closest to'), fam('Name a music festival or concert event'), fam('Name the first player picked in the NFL')],
 [fam('Name a meme, viral video'), fam('Name a race that goes closest to'), fam('Name a famous couple who got married'), fam('Name something that famously comes in closest'),
  fam('Name a famous sports moment, upset'), fam('Name a famous house, palace, castle or hotel'), fam('Name a director who won the Best Director'), fam('Name a US holiday or observance that was first')],
 [fam('Name a popular podcast that put out'), fam('Name a Super Bowl MVP from the game'), fam('Name a celebrity, athlete or brand with closest to'), fam('Name a famous band or group that broke up'),
  fam('Name a company or employer with closest to'), fam('Name a driver who won the Daytona'), fam('Name a song that spent closest to'), fam('Name a big-league baseball team whose franchise')],
 [fam('Name a Christmas movie or TV special that first'), fam('Name a fighter who first won a UFC'), fam('Name something you can buy in the US'), fam('Name a singer, rapper or band whose first studio'),
  fam('Name someone who has hosted "Saturday'), fam('Name a sports venue that opened'), fam('Name a household item, appliance or car part'), fam('Name an ad slogan, ad mascot')],
 [fam('Name a roller coaster outside the Disney'), fam('Name an NBA player whose highest-scoring'), fam('Name a famous sneaker, shoe or boot'), fam('Name a US college that accepts'),
  fam('Name a Las Vegas resort, casino or big venue'), fam('Name a snack, sweet or drink with closest'), fam('Name a sports league, tour or college'), fam('Name a workout craze, diet plan')],
 [fam('Name a yearly awards show, pageant'), fam('Name a boxer who won the world heavyweight'), fam('Name an album certified for closest'), fam('Name a famous railway, subway, train service'),
  fam('Name a TV host who hosted the same show'), fam('Name a famous Olympian who won a first'), fam('Name a single book that has sold'), fam('Name a sport or event that joined the Olympic')],
]
for _row in _NEWC:
    assert len(_row) == 8
    for _li in range(8): CLOSE_LANES[_li].append(_row[_li])
# Later Rare rounds, a round at a time (8 questions, any lanes). The label shown in the game comes from CAT_OVERRIDE where the
# subject does not match the lane it sits in.
CAT_OVERRIDE = {'organ': 'Science', 'olysport': 'Sports & Games', 'subject': 'Everyday', 'streaming': 'Brands',
                'altitude': 'Science', 'amendment': 'History & Civics', 'caffeine': 'Food & Drink', 'phonenum': 'Everyday Numbers', 'topspeed': 'Science'}
CAT_OVERRIDE.update({'sleuth': 'Characters', 'salad': 'Food & Drink', 'milbase': 'Places', 'oscaractor': 'People', 'wrestlemove': 'Sports & Games',
                     'warmovie': 'Titles', 'telecom': 'Brands', 'instr': 'Everyday', 'rings': 'Sports', 'celebheight': 'Pop Culture', 'deep': 'Geography',
                     'volts': 'Science', 'lifespan': 'Science', 'cooktime': 'Food & Drink', 'timeofday': 'Dates & Life', 'screensize': 'Everyday Numbers'})
# Daily Challenge: 5 Rare + 5 Closest a day. DAILY_FRESH[day] = a set made of brand-new questions (day 0 = 26 Dec); they are not
# in any regular round. DAILY_ONLY = every subject written for the challenge as (lane, question(s), first day it may be drawn
# for a later challenge); lanes as in LANE_NAMES.
_DR = {'sleuth': 'Name a fictional detective, spy or cop (TV, movies, books or cartoons)', 'salad': 'Name a kind of salad or salad dressing',
       'milbase': 'Name a US military base or fort (old names count)', 'oscar': 'Name an actor or actress who has won an Oscar for acting',
       'wrestle': 'Name a wrestling move or submission hold (pro wrestling counts)', 'war': 'Name a war movie',
       'telecom': 'Name a phone, cable or internet company', 'instr': 'Name a musical instrument'}
_DC = {'deep': fam('Name a famous deep place, wreck or dive'), 'rings': fam('Name an athlete who won closest to'), 'height': fam('Name a famous person who stands closest to'),
       'volts': fam('Name something that runs on (or puts out)'), 'life': fam('Name an animal that typically lives closest to'),
       'tod': fam('Name something with a set time of day'), 'screen': fam('Name a gadget or screen that measures'), 'cook': fam('Name a food that takes closest to')}
_DR.update({'casino': 'Name a casino game or a kind of bet', 'fabric': 'Name a kind of fabric or clothing material'})
_DC.update({'oscars': fam('Name a movie that won closest to'), 'vehlen': fam('Name a vehicle (car, ship, plane, rocket')})
CAT_OVERRIDE.update({'foodyear': 'Food & Drink', 'reign': 'History', 'quake': 'Geography', 'percent': 'Everyday Numbers', 'gallons': 'Everyday Numbers'})
CAT_OVERRIDE.update({'howoften': 'Dates & Life', 'coaster': 'Places', 'chains': 'Brands'})
CAT_OVERRIDE.update({'bible': 'Titles', 'ship': 'History'})
CAT_OVERRIDE.update({'college': 'Schools', 'ageat': 'People', 'lasts': 'Everyday Numbers', 'wordcount': 'Books & Words'})
CAT_OVERRIDE.update({'superpower': 'Pop Culture'})
CAT_OVERRIDE.update({'bytes': 'Tech', 'salary': 'Jobs'})
CAT_OVERRIDE.update({'tzdiff': 'Time Zones', 'pricetag': 'Big Money'})
CAT_OVERRIDE.update({'gameyear': 'Video Games', 'livedto': 'People', 'bookyear': 'Books & Words', 'toonyear': 'Characters', 'lightyears': 'Science'})
CAT_OVERRIDE.update({'nbachamp': 'NBA Champions', 'idol': 'American Idol', 'battleyear': 'Battles', 'planenum': 'Aircraft', 'winterhost': 'Winter Games', 'wimbledon': 'Wimbledon', 'seriesorder': 'Book Series', 'interstates': 'Interstates'})
CAT_OVERRIDE.update({'wcwin': 'World Cup', 'ncaachamp': 'March Madness', 'swyear': 'Star Wars', 'inaugage': 'Presidents', 'nflborn': 'NFL History', 'dexnum': 'Pok\u00e9dex', 'casesyear': 'Supreme Court', 'ballwt': 'Sports Gear'})
CAT_OVERRIDE.update({'cfbchamp': 'College Football', 'nflmvp': 'NFL MVPs', 'bestactress': 'Best Actress', 'coastmiles': 'Coastlines', 'gameparts': 'Sports Rules', 'carolyear': 'Christmas Songs', 'eurotitles': 'Champions League', 'shopborn': 'Stores & Brands'})
CAT_OVERRIDE.update({'suffrage': 'Voting Rights', 'latenight': 'Late Night', 'ipoyear': 'Wall Street', 'shipyear': 'Famous Ships', 'presbirth': 'Presidents', 'surnamerank': 'Last Names', 'beatlesorder': 'The Beatles', 'newartist': 'Grammys'})
CAT_OVERRIDE.update({'bestactor': 'Best Actor', 'crownyear': 'Kings & Queens', 'maddencover': 'Madden Covers', 'timeperson': 'Person of the Year', 'sexiestman': 'Sexiest Man Alive', 'nbatop': 'NBA Draft', 'emmydrama': 'Emmys', 'poolball': 'Pool Balls'})
CAT_OVERRIDE.update({'wheels': 'Wheels', 'golfpar5': 'Golf Scores', 'letterrank': 'Letters', 'bandnum': 'Band Names', 'sleighorder': 'Reindeer', 'alsoran': 'Elections', 'teammoved': 'Team Moves', 'rockhall': 'Rock Hall'})
CAT_OVERRIDE.update({'olyhosts': 'Olympic Hosts', 'armyunit': 'Army Units', 'gradeage': 'School Years', 'romeemperor': 'Roman Emperors', 'oscarhost': 'Oscars Hosts', 'airlineborn': 'Airlines', 'bestanimated': 'Animated Films', 'leaderyear': 'World Leaders'})
CAT_OVERRIDE.update({'stscrabble': 'Scrabble', 'rostersize': 'Rosters', 'grandprize': 'Prize Money', 'worldsfair': 'World Fairs', 'tvfinale': 'TV Finales', 'retiredyear': 'Retirements', 'rideyear': 'Disney Rides', 'wimbledonw': 'Wimbledon'})
CAT_OVERRIDE.update({'mvpcount': 'MVP Awards', 'babyname': 'Baby Names', 'pgawins': 'PGA Tour', 'emmycomedy': 'Emmys', 'nfltop': 'NFL Draft', 'wordyear': 'Word of the Year', 'dancecraze': 'Dance Crazes', 'festyear': 'Festivals'})
CAT_OVERRIDE.update({'colorcount': 'Colors', 'roomcount': 'Rooms', 'lapcount': 'Laps', 'sportsmoment': 'Sports Moments', 'memeyear': 'Memes', 'weddingyear': 'Weddings', 'bestdirector': 'Best Director', 'holidayborn': 'Holidays'})
CAT_OVERRIDE.update({'weeksatone': 'Hot 100', 'headcount': 'Big Employers', 'instafollow': 'Instagram', 'mlbborn': 'MLB History', 'sbmvp': 'Super Bowl MVPs', 'podyear': 'Podcasts', 'bandsplit': 'Band Breakups', 'daytona': 'Daytona 500'})
CAT_OVERRIDE.update({'shelfprice': 'Price Tags', 'snlhosts': 'SNL Hosts', 'wearout': 'Around the House', 'adyear': 'Ads', 'venueyear': 'Stadiums', 'debutyear': 'Debut Albums', 'ufcchamp': 'UFC', 'yulefilm': 'Christmas Movies'})
CAT_OVERRIDE.update({'acceptrate': 'College Admissions', 'sugargrams': 'Sugar', 'careerhigh': 'Career Highs', 'coasteryear': 'Roller Coasters', 'leagueborn': 'Leagues', 'fitfad': 'Fitness Fads', 'kicksyear': 'Sneakers', 'vegasyear': 'Las Vegas'})
CAT_OVERRIDE.update({'hostyears': 'TV Hosts', 'albumsales': 'Album Sales', 'bookcopies': 'Bestsellers', 'heavychamp': 'Heavyweights', 'routeyear': 'Rails & Roads', 'olydebut': 'Olympic Sports', 'annualevent': 'Yearly Events', 'firstgold': 'Olympians'})
CAT_OVERRIDE.update({'booknum': 'Book Titles', 'sbapps': 'Super Bowl', 'olyevents': 'Olympics', 'parkopened': 'Theme Parks', 'bloodtype': 'Blood Types', 'birthstone': 'Birthstones', 'agencyyear': 'Government', 'stanleyyear': 'Stanley Cup'})
CAT_OVERRIDE.update({'tvnum': 'TV Titles', 'masters': 'The Masters', 'chromosomes': 'Biology', 'docyear': 'Laws & Documents', 'towin': 'Winning Scores', 'natojoin': 'NATO', 'tonys': 'Broadway', 'versions': 'Tech Releases'})
CAT_OVERRIDE.update({'bardyear': 'Shakespeare', 'statenps': 'National Parks', 'eujoin': 'Europe', 'faces': 'Shapes', 'movienum': 'Movie Titles', 'timezones': 'Time Zones', 'windscale': 'Wind', 'f1titles': 'Formula 1'})
CAT_OVERRIDE.update({'receiving': 'Football', 'parkyear': 'National Parks', 'golfclub': 'Golf', 'tracks': 'Albums', 'speedlimit': 'Speed Limits', 'julyhigh': 'Summer Heat', 'sportinvented': 'Sports History', 'proglangyear': 'Tech'})
CAT_OVERRIDE.update({'tennis1': 'Tennis', 'rangelen': 'Mountain Ranges', 'animallen': 'Animal Sizes', 'chainfounded': 'Restaurants', 'filmbudget': 'Movie Budgets', 'islandscount': 'Islands', 'terms': 'Terms of Office', 'tarot': 'Tarot'})
CAT_OVERRIDE.update({'rebounds': 'Basketball', 'seaarea': 'Seas', 'volcano': 'Volcanoes', 'disneyorder': 'Disney', 'nobelpeace': 'Nobel Peace Prize', 'derby': 'Horse Racing', 'capletters': 'Spelling', 'numberones': 'Number Ones'})
CAT_OVERRIDE.update({'sbyear': 'Super Bowl', 'capitalpop': 'State Capitals', 'dogweight': 'Dogs', 'bondorder': 'James Bond', 'paris2024': 'Olympics', 'digits': 'Digits', 'bandformed': 'Bands', 'carfounded': 'Car Makers'})
CAT_OVERRIDE.update({'countryarea': 'Country Sizes', 'wchost': 'World Cup', 'rushing': 'Football', 'scotusyears': 'Supreme Court', 'rainfall': 'Rainfall', 'mcuorder': 'Marvel', 'bestpicture': 'Best Picture', 'members': 'Unions'})
CAT_OVERRIDE.update({'statehigh': 'High Points', 'nhlgoals': 'Hockey', 'symphonies': 'Composers', 'eyes': 'Eyes', 'snlseasons': 'SNL', 'novels': 'Authors', 'cardhands': 'Card Games', 'dialcodes': 'Dialing Codes'})
CAT_OVERRIDE.update({'canals': 'Canals', 'proteams': 'Pro Teams', 'pitcherwins': 'Baseball', 'breath': 'Deep Breaths', 'seriesbooks': 'Book Series', 'floors': 'Skyscrapers', 'horsepower': 'Horsepower', 'stateneighbors': 'Neighbors'})
CAT_OVERRIDE.update({'subway': 'Subways', 'albums': 'Albums', 'heartrate': 'Heartbeats', 'oscarnoms': 'Oscars', 'keys': 'Buttons', 'poemlines': 'Poetry', 'holes': 'Odd Counts'})
CAT_OVERRIDE.update({'flagstars': 'Flags', 'tdpasses': 'Football', 'grammys': 'Music', 'legs': 'Creatures', 'episodes': 'TV', 'biblechapters': 'The Bible', 'alphabets': 'Languages', 'airports': 'Airports'})
CAT_OVERRIDE.update({'deserts': 'Deserts', 'boxwins': 'Boxing', 'stairs': 'Landmarks', 'bodylen': 'The Body', 'legopieces': 'LEGO', 'brandlife': 'Brands', 'carats': 'Jewels', 'mpg': 'Cars'})
CAT_OVERRIDE.update({'lakearea': 'Lakes', 'careerlen': 'Sports', 'wildcount': 'Wildlife', 'hertz': 'Science', 'gamesales': 'Video Games', 'cityfounded': 'Cities', 'fxrate': 'Money', 'wpm': 'Words'})
CAT_OVERRIDE.update({'latitude': 'Places', 'nbapoints': 'Sports', 'discovery': 'Discoveries', 'littersize': 'Nature', 'teeth': 'Nature', 'boxoffice': 'Movies', 'eralen': 'History', 'buildtime': 'Landmarks', 'rpm': 'Science', 'sleephours': 'Nature'})
CAT_OVERRIDE.update({'collegeyear': 'Colleges', 'tvyear': 'TV', 'species': 'Nature', 'visitors': 'Travel', 'solardiam': 'Space', 'watts': 'Science', 'tracklen': 'Racing'})
CAT_OVERRIDE.update({'mediayear': 'Media', 'pokedex': 'Pokémon', 'filmcount': 'Movies', 'setyear': 'Sci-Fi', 'psi': 'Science', 'stadiumcap': 'Sports', 'dinolen': 'Dinosaurs'})
CAT_OVERRIDE.update({'caryear': 'Cars', 'songlen': 'Music', 'paintyear': 'Art', 'zipcode': 'ZIP Codes', 'bridgelen': 'Bridges & Tunnels', 'plantheight': 'Nature', 'wingspan': 'Science'})
CAT_OVERRIDE.update({'albumyear': 'Music', 'broadwayyear': 'Stage & Screen', 'speakers': 'Languages', 'parkarea': 'National Parks', 'eventfirst': 'What Year', 'mohs': 'Science'})
CAT_OVERRIDE.update({'duo': 'Famous Pairs', 'gamechar': 'Video Games', 'swiftsong': 'Music'})
CAT_OVERRIDE.update({'longword': 'Books & Words', 'seconds': 'Everyday Numbers', 'numeral': 'History', 'healthnum': 'Health'})
CAT_OVERRIDE.update({'casino': 'Sports & Games', 'fabric': 'Everyday', 'oscarwins': 'Pop Culture', 'vehlen': 'Everyday Numbers'})
DAILY_FRESH = {0: {'r': [_DR['oscar'], _DR['salad'], _DR['sleuth'], _DR['wrestle'], _DR['war']],
                   'c': [_DC['height'], _DC['cook'], _DC['rings'], _DC['life'], _DC['tod']]},
               1: {'r': [_DR['milbase'], _DR['casino'], _DR['instr'], _DR['fabric'], _DR['telecom']],
                   'c': [_DC['vehlen'], _DC['oscars'], _DC['volts'], _DC['deep'], _DC['screen']]}}
DAILY_ONLY = {'r': [(0, _DR['sleuth'], 1), (1, _DR['salad'], 1), (2, _DR['milbase'], 2), (3, _DR['oscar'], 1), (4, _DR['wrestle'], 1), (5, _DR['war'], 1),
                    (6, _DR['telecom'], 2), (7, _DR['instr'], 2), (4, _DR['casino'], 2), (7, _DR['fabric'], 2)],
              'c': [(0, _DC['deep'], 2), (1, _DC['rings'], 1), (2, _DC['life'], 1), (3, _DC['volts'], 2), (4, _DC['height'], 1), (5, _DC['tod'], 1),
                    (6, _DC['screen'], 2), (7, _DC['cook'], 1), (4, _DC['oscars'], 2), (7, _DC['vehlen'], 2)]}
_NEWR = [
 ['Name a Norse god or goddess', 'Name an organ in the human body', 'Name a sport that has been in the Summer Olympics since 2016', 'Name a school subject',
  'Name an NHL team', 'Name a streaming service', 'Name a clothing brand', 'Name a dog breed'], ['Name a character from Family Guy', 'Name a kind of pie (sweet or savory)', 'Name a city or town in Florida', 'Name an NBA player (past or present)',
  'Name a yoga pose or a common stretch', 'Name a Walt Disney Animation movie (Pixar does not count)', 'Name an energy drink, sports drink or bottled water brand',
  "Name an animal you'd see at a zoo"], ['Name a Batman villain', 'Name a kind of doughnut or breakfast pastry', 'Name a famous museum (anywhere in the world)',
  'Name a world leader, past or present, who was not American', 'Name a track and field event', 'Name a James Bond movie',
  'Name a brand of tools or home appliances', 'Name a hobby'], ['Name a character from Modern Family', 'Name an appetizer or bar snack', 'Name a city or town in California', 'Name a US vice president (past or present)',
  'Name a penalty, foul or violation in any sport', 'Name a movie with a number in its title (sequel numbers like "Part 2" do not count)',
  'Name a car rental, ride or delivery company', 'Name a household chore'], ['Name a character from Peanuts (Charlie Brown)', 'Name a kind of cake', 'Name an African country', 'Name a US Supreme Court justice (past or present)',
  'Name a NASCAR, IndyCar or Formula 1 driver (past or present)', 'Name a Western (movie or TV show)', 'Name a brand of soap, shampoo or deodorant',
  'Name a kind of hat or headwear'], ['Name a character from South Park', 'Name something on the menu at an Indian restaurant', 'Name a city or town in Texas',
  'Name a famous soccer player (men or women, any era)', 'Name a book of the Bible (Old or New Testament)',
  'Name a TV drama (not a sitcom or a reality show)', 'Name a famous ship, boat or submarine (real or fictional)',
  'Name a phobia or a very common fear (the thing or the fancy name)'], ["Name a character from Grey's Anatomy", 'Name an Italian dish (more than just a pasta shape)', 'Name a famous castle or palace (real or fictional)',
  'Name a boy band or girl group (any era)', 'Name a famous coach or manager (any sport, real people)', 'Name a Disney Channel or Cartoon Network show',
  'Name a brand of gum or mints', 'Name a part of a car'], ['Name a fictional teacher, professor, principal or coach at a school', 'Name a kind of tea or a brand of tea',
  'Name a famous waterfall, volcano, cave or canyon (rock formations count)', 'Name a famous YouTuber, streamer or social media star',
  'Name a sports team mascot by name (pro or college)', 'Name a movie set in high school', 'Name a newspaper (real or fictional)',
  'Name something people collect'], ['Name a superpower', 'Name an ingredient you bake with', 'Name a famous prison or jail (real or fictional)',
  'Name a famous pirate, outlaw, gangster or mobster (real or fictional)', 'Name a sports announcer, analyst or TV sports host',
  'Name a famous painting or sculpture (the name of the work)', 'Name a brand of pet food, pet supplies or a pet store',
  'Name a word for a baby animal (what the baby is called, not the grown-up)'], ['Name a character from The Big Bang Theory', 'Name a kind of bagel or something you put on one', 'Name a bay, gulf, strait, sound or harbor',
  'Name a TV news anchor, reporter or journalist (real or fictional)', 'Name an NHL player (past or present)',
  'Name a movie about outer space or aliens', 'Name a toy brand or a classic toy line', 'Name a kind of shoe or boot'], ['Name a fictional doctor (anyone called Dr. or Doc counts)', 'Name a kind of seafood or a seafood dish on a menu',
  'Name a US state nickname (like "the Sunshine State" - type the nickname, not the state)', 'Name a famous model or supermodel',
  'Name a famous sports trophy, award or prize', 'Name a movie based on a true story',
  'Name a lunchbox snack or snack cake (the stuff kids trade at school)', 'Name an emotion or feeling'], ['Name a famous fictional family (TV, movies or books - type the family name)',
  'Name a Mediterranean or Middle Eastern food (hummus-and-kebab territory, not Italian)',
  'Name a fictional place (a town, land, school or planet from a movie, show, book or game)',
  'Name a famous person known by just one name (stage names and first-name-only fame both count)',
  'Name a famous female athlete (any sport, any era)', 'Name a one-hit wonder (type the song or the act)',
  'Name a furniture, mattress or home goods store or brand', 'Name something you see or do at a wedding'], ['Name a famous pair (two people, characters or things that go together - type both)',
  'Name a Thai, Korean or Vietnamese dish or drink (pad thai territory)', 'Name something to see or do in London or Paris',
  'Name a famous child star (someone who was famous as a kid)',
  'Name a video game character (anyone except the Super Mario crew and Pokémon)', 'Name a Taylor Swift song',
  'Name a kitchen or cookware brand (appliances, pots and pans, containers, grills)', 'Name something you see, bring or do at the beach'], ['Name a character from a Christmas movie or TV special', 'Name a French food or drink',
  'Name a classic honeymoon or dream-vacation destination', 'Name a judge on a TV talent, cooking, business or court show',
  'Name a famous NFL player who is NOT a quarterback (any era)', 'Name a fairy tale, fable, nursery story or folk tale',
  'Name a perfume, cologne or body spray', "Name a New Year's resolution people make"],
 ['Name a famous fictional cat (lions, tigers and other big cats count)', 'Name a Christmas or winter-holiday food, treat or drink',
  'Name a country in Asia (the Middle East counts)', 'Name a famous guitarist or drummer', 'Name a school in the SEC or the Big Ten',
  "Name a comedy movie from the 2000s or 2010s (rom-coms and cartoons don't count)", 'Name a cruise line, travel website or luggage brand',
  'Name something you see or do at an airport'],
 ['Name a sidekick from a Disney or Pixar animated movie (not the hero, the princess or the main villain)', 'Name a chicken wing flavor, sauce or rub',
  'Name a famous mountain or mountain range', 'Name a game show or reality show host', 'Name a famous baseball player (any era)',
  'Name a horror or scary movie', 'Name an auto parts store, tire, motor oil or car-care brand', "Name something you'd find in a junk drawer"],
 ['Name a movie starring Will Ferrell or Jim Carrey', 'Name a brand of cookies or crackers', 'Name a country on the continent of Europe', 'Name a genre or style of music',
  'Name a person from the Bible', 'Name something in outer space (a planet, a moon, a star, a constellation, anything out there)', 'Name a college major or a degree people earn',
  "Name an animal, crop or thing you'd see on a farm"],
 ['Name a Marvel villain (comics, movies or shows)', "Name a cuisine (one country's or region's style of food)", 'Name a job where people wear a uniform',
  'Name a song people belt out at karaoke or on a wedding dance floor', 'Name a movie starring Tom Cruise or Denzel Washington', 'Name a bad habit',
  'Name a gym chain, workout class or fitness brand', "Name something you'd find in a bathroom"],
 ['Name a spell, class, house, shop, creature or place from Harry Potter (anything except a character)', 'Name a brand of ice cream or frozen treat, or an ice cream shop chain',
  'Name a rank or title in the military or a police department', 'Name an R&B, soul or Motown singer or group', 'Name an action movie (car chases, shootouts, explosions)',
  'Name a way to cook or prepare food (a cooking method)', 'Name an app on your phone that is NOT social media', 'Name something you see along the highway on a road trip'],
 ['Name an animated TV show made for grown-ups or teens (not a little-kid show)', 'Name something people put on a burger', 'Name a famous Canadian',
  'Name a genre or a section you would find in a bookstore or library', 'Name a movie that came out in the 1980s', 'Name a position in baseball, basketball, hockey or soccer',
  'Name a pet peeve (a little thing that drives people crazy)', 'Name something you bring on a camping trip'],
 ['Name an HBO show (HBO or Max originals count)', 'Name a brand of canned, boxed, bagged or jarred food you keep in the pantry',
  'Name a king, queen, emperor, pharaoh or other monarch from history (any country, any era)', 'Name a song by Michael Jackson or by Beyonce (solo or with their groups)',
  'Name a movie starring Leonardo DiCaprio or Brad Pitt', 'Name a play, formation or piece of football lingo (anything except a position or a penalty)',
  'Name a road sign or something painted or posted along a road', 'Name something people carry in a purse, wallet or pocket'],
 ['Name a famous TV couple', 'Name a brand of coffee or a coffee shop chain', 'Name a Founding Father or another famous figure from the American Revolution',
  'Name a style or type of beer (a style, not a brand)', 'Name a movie that came out in the 1990s', 'Name an extreme sport or outdoor adventure activity',
  'Name an excuse people give for being late or for missing work', "Name something you see in a hospital or a doctor's office"],
 ['Name a superhero movie', "Name a side dish you'd order with dinner at a steakhouse or a restaurant", 'Name a famous landmark or tourist attraction outside the United States',
  'Name a famous person or character named John, Jon, Johnny or Jonathan', 'Name a department store, big-box store or warehouse club',
  'Name a basketball term, move or piece of hoops lingo', "Name something you see at a kid's birthday party", 'Name something people are always losing'],
]
for _row in _NEWR:
    assert len(_row) == 8
    for _li in range(8): RARE_LANES[_li].append(_row[_li])
LANES = {'r': [[slot('r', q) for q in lane] for lane in RARE_LANES], 'c': [[slot('c', q) for q in lane] for lane in CLOSE_LANES]}
PER_DAY = {'r': 9, 'c': 3}
# A day's block of rounds is PER_DAY long unless SIZES says otherwise (blocks in order; only list the ones that differ).
# 26 Dec: the three Closest rounds first held for 27 Dec were opened up on the day, so the first Closest block is six rounds.
# Later on 26 Dec everything that existed was opened for the day: all 27 Rare rounds and all 12 Closest rounds.
SIZES = {'r': [len(RARE_LANES[0])], 'c': [len(CLOSE_LANES[0])]}   # everything written so far is open on 26 Dec
# BORN[mode][b] = the day (0 = 26 Dec) block b is first played. Default: block b on day b. A block added later must be
# given a day after the one it goes live on, or it would replace the set people are already playing that day.
BORN = {}
# Rounds added during a day: 'block:turn' -> how many rows that block had when the day began (turn = days since 26 Dec for block 0).
# Add a line here on every day that gets new rounds, BEFORE the first build of that day, or that day's earlier rounds get re-mixed.
GREW = {'c': {'0:1': 25}, 'r': {'0:1': 43}}   # 27 Dec started with 25 Closest rounds and 43 Rare rounds
# 27 Dec, Gil's call: the rounds are locked from day 1 (27 Dec) on. A round number always means the same 8 questions, a subject is
# asked once with one number, nothing re-deals overnight, and new rounds go on the end. So GREW above stays as it is for good:
# never add another day to it, and never remove or reorder a row. The number a subject shows is the second one in its list.
LOCK = 1
for _m in 'rc':
    _n = len(LANES[_m][0])
    assert len(LANES[_m]) == 8 and all(len(l) == _n for l in LANES[_m]), [len(l) for l in LANES[_m]]
    assert _n >= 2 * PER_DAY[_m]
# The rule itself, checked by the build: no question in two slots, and no list of answers in two slots, across both modes.
_seenq, _owner = set(), {}
for _m in 'rc':
    for _li, _lane in enumerate(LANES[_m]):
        for _si, _sl in enumerate(_lane):
            if _m == 'c' and ENCORE['c'][0] <= _si < ENCORE['c'][1] and (_li, _si - ENCORE['c'][0]) not in _FRESH:
                assert len(_sl) >= 2 and any(sorted(_sl) == sorted(_b) for _b in _lane[:ENCORE['c'][0]]), 'encore slot is not an earlier subject'
                continue
            for _pi in _sl:
                assert _pi not in _seenq, 'question in two slots: ' + PROMPTS[_pi]['q']
                _seenq.add(_pi)
                _o = _owner.setdefault(PROMPTS[_pi]['ds'], (_m, _li, _si))
                assert _o == (_m, _li, _si), 'answer list used by two slots: ' + PROMPTS[_pi]['ds'] + ' / ' + PROMPTS[_pi]['q']
print('bank: rare', len(LANES['r'][0]), 'rounds per cycle, closest', len(LANES['c'][0]), '| questions', len(_seenq), '| per day', PER_DAY, file=sys.stderr)
