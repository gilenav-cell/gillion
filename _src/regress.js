// usage: node regress.js before.js after.js ds [ds ...]
// For every list named: every old answer, every alias and every single word of them must still land on the same answer (or at least
// not get worse). Prints what changed, so a deepening pass cannot quietly break "roberts" or "stewart".
const fs = require('fs'), vm = require('vm');
function load(f) { const w = {}, ctx = { window: w }; vm.createContext(ctx); vm.runInContext(fs.readFileSync(f, 'utf8'), ctx); vm.runInContext(fs.readFileSync(__dirname + '/engine.js', 'utf8'), ctx); const D = w.GILLION_DATA, E = w.GillionEngine.create(D); const byq = {}; D.prompts.forEach(p => { if (!byq[p.ds]) byq[p.ds] = p; }); return { D, E, byq }; }
const [bf, af, ...lists] = process.argv.slice(2); const B = load(bf), A = load(af); let bad = 0, checked = 0;
for (const ds of lists) {
  const pb = B.byq[ds], pa = A.byq[ds]; if (!pb || !pa) { console.log(ds, 'NO SUCH LIST'); continue; }
  const tries = new Set();
  for (const e of B.D.ds[ds]) { const keys = [e.d].concat(e.k || e.a || []); for (const k of keys) { const s = String(k); tries.add(s); s.split(/[^A-Za-z0-9']+/).forEach(w => { if (w.length >= 2) tries.add(w); }); } }
  for (const t of tries) {
    const x = B.E.judge(pb, t), y = A.E.judge(pa, t); checked++;
    if (x.status === 'ok' && (y.status !== 'ok' || y.display !== x.display)) { bad++; console.log(ds, JSON.stringify(t), ':', x.display, '=>', y.status === 'ok' ? y.display : y.status); }
  }
}
console.log('checked', checked, 'changed', bad);
