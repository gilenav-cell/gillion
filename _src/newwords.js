// usage: node newwords.js before.js ds...  : for every answer added since "before", each word of its name is typed alone; prints the ones that land on a DIFFERENT answer
const fs = require('fs'), vm = require('vm');
function load(f) { const w = {}, ctx = { window: w }; vm.createContext(ctx); vm.runInContext(fs.readFileSync(f, 'utf8'), ctx); vm.runInContext(fs.readFileSync(__dirname + '/engine.js', 'utf8'), ctx); const D = w.GILLION_DATA, E = w.GillionEngine.create(D); const byq = {}; D.prompts.forEach(p => { if (!byq[p.ds]) byq[p.ds] = p; }); return { D, E, byq }; }
const [bf, ...lists] = process.argv.slice(2); const B = load(bf), A = load(__dirname + '/data.js');
const STOP = new Set('the of and a an in on at to for de la le el di da del von van st mr mrs dr jr sr ii iii iv'.split(' '));
for (const ds of lists) {
  const old = new Set(B.D.ds[ds].map(e => e.d)), out = [];
  for (const e of A.D.ds[ds]) {
    if (old.has(e.d)) continue;
    const words = e.d.replace(/\(.*?\)/g, ' ').split(/[^A-Za-z0-9'À-ÿ-]+/).filter(w => w.length >= 3 && !STOP.has(w.toLowerCase()));
    for (const w of new Set(words)) { const g = A.E.judge(A.byq[ds], w); if (g.status === 'ok' && g.display !== e.d && !g.display.toLowerCase().split(/[^a-z0-9']+/).includes(w.toLowerCase())) out.push(w + ' (' + e.d + ') → ' + g.display + ' ' + g.pts); }
  }
  if (out.length) console.log('## ' + ds + ': ' + out.join(' | '));
}
