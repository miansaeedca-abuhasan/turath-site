import glob,sys
sys.path.insert(0,'tools/addbook/newlang')
import honor
LANGS=sorted(set(honor.RULES)|set(honor.LAT)|{'bn','ckb','fa','ps','so','ta','ru','nl','zh'})
for l in LANGS:
    for f in sorted(glob.glob('data/%s[0-9].js'%l)):
        t=open(f,encoding='utf-8').read();u=honor.fix(l,t)
        if u!=t: open(f,'w',encoding='utf-8').write(u);print(f)
f='quiz/data_gu.js';t=open(f,encoding='utf-8').read();u=honor.fix('gu',t)
if u!=t: open(f,'w',encoding='utf-8').write(u);print(f)
