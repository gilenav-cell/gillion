// node exscan.js : for every question a player can be dealt (locked rounds, both modes), does the example in the question ("like X") score points as an answer?
const fs=require('fs'),vm=require('vm');const w={},ctx={window:w};vm.createContext(ctx);vm.runInContext(fs.readFileSync(process.argv[2]||'data.js','utf8'),ctx);vm.runInContext(fs.readFileSync('engine.js','utf8'),ctx);
const D=w.GILLION_DATA,E=w.GillionEngine.create(D);let n=0,bad=0;const out=[];
for(const m of ['r','c']){const cnt=E.round(m,1,5).count;for(let r=1;r<=cnt;r++)E.round(m,r,5).prompts.forEach(p=>{
  const ex=/\((?:like|such as|think)\s+([^)]*)\)/i.exec(p.q)||/\(([^)]*\b(?:is|was|are|for|at|about|means|has|had|goes|go)\b[^)]*)\)/i.exec(p.q);if(!ex)return;n++;
  // try the phrases inside the example
  const txt=ex[1].replace(/["“”']/g,'');const cands=new Set();const words=txt.split(/\s+/);
  for(let i=0;i<words.length;i++)for(let j=i+1;j<=Math.min(words.length,i+5);j++)cands.add(words.slice(i,j).join(' ').replace(/[,.;:]+$/,''));
  let best=null;for(const c of cands){if(c.length<3)continue;const g=E.judge(p,c);if(g.status==='ok'&&(!best||g.pts>best.pts))best={c,pts:g.pts,d:g.display};}
  if(best&&best.pts>=(m==='c'?40:1)){bad++;out.push(m+' '+r+' | '+best.pts+' | '+best.c+' → '+best.d.slice(0,30)+' | '+p.q.slice(0,120));}
});}
console.log('questions with an example',n,'| example scores',bad);console.log(out.join('\n'));
