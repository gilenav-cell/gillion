# Gillion

A party trivia game for phones. Everyone opens the same link, joins a room, and plays the same rounds.

Play: https://playgillion.com

- `index.html`, `engine.js`, `scene.js`, `data.js`, `mqtt.min.js` are the game.
- `_src/` holds the scripts that build `data.js` and the tests. See `_src/README.md`.
- Picking this project up in a new session? Read `_src/HANDOFF.md` and run `_src/setup.sh`.
- Branch `pvdata` holds the popularity data used to rank Rare answers (restored by `_src/setup.sh pv`).
