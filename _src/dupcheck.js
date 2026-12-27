// node dupcheck.js before.js ds... : new answers whose full name the OLD data already accepted (likely the same idea twice)
const fs=require('fs'),vm=require('vm');
function load(f){const w={},c={window:w};vm.createContext(c);vm.runInContext(fs.readFileSync(f,'utf8'),c);vm.runInContext(fs.readFileSync('./engine.js','utf8'),c);return {D:w.GILLION_DATA,E:w.GillionEngine.create(w.GILLION_DATA)}}
const B=load(process.argv[2]),A=load('./data.js');
for(const ds of process.argv.slice(3)){
  const old=new Set(B.D.ds[ds].map(e=>e.d));const pB=B.E.promptFor?B.E.promptFor(ds):null;
  const arr=Object.values(B.D.rare||{}).filter?null:null;
  // find a rare prompt that uses this list in the old data
  let prompt=null;const n=B.E.round('r',1,0).count;
  for(let day=0;day<6&&!prompt;day++)for(let r=1;r<=n&&!prompt;r++)for(const p of B.E.round('r',r,day).prompts)if(p.ds===ds){prompt=p;break}
  if(!prompt){console.log('## '+ds+': no prompt found');continue}
  const out=[];
  for(const e of A.D.ds[ds]){if(old.has(e.d))continue;const j=B.E.judge(prompt,e.d);if(j.status==='ok')out.push(e.d+' ⇒ '+j.display)}
  console.log('## '+ds+': '+out.join(' | '));
}
