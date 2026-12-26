// usage: node judge2.js "ds|answer" ... : judges a typed answer against the first prompt in the bank that uses that list
const fs=require('fs'),vm=require('vm');const w={};const ctx={window:w};vm.createContext(ctx);vm.runInContext(fs.readFileSync(__dirname+'/data.js','utf8'),ctx);vm.runInContext(fs.readFileSync(__dirname+'/engine.js','utf8'),ctx);
const D=w.GILLION_DATA,E=w.GillionEngine.create(D);const byq={};D.prompts.forEach(p=>{if(!byq[p.ds])byq[p.ds]=p});
process.argv.slice(2).forEach(x=>{const [ds,s]=x.split('|');if(!byq[ds]){console.log(ds,'NO SUCH LIST');return;}const g=E.judge(byq[ds],s);console.log(ds,JSON.stringify(s),'=>',g.status==='ok'?g.display+' ('+g.pts+(g.val?', '+g.val:'')+')':g.status);});
