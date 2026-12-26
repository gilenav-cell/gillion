# Batch 21 (26 Dec): two Closest subjects for the 27 Dec Daily Challenge. Each answer shows the figure used.
OSC = numlist('oscarwins', """
Titanic;11
Ben-Hur|ben hur;11
The Lord of the Rings: The Return of the King|return of the king|lord of the rings|lotr return of the king;11
West Side Story;10
The English Patient|english patient;9
The Last Emperor|last emperor;9
Gigi;9
Gone with the Wind;8
Slumdog Millionaire|slumdog;8
Gandhi;8
Amadeus;8
My Fair Lady;8
Cabaret;8
On the Waterfront;8
From Here to Eternity;8
Schindler's List|schindlers list;7
Oppenheimer;7
Everything Everywhere All at Once|everything everywhere|eeaao;7
Gravity;7
Shakespeare in Love;7
Dances with Wolves;7
Out of Africa;7
The Sting|sting;7
Patton;7
Lawrence of Arabia;7
The Bridge on the River Kwai|bridge on the river kwai;7
Star Wars|a new hope|star wars a new hope;6
Forrest Gump;6
The Godfather Part II|godfather part ii|godfather 2|the godfather part 2;6
La La Land;6
Mad Max: Fury Road|mad max fury road|fury road|mad max;6
Dune;6
Chicago;6
The Hurt Locker|hurt locker;6
One Battle After Another;6
All About Eve;6
Braveheart;5
Gladiator;5
The Silence of the Lambs|silence of the lambs;5
One Flew Over the Cuckoo's Nest|one flew over the cuckoos nest|cuckoos nest;5
American Beauty;5
Saving Private Ryan;5
The Sound of Music|sound of music;5
The Aviator|aviator;5
The Artist|artist;5
Hugo;5
Anora;5
Terms of Endearment;5
Kramer vs. Kramer|kramer vs kramer;5
The Deer Hunter|deer hunter;5
Mary Poppins;5
Doctor Zhivago|dr zhivago;5
The Departed|departed;4
No Country for Old Men;4
Rain Man;4
Platoon;4
Parasite;4
Bohemian Rhapsody;4
Inception;4
The Matrix|matrix;4
The Lord of the Rings: The Fellowship of the Ring|fellowship of the ring|the fellowship of the ring;4
The King's Speech|kings speech;4
Million Dollar Baby;4
Birdman;4
The Shape of Water|shape of water;4
Poor Things;4
Sinners;4
E.T.|et|e t the extra terrestrial;4
Raiders of the Lost Ark|indiana jones|raiders;4
Unforgiven;4
Annie Hall;4
A Beautiful Mind|beautiful mind;4
Terminator 2|terminator 2 judgment day|t2;4
Life of Pi;4
The Grand Budapest Hotel|grand budapest hotel;4
Crouching Tiger, Hidden Dragon|crouching tiger hidden dragon;4
Traffic;4
The Godfather|godfather;3
Avatar;3
Jurassic Park;3
Jaws;3
Rocky;3
Casablanca;3
12 Years a Slave|twelve years a slave;3
Green Book;3
Argo;3
CODA;3
Nomadland;3
Moonlight;3
Crash;3
Black Panther;3
The Revenant|revenant;3
Whiplash;3
The Social Network|social network;3
Brokeback Mountain;3
The Pianist|pianist;3
1917;3
Dunkirk;3
Les Misérables|les miserables|les mis;3
Dallas Buyers Club;3
Who Framed Roger Rabbit|roger rabbit;3
The Dark Knight|dark knight;2
Frozen;2
Joker;2
Wicked;2
Good Will Hunting;2
Fargo;2
The Wizard of Oz|wizard of oz;2
Spotlight;2
Apollo 13;2
The Lion King|lion king;2
Aladdin;2
Beauty and the Beast;2
The Little Mermaid|little mermaid;2
Up;2
Coco;2
Toy Story 3;2
Django Unchained|django;2
Lincoln;2
Ghost;2
The Exorcist|exorcist;2
Aliens;2
Skyfall;2
Once Upon a Time in Hollywood|once upon a time in hollywood;2
Ford v Ferrari|ford vs ferrari;2
Dune: Part Two|dune part two|dune 2;2
The Lord of the Rings: The Two Towers|two towers|the two towers;2
Philadelphia;2
Ray;2
Mystic River;2
Hacksaw Ridge;2
Three Billboards Outside Ebbing, Missouri|three billboards;2
Pulp Fiction;1
Goodfellas;1
Top Gun;1
Top Gun: Maverick|top gun maverick|maverick;1
Barbie;1
Citizen Kane;1
Get Out;1
Back to the Future;1
Jerry Maguire;1
Interstellar;1
Inglourious Basterds|inglorious bastards|inglorious basterds;1
Finding Nemo;1
Shrek;1
Encanto;1
Zootopia;1
Inside Out;1
Erin Brockovich;1
The Blind Side|blind side;1
The Help|help;1
Walk the Line;1
Training Day;1
Black Swan;1
A Star Is Born|star is born;1
The Empire Strikes Back|empire strikes back;1
Alien;1
Her;1
Avatar: The Way of Water|avatar the way of water|avatar 2;1
The Shawshank Redemption|shawshank redemption|shawshank;0
The Color Purple|color purple;0
Killers of the Flower Moon;0
The Irishman|irishman;0
Gangs of New York;0
American Hustle;0
It's a Wonderful Life|its a wonderful life;0
Psycho;0
Fight Club;0
Taxi Driver;0
The Sixth Sense|sixth sense;0
The Wolf of Wall Street|wolf of wall street;0
Elvis;0
Home Alone;0
A Clockwork Orange|clockwork orange;0
The Greatest Showman|greatest showman;0
Harry Potter and the Sorcerer's Stone|harry potter;0
Return of the Jedi;0
""", POP)
for _t in (7, 4, 10, 2, 5):
    closest(f'Name a movie that won closest to {_t} Oscars', POP, 'k-oscarwins', 'oscarwins', _t, f'{_t} Oscars', OSC,
            lambda v: f'{int(v)} Oscar' + ('' if int(v) == 1 else 's'), 'abs', 8)
