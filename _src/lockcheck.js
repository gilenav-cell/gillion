// The lock: every day from data.lock on must deal exactly the lock day's rounds.
const fs = require('fs'), vm = require('vm');
function load(f) { const w = {}, ctx = { window: w }; vm.createContext(ctx); vm.runInContext(fs.readFileSync(f, 'utf8'), ctx); vm.runInContext(fs.readFileSync(__dirname + '/engine.js', 'utf8'), ctx); const D = w.GILLION_DATA, E = w.GillionEngine.create(D); return { D, E }; }
const A = load(__dirname + '/data.js'), L = A.D.lock; let bad = 0, n = 0;
for (const m of ['r', 'c']) { const k = A.E.round(m, 1, L).count; for (const day of [L + 1, L + 2, L + 9, L + 400]) for (let r = 1; r <= k; r++) { n++; const x = A.E.round(m, r, L), y = A.E.round(m, r, day); if (x.id !== y.id || x.count !== y.count || x.prompts.map(p => p.q).join('|') !== y.prompts.map(p => p.q).join('|')) bad++; } }
// and how many subjects are still asked in more than one Closest slot
const seen = {}; for (let r = 1; r <= A.E.round('c', 1, L).count; r++) A.E.round('c', r, L).prompts.forEach(p => { (seen[p.ds] = seen[p.ds] || []).push(r); });
const dup = Object.keys(seen).filter(k => seen[k].length > 1);
console.log('lock day', L, '| rounds checked on later days', n, 'different', bad, '| Closest subjects', Object.keys(seen).length, 'asked twice', dup.length, dup.length && dup.length < 12 ? dup.join(' ') : '');
