# Builds progress/index.html for Gil: what is done / in progress / left in the deepening pass.
import json, subprocess, re, html, datetime, sys
D = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('./data.js');const D=window.GILLION_DATA;const o=[];const seen={};for(const p of D.prompts){if(p.m==='r'&&!seen[p.ds]){seen[p.ds]=1;o.push([p.ds,p.q,p.a.length])}}console.log(JSON.stringify(o))"], text=True))
B = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/tmp/data.b158.js');const D=window.GILLION_DATA;const o={};for(const p of D.prompts){if(p.m==='r')o[p.ds]=p.a.length}console.log(JSON.stringify(o))"], text=True))
try: BASE = json.load(open('progress/base.json'))
except Exception:
    BASE = {}
for ds, q, n in D:
    BASE.setdefault(ds, B.get(ds, n))
json.dump(BASE, open('progress/base.json', 'w'))
build = re.search(r'var BUILD = (\d+)', open('index.html').read()).group(1)
now = sys.argv[1] if len(sys.argv) > 1 else ''
doing = sys.argv[2] if len(sys.argv) > 2 else ''
reg = [(ds, q, n, BASE[ds]) for ds, q, n in D if not ds.startswith('d_')]
dly = [(ds, q, n, BASE[ds]) for ds, q, n in D if ds.startswith('d_')]
def grown(r): return r[2] >= r[3] * 1.25 and r[2] - r[3] >= 15
def rows(rs):
    rs = sorted(rs, key=lambda r: -(r[2] - r[3]))
    return ''.join('<tr><td>%s</td><td class="n">%d</td><td class="n">%d</td><td class="n g">+%d</td></tr>' % (html.escape(q), b, n, n - b) for ds, q, n, b in rs)
def sec(title, rs):
    done = [r for r in rs if grown(r)]; rest = [r for r in rs if not grown(r)]
    return ('<h2>%s</h2><p class="sum"><b>%d</b> of %d lists deepened &middot; %s answers now (was %s)</p>'
            '<details open><summary>Deepened (%d)</summary><div class="tw"><table><tr><th>Question</th><th>Before</th><th>Now</th><th>Added</th></tr>%s</table></div></details>'
            '<details><summary>Not deepened yet (%d)</summary><div class="tw"><table><tr><th>Question</th><th>Before</th><th>Now</th><th>Added</th></tr>%s</table></div></details>') % (
            title, len(done), len(rs), format(sum(r[2] for r in rs), ','), format(sum(r[3] for r in rs), ','), len(done), rows(done), len(rest), rows(rest))
page = '''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Gillion deepening progress</title>
<style>:root{color-scheme:light dark}body{font:15px/1.45 system-ui,sans-serif;margin:0;padding:20px;max-width:860px;margin:auto;background:#14141a;color:#ececf1}
h1{font-size:22px;margin:0 0 4px}h2{font-size:17px;margin:26px 0 4px}.meta{color:#9a9aa8;font-size:13px}.now{background:#1f1f29;border-left:3px solid #f5c542;padding:10px 12px;border-radius:6px;margin:14px 0}
.sum{margin:2px 0 8px;color:#c9c9d4}.tw{overflow-x:auto}table{border-collapse:collapse;width:100%%;font-size:13px}th,td{text-align:left;padding:5px 8px;border-bottom:1px solid #2a2a36}th{color:#9a9aa8;font-weight:600}
.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}.g{color:#7ad68a}details{margin:8px 0}summary{cursor:pointer;color:#f5c542;padding:4px 0}ul{margin:6px 0 0 18px;padding:0}</style></head><body>
<h1>Gillion: answer quality and scoring</h1><div class="meta">Live build %s &middot; page updated %s (Eastern)</div>
<div class="now"><b>Working on now:</b> %s<br><b>Scoring hand-checked so far:</b> %s<br><b>Order of work:</b> 1) scoring of every Daily set, day by day &middot; 2) good answers that scored zero &middot; 3) thin Closest lists &middot; 4) the regular rounds. Adding more answers is paused until this is done.</div>
%s%s<p class="meta">"Before" is the size when this pass began (28 Dec). A list counts as deepened once it has grown by at least a quarter and 15 answers.</p></body></html>''' % (
    build, html.escape(now), html.escape(doing), html.escape(sys.argv[3] if len(sys.argv)>3 else ''), sec('Regular Rare lists (the 50 rounds)', reg), sec('Daily Challenge lists (29 Dec to 23 Jan)', dly))
open('progress/index.html', 'w').write(page)
print(len(page), sum(grown(r) for r in reg), len(reg), sum(grown(r) for r in dly), len(dly))
