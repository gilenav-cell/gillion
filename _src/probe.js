// usage: node probe.js file.json   {ds: "word, word, ..."}: prints, per list, what each typed word is accepted as (and the before answer when it differs)
const fs = require('fs'), vm = require('vm');
function load(f) { const w = {}, ctx = { window: w }; vm.createContext(ctx); vm.runInContext(fs.readFileSync(f, 'utf8'), ctx); vm.runInContext(fs.readFileSync(__dirname + '/engine.js', 'utf8'), ctx); const D = w.GILLION_DATA, E = w.GillionEngine.create(D); const byq = {}; D.prompts.forEach(p => { if (!byq[p.ds]) byq[p.ds] = p; }); return { D, E, byq }; }
const A = load(__dirname + '/data.js'), B = fs.existsSync('/tmp/data.before.js') ? load('/tmp/data.before.js') : null;
const P = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
for (const ds in P) {
  const out = [], no = [];
  for (const t of P[ds].split(',').map(s => s.trim()).filter(Boolean)) {
    const g = A.E.judge(A.byq[ds], t), b = B && B.byq[ds] ? B.E.judge(B.byq[ds], t) : null;
    const was = b && b.status === 'ok' ? b.display : '';
    if (g.status === 'ok') out.push(t + ' → ' + g.display + ' ' + g.pts + (was && was !== g.display ? ' [was ' + was + ']' : (was ? '' : ' [NEW]')));
    else no.push(t + (g.status === 'invalid' ? '(turned down)' : '') + (was ? ' [WAS ' + was + ']' : ''));
  }
  console.log('## ' + ds + '\n  OK: ' + out.join(' | ') + '\n  no: ' + no.join(', '));
}
