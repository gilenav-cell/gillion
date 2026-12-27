// usage: node freeze_check.js before.js : the 26 Dec and 27 Dec Daily Challenge sets must be identical (questions, answers, points), and every existing round slot must hold the same question
const fs = require('fs'), vm = require('vm');
function load(f) { const w = {}, ctx = { window: w }; vm.createContext(ctx); vm.runInContext(fs.readFileSync(f, 'utf8'), ctx); vm.runInContext(fs.readFileSync(__dirname + '/engine.js', 'utf8'), ctx); const D = w.GILLION_DATA, E = w.GillionEngine.create(D); return { D, E }; }
const B = load(process.argv[2]), A = load(__dirname + '/data.js'); let same = 0, tot = 0, slots = 0, slotSame = 0;
function sig(X, p) { return JSON.stringify([p.q, p.m, p.t || '', p.a.map(a => [X.D.ds[p.ds][a[0]].d, a[1], a[2] || ''])]); }
for (const day of [0, 1]) for (const m of ['r', 'c']) { const x = B.E.daily(m, day).prompts, y = A.E.daily(m, day).prompts; x.forEach((p, i) => { tot++; if (y[i] && sig(B, p) === sig(A, y[i])) same++; else console.log('DAILY CHANGED', day, m, i, p.q); }); }
for (const m of ['r', 'c']) { const n = B.E.round(m, 1, 0).count; for (const day of [0, 1, 2]) for (let r = 1; r <= B.E.round(m, 1, day).count; r++) { const x = B.E.round(m, r, day).prompts, y = A.E.round(m, r, day).prompts; x.forEach((p, i) => { slots++; if (y[i] && y[i].q === p.q) slotSame++; else console.log('SLOT CHANGED', m, day, r, i, p.q, '=>', y[i] && y[i].q); }); } }
console.log('daily identical', same + '/' + tot, '| round slots with the same question', slotSame + '/' + slots, '| rounds now', A.E.round('r', 1, 0).count, A.E.round('c', 1, 0).count);
