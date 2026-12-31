# Gillion handoff (written 31 Dec 2026, live build 359)

Gillion is Gil's phone party trivia game at https://playgillion.com (GitHub Pages, repository `gilenav-cell/gillion`, branch `main`; the top level of the repository IS the live site, so every push to `main` deploys). This note is everything a new session needs. The full history is in `_src/WORKLOG.md` (long; read the last 60 lines first).

## 1. Get set up (5 minutes)

1. Attach the repository `gilenav-cell/gillion` with push access and clone it in full (not a shallow clone; the checks read old builds from git history) to `/home/claude/gillion-site` (the tools use that exact path; if the clone lands elsewhere, `setup.sh` symlinks it).
2. Run `bash /home/claude/gillion-site/_src/setup.sh`. It copies `_src` plus the site files into the working folder `/home/claude/gillion`, installs the test dependencies, and recreates the old-build snapshots in `/tmp` that the checks compare against.
3. Only if you are going to add or re-rank Rare answers: `bash /home/claude/gillion-site/_src/setup.sh pv`. That restores the popularity data into `/home/claude/pv` from the `pvdata` branch (about 3 minutes, needs about 2 GB of disk).
4. Check: `cd /home/claude/gillion && python3 build_data.py && python3 test_teams.py && python3 test_room.py`.

`/tmp` snapshots disappear between sessions; rerun `setup.sh` (it is safe to repeat) or the lines in it that start with `git -C`.

## 1b. Two chats share this repository (Gil's decision, 31 Dec)

The original chat keeps working on the QUESTION LISTS. A new chat set up with `setup.sh` owns THE PAGE AND FEATURES. The file `ROLE` in the working folder says which one you are (`page` after `setup.sh`; never committed).

- **Lists chat owns:** `extra_topics*.py`, `build_data.py`, `deepen*.py`, `metrics/`, `deep/`, `pv_hints.json`, `pv_overrides.json`, `daily_curated.json`, the `rounds_*.json` files, the ranking tools (`pvrank.py`, `addans.py` and friends) and `WORKLOG.md`.
- **Page chat owns:** `index.html`, `engine.js`, `scene.js`, the tests, the build and ship scripts, everything else, and its own log `WORKLOG_page.md` (create it; do not write in `WORKLOG.md`).
- **Do not edit a file the other chat owns.** If you need a change there, tell Gil and he will pass it on. `syncin.py` overwrites your copy of the other chat's files with the repository's version, so such edits would be lost anyway.
- `python3 syncin.py` pulls the repository and takes in the other chat's files. Run it before you start any piece of work. `ship.sh` runs it automatically, and it keeps the build number from ever going backwards.
- If a ship prints `PUSH REJECTED`, the other chat shipped a moment earlier; nothing was deployed, just run `./ship.sh` again.
- Read the other chat's log when you start a session (`WORKLOG.md` for lists, `WORKLOG_page.md` for the page).

## 2. How to change and ship

- Work in `/home/claude/gillion`. The page is `index.html` (all UI and room logic), `engine.js` (judging and scoring), `scene.js` (the character art), `data.js` (generated; never edit by hand).
- Question data: `python3 build_data.py` builds `data.js` from `extra_topics*.py` (Daily-only `d_` lists are in `extra_topics84.py`). Lines are `Answer|alias|alias`. For Rare questions the points come from the POSITION in the list.
- Ship: `./ship.sh "Build NNN: what changed"`. It rebuilds, bumps the build number, runs every check and deploys only if they pass, then waits until the live site serves the new build. A good run prints `missing old lines 0 | all lists total N`, `daily identical 20/20`, `rounds checked on later days 400 different 0`, an `AssertionError: {'Name a ...'}` line (expected, harmless), and `live: build NNN`.
- `deploy.sh` (called by ship) copies the whole working folder (minus images and generated files) into `_src` on every ship, so new tools and tests travel with the repository automatically.
- Page tests (headless Chrome against a local relay, `broker.js`): `test_teams.py` (5 phones, 2 rounds), `test_room.py`, `test_home.py`, `test_jump.py`, `test_day.py`, `test_daily.py`, `test_alltime.py`. `test_all.py` is stale (predates locked rounds) and `test_kb.py` is slow; ignore failures there unless you touched the keyboard layout.
- Judge an answer from the shell: `node -e "global.window={};require('./data.js');const D=window.GILLION_DATA,E=require('./engine.js').create(D);const p=D.prompts.find(p=>p.ds==='d_80ssongs');console.log(E.judge(p,'take on me'))"`.

## 3. Adding and ranking Rare answers (needs step 3 above)

- Draft new answers into `deep/<list>.txt` (real answers only), then `python3 addans.py <list> deep/<list>.txt`. Never run addans twice without rebuilding `data.js` in between.
- Rank: `python3 pvrank.py <list> --blend --write` plus the options that list was ranked with before (see `pv_hints.json`, `pv_overrides.json` and the WORKLOG line for that list). People lists: `./peoplebatch.sh <list>` (= `--hints zzznone --maxname --share --blend --write`). Songs: `python3 deep/songverify.py deep/<list>.txt` first, then `--hints song`. First-name lists: `--kind name`.
- The metric is the median monthly English Wikipedia page views (`/home/claude/pv/enwiki_med.tsv`, May/Aug/Nov 2026). BLEND = half measured rank, half the hand-ranked position from build 248; answers newer than build 248 get hand position 0.8.
- After ranking, always look for wrong-page matches (a namesake person, a remake, a film instead of a song) and fix with `--fix "Answer=Wiki_Title;..."` (`=ZZZNONE` for no page). Check that no two answers share a page.
- `metrics/<list>.json` records the page and value used for every answer.
- To refresh the popularity data with newer months: `/home/claude/pv/extract.py` (in the `pvdata` branch) reads a monthly dump from `https://dumps.wikimedia.org/other/pageview_complete/monthly/`; the Wikipedia API itself is rate-limited from the sandbox, do not use it.

