// Lists answers scored as rare (>=60) that are just a longer form of a common answer (<=20) in the same list.
global.window={};require('./data.js');const D=window.GILLION_DATA;const seen={};const out=[];let tot=0;
const norm=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9 ]/g,' ').replace(/\s+/g,' ').trim();
for(const p of D.prompts){if(p.m!=='r'||seen[p.ds])continue;seen[p.ds]=1;const l=D.ds[p.ds];
 const common=p.a.filter(x=>x[1]<=20).map(x=>norm(l[x[0]].d)).filter(s=>s.length>=5);
 const hits=[];for(const [i,pts] of p.a){if(pts<60)continue;const n=norm(l[i].d);const c=common.find(c=>n!==c&&(n.startsWith(c+' ')));if(c)hits.push(l[i].d+'='+pts)}
 if(hits.length){tot+=hits.length;out.push([hits.length,p.ds,hits.slice(0,6).join(' ; ')])}}
out.sort((a,b)=>b[0]-a[0]);console.log(out.length,'lists',tot,'answers');console.log(out.slice(0,40).map(x=>x.join(' | ')).join('\n'));
