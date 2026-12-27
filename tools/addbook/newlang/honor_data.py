import glob,sys
sys.path.insert(0,'tools/addbook/newlang')
from honor import fix
n=0
for l in ('ne','hi','gu'):
    for f in sorted(glob.glob('data/%s[0-9].js'%l)):
        t=open(f,encoding='utf-8').read();u=fix(l,t)
        if u!=t: open(f,'w',encoding='utf-8').write(u);n+=1;print(f)
f='quiz/data_gu.js';t=open(f,encoding='utf-8').read();u=fix('gu',t)
if u!=t: open(f,'w',encoding='utf-8').write(u);print(f)
