// Checks every question in the bank, then deals 120 days of rounds and checks the daily rules.
const fs = require('fs');
global.window = {};
eval(fs.readFileSync('data.js', 'utf8').replace('window.GILLION_DATA', 'global.DATA'));
const G = require('./engine.js');
const D = global.DATA, E = G.create(D);
let checks = 0, fails = [];
const ok = (c, msg) => { checks++; if (!c) fails.push(msg); };
const typo = s => { if (s.length < 6) return s; const i = 2 + (s.length * 7) % (s.length - 3); const k = s.length % 3;
  return k === 0 ? s.slice(0, i) + s.slice(i + 1) : k === 1 ? s.slice(0, i) + s[i] + s.slice(i) : s.slice(0, i) + s[i + 1] + s[i] + s.slice(i + 2); };
const seen = new Set(), dsOwner = {};
// An encore slot asks an earlier subject of its lane again, starting from a different question.
function isEncore(m, lane, slot, si) {
  const e = (D.encore || {})[m]; if (!e || si < e[0] || si >= e[1]) return false;
  const base = lane.slice(0, e[0]).find(b => b.length === slot.length && b.every(x => slot.includes(x)));
  if (!base) return false;
  ok(slot.length >= 2 && slot.every((x, i) => x !== base[i]), 'encore slot can ask the same question as its subject on the same day');
  return true;
}
for (const m of ['r', 'c']) {
  ok(D.lanes[m].length === 8, m + ' lanes');
  D.lanes[m].forEach((lane, li) => lane.forEach((slot, si) => (isEncore(m, lane, slot, si) ? [] : slot).forEach(pi => {
    ok(!seen.has(pi), 'question in two slots: ' + D.prompts[pi].q); seen.add(pi);
    const p = D.prompts[pi], tag = m + li + ':' + si;
    ok(!dsOwner[p.ds] || dsOwner[p.ds] === tag, 'answer list in two slots: ' + p.ds); dsOwner[p.ds] = tag;
    checkPrompt(p, m);
  })));
}
function checkPrompt(p, m) {
    const ents = D.ds[p.ds];
    ok(p.m === m, 'wrong mode ' + p.q);
    ok(p.a.some(a => a[1] === 100), 'no 100-pt answer: ' + p.q);
    ok(p.a.every(a => a[1] >= 5 && a[1] <= 100), 'points out of range: ' + p.q);
    ok(p.a.length >= 6, 'fewer than 6 answers: ' + p.q);
    ok(E.best(p).length > 0, 'no best answer: ' + p.q);
    const valid = new Map(p.a.map(a => [a[0], a]));
    p.a.forEach(a => {
      const e = ents[a[0]];
      [e.d, e.d.toUpperCase(), '  ' + e.d.toLowerCase() + ' '].forEach(txt => {
        const j = E.judge(p, txt);
        ok(j.status === 'ok' && j.ei === a[0] && j.pts === a[1], `display "${txt}" -> ${JSON.stringify(j)} for ${p.q}`);
      });
      e.k.forEach(k => { const j = E.judge(p, k); ok(j.status === 'ok' && (j.ei === a[0] || valid.has(j.ei)), `alias "${k}" of ${e.d} -> ${j.status} ${j.display || ''} for ${p.q}`); });
      const t = typo(e.d), j = E.judge(p, t);
      if (j.status === 'ok' && j.ei !== a[0]) ok(valid.has(j.ei), `typo "${t}" matched non-answer in ${p.q}`);
    });
    ['', '   ', 'zzzzqqq', 'asdfghjkl', '<b>x</b>', 'the'].forEach(txt => ok(E.judge(p, txt).status !== 'ok', `junk "${txt}" scored on ${p.q}`));
}
// the Daily Challenge: 5 + 5 questions a day, five different subjects per mode, nothing repeated the next day,
// and a day made of brand-new questions shares no subject with the regular rounds
const inBank = new Set(Object.keys(dsOwner)), freshSeen = new Set();
ok(D.daily && D.daily.r.length === D.daily.c.length && D.daily.r.length >= 60, 'daily schedule missing or short');
for (const m of ['r', 'c']) {
  let prev = new Set();
  D.daily[m].forEach((row, d) => {
    const got = E.daily(m, d);
    ok(row.length === 5 && got.prompts.length === 5 && got.prompts.every((p, i) => p === D.prompts[row[i]]), `daily ${m} day ${d} is not 5 questions`);
    const subj = new Set(row.map(pi => D.prompts[pi].ds));
    ok(subj.size === 5, `daily ${m} day ${d} repeats a subject`);
    ok(![...subj].some(s => prev.has(s)), `daily ${m} day ${d} repeats a subject from the day before`);
    prev = subj;
    row.forEach(pi => { if (!seen.has(pi)) { seen.add(pi); checkPrompt(D.prompts[pi], m); } });
    if (d === 0) row.forEach(pi => ok(!inBank.has(D.prompts[pi].ds), 'day 0 challenge question is also in a regular round: ' + D.prompts[pi].q));
  });
  ok(E.daily(m, D.daily[m].length + 3).prompts[0] === D.prompts[D.daily[m][3][0]], 'daily schedule does not wrap');
}
ok(seen.size === D.prompts.length, 'unused prompts in data: ' + (D.prompts.length - seen.size));
// the daily deck
const E2 = G.create(D);
const blockSizes = m => { const n = D.lanes[m][0].length, out = []; let at = 0; while (at < n) { const z = Math.min(((D.sizes || {})[m] || [])[out.length] || D.perDay[m], n - at); out.push(z); at += z; } return out; };
const warnings = [];
for (const m of ['r', 'c']) {
  const sizes = blockSizes(m), B = sizes.length, N = D.lanes[m][0].length;
  ok(sizes.reduce((a, b) => a + b, 0) === N, 'block sizes do not cover the lanes');
  if (B < 2) warnings.push(`${m === 'r' ? 'Rare' : 'Closest'} has one block: the same subjects come back the next day until another block is added`);
  let prevDay = new Set(), lastDay = {}, usedInCycle = new Set();
  for (let day = 0; day < 120; day++) {
    const todaySlots = new Set(), todayQ = new Set(), K = E.round(m, 1, day).count;
    ok(sizes.indexOf(K) >= 0, 'round count is not a block size');
    for (let n = 1; n <= K; n++) {
      const r = E.round(m, n, day), r2 = E2.round(m, n, day);
      ok(r.prompts.length === 8 && r.count === K && r.id === (typeof D.lock === 'number' && day > D.lock ? D.lock : day) * 100 + n, 'round shape');   // once locked, a round keeps its id
      ok(JSON.stringify(r.prompts.map(p => p.q)) === JSON.stringify(r2.prompts.map(p => p.q)), 'two phones disagree on day ' + day);
      ok(r.prompts.reduce((s, p) => s + Math.max(...p.a.map(a => a[1])), 0) === 800, 'max is not 800');
      ok(new Set(r.slots.map(s => s.split(':')[0])).size === 8, 'a lane appears twice in a round');
      ok(new Set(r.prompts.map(p => p.ds)).size === 8, 'an answer list appears twice in a round');
      r.slots.forEach(s => {
        ok(!todaySlots.has(s), `subject twice in one day (${m} day ${day})`); todaySlots.add(s);
        if (B >= 2) ok(!prevDay.has(s), `subject on consecutive days (${m} day ${day})`);
        if (lastDay[s] !== undefined && lastDay[s] !== day) ok(day - lastDay[s] >= B, `subject back after ${day - lastDay[s]} days, want ${B} (${m} day ${day})`);
      });
      r.prompts.forEach(p => { ok(!todayQ.has(p.q), 'question twice in a day'); todayQ.add(p.q); });
    }
    todaySlots.forEach(s => { lastDay[s] = day; usedInCycle.add(s); });
    if ((day + 1) % B === 0) { ok(usedInCycle.size === 8 * N, 'a turn of the blocks did not use every subject once'); usedInCycle = new Set(); }
    prevDay = todaySlots;
  }
  ok(E.round(m, 0, 0).prompts.length === 8 && E.round(m, 99, 0).prompts.length === 8 && E.round(m, 1, -5).prompts.length === 8, 'out-of-range lookups are safe');
  // a slot with several questions must ask a different one when it comes back
  const first = E.round(m, 1, 0), again = E.round(m, 1, B);
  ok(first.cycle === 0 && again.cycle === 1, 'cycle counter');
}
// growing the bank later: a block that joins on day 5 plays that day, changes nothing before it, and nothing repeats on consecutive days
{
  const m = 'r', K = D.perDay[m], blocks = blockSizes(m).length;
  if (blocks >= 3 && !(D.sizes || {})[m]) {
    const small = Object.assign({}, D, { lanes: { r: D.lanes.r.map(l => l.slice(0, (blocks - 1) * K)), c: D.lanes.c } });
    const late = Object.assign({}, D, { born: { r: Array.from({ length: blocks }, (_, b) => (b === blocks - 1 ? blocks + 2 : b)) } });
    const Es = G.create(small), El = G.create(late), debut = blocks + 2;
    let prev = new Set();
    for (let day = 0; day < 40; day++) {
      const today = new Set();
      for (let n = 1; n <= K; n++) {
        const r = El.round(m, n, day);
        if (day < debut) ok(JSON.stringify(r.prompts.map(p => p.q)) === JSON.stringify(Es.round(m, n, day).prompts.map(p => p.q)), 'a later block changed day ' + day);
        if (day === debut) ok(r.block === blocks - 1 && r.cycle === 0, 'new block did not play on its first day');
        r.slots.forEach(s => { ok(!prev.has(s), 'subject on consecutive days after the bank grew (day ' + day + ')'); today.add(s); });
      }
      prev = today;
    }
  }
}
// day 0 is dealt exactly as written
['r', 'c'].forEach(m => { for (let n = 1; n <= E.round(m, 1, 0).count; n++) { const want = D.lanes[m].map(l => D.prompts[l[n - 1][0]].q).sort(), got = E.round(m, n, 0).prompts.map(p => p.q).sort(); ok(JSON.stringify(want) === JSON.stringify(got), 'day 0 round ' + n); } });
// spelling leniency a player would notice
const find = q => D.prompts.find(p => p.q.startsWith(q));
[['Name a rapper', 'eminnem', 'Eminem'], ['Name a rapper', 'kendrik lamar', 'Kendrick Lamar'], ['Name a river', 'missisipi', 'Mississippi'], ['Name a cocktail', 'margerita', 'Margarita'],
 ['Name a cocktail', 'old fashion', 'Old Fashioned'], ['Name one of the original 151', 'charzard', 'Charizard'], ['Name one of the original 151', 'pickachu', 'Pikachu'],
 ['Name a character from Game of Thrones', 'danaerys', 'Daenerys'], ['Name a character from Game of Thrones', 'tirion', 'Tyrion'], ['Name a famous composer', 'tchaikovski', 'Tchaikovsky'],
 ['Name a famous painter', 'picaso', 'Pablo Picasso'], ['Name a famous painter', 'van goh', 'Vincent van Gogh'], ['Name a font', 'helvetika', 'Helvetica'], ['Name a kind of cookie', 'snickerdoodel', 'Snickerdoodle'],
 ['Name a Mexican food', 'quesedilla', 'Quesadilla'], ['Name a Mexican food', 'guacamoli', 'Guacamole'], ['Name a brand of chips', 'dorritos', 'Doritos'], ['Name a grocery store', 'trader joes', "Trader Joe's"],
 ['Name a famous tennis player', 'djokavic', 'Novak Djokovic'], ['Name a famous scientist', 'einstien', 'Albert Einstein'], ['Name a martial art', 'jujitsu', 'Jiu-Jitsu'], ['Name a martial art', 'tai kwon do', 'Taekwondo'],
 ['Name a Broadway musical', 'les miserable', 'Les Miserables'], ['Name a song by the Beatles', 'elenor rigby', 'Eleanor Rigby'], ['Name a brand of beer', 'yeungling', 'Yuengling'],
 ['Name a luxury', 'louis vitton', 'Louis Vuitton'], ['Name a character from the Shrek', 'lord farquad', 'Lord Farquaad'], ['Name a ski resort', 'brekenridge', 'Breckenridge'],
 ['Name a word that stands', 'fortnite', 'Fortnight'], ['Name a kind of alcohol', 'jaeger', 'Jagermeister'], ['Name a famous movie with a running', 'oppenhiemer', 'Oppenheimer'],
 ['Name a pepper or hot sauce', 'jalepeno', 'Jalapeno'], ['Name a pepper or hot sauce', 'siracha', 'Sriracha'], ['Name a video game console', 'playstation 2', 'PlayStation 2'],
 ['Name a famous event in history', 'titanic', 'Titanic sinks'], ['Name a famous event in history', 'moon landing', 'Moon landing'], ['Name something with a well-known temperature', 'body temp', 'Normal body temperature'],
 ['Name something in American government', 'amendments', 'Amendments to the Constitution'], ['Name a scoring play', 'grand slam', 'Grand slam'], ['Name a drink container', 'big gulp', 'Big Gulp'],
].forEach(([q, typed, want]) => { const p = find(q); if (!p) return ok(false, 'spot-check question missing: ' + q); const j = E.judge(p, typed); ok(j.status === 'ok' && j.display === want, `"${typed}" on "${q}" gave ${j.status} ${j.display || ''}`); });
console.log(`bank: rare ${D.lanes.r[0].length} rounds in blocks of ${blockSizes('r').join('/')}, closest ${D.lanes.c[0].length} in blocks of ${blockSizes('c').join('/')}; questions ${D.prompts.length}; checks ${checks}; failures ${fails.length}`);
warnings.forEach(w => console.log('  NOTE ' + w));
fails.slice(0, 40).forEach(f => console.log('  FAIL ' + f));
process.exit(fails.length ? 1 : 0);
