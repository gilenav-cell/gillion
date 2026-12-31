// node daily_curate.js FIRST_DAY DAYS : hand-rule pick of the strongest questions for the Daily Challenge, written to daily_curated.json.
// Rare: lists with 100+ accepted answers, no example that scores. Closest: subjects from rounds 1-35 (the refined ones), 40+ answers,
// 3+ answers at 90+, at most 35% of the list at the floor, a number DIFFERENT from the one the regular round shows, no example that scores.
// No subject twice, five different categories a day in each mode.
const fs=require('fs'),vm=require('vm');const w={},ctx={window:w};vm.createContext(ctx);vm.runInContext(fs.readFileSync('data.js','utf8'),ctx);vm.runInContext(fs.readFileSync('engine.js','utf8'),ctx);
const D=w.GILLION_DATA,E=w.GillionEngine.create(D);const first=+process.argv[2],days=+process.argv[3];
const frozen=JSON.parse(fs.readFileSync('daily_frozen.json','utf8'));const qi={};D.prompts.forEach((p,i)=>qi[p.m+'|'+p.q]=i);
const usedDs={r:new Set(),c:new Set()};for(const d in frozen)for(const m of ['r','c'])frozen[d][m].forEach(q=>{const p=D.prompts[qi[m+'|'+q]];if(p)usedDs[m].add(p.ds)});
function exScore(p,m){const ex=/\((?:like|such as|think)\s+([^)]*)\)/i.exec(p.q)||/\(([^)]*\b(?:is|was|are|for|at|about|means|has|had|goes|go)\b[^)]*)\)/i.exec(p.q);if(!ex)return 0;
  const words=ex[1].replace(/["“”']/g,'').split(/\s+/);let best=0;for(let i=0;i<words.length;i++)for(let j=i+1;j<=Math.min(words.length,i+5);j++){const c=words.slice(i,j).join(' ').replace(/[,.;:]+$/,'');if(c.length<3)continue;const g=E.judge(p,c);if(g.status==='ok'&&g.pts>best)best=g.pts}return best}
const SOFT=new Set(['fxrate','pricetag','wildcount','college','species','bytes','odds','healthnum','worldrecord','sqft','capacity','daycount','howoften','seconds','training','rpm','hertz','watts','gallons','topspeed','snowfall']);
const cand={r:[],c:[]};
D.lanes.r.forEach(lane=>lane.forEach(sl=>{const p=D.prompts[sl[0]];if(p.a.length<100||usedDs.r.has(p.ds))return;if(/^Name a major sporting event or championship/.test(p.q))return;if(exScore(p,'r')>0)return;cand.r.push({q:p.q,ds:p.ds,cat:p.c,score:p.a.length})}));
D.lanes.c.forEach(lane=>lane.forEach((sl,si)=>{if(si>=35||sl.length<2)return;let best=null;sl.forEach((pi,k)=>{if(k===1)return;const p=D.prompts[pi];if(usedDs.c.has(p.ds)||SOFT.has(p.ds))return;const pts=p.a.map(x=>x[1]),n=pts.length;
  const g90=pts.filter(v=>v>=90).length,fl=pts.filter(v=>v<=5).length/n,mid=pts.filter(v=>v>=40&&v<90).length/n;
  if(n<40||g90<3||fl>0.35)return;if(/closest to 1 [a-z]+s\b/.test(p.q)||/closest to (a|an|one|half) /.test(p.q))return;if(exScore(p,'c')>=30)return;
  const sc=mid*100-fl*60+Math.min(g90,8)*2+Math.min(n,150)/10;if(!best||sc>best.score)best={q:p.q,ds:p.ds,cat:p.c,score:sc}});if(best)cand.c.push(best)}));
console.log('candidates: rare',cand.r.length,'closest',cand.c.length);
function rng(seed){let h=2166136261;for(const ch of seed){h^=ch.charCodeAt(0);h=Math.imul(h,16777619)}return()=>{h^=h<<13;h^=h>>>17;h^=h<<5;return((h>>>0)%100000)/100000}}
const out={};for(const m of ['r','c']){const r=rng('daily-curated-'+m);const pool=cand[m].map(x=>({...x,k:x.score+(m==='r'?40:8)*r()})).sort((a,b)=>b.k-a.k);
  for(let d=first;d<first+days;d++){const pick=[],cats=new Set();for(let i=0;i<pool.length&&pick.length<5;i++){if(cats.has(pool[i].cat))continue;cats.add(pool[i].cat);pick.push(pool.splice(i,1)[0]);i--}
    if(pick.length<5){console.log('ran out at day',d,m);break}(out[d]=out[d]||{})[m]=pick.map(x=>x.q)}}
const full={};for(const d in out)if(out[d].r&&out[d].c)full[d]=out[d];fs.writeFileSync('daily_curated.json',JSON.stringify(full,null,0));console.log('days written',Object.keys(full).length,'(',Object.keys(full)[0],'to',Object.keys(full).slice(-1)[0],')');
