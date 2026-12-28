def S(t):
    return [x.strip() for x in t.replace('\n', ' ').split(';') if x.strip()]

SPEC = {
 'scarymovie': [('The Monkey', S("""Psycho; The Birds|birds; Night of the Living Dead; Rosemary's Baby|rosemarys baby; The Exorcist|exorcist; The Texas Chain Saw Massacre|texas chainsaw massacre; Jaws; Carrie; The Omen|omen; Halloween; Alien;
    Dawn of the Dead; The Amityville Horror|amityville horror; Friday the 13th; The Shining|shining; An American Werewolf in London|american werewolf in london; The Evil Dead|evil dead; Evil Dead II|evil dead 2; Poltergeist; The Thing|thing;
    A Nightmare on Elm Street|nightmare on elm street; Children of the Corn; Fright Night; Re-Animator|reanimator; The Fly|fly; Hellraiser; The Lost Boys|lost boys; Child's Play|childs play|chucky; Pet Sematary; Misery; It|it chapter one;
    It Chapter Two|it chapter 2; The Silence of the Lambs|silence of the lambs; Candyman; Bram Stoker's Dracula|dracula; Interview with the Vampire; Scream; Scream 2; Scream 3; Scream 4; Scream VI|scream 6; I Know What You Did Last Summer;
    The Blair Witch Project|blair witch project|blair witch; The Sixth Sense|sixth sense; Sleepy Hollow; Final Destination; Final Destination 2; Final Destination 3; Final Destination 5; Final Destination Bloodlines|final destination: bloodlines;
    The Others|others; Jeepers Creepers; The Ring|ring; 28 Days Later; 28 Weeks Later; 28 Years Later; Cabin Fever; Saw; Saw II|saw 2; Saw III|saw 3; Saw X|saw 10; Jigsaw; Spiral; The Grudge|grudge; Shaun of the Dead; Hostel; The Descent|descent;
    The Hills Have Eyes|hills have eyes; Silent Hill; Paranormal Activity; The Mist|mist; 1408; REC|[rec]; The Orphanage|orphanage; Let the Right One In; Cloverfield; The Strangers|strangers; Drag Me to Hell; Zombieland; Orphan; Insidious;
    Insidious: Chapter 2|insidious 2; The Cabin in the Woods|cabin in the woods; Sinister; The Woman in Black|woman in black; The Conjuring|conjuring; The Conjuring 2; The Conjuring: The Devil Made Me Do It|the devil made me do it;
    The Conjuring: Last Rites|last rites; Annabelle; Annabelle: Creation|annabelle creation; Annabelle Comes Home; The Nun|nun; The Nun II|nun 2; The Curse of La Llorona|curse of la llorona; Mama; The Purge|purge; The Purge: Anarchy|purge anarchy;
    The Purge: Election Year; The First Purge|first purge; The Forever Purge; You're Next|youre next; World War Z; Oculus; The Babadook|babadook; It Follows; Unfriended; Krampus; The Witch|the vvitch|witch; Green Room; Don't Breathe|dont breathe;
    Lights Out; 10 Cloverfield Lane; Train to Busan; Split; Get Out; Happy Death Day; Happy Death Day 2U; A Quiet Place|quiet place; A Quiet Place Part II|quiet place 2; A Quiet Place: Day One|day one; Hereditary; Halloween Kills; Halloween Ends;
    Us; Midsommar; Ready or Not; Doctor Sleep; The Lighthouse|lighthouse; The Invisible Man|invisible man; Freaky; Malignant; Last Night in Soho; X; Pearl; MaXXXine|maxxxine; Nope; Barbarian; Smile; Smile 2;
    The Black Phone|black phone; Black Phone 2; Bodies Bodies Bodies; The Menu|menu; Terrifier; Terrifier 2; Terrifier 3; M3GAN|megan|m3gan; M3GAN 2.0|megan 2.0; Evil Dead Rise; Talk to Me; Five Nights at Freddy's|five nights at freddys|fnaf;
    The Exorcist: Believer|exorcist believer; Thanksgiving; Abigail; Late Night with the Devil; Longlegs; The Substance|substance; Alien: Romulus|alien romulus; Nosferatu; Heretic; Speak No Evil; Trap; Cuckoo; In a Violent Nature;
    Immaculate; The First Omen|first omen; Imaginary; Night Swim; Tarot; The Watchers|watchers; Oddity; Strange Darling; Blink Twice; Salem's Lot|salems lot; Wolf Man; Companion; Sinners; Weapons; Bring Her Back;
    Until Dawn; The Ugly Stepsister|ugly stepsister; Together; Presence; Heart Eyes; Drop; The Woman in the Yard|woman in the yard; Clown in a Cornfield; Him;
    Frankenstein; The Mummy|mummy; The Wolf Man|wolf man 1941; Creature from the Black Lagoon; Bride of Frankenstein; The Cabinet of Dr. Caligari|cabinet of dr caligari;
    The Phantom of the Opera|phantom of the opera; Freaks; King Kong; Cat People; Invasion of the Body Snatchers; House on Haunted Hill; House of Wax; The Blob|blob; Them!|them; The Tingler|tingler; Peeping Tom; Eyes Without a Face;
    Village of the Damned; The Haunting|haunting; The Innocents|innocents; Carnival of Souls; Black Sunday; Black Sabbath; Repulsion; Wait Until Dark; The Wicker Man|wicker man; Don't Look Now|dont look now; The Last House on the Left|last house on the left;
    Black Christmas; It's Alive|its alive; Deep Red; Suspiria; The Sentinel|sentinel; Eraserhead; Phantasm; The Brood|brood; When a Stranger Calls; Zombi 2|zombie; The Fog|fog; Prom Night; Terror Train; My Bloody Valentine;
    The Burning|burning; The Howling|howling; Scanners; The Funhouse|funhouse; Happy Birthday to Me; The Entity|entity; Creepshow; Creepshow 2; Cujo; Christine; The Dead Zone|dead zone; Videodrome; Sleepaway Camp; Firestarter; Gremlins;
    Night of the Comet; Silent Night, Deadly Night|silent night deadly night; Day of the Dead; The Return of the Living Dead|return of the living dead; Silver Bullet; Cat's Eye|cats eye; Lifeforce; Demons; Aliens; April Fool's Day|april fools day;
    Critters; House; The Hitcher|hitcher; Maximum Overdrive; Manhunter; Poltergeist II: The Other Side|poltergeist 2; Poltergeist III|poltergeist 3; Near Dark; Prince of Darkness; The Monster Squad|monster squad; The Gate|gate; Angel Heart;
    The Serpent and the Rainbow|serpent and the rainbow; Killer Klowns from Outer Space|killer klowns; Pumpkinhead; They Live; Dead Ringers; Night of the Demons; Phantasm II; Halloween II|halloween 2; Halloween III: Season of the Witch|halloween 3;
    Halloween 4: The Return of Michael Myers|halloween 4; Halloween 5; Halloween: The Curse of Michael Myers; Halloween H20|h20; Halloween: Resurrection; Friday the 13th Part 2; Friday the 13th Part III|friday the 13th part 3;
    Friday the 13th: The Final Chapter|the final chapter; Jason Lives|friday the 13th part vi: jason lives; Jason Takes Manhattan; Jason Goes to Hell; Jason X; Freddy vs. Jason|freddy vs jason; A Nightmare on Elm Street 2: Freddy's Revenge|freddys revenge;
    A Nightmare on Elm Street 3: Dream Warriors|dream warriors; Wes Craven's New Nightmare|new nightmare; Child's Play 2|childs play 2; Child's Play 3; Bride of Chucky; Seed of Chucky; Curse of Chucky; Cult of Chucky; Hellbound: Hellraiser II|hellraiser 2;
    The Texas Chainsaw Massacre 2; Leatherface; Texas Chainsaw 3D; Puppet Master; Leprechaun; Wishmaster; Tremors; Arachnophobia; Flatliners; Jacob's Ladder|jacobs ladder; The Exorcist III|exorcist 3; Nightbreed; Tales from the Darkside: the Movie|tales from the darkside;
    The People Under the Stairs|people under the stairs; Cape Fear; Army of Darkness; Braindead|dead alive; Dr. Giggles|dr giggles; Needful Things; The Dark Half|dark half; Body Snatchers; Cronos; Wolf; Mary Shelley's Frankenstein;
    In the Mouth of Madness; Tales from the Crypt: Demon Knight|demon knight; Bordello of Blood; Lord of Illusions; Se7en|seven; Species; From Dusk till Dawn; The Craft|craft; The Frighteners|frighteners;
    Thinner; Event Horizon; Mimic; The Relic|relic; Anaconda; I Still Know What You Did Last Summer; Urban Legend; The Faculty|faculty; Disturbing Behavior; Blade; Ringu|ring 1998; Audition; Stir of Echoes; Deep Blue Sea;
    Lake Placid; Idle Hands; The Rage: Carrie 2|carrie 2; Stigmata; End of Days; The Ninth Gate|ninth gate; American Psycho; What Lies Beneath; The Cell|cell; Scary Movie; Scary Movie 2; Scary Movie 3;
    Hollow Man; Urban Legends: Final Cut; Book of Shadows: Blair Witch 2|blair witch 2; Ginger Snaps; Battle Royale; The Gift|gift; Thirteen Ghosts|thir13en ghosts|13 ghosts; From Hell; Joy Ride; Session 9; The Devil's Backbone|devils backbone;
    Frailty; Dog Soldiers; Ghost Ship; Resident Evil; Queen of the Damned; Signs; Red Dragon; Darkness Falls; Dreamcatcher; House of 1000 Corpses; The Devil's Rejects|devils rejects; Wrong Turn; Identity; Gothika; High Tension|haute tension;
    Ju-On: The Grudge|ju-on; A Tale of Two Sisters|tale of two sisters; The Village|village; The Butterfly Effect|butterfly effect; Secret Window; Van Helsing; Alien vs. Predator|alien vs predator|avp;
    Exorcist: The Beginning; The Grudge 2; The Ring Two|ring 2; Boogeyman; The Skeleton Key|skeleton key; The Exorcism of Emily Rose|exorcism of emily rose;
    Constantine; Land of the Dead; Wolf Creek; Slither; See No Evil; Pulse; Stay Alive; Turistas; The Hills Have Eyes 2;
    Hostel: Part II|hostel 2; Grindhouse; Planet Terror; Death Proof; 30 Days of Night; Halloween 2007|rob zombie's halloween; I Am Legend; Vacancy; Disturbia; The Messengers|messengers; Dead Silence; The Reaping|reaping; Trick 'r Treat|trick r treat;
    The Ruins|ruins; Quarantine; Mirrors; The Eye|eye; One Missed Call; Shutter; The Unborn|unborn; My Bloody Valentine 3D; The Uninvited|uninvited;
    The Haunting in Connecticut|haunting in connecticut; Jennifer's Body|jennifers body; Sorority Row; The Stepfather|stepfather; The Final Destination|final destination 4; Antichrist; Thirst; The House of the Devil|house of the devil;
    The Human Centipede|human centipede; Daybreakers; The Crazies|crazies; Shutter Island; The Wolfman|wolfman; Splice; Piranha 3D|piranha; The Last Exorcism|last exorcism; Devil; Let Me In;
    Black Swan; I Saw the Devil; Paranormal Activity 2; Paranormal Activity 3; Paranormal Activity 4; The Rite|rite; Priest; Don't Be Afraid of the Dark|dont be afraid of the dark;
    Apollo 18; Red State; The Innkeepers|innkeepers; The Devil Inside|devil inside; Chernobyl Diaries; Prometheus; The Possession|possession; House at the End of the Street; V/H/S|vhs; The Collection|collection; The Collector|collector;
    Warm Bodies; Dark Skies; The Last Exorcism Part II; Evil Dead 2013|evil dead remake; As Above, So Below|as above so below; Deliver Us from Evil;
    Ouija; Ouija: Origin of Evil|ouija origin of evil; The Pyramid|pyramid; Tusk; Horns; Dracula Untold; The Lazarus Effect|lazarus effect; The Gallows|gallows; Sinister 2; The Visit|visit; Crimson Peak;
    Goosebumps; The Boy|boy; The Forest|forest; The Other Side of the Door; Hush; The Shallows|shallows; Blair Witch; Rings; Resident Evil: The Final Chapter; The Bye Bye Man|bye bye man; A Cure for Wellness|cure for wellness; Life; Alien: Covenant|alien covenant;
    It Comes at Night; 47 Meters Down; Wish Upon; Mother!|mother; Gerald's Game|geralds game; 1922; The Killing of a Sacred Deer|killing of a sacred deer; Raw; The Ritual|ritual; Veronica;
    Winchester; Truth or Dare; Slender Man; The Meg|meg; Mandy; Overlord; Bird Box; Apostle; The House That Jack Built|house that jack built; Climax; Escape Room; Glass; The Prodigy|prodigy;
    Brightburn; Ma; Crawl; Scary Stories to Tell in the Dark; Countdown; Gretel & Hansel|gretel and hansel; Fantasy Island; The Hunt|hunt;
    Antebellum; His House; Relic; Host; The Empty Man|empty man; Run; Come Play; Saint Maud; The Unholy|unholy; A Classic Horror Story; Fear Street|fear street part one: 1994|fear street 1994; Old; The Night House|night house;
    Antlers; Titane; The Medium|medium; Lamb; Fresh; Men; Watcher; Prey; Orphan: First Kill|orphan first kill; The Invitation|invitation; Deadstream;
    Prey for the Devil; Bones and All; Violent Night; Knock at the Cabin; Cocaine Bear; Renfield; The Pope's Exorcist|popes exorcist; The Boogeyman|boogeyman 2023; Insidious: The Red Door|the red door;
    The Last Voyage of the Demeter|last voyage of the demeter; No One Will Save You; When Evil Lurks; Totally Killer; It Lives Inside; Godzilla Minus One; Lisa Frankenstein; Stopmotion; Arcadian;
    Infested; Exhuma; Humane; I Saw the TV Glow|i saw the tv glow; Sting; Never Let Go; Azrael; Apartment 7A; V/H/S/Beyond; The Front Room|front room; AfrAId|afraid; Werewolves;
    The Gorge|gorge; Opus; Death of a Unicorn; Ash; Hell of a Summer; The Rule of Jenny Pen; Dangerous Animals; The Home|home; Good Boy; The Long Walk|long walk;
    Keeper; Shelby Oaks; The Strangers: Chapter 1|strangers chapter 1; The Strangers: Prey at Night|strangers prey at night"""))],
}
