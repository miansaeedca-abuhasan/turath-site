import re,json
s=open('index.html',encoding='utf8').read()
m=re.search(r'const NFW=(\{.*?\});const NFJ',s,re.S)
d=json.loads(m.group(1))
new=json.load(open('/tmp/nfw_new.json',encoding='utf8'))
add=[c for c in new if c not in d]
for c in add: d[c]=new[c]
s=s[:m.start(1)]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[m.end(1):]
open('index.html','w',encoding='utf8').write(s)
print('added',len(add))
