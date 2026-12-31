const fs=require('fs');let R;global.COLLS=a=>{R=a};require('../coll/index.js');
const b=R.find(x=>x.key==='muslim');
if(b.trn&&/علوی/.test(b.trn.ur))throw new Error('main Urdu text is not Alawi (same words as Jalalpuri) - do not label it');
if(!b.trn2||!/جلالپوری/.test(b.trn2.ur))throw new Error('second translator name missing');
console.log('ok');
