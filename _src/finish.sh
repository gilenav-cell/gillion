#!/bin/bash
# ./finish.sh deepen_NN.py : build -> bump BUILD by one -> sizes/fragment scan -> alias audit for the batch lists -> old-lines check. Then ./shipit.sh "msg"
cd /home/claude/gillion; python3 build_data.py 2>&1 | grep -i "error\|Traceback\|assert" | head -5
B=$(grep -o "var BUILD = [0-9]*" index.html | grep -o "[0-9]*"); N=$((B+1)); L=$(grep -o '?v=[0-9]*"' /home/claude/gillion-site/index.html | head -1 | grep -o "[0-9]*")
if [ "$B" = "$L" ]; then sed -i "s/var BUILD = $B,/var BUILD = $N,/; s/?v=$B\"/?v=$N\"/g" index.html; echo "{\"v\": $N}" > version.json; echo "BUILD $B -> $N"; else echo "BUILD already $B (live $L)"; fi
node -e "
global.window={};require('/tmp/data.before.js');const B=window.GILLION_DATA;const bs={};for(const p of B.prompts)if(p.m==='r')bs[p.ds]=p.a.length;delete require.cache[require.resolve('/tmp/data.before.js')];global.window={};require('./data.js');const D=window.GILLION_DATA;const out=[];const bad=[];for(const p of D.prompts)if(p.m==='r'&&bs[p.ds]!==p.a.length){out.push(p.ds+' '+bs[p.ds]+'->'+p.a.length);for(const e of D.ds[p.ds])if(/ is skipped| is not one|is listed| twice is| thrice|four times|fuck|\\bshit|porn|bitch/i.test(e.d+'|'+e.k.join('|')))bad.push(p.ds+':'+e.d)}console.log(out.join(', '));console.log('bad',JSON.stringify(bad))"
python3 aliasaudit.py > /tmp/audit_now.txt; python3 - "$1" <<'PY'
import sys,re
g={}; exec(open(sys.argv[1]).read(),g); ds=set(g['SPEC'])
for l in open('/tmp/audit_now.txt'):
    if l.split(' ')[0] in ds: print('AUDIT', l.strip()[:1800])
PY
node oldlines.js | tail -2
