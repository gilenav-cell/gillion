def S(t):
    return [x.strip() for x in t.replace('\n', ' ').split(';') if x.strip()]

SPEC = {
 'resolution': [('Volunteer', S("""Pick up a new hobby|get a hobby|new hobby|hobby|find a hobby|start a hobby; Less social media|get off social media|quit social media|delete social media|delete instagram|delete tiktok|less phone|off my phone;
    Stop eating out|eat out less|quit fast food|less fast food|no fast food|stop ordering takeout|less takeout|cook at home; Start a garden|garden|gardening|grow a garden|plant a garden;
    Stop gambling|quit gambling|gamble less|stop betting; Dress better|new wardrobe|better style|upgrade my wardrobe; Play fewer video games|play less video games|less video games|less gaming|quit gaming;
    Be a better friend|text back|text people back|answer my phone|stop gossiping|gossip less|be a better listener; Learn a language|learn a new language|learn spanish|learn french|new language;
    Learn an instrument|learn guitar|learn piano|learn to play guitar|play an instrument; Be on time|stop being late|be punctual|be early; Get a promotion or a raise|get a promotion|get a raise|promotion|raise|make more money|earn more;
    Go to the doctor and dentist|go to the doctor|go to the dentist|floss|floss more|get a checkup|get a physical; Be more patient|patience|more patience|be patient|stop yelling|yell less;
    Get married or engaged|get married|get engaged|propose; Watch less TV|less tv|stop binge watching|less netflix; Take a class|take a cooking class|learn to dance|dance lessons|learn to swim|learn to code;
    Be more confident|confidence|more confidence|believe in myself|love myself|self love; Live in the moment|be present|be more present|slow down|stress less|less stress|worry less|relax more"""))],
 'organ': [('Thymus', S("""Colon|large intestine|bowel|bowels; Small intestine|duodenum|ileum|jejunum; Blood vessels|veins|arteries|vein|artery|aorta|capillaries; Cornea or retina|cornea|retina|iris|lens of the eye;
    Vocal cords|voice box cords|vocal folds; Sinuses|sinus; Eardrum|inner ear|cochlea; Cerebellum|brain stem|brainstem|cerebrum|hippocampus|amygdala|frontal lobe;
    Hair and nails|hair|nails|fingernails|hair follicle|hair follicles; Gums|lips|uvula|epiglottis|taste buds; Tendons and ligaments|tendons|ligaments|tendon|ligament|cartilage|joints;
    Scrotum|clitoris|vulva|sex organs|genitals|reproductive organs; Bile duct|bile ducts; Blood|plasma"""))],
 'trackfield': [('Cross country', S("""Sprints (the dash)|dash|sprints|the dash|running|a race|foot race|distance run|long distance|distance running|long distance running;
    Throws|throwing|throw; Jumps|jumping|jump; 300-meter hurdles|300 hurdles|300m hurdles|300 meter hurdles|low hurdles|200 hurdles|200 meter hurdles;
    40-yard dash|40 yard dash|forty yard dash|the 40; 55 meters|55m|55 meter dash|50 meters|50 meter dash|50 yard dash; Sack race|three-legged race|three legged race|egg and spoon race"""))],
 'pitch': [('Spitball', S("""Sinking fastball|sinking fast ball; Breaking ball|breaking pitch|off-speed pitch|off speed|offspeed|off speed pitch|slow ball|junk ball;
    Uncle Charlie|yakker|hook|deuce|the hook; Submarine pitch|submarine|sidearm|side arm|sidearm pitch|underhand|underhand pitch; Back-door slider|back door slider|backdoor slider|hard slider|power slider;
    Straight change|straight changeup|three-finger change|three finger change; Power curve|hard curve|hammer curve|hammer; Drop ball|rise ball|riseball|dropball;
    Intentional ball|intentional walk pitch|lob|a lob|soft toss; Strike or ball|strike|ball|a strike|a ball; Gas (high heat)|gas|cheese|high cheese|high heat|heat|smoke"""))],
 'nut': [('Acorn', S("""Lock nut|locknut|lock-nut|cap nut|square nut|t-nut|t nut|coupling nut|flange nut|jam nut; Mixed nuts|honey roasted nuts|honey roasted|trail mix nuts|cocktail nuts;
    Doughnut|donut|do-nut; Grape-Nuts|grape nuts|grape nut; Conker|conkers; Sunflower seed (not a nut, but close)|sunflower seed|sunflower seeds|pumpkin seed|pumpkin seeds|pepitas;
    Cacao or coffee bean|cocoa bean|cacao|cocoa|cacao bean|coffee bean"""))],
}
