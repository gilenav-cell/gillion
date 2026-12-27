def S(t):
    return [x.strip() for x in t.replace('\n', ' ').split(';') if x.strip()]

SPEC = {
 'sportevent': [('Winter Classic', S("""NBA Finals; Stanley Cup|stanley cup final|stanley cup finals; World Cup|fifa world cup; The Masters|masters; Wimbledon; Kentucky Derby; Daytona 500; Indy 500|indianapolis 500;
    March Madness|ncaa tournament; Final Four; US Open; French Open|roland garros; Australian Open; British Open|the open|open championship; PGA Championship; Ryder Cup; Tour de France;
    Boston Marathon; New York City Marathon|nyc marathon|new york marathon; Rose Bowl; College Football Playoff|national championship|cfp; Army-Navy Game|army navy; College World Series;
    Little League World Series; Preakness|preakness stakes; Belmont Stakes|belmont; Triple Crown; Monaco Grand Prix; 24 Hours of Le Mans|le mans; Winter Olympics; Paralympics; X Games;
    WrestleMania; NFL Draft; All-Star Game|mlb all-star game|nba all-star game; Home Run Derby; Slam Dunk Contest|dunk contest; Pro Bowl; Champions League|uefa champions league;
    Euros|european championship|euro; Copa America; MLS Cup; FA Cup; Women's World Cup; Rugby World Cup; Cricket World Cup; World Baseball Classic; Davis Cup; Presidents Cup; Sugar Bowl;
    Orange Bowl; Cotton Bowl; Fiesta Bowl; Peach Bowl; SEC Championship; Iron Bowl; NFC Championship|afc championship|conference championship; WNBA Finals; Ironman|ironman triathlon|kona;
    CrossFit Games; World's Strongest Man; Iditarod; Westminster Dog Show|westminster; Breeders' Cup|breeders cup; Coca-Cola 600; Talladega; Players Championship|the players;
    World Series of Poker|wsop; Puppy Bowl; Special Olympics; Commonwealth Games; Royal Rumble; SummerSlam; Big Ten Championship; ACC Tournament; Big East Tournament; NIT; Gold Cup;
    London Marathon; Chicago Marathon; Marine Corps Marathon; Turkey Trot; Tough Mudder; Spartan Race; Solheim Cup; US Women's Open; Tour Championship|fedex cup; NBA Cup|in-season tournament;
    Thanksgiving Day games|thanksgiving football; The Ashes; Six Nations; Penn Relays; World Juniors|world junior championship; Memorial Cup; Kentucky Oaks; Grand National""")),
                ('National Spelling Bee', S("""Pan American Games; Asian Games; Laver Cup; ATP Finals; Phoenix Open|waste management open; Pebble Beach Pro-Am; Red River Rivalry|red river showdown; Egg Bowl;
    Apple Cup; Maui Invitational; Millrose Games; Prefontaine Classic; World Athletics Championships; Diamond League; Arnold Classic; Mr. Olympia; Calgary Stampede;
    National Finals Rodeo|nfr; Cheyenne Frontier Days; Brickyard 400; Southern 500; Chili Bowl; Knoxville Nationals; Baja 1000; Dakar Rally|dakar; Isle of Man TT; Pikes Peak Hill Climb;
    Rolex 24|24 hours of daytona; 12 Hours of Sebring; Bathurst 1000; British Grand Prix; Italian Grand Prix; Las Vegas Grand Prix; Miami Grand Prix; Royal Ascot; Epsom Derby; Melbourne Cup;
    Dubai World Cup; Pegasus World Cup; Travers Stakes; Henley Regatta|henley royal regatta; The Boat Race|oxford cambridge boat race; America's Cup|americas cup; Head of the Charles;
    Sydney to Hobart; The International; Lumberjack World Championship; Pipeline Masters; The Eddie; Winter X Games; Dew Tour; Hahnenkamm; Vasaloppet; Birkebeiner; Calder Cup; Spengler Cup;
    4 Nations Face-Off|four nations face-off; Giro d'Italia|giro; Vuelta a Espana|vuelta; Paris-Roubaix; Tour of Flanders; Berlin Marathon; Tokyo Marathon; Western States 100; UTMB;
    Leadville 100|leadville; Badwater; Peachtree Road Race; Bay to Breakers; Bolder Boulder; Monument Avenue 10K|monument ave 10k; Richmond Marathon; Cherry Blossom Ten Mile Run|cherry blossom 10 miler;
    Army Ten-Miler; Broad Street Run; Red Bull Rampage; Red Bull Flugtag|flugtag; Wife Carrying World Championship|wife carrying; Cheese rolling; Golden Gloves; World Chess Championship;
    Invictus Games; Gay Games; Maccabiah Games|maccabiah; Goodwill Games; Youth Olympics; World Games; Highland Games; Senior Games|senior olympics; Warrior Games; Deaflympics; Universiade"""))],
 'fairytale': [('Pecos Bill', S("""The Emperor's New Clothes|emperors new clothes; Thumbelina; Aladdin|aladdin and the magic lamp; Ali Baba and the Forty Thieves|ali baba; Sinbad the Sailor|sinbad;
    The Little Match Girl|little match girl; The Snow Queen|snow queen; The Pied Piper|pied piper of hamelin|pied piper; Chicken Little|henny penny|the sky is falling; The Little Red Hen|little red hen;
    The Goose That Laid the Golden Eggs|golden goose egg|goose that laid the golden egg; The Ant and the Grasshopper|ant and the grasshopper; The Fox and the Grapes|fox and the grapes|sour grapes;
    The Lion and the Mouse|lion and the mouse; The City Mouse and the Country Mouse|town mouse and country mouse|city mouse country mouse; Stone Soup; Paul Bunyan; Johnny Appleseed;
    Br'er Rabbit|brer rabbit|tar baby; Tom Thumb; Robin Hood; King Arthur|sword in the stone; King Midas|midas touch|midas; The Little Engine That Could|little engine that could;
    The Velveteen Rabbit|velveteen rabbit; Peter Rabbit|tale of peter rabbit; Peter and the Wolf; The Nutcracker|nutcracker; The Legend of Sleepy Hollow|sleepy hollow|headless horseman;
    Arabian Nights|one thousand and one nights|scheherazade|1001 nights; The Monkey King|journey to the west|monkey king; The Golem|golem; The Twelve Dancing Princesses|twelve dancing princesses;
    Bluebeard; Baba Yaga; Anansi|anansi the spider; The Scorpion and the Frog|scorpion and the frog; The Blind Men and the Elephant|blind men and the elephant;
    The Wolf in Sheep's Clothing|wolf in sheeps clothing; The Crow and the Pitcher|crow and the pitcher; The North Wind and the Sun|north wind and the sun; Belling the Cat;
    The Dog in the Manger|dog in the manger; The Fox and the Crow|fox and the crow; Jack the Giant Killer; The Elves and the Shoemaker|elves and the shoemaker|shoemaker and the elves;
    The Bremen Town Musicians|bremen town musicians|musicians of bremen; The Steadfast Tin Soldier|steadfast tin soldier|tin soldier; The Golden Goose|golden goose;
    The Fisherman and His Wife|fisherman and his wife; The Goose Girl|goose girl; The Red Shoes|red shoes; The Wild Swans|wild swans; The Happy Prince|happy prince;
    The Selfish Giant|selfish giant; Tikki Tikki Tembo; Mulan|ballad of mulan; Humpty Dumpty; Mother Goose; Peter Pan; The Tooth Fairy|tooth fairy; The Sandman|sandman; Davy Crockett;
    The Three Bears|three bears; The Gingerbread Man|gingerbread man; Three Billy Goats Gruff|billy goats gruff; The Princess and the Pea|princess and the pea; The Frog Prince|frog prince;
    Puss in Boots; The Ugly Duckling|ugly duckling; The Tortoise and the Hare|tortoise and the hare; The Boy Who Cried Wolf|boy who cried wolf; Rumpelstiltskin; Pinocchio""")),
               ('Jack Frost', S("""Snow-White and Rose-Red|snow white and rose red; The Brave Little Tailor|brave little tailor|seven at one blow; The Six Swans|six swans; The Nightingale|nightingale;
    East of the Sun and West of the Moon|east of the sun west of the moon; Vasilisa the Beautiful|vasilisa; The Firebird|firebird; The Snow Maiden|snegurochka|snow maiden; Momotaro|peach boy;
    Urashima Taro; The Tale of the Bamboo Cutter|bamboo cutter|princess kaguya; Yeh-Shen; Tam Lin; The Selkie|selkie; Finn McCool|fionn mac cumhaill; The Children of Lir|children of lir;
    Why Mosquitoes Buzz in People's Ears|why mosquitoes buzz; Juan Bobo; Stingy Jack|jack o lantern; The Wise Men of Chelm|chelm; It Could Always Be Worse; Mike Fink; Febold Feboldson;
    Slue-Foot Sue; Old Stormalong|stormalong; Joe Magarac; The Teeny-Tiny Woman|teeny tiny woman; The Three Sillies|three sillies; Lazy Jack; Dick Whittington|dick whittington and his cat;
    Molly Whuppie; Tattercoats; Cap o' Rushes; Donkeyskin; Diamonds and Toads; Hop-o'-My-Thumb|hop o my thumb; The Juniper Tree|juniper tree; Hans in Luck; Iron Hans|iron john;
    Mother Holle|frau holle; King Thrushbeard; Jorinde and Joringel; The Seven Ravens|seven ravens; The Wolf and the Seven Young Kids|wolf and the seven kids; Clever Hans; Clever Gretel;
    The Singing Bone|singing bone; The Robber Bridegroom|robber bridegroom; Godfather Death; Fitcher's Bird; The Magic Porridge Pot|sweet porridge|magic porridge pot; The Tinderbox|tinderbox;
    Little Claus and Big Claus; The Flying Trunk|flying trunk; The Fir Tree|fir tree; The Swineherd|swineherd; Reynard the Fox|reynard; Chanticleer and the Fox|chanticleer;
    The Fox and the Stork|fox and the stork; The Milkmaid and Her Pail|milkmaid and her pail; The Bundle of Sticks|bundle of sticks; The Frogs Who Desired a King|frogs who wanted a king;
    The Oak and the Reed|oak and the reed; The Legend of the Bluebonnet|legend of the bluebonnet; How the Leopard Got His Spots|just so stories"""))],
 'beatles': [('Here, There and Everywhere', S("""A Day in the Life; A Hard Day's Night|hard days night; Across the Universe; All My Loving; All You Need Is Love; Back in the U.S.S.R.|back in the ussr; Blackbird;
    Can't Buy Me Love|cant buy me love; Come Together; Day Tripper; Dear Prudence; Don't Let Me Down|dont let me down; Drive My Car; Eight Days a Week; Eleanor Rigby; Get Back; Getting Better;
    Good Day Sunshine; Got to Get You into My Life; Hello, Goodbye|hello goodbye; Help!|help; Helter Skelter; Here Comes the Sun; I Am the Walrus; I Feel Fine; I Saw Her Standing There;
    I Want to Hold Your Hand|i wanna hold your hand; I Will; I'll Follow the Sun; I've Just Seen a Face; If I Fell; In My Life; Love Me Do; Lucy in the Sky with Diamonds; Magical Mystery Tour;
    Michelle; Norwegian Wood; Nowhere Man; Ob-La-Di, Ob-La-Da|obladi oblada; Octopus's Garden|octopus garden; Oh! Darling|oh darling; Paperback Writer; Penny Lane; Please Please Me;
    Revolution; Rocky Raccoon; Sgt. Pepper's Lonely Hearts Club Band|sgt pepper|sergeant pepper; She Loves You; She's Leaving Home; Something; Strawberry Fields Forever|strawberry fields;
    Taxman; The Fool on the Hill|fool on the hill; The Long and Winding Road|long and winding road; Ticket to Ride; Tomorrow Never Knows; Twist and Shout; Two of Us; We Can Work It Out;
    When I'm Sixty-Four|when im 64|when i'm 64; While My Guitar Gently Weeps; With a Little Help from My Friends; Yellow Submarine; You've Got to Hide Your Love Away; From Me to You;
    Golden Slumbers; Carry That Weight; The End; Because; Maxwell's Silver Hammer; I Want You (She's So Heavy)|i want you|shes so heavy; Hey Bulldog; Birthday; Julia; Girl; Rain;
    Happiness Is a Warm Gun; Glass Onion; Martha My Dear; I'm So Tired; Mother Nature's Son; Sexy Sadie; Honey Pie; Good Night; All Together Now; Baby, You're a Rich Man|baby youre a rich man;
    Being for the Benefit of Mr. Kite!|mr kite; Fixing a Hole; Lovely Rita; Good Morning Good Morning|good morning; Within You Without You; She Said She Said; And Your Bird Can Sing;
    For No One; I'm Only Sleeping; Think for Yourself; You Won't See Me; I'm Looking Through You; If I Needed Someone; Run for Your Life; The Night Before; I Should Have Known Better;
    Things We Said Today; You Can't Do That; I'll Be Back; It Won't Be Long; Till There Was You; Please Mister Postman|please mr postman; Roll Over Beethoven; Money (That's What I Want)|money;
    Do You Want to Know a Secret; P.S. I Love You|ps i love you; This Boy; She's a Woman; I'm Down; The Ballad of John and Yoko|ballad of john and yoko; I Me Mine; I've Got a Feeling;
    Her Majesty; Mean Mr. Mustard; Polythene Pam; She Came in Through the Bathroom Window; You Never Give Me Your Money; Sun King; Piggies; Wait; Boys; Chains; Misery; Flying; The Word;
    Anna (Go to Him)|anna; Matchbox; Bad Boy; I'm a Loser; No Reply; I Need You; Another Girl; Tell Me Why; Any Time at All; Yes It Is; Long Tall Sally; I Call Your Name; Slow Down""")),
             ('Now and Then', S("""Dig a Pony; Dig It; Maggie Mae; One After 909; For You Blue; Wild Honey Pie; The Continuing Story of Bungalow Bill|bungalow bill; Don't Pass Me By;
    Why Don't We Do It in the Road?|why dont we do it in the road; Yer Blues; Everybody's Got Something to Hide Except Me and My Monkey|me and my monkey; Long, Long, Long|long long long;
    Revolution 1; Savoy Truffle; Cry Baby Cry; Revolution 9|number 9; It's All Too Much; Only a Northern Song; Blue Jay Way; Your Mother Should Know; Doctor Robert|dr robert; I Want to Tell You;
    Love You To; What Goes On; Act Naturally; It's Only Love; You Like Me Too Much; Tell Me What You See; You're Going to Lose That Girl; Dizzy Miss Lizzy; Baby's in Black;
    Rock and Roll Music; Mr. Moonlight; Kansas City; Words of Love; Honey Don't; Every Little Thing; I Don't Want to Spoil the Party; What You're Doing; Everybody's Trying to Be My Baby;
    I'm Happy Just to Dance with You; I'll Cry Instead; When I Get Home; All I've Got to Do; Don't Bother Me; Little Child; Hold Me Tight; You Really Got a Hold on Me; I Wanna Be Your Man;
    Devil in Her Heart; Not a Second Time; Ask Me Why; Baby It's You; A Taste of Honey; There's a Place; Thank You Girl; I'll Get You; The Inner Light; Old Brown Shoe;
    You Know My Name (Look Up the Number)|you know my name"""))],
}
