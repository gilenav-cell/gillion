// node oldlines.js : every answer that was in the build-60 data (/tmp/data.b60.js, from `git show ef6c168:data.js` in gillion-site) must still exist
const fs=require('fs'),vm=require('vm');function load(f){const w={},c={window:w};vm.createContext(c);vm.runInContext(fs.readFileSync(f,'utf8'),c);return w.GILLION_DATA}
const B=load('/tmp/data.b60.js'),A=load('./data.js');let n=0;
const RETIRED=['pres','elem'];for(const ds in B.ds){if(!A.ds[ds]){if(RETIRED.indexOf(ds)<0){n+=B.ds[ds].length;console.log('LIST GONE: '+ds)}continue}const now=new Set(A.ds[ds].map(e=>e.d));const gone=B.ds[ds].filter(e=>!now.has(e.d)).map(e=>e.d);if(gone.length){n+=gone.length;console.log(ds+': '+gone.join(' | '))}}
let ta=0;for(const k in A.ds)ta+=A.ds[k].length;console.log('missing old lines',n,'| all lists total',ta);
if(process.argv[2]){const P=load(process.argv[2]);const L=process.argv.slice(3);let add=0;console.log(L.map(ds=>{add+=A.ds[ds].length-P.ds[ds].length;return ds+' '+P.ds[ds].length+'→'+A.ds[ds].length}).join(', '));console.log('added',add)}
