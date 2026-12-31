global.window={};require('../data.js');const D=window.GILLION_DATA;
const E=require('../engine.js');const mk=E.create||E.Gillion||E.make||E;
const eng=(typeof mk==='function'?mk(D):(window.GillionEngine||window.GILLION_ENGINE)(D));
const fs=require('fs');
for(const d of [2,3]){const qs=[...D.daily.r[d],...D.daily.c[d]];
 for(const line of fs.readFileSync(__dirname+'/day'+d+'.txt','utf8').trim().split('\n')){
  line.split('|').forEach((a,k)=>{if(!a)return;const p=D.prompts[qs[k]];const j=eng.judge(p,a);
   const pts=j.points!=null?j.points:(j.score!=null?j.score:'?');
   if(j.status!=='ok'&&j.status!=='valid'||pts<40)console.log('D'+d,'q'+k,p.ds,'|',a,'->',j.status,pts,j.display||'');});}}
