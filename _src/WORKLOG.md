# Gillion work log (read this first when picking the work back up)

Site: https://gilenav-cell.github.io/gillion/  ·  repo clone: /home/claude/gillion-site (push = deploy)  ·  work dir: /home/claude/gillion
Never touch /home/claude/savta except nothing (its gillion folder only forwards to the new address).

## Standing instructions from Gil (26 Dec, he is playing with family all day)
- "Just keep building more subjects and questions all day and deepening the existing datasets so I don't have to keep asking."
- "Drop more rounds as they're built because we are actively playing."  -> deploy each chunk as soon as it passes; tell him with SendUserMessage.
- "Go deeper on the existing round datasets simultaneously and refine the scoring deeper too."
- "Let me know when you have 50 unique rare and closest, no overlaps."  -> milestone: 50 Rare rounds and 50 Closest rounds, every subject used once.
- No dollar amounts, points only. No subject twice. Quality over quantity. Progress notes in chat (he cannot see task lists).

## Where things stand (build 16, live)
- Rare: 27 rounds open today, 216 subjects, all unique. 13-step points scale (TIERS in build_data.py).
- Closest: rounds 1-6 unique, 7-12 repeat earlier subjects with new numbers (labelled on the home screen), 13 unique. 7 unique rounds = 56 subjects.
- Everything written is open on 26 Dec (SIZES = whole lane length). New rows appended to a lane appear as new rounds at the end.
- 27 Dec 4am ET: with one block per mode the whole bank comes back reshuffled (Closest with its next target number). Asked Gil whether
  to switch to "advance only when rounds are played" (no answer yet). Do not change this without his yes.
- Open question from Gil: custom domain. gillion.io is taken; gillion.app / .games / .fun were unregistered. He has to buy it; I connect it.

## How to add a chunk
Rare (one round = 8 new lists, one per lane, in lane order: characters, food, places, people, sports/games, titles, brands, everyday):
1. New file extra_topicsNN.py with simple('name', """most obvious first ... rarest last""", ['Question'], CAT). Add its exec to build_data.py
   inside the tidy-up block (before `simple = _simple_raw`).
2. Append the question text to the END of each lane in RARE_LANES (extra_topics5.py). Never reorder or edit earlier rows.
Closest (one round = 8 new subjects: geography, sports, what-year, science, pop culture, dates/life, everyday numbers, mixed):
1. New file with numlist(...) + closest(...) (see extra_topics12.py). exec it in build_data.py after extra_topics12.py.
2. Append a row of 8 fam('question prefix') to _NEWC in extra_topics5.py.
Then: python3 build_data.py && node test_engine2.js   (must say failures 0)
      python3 smoke.py c <round>  /  python3 smoke.py r <round>   (plays that round locally)
      bump BUILD in index.html, ?v= on the three script tags, version.json (same number)
      ./deploy.sh "message"   (waits until live), then tell Gil the new round numbers.
Full suites when the engine or page changes: GDAYS=0 python3 test_all.py ; python3 test_room.py ; python3 test_day.py

## Material in hand
Unused Closest subjects already written: Star Wars film year (swfilm), Disney animated movie year (disney), Harry Potter book year (hpbook),
World Series winner year (mlb). ('money' = people on US money overlaps the coins-and-bills subject: do not count as unique.)
Closest ideas not written yet: NHL team Stanley Cup count; Heisman winner by year; hit song by year; classic album by year; generations by
first birth year; Oscar acting wins; sports ball diameter; golf club loft; things sold in standard packs; inventions by year (overlaps events).
Unused Rare lists already written: nhl, norse, dog, zoo, subject, organ, clothing, streaming, czodiac, sins, olysport, sec, bigten, ivy, instr.
(mlb is reserved for Closest. disney is reserved for Closest.)
Rare ideas not written yet: fairy tales, world leaders, NBA legends, race car drivers, Disney Channel stars, R&B singers, adult cartoons,
Italian dishes (not pasta shapes), Indian dishes, salad and dressings, breakfast pastry/donuts, kinds of fish to eat, pies, cake flavours,
tea, cheeses already used, cities in the UK, cities in Florida, mountain ranges, wonders, museums, universities, appliance/tool brands,
cruise lines, energy drinks and bottled water, cookies-and-crackers brands, emoji, hobbies, jobs, fabrics, musical instruments (clashes with
the string-instrument Closest subject), yoga poses, lawn games, summer Olympic sports (twin of winter), MLB/NHL teams (twins of NBA teams).

## Deepening existing lists
Add valid answers people would plausibly type, in fame position (not just at the end), plus rarer ones at the tail. Smallest lists first.
Use an EXTEND step in the build if needed; never remove or rename an entry mid-day (scores already given).
