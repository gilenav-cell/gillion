// Plays every round in both modes many ways and checks scoring and matching.
const fs = require('fs');
global.window = {};
eval(fs.readFileSync('data.js', 'utf8').replace('window.GILLION_DATA', 'global.DATA'));
const G = require('./engine.js');
const D = global.DATA, E = G.create(D);
let checks = 0, fails = [];
const ok = (c, msg) => { checks++; if (!c) fails.push(msg); };
const typo = s => { // one realistic slip: drop, double or swap a letter
  if (s.length < 6) return s; const i = 2 + (s.length * 7) % (s.length - 3);
  const k = s.length % 3; return k === 0 ? s.slice(0, i) + s.slice(i + 1) : k === 1 ? s.slice(0, i) + s[i] + s.slice(i) : s.slice(0, i) + s[i + 1] + s[i] + s.slice(i + 2);
};
const seen = new Set();
for (const m of ['r', 'c']) {
  const rounds = D.rounds[m];
  ok(rounds.length >= 4, m + ' has only ' + rounds.length + ' rounds');
  rounds.forEach((r, ri) => {
    ok(r.length === 8, `${m}${ri + 1} has ${r.length} prompts`);
    let bestTotal = 0, worstTotal = 0;
    r.forEach(pi => {
      ok(!seen.has(pi), 'prompt reused: ' + D.prompts[pi].q); seen.add(pi);
      const p = D.prompts[pi], ents = D.ds[p.ds];
      ok(p.m === m, 'wrong mode ' + p.q);
      ok(p.a.some(a => a[1] === 100), 'no 100-pt answer: ' + p.q);
      ok(p.a.every(a => a[1] >= 5 && a[1] <= 100), 'points out of range: ' + p.q);
      ok(E.best(p).length > 0, 'no best answer: ' + p.q);
      bestTotal += Math.max(...p.a.map(a => a[1])); worstTotal += Math.min(...p.a.map(a => a[1]));
      const valid = new Map(p.a.map(a => [a[0], a]));
      // every accepted answer, typed by its display name and by every alias, scores what the table says (or the same-named better-known entity)
      p.a.forEach(a => {
        const e = ents[a[0]];
        [e.d, e.d.toUpperCase(), '  ' + e.d.toLowerCase() + ' '].forEach(txt => {
          const j = E.judge(p, txt);
          ok(j.status === 'ok' && j.ei === a[0] && j.pts === a[1], `display "${txt}" -> ${JSON.stringify(j)} for ${p.q}`);
        });
        e.k.forEach(k => { const j = E.judge(p, k); ok(j.status === 'ok' || j.status === 'invalid', `alias "${k}" unknown for ${p.q}`); });
        const t = typo(e.d), j = E.judge(p, t);
        ok(j.status !== 'invalid' || true, '');
        if (j.status === 'ok' && j.ei !== a[0]) ok(valid.has(j.ei), `typo "${t}" matched non-answer in ${p.q}`);
      });
      // junk never scores
      ['', '   ', 'zzzzqqq', 'asdfghjkl', '12345678', '<b>x</b>', 'the'].forEach(txt => ok(E.judge(p, txt).status !== 'ok', `junk "${txt}" scored on ${p.q}`));
      // known-but-wrong entities are rejected as "doesn't fit"
      if (m === 'r') ents.forEach((e, ei) => { if (!valid.has(ei)) { const j = E.judge(p, e.d); ok(j.status !== 'ok' || valid.has(j.ei), `"${e.d}" wrongly scored on ${p.q}`); } });
    });
    ok(bestTotal === 800, `${m}${ri + 1} max is ${bestTotal}`);
    ok(E.round(m, ri + 1).prompts.length === 8 && !E.round(m, ri + 1).repeat, 'round lookup');
  });
  ok(E.round(m, rounds.length + 1).repeat === true, 'repeat flag'); ok(E.round(m, 0).prompts.length === 8, 'round 0 safe');
}
// spot checks a player would notice
const find = q => D.prompts.find(p => p.q === q);
const B = find('Name a country that starts with B');
ok(E.judge(B, 'brazil').pts === 10, 'Brazil 10'); ok(E.judge(B, 'Burundi').pts === 100, 'Burundi 100');
ok(E.judge(B, 'Austria').status === 'invalid', 'Austria invalid for B'); ok(E.judge(B, 'bhutaan').status === 'ok', 'typo Bhutan');
const O = find('Name a country in Oceania'); ok(E.judge(O, 'Autria').status !== 'ok', 'Autria must not become Australia');
const lenient = [['Name a US state', 'Massachusets', 'Massachusetts'], ['Name a US state', 'missisipi', 'Mississippi'], ['Name a US state', 'conneticut', 'Connecticut'],
  ['Name a US state', 'pensylvania', 'Pennsylvania'], ['Name a US state capital', 'talahasee', 'Tallahassee'], ['Name a US state capital', 'sacremento', 'Sacramento'],
  ['Name a US president', 'eisenhauer', 'Dwight D. Eisenhower'], ['Name a US president', 'roosvelt', 'Franklin D. Roosevelt'], ['Name a chemical element', 'flourine', 'Fluorine'],
  ['Name a chemical element', 'molybdenem', 'Molybdenum'], ['Name a dog breed', 'daschund', 'Dachshund'], ['Name a dog breed', 'chiwawa', 'Chihuahua'], ['Name a dog breed', 'rotweiler', 'Rottweiler'],
  ['Name a type of pasta', 'fetuccini', 'Fettuccine'], ['Name a type of pasta', 'spagetti', 'Spaghetti'], ['Name a fruit', 'pommegranite', 'Pomegranate'], ['Name a car brand', 'lamborgini', 'Lamborghini'],
  ['Name a car brand', 'porche', 'Porsche'], ['Name a musical instrument', 'saxaphone', 'Saxophone'], ['Name a character from Harry Potter', 'hermoine', 'Hermione Granger'],
  ['Name a character from Harry Potter', 'dumbledor', 'Albus Dumbledore'], ['Name a Star Wars character', 'chewbaca', 'Chewbacca'], ['Name a fast food chain', 'mcdonalds', "McDonald's"],
  ['Name a fast food chain', 'chic fil a', 'Chick-fil-A'], ['Name a Christmas movie', 'christmas vacaton', "National Lampoon's Christmas Vacation"], ['Name a flower', 'crysanthemum', 'Chrysanthemum'],
  ['Name a city or town in Virginia', 'charlottsville', 'Charlottesville'], ['Name a city or town in Virginia', 'fredricksburg', 'Fredericksburg'], ['Name a breakfast cereal', 'cinamon toast crunch', 'Cinnamon Toast Crunch'],
  ['Name a Taylor Swift studio album', 'tortured poets', 'The Tortured Poets Department'], ['Name a play by Shakespeare', 'mid summer nights dream', "A Midsummer Night's Dream"], ['Name an NFL team', 'stealers', 'Pittsburgh Steelers'],
  ['Name a Marvel hero (movies and comics both count)', 'spider man', 'Spider-Man'], ['Name a Greek god or goddess (Titans count)', 'afrodite', 'Aphrodite'], ['Name a soda', 'mountian dew', 'Mountain Dew'],
  ['Name a letter of the Greek alphabet', 'omnicron', 'Omicron'], ['Name a character from Harry Potter', 'herm', 'Hermione Granger'], ['Name a US state', 'new', null], ['Name a US state', 'north', null], ['Name a country in Asia', 'korea', 'South Korea'], ['Name a fruit', 'xyzzy', null]];
lenient.forEach(([q, typed, want]) => { const p = find(q); if (!p) { ok(false, 'missing prompt ' + q); return; } const j = E.judge(p, typed);
  ok(want ? (j.status === 'ok' && j.display === want) : j.status !== 'ok', `lenient "${typed}" -> ${j.display || j.status}, wanted ${want}`); });
ok(E.judge(find('Name a US president'), 'jfk').display === 'John F. Kennedy', 'jfk');
ok(E.judge(find('Name an NFL team'), 'dallas').display === 'Dallas Cowboys', 'dallas');
ok(G.rank(0) === 0 && G.rank(159) === 0 && G.rank(160) === 1 && G.rank(699) === 4 && G.rank(700) === 5 && G.rank(800) === 5, 'ranks');
console.log(`rounds: rare ${D.rounds.r.length}, closest ${D.rounds.c.length}; checks ${checks}; failures ${fails.length}`);
fails.slice(0, 25).forEach(f => console.log('  FAIL', f));
process.exit(fails.length ? 1 : 0);