## 4. Gil's standing rules (all still in force)

Game
- 8 questions per regular round; two modes, Rare (any valid answer scores, rarer = more) and Closest (target number). No double points on the last question. Points only, no dollar amounts.
- Be generous with spelling. An example shown in a question must not earn points.
- Everyone in a room plays the same questions for a round. One subject, one question, ever, in regular rounds. 50 Rare and 50 Closest rounds exist; never move an existing round (append only) and never change a question's text or the number shown in an existing round.
- Do not significantly change the home screen. The wordmark must not read "Gil Lion".
- Quality over speed: "I'd rather wait than have bad quality." Every Rare answer needs an objective metric behind its score.
- Play it yourself repeatedly before shipping anything.
- Family-friendly answers only (ship.sh enforces a word check; three long-live answers are whitelisted there).
- Never remove an answer that was live at build 248. Answers added since may be removed or merged if wrong or duplicated.
- Never use Gil's surname, address or other personal details in game content.

Daily Challenge
- 5 Rare + 5 Closest per day; day 0 is 26 Dec 2026 and a day runs 05:00 UTC to 05:00 UTC. Curated through day 32 (27 Jan); after that it falls back to an automatic draw (open item).
- Never change the 26 Dec or 27 Dec Daily questions or their scoring. Frozen lists (never deepen, rescore or reorder): Rare `oscaractor salad sleuth wrestlemove warmovie milbase casino instr fabric telecom`; Closest `celebheight cooktime rings lifespan timeofday vehlen oscarwins volts deep screensize`. Never touch a `c` row of `daily_curated.json`.
- Never touch the lists of the day that is live. Check with: `node -e "global.window={};require('./data.js');const D=window.GILLION_DATA;const d=Math.floor((Date.now()-Date.parse(D.epoch+'T05:00:00Z'))/864e5);console.log(d,D.daily.r[d].map(i=>D.prompts[i].ds))"`.
- All-time Daily leaderboard is keyed by exact player name. Leave no test data on the real boards.

Working with Gil
- If he asks a question, answer it before doing anything else.
- Keep replies short. During long background work, report once at the end unless something breaks. Give a time estimate up front for long builds.
- He approved a public site and a free public relay (MQTT). Do not add anything that sends more than names, scores and matched answers without asking.
- Never ask for or type a password. Sign-ins go through the sign-in card only.
- In the separate `savta` repository only its `gillion` folder (a forwarding page) may ever be touched.
- "You create the repository, don't ask me again."

Not to build yet
- Shuffle button (Gil: later).
- Recording unrecognised typed answers on the public relay (asked twice, no answer yet).

## 5. Where things stand

- Live: build 359. 177,160 answers across all lists. The deepening pass is done except three Daily lists that were live on 31 Dec and are free from 05:00 UTC 1 Jan: `d_pitchers`, `d_90ssongs`, `d_notchoc`.
- Teams (builds 358-359, `index.html` only): inside a room each phone picks Red, Blue, Green or Gold (no host). Each finished round remembers the team it was played for. Per round, team score = total of its players' scores, or the average when teams have a different number of scores that round; top team gets 1 point (ties: a point each; needs two teams with a score). Shown above the round board on the results screen and on the Teams button. Tested on a local relay only, not on the public brokers with real phones.
- Rooms use retained MQTT messages on `wss://broker.emqx.io:8084/mqtt` and `wss://broker.hivemq.com:8884/mqtt`, topics `gillion/v1/<ROOM>/...`; Daily boards use `gillion/v1/daily/<day>/...`.
- Progress page: artifact `2d3989d6-7aa3-4097-9f9e-9eb3e72b7710` ("Gillion quality and scoring progress"), generated by `progress.py`. It belongs to the old session; a new session can make its own or drop it.
- The old session has one scheduled wake-up (1 Jan 15:00 UTC) to deepen the three lists above. If you take the work over, tell Gil so that chat can be left alone, and do the three lists yourself.

## 6. Open questions for Gil

1. Record unrecognised typed answers so real ones can be added? (not built)
2. Keep the half-measured, half-hand-ranked blend for Rare scoring, or go pure measurement?
3. Daily after 27 Jan: curate more days or accept the automatic draw? Daily-only Rare questions for 24-27 Jan are paused.
4. Smaller items: the "Fifty Shades" row; 56 Closest questions with fewer than two answers at 90+; 2026 World Cup winner for `wcwin`; far-answer scoring keep or revert; what "top 3" on the Daily results should mean; home-screen spacing; the "Sunshine State" example; whether the favicon shows on his phone; `d_nfldefense` alias "josh allen"; Dave Grohl now counts as a guitarist; The Prodigy and Portishead remain on the UK bands list.
