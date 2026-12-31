// node daydump.js DAY [lo|hi|all]  -> today's Rare lists grouped by points ('+' = added by deepening)
global.window={};require('./data.js');const D=window.GILLION_DATA;require('/tmp/data.b158.js');const B=window.GILLION_DATA;
const day=+process.argv[2],mode=process.argv[3]||'all';
for(const pi of D.daily.r[day]){const p=D.prompts[pi];const l=D.ds[p.ds];const bl=new Set((B.ds[p.ds]||[]).map(e=>e.d));const t={};
 for(const [i,pts] of p.a){(t[pts]=t[pts]||[]).push((bl.has(l[i].d)?'':'+')+l[i].d)}
 console.log('\n## '+p.ds+' | '+p.q+' | '+p.a.length);
 for(const k of Object.keys(t).map(Number).sort((a,b)=>a-b)){if(mode==='lo'&&k>25)continue;if(mode==='hi'&&k<55)continue;console.log(k+': '+t[k].join('; '))}}