VLEN = numlist('vehlen', """
School bus|bus|yellow bus;40
Titanic|the titanic;883
Boeing 747|747|jumbo jet|air force one|airplane|plane|jet;232
Semi truck with trailer|semi truck|semi|18 wheeler|tractor trailer|big rig|eighteen wheeler;72
Aircraft carrier|uss gerald r ford|uss nimitz|nimitz;1100
Space Shuttle|space shuttle orbiter|shuttle;122
Limousine|limo|stretch limo;30
Pickup truck (F-150)|pickup truck|f 150|f150|truck|pickup|ford f 150;19
Cruise ship (Icon of the Seas)|cruise ship|icon of the seas;1198
Saturn V rocket|saturn v|saturn 5|rocket|moon rocket;363
Canoe;16
Kayak;12
Sedan (Toyota Camry)|car|sedan|camry|toyota camry|honda accord;16
Smart car;8.8
Mini Cooper|mini;12.7
Fire truck|fire engine|ladder truck;40
Motorcycle|harley|harley davidson;8
Bicycle|bike;5.7
Golf cart;8
Skateboard;2.7
Surfboard (longboard)|surfboard|longboard;9
Wienermobile|oscar mayer wienermobile|hot dog car;27
Hindenburg|the hindenburg;804
Goodyear Blimp|blimp;246
Mayflower|the mayflower;100
Noah's Ark|noahs ark|the ark;450
Airbus A380|a380;239
Boeing 737|737;130
Concorde;202
Cessna 172|cessna|small plane;27
F-16 fighter jet|f 16|f16|fighter jet;49
B-52 bomber|b 52|b52;159
Wright Flyer|wright brothers plane|wright brothers flyer;21
Amtrak passenger car|train car|amtrak car|passenger car;85
Subway car|subway;60
Locomotive|train engine|train;73
Greyhound bus|coach bus|tour bus|charter bus;45
City bus|metro bus|transit bus;40
Double-decker bus|double decker bus|london bus;36
RV (motorhome)|rv|motorhome|camper|winnebago;35
Ambulance;22
UPS truck|delivery truck|mail truck|fedex truck;25
Garbage truck|trash truck;30
Suburban|chevy suburban|suv;19
Cybertruck|tesla cybertruck;18.6
Tesla Model 3|tesla;15.5
Hummer H1|hummer|humvee;15.4
Stretch Hummer limo|hummer limo;35
Zamboni;13
Jet ski|waverunner;11
Pontoon boat|pontoon;22
Bass boat|fishing boat|boat|motorboat|speedboat;20
Staten Island Ferry|ferry;310
Tugboat|tug boat;90
Nuclear submarine (Ohio class)|submarine|sub|nuclear submarine|ohio class submarine;560
USS Constitution|old ironsides;204
USS Missouri|battleship|uss arizona|uss iowa;887
Queen Mary 2|queen mary;1132
Edmund Fitzgerald|the edmund fitzgerald;729
Lusitania;787
Viking longship|viking ship|longship;76
Venetian gondola|gondola;36
Santa Maria (Columbus's ship)|santa maria|nina|pinta;62
Falcon 9 rocket|falcon 9|spacex rocket;230
SpaceX Starship|starship;403
International Space Station|iss|space station;357
Hubble Space Telescope|hubble;43
Mars rover (Perseverance)|mars rover|perseverance|curiosity;10
Apollo lunar rover|lunar rover|moon buggy;10
C-5 Galaxy cargo plane|c 5|c5 galaxy|cargo plane;247
SR-71 Blackbird|sr 71|blackbird;107
Black Hawk helicopter|helicopter|black hawk|blackhawk;65
Hot air balloon (height)|hot air balloon;70
Monster truck (Grave Digger)|monster truck|grave digger;17
DeLorean|delorean time machine;14
Millennium Falcon (in Star Wars)|millennium falcon;114
Starship Enterprise (in Star Trek)|enterprise|uss enterprise|starship enterprise;947
Shopping cart;3
Stroller|baby stroller;3.5
Wheelbarrow;5
Riding lawn mower|lawn mower|riding mower;6
Tractor|john deere tractor|farm tractor;13
Combine harvester|combine;30
Tank (M1 Abrams)|tank|m1 abrams|abrams;32
Humvee (military)|military humvee;15
Stagecoach|covered wagon|wagon;14
Horse-drawn carriage|carriage;13
Rowboat|row boat|dinghy;12
Sailboat|sail boat|yacht;30
Superyacht|mega yacht|megayacht;300
Container ship|cargo ship|ever given;1300
Oil supertanker|oil tanker|supertanker|tanker;1100
Tesla Semi;26
Tiny house on wheels|tiny house;24
Airstream trailer|airstream|travel trailer;28
Ice cream truck|food truck;20
Popemobile;16
Presidential limo (The Beast)|the beast|presidential limo;18
Bobsled|four man bobsled;12.5
NASCAR stock car|nascar|race car|stock car;16
Formula 1 car|f1 car|formula one car|f1;18
Go-kart|go kart;6
Segway|scooter|electric scooter;4
Unicycle;1.5
""", MIX)
for _t, _s in ((100, '100'), (20, '20'), (500, '500'), (50, '50'), (250, '250')):
    closest(f'Name a vehicle (car, ship, plane, rocket, anything that moves) closest to {_s} feet long', MIX, 'k-vehlen', 'vehlen', _t, f'{_s} ft', VLEN,
            lambda v: 'about ' + (f'{v:,.0f}' if v >= 20 else ('%g' % v)) + ' ft', 'ratio', 5)
