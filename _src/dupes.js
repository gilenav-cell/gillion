const fs = require('fs'), vm = require('vm');
const src = fs.readFileSync('/home/claude/gillion/freeze_check.js', 'utf8').split('\n')[2];
eval(src); // defines load()
const A = load('/home/claude/gillion/data.js');
for (const day of [0, 1, 2]) {
  for (const m of ['c', 'r']) {
    const n = A.E.round(m, 1, day).count, seen = {};
    for (let r = 1; r <= n; r++) A.E.round(m, r, day).prompts.forEach(p => { (seen[p.ds] = seen[p.ds] || []).push(r + ':' + (p.t || '')); });
    const dup = Object.keys(seen).filter(k => seen[k].length > 1);
    console.log('day', day, m, 'rounds', n, 'subjects', Object.keys(seen).length, 'subjects used twice or more', dup.length);
    if (m === 'c' && day === 1) { console.log('  pres:', seen.pres, 'elem:', seen.elem); console.log('  dup subjects:', dup.join(' ')); 
      let clean = []; for (let r = 1; r <= n; r++) { if (A.E.round(m, r, day).prompts.every(p => seen[p.ds].length === 1)) clean.push(r); } console.log('  rounds today with no repeated subject:', clean.join(',')); }
    if (m === 'c' && day === 0) console.log('  pres:', seen.pres, 'elem:', seen.elem);
  }
}
// across days: is a Closest subject asked with the same number two days running?
const d0 = {}, d1 = {}; 
for (let r = 1; r <= 25; r++) A.E.round('c', r, 0).prompts.forEach(p => d0[p.ds + '|' + p.t] = 1);
let same = 0, tot = 0; for (let r = 1; r <= 27; r++) A.E.round('c', r, 1).prompts.forEach(p => { tot++; if (d0[p.ds + '|' + p.t]) same++; });
console.log('today Closest questions identical to one from yesterday:', same, 'of', tot);
