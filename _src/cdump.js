// node cdump.js <dayFrom> <dayTo> [n]  -> top n answers with stored value for each Daily Closest question
global.window={};require('./data.js');const D=window.GILLION_DATA;
const [a,b,n]=[+process.argv[2],+process.argv[3],+(process.argv[4]||25)];
const nm=e=>typeof e==='string'?e:Array.isArray(e)?e[0]:(e.n||e.name||e.d||JSON.stringify(e).slice(0,40));
for(let d=a;d<=b;d++)for(const i of D.daily.c[d]){const p=D.prompts[i];const L=D.ds[p.ds];
console.log('D'+d+' ['+p.ds+'] '+p.q+' ('+p.a.length+')');
console.log('   '+p.a.slice(0,n).map(x=>nm(L[x[0]])+'='+String(x[2]).replace(/^about /,'~').replace(/ (kids|majors|wins|letters|points|teams|degrees|seasons|times|touchdown passes|years|neighbors|other states|championships?|titles?|at a time|fl oz|ft|miles)$/,'')).join('; '));}
