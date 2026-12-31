// Audit every slotted question: list depth for Rare, list depth and score spread for Closest (the number players see).
const fs=require("fs"),vm=require("vm");const w={},ctx={window:w};vm.createContext(ctx);vm.runInContext(fs.readFileSync("data.js","utf8"),ctx);const D=w.GILLION_DATA;
const out={r:[],c:[]};
for(const m of ["r","c"]){const L=D.lanes[m],n=L[0].length;for(let s=0;s<n;s++)for(let l=0;l<8;l++){const sl=L[l][s];const pi=(m=="c"&&sl.length>1)?sl[1]:sl[0];const p=D.prompts[pi];const a=p.a;
 const keys=a.reduce((t,x)=>t+D.ds[p.ds][x[0]].k.length,0);
 const o={round:s+1,lane:l,ds:p.ds,q:p.q,n:a.length,keys};
 if(m=="c"){const pts=a.map(x=>x[1]);o.top=Math.max(...pts);o.ge90=pts.filter(v=>v>=90).length;o.ge70=pts.filter(v=>v>=70).length;o.floor=pts.filter(v=>v<=5).length;o.alt=sl.length;}
 else{o.max=Math.max(...a.map(x=>x[1]));o.min=Math.min(...a.map(x=>x[1]));}
 out[m].push(o);}}
fs.writeFileSync("/tmp/audit.json",JSON.stringify(out));
const R=out.r,C=out.c;const q=(arr,f)=>{const v=arr.map(f).sort((a,b)=>a-b);return [v[0],v[Math.floor(v.length/4)],v[Math.floor(v.length/2)],v[Math.floor(3*v.length/4)],v[v.length-1]].join("/")};
console.log("RARE questions",R.length,"| answers min/q1/median/q3/max",q(R,o=>o.n),"| under 40:",R.filter(o=>o.n<40).length,"| under 60:",R.filter(o=>o.n<60).length,"| aliases per answer median",q(R,o=>Math.round(10*o.keys/o.n)/10));
console.log("CLOSEST questions",C.length,"| answers min/q1/median/q3/max",q(C,o=>o.n),"| under 15:",C.filter(o=>o.n<15).length,"| under 25:",C.filter(o=>o.n<25).length);
console.log(" top score not 100:",C.filter(o=>o.top<100).length,"| fewer than 2 answers at 90+:",C.filter(o=>o.ge90<2).length,"| over half the list at the 5-point floor:",C.filter(o=>o.floor>o.n/2).length,"| over 70% of the list at 70+ (too easy):",C.filter(o=>o.ge70>0.7*o.n).length,"| only one number written:",C.filter(o=>o.alt<2).length);
if(process.argv[2]=="list"){
 console.log("\nRARE under 60:");R.filter(o=>o.n<60).sort((a,b)=>a.n-b.n).forEach(o=>console.log(" ",o.n,"r"+o.round,o.ds,"|",o.q.slice(0,70)));
 console.log("\nCLOSEST flags:");C.forEach(o=>{const f=[];if(o.n<15)f.push("thin "+o.n);if(o.top<100)f.push("top "+o.top);if(o.ge90<2)f.push("90+ only "+o.ge90);if(o.floor>o.n/2)f.push("floor "+o.floor+"/"+o.n);if(o.ge70>0.7*o.n)f.push("easy "+o.ge70+"/"+o.n);if(f.length)console.log("  c"+o.round,o.ds,"|",f.join(", "),"|",o.q.slice(0,75))});}
