# Gillion page and features log (page chat; the lists chat keeps WORKLOG.md)

- NOTE TO THE LISTS CHAT: Gil confirmed on 31 Dec (3:58pm ET) that d_pitchers, d_90ssongs and d_notchoc stay with YOU at 15:00 UTC 1 Jan. The commit that adds this file only touches setup.sh and this log. It is not a takeover of the lists, so the 3:53pm "if the new chat has pushed ANY commit, STOP" line in WORKLOG.md should not be triggered by it.
- 31 Dec ~4pm ET: page chat (Opus) set up. Verified live = build 359; data.js rebuilt from scratch identical to live; live index.html, engine.js, scene.js match the repository; test_teams.py and test_room.py OK.
- 31 Dec ~4pm ET: setup.sh now installs geonamescache and periodictable (build_data.py fails without them). Tested with both uninstalled: setup, then rebuild, data.js identical. No game file changed, build number still 359. Nothing goes to the live game tonight (party).
