// compares answer + alias ownership of metric-ranked lists against build 248 (before ranking). Must print nothing.
const fs=require('fs');const ref=JSON.parse(fs.readFileSync('/tmp/b248ds.json'));global.window={};require('./data.js');const D=window.GILLION_DATA;let n=0,added=0;
for(const f of fs.readdirSync('metrics')){const ds=f.replace('.json','');if(!ref[ds])continue;const a=new Map(ref[ds].map(([d,k])=>[d,k.slice().sort().join(',')]));const b=new Map(D.ds[ds].map(e=>[e.d,e.k.slice().sort().join(',')]));
for(const [d,k] of a){if(!b.has(d)){console.log(ds,'LOST',d,'|',k);n++}else if(b.get(d)!==k){const was=String(k).split(','),now=new Set(String(b.get(d)).split(','));if(was.every(x=>now.has(x))){console.log(ds,'KEYS ADDED (allowed)',d,'| now',b.get(d))}else{console.log(ds,'KEYS',d,'| was',k,'| now',b.get(d));n++}}}for(const d of b.keys())if(!a.has(d)){added++}}
console.log('answers added since build 248 (allowed):',added);console.log('alias differences',n);
