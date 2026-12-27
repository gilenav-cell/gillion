// usage: node alias_if_unknown.js cand.json out.py : {ds: {display: [alias...]}} -> writes FIX with only the aliases that are not accepted today (so no key can clash)
const fs = require('fs'), vm = require('vm'); const w = {}, ctx = { window: w }; vm.createContext(ctx);
vm.runInContext(fs.readFileSync(__dirname + '/data.js', 'utf8'), ctx); vm.runInContext(fs.readFileSync(__dirname + '/engine.js', 'utf8'), ctx);
const D = w.GILLION_DATA, E = w.GillionEngine.create(D); const byq = {}; D.prompts.forEach(p => { if (!byq[p.ds]) byq[p.ds] = p; });
const C = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')), out = {}; let kept = 0, drop = [];
for (const ds in C) for (const d in C[ds]) for (const a of C[ds][d]) { const g = E.judge(byq[ds], a); if (g.status === 'ok' && g.display === d) continue; if (g.status === 'ok' && g.pts <= 100 && E.judge(byq[ds], a).display !== d && D.ds[ds].some(e => (e.k || []).includes(a.toLowerCase()))) { drop.push(a + '=' + g.display); continue; } ((out[ds] = out[ds] || {})[d] = out[ds][d] || []).push('+' + a); kept++; }
fs.writeFileSync(process.argv[3], 'FIX = ' + JSON.stringify(out, null, 1) + '\n'); console.log('aliases to add', kept, '| exact key already taken:', drop.join(', '));
