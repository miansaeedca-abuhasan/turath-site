// owner 28-11-2026: 5th misc PDF is an archive.org ITEM id; /api/pdf finds its PDF file name from the item's metadata
const fs=require('fs');let src=fs.readFileSync(__dirname+'/../functions/api/pdf.js','utf8').replace('export async function onRequest','async function onRequest')+';module.exports=onRequest;';
const m={exports:{}};new Function('module','fetch','Response','Headers','URL',src)(m,async(u)=>{
 if(/\/metadata\//.test(u))return{json:async()=>({files:[{name:'x_text.pdf',source:'derivative'},{name:'Nabi e Rehmat.pdf',source:'original'}]})};
 global.__u=u;return{ok:true,status:200,body:'b',headers:{get:()=>null}}},Response,Headers,URL);
(async()=>{let bad=0;const r=await m.exports({request:new Request('http://x/api/pdf?b=4',{method:'GET'})});
if(r.status!==200||!/archive\.org\/download\/nabi-e-rehmat-ke-mojazat-aur-pesheengoiya-n\/Nabi%20e%20Rehmat\.pdf$/.test(global.__u)){bad=1;console.log('FAIL',r.status,global.__u)}
const r2=await m.exports({request:new Request('http://x/api/pdf?b=99')});if(r2.status!==404){bad=1;console.log('FAIL 404')}
console.log(bad?'FAILED':'OK');process.exit(bad)})();
