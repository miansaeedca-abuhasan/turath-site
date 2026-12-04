// owner 04-12-2026: Urdu translation of a verse is not in round brackets
const {execSync}=require('child_process');
const o=execSync('python3 tools/verse_fix/paren_translation.py',{encoding:'utf8'});
if(!/\{'notquran': \d+\}|\{'notquran': \d+, 'fixed': 0\}/.test(o)&&!/^\{\}/.test(o)){console.log('FAIL still brackets:',o.slice(0,200));process.exit(1)}
console.log('PASS verse_paren_translation');
