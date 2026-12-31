// node cfull.js <ds> [ds...] -> every answer in a Closest list with its first stored value (for gap hunting)
global.window={};require('./data.js');const D=window.GILLION_DATA;
for(const ds of process.argv.slice(2)){const p=D.prompts.find(p=>p.m==='c'&&p.ds===ds);if(!p){console.log('no',ds);continue;}
const L=D.ds[ds];console.log('['+ds+'] '+p.q+' ('+p.a.length+')\n   '+p.a.map(a=>L[a[0]].d+'='+String(a[2]).replace(/^about |~/,'').replace(/ [a-zA-Z].*$/,'')).join('; '));}
