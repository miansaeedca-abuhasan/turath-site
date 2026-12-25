# owner 24-12-2026: ﴿ ﴾ never holds an Urdu translation; stray unpaired ﴿ ﴾ removed in Urdu rows
import re,glob,sys
UR=re.compile('[ےںٹڈڑگپچھژ]');HH=re.compile('[\u064b-\u0652\u0670]')
VR=re.compile(r'﴿([^﴿﴾"]{3,}?)﴾')
def isurdu(c):
    c=c.strip()
    if c.startswith('’’'):return False
    if len(HH.findall(c))>=2:return False
    return len(UR.findall(c))>=2
def sub(m):
    c=m.group(1).strip()
    if not isurdu(m.group(1)):return m.group(0)
    return '’'+c+'‘' if ('’’' in c or '‘‘' in c) else '’’'+c+'‘‘'
n=0
for f in glob.glob('coll/*_ur_*.js'):
    s=open(f,encoding='utf8').read()
    if '﴿' not in s and '﴾' not in s:continue
    t=VR.sub(sub,s)
    if '/sh22547_' in f or True:
        # stray brackets: remove those not forming a ﴿..﴾ pair on one line
        out=[];i=0;L=len(t)
        pos=[(k,c) for k,c in enumerate(t) if c in '﴿﴾']
        keep=set();j=0
        while j<len(pos):
            k,c=pos[j]
            if c=='﴿' and j+1<len(pos) and pos[j+1][1]=='﴾' and '\\n' not in t[k:pos[j+1][0]] and pos[j+1][0]-k<1500:
                keep|={k,pos[j+1][0]};j+=2
            else:j+=1
        if f.startswith('coll/sh22547_'):
            t=''.join(c for k,c in enumerate(t) if c not in '﴿﴾' or k in keep)
    if t!=s:
        n+=1;open(f,'w',encoding='utf8').write(t)
print(n,'files')
