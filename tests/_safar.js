const fs=require('fs');function f(){let L=[];for(let k=0;fs.existsSync('data/safar/b'+k+'.json');k++)L=L.concat(JSON.parse(fs.readFileSync('data/safar/b'+k+'.json','utf8')));return{imams:L}}
module.exports=f;module.exports.raw=()=>JSON.stringify(f());
