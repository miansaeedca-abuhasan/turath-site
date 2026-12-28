// Cloudflare Pages refuses a deployment with more than 20,000 files (builds failed 27-12-2026 at 21,020): keep the deployable file count below 19,500
const {execSync}=require('child_process'),fs=require('fs');process.chdir(__dirname+'/..');
const n=execSync("git ls-files -co --exclude-standard",{maxBuffer:1e9}).toString().split('\n').filter(f=>f&&!/^(tools|tests|\.github)\//.test(f)&&fs.existsSync(f)).length;
if(n>=19500){console.log('FAIL deployable files',n);process.exit(1)}console.log('ok deployable files',n);
