#!/bin/bash
# after pvrank --write + build_data: answers and alias ownership of every metric-ranked list must equal build 248 (pre-ranking). Prints "alias differences 0" when clean.
cd /home/claude/gillion; [ -s /tmp/data.b248.js ] || git -C /home/claude/gillion-site show 5e1345f:data.js > /tmp/data.b248.js
node -e "global.window={};require('/tmp/data.b248.js');const D=window.GILLION_DATA;const fs=require('fs');const o={};for(const f of fs.readdirSync('metrics')){const ds=f.replace('.json','');if(D.ds[ds])o[ds]=D.ds[ds].map(e=>[e.d,e.k])}fs.writeFileSync('/tmp/b248ds.json',JSON.stringify(o))"
node aliascmp.js | cut -c1-260 | tee /tmp/aliaschk.out; grep -q "alias differences 0" /tmp/aliaschk.out
