import json,re
SRC="/mnt/user-data/attachments/c78c1915-dfa8-5395-875d-805b90bb4e15/2a372c98-Musnad_Abu_Huraira.json"
def pages():
    d=json.load(open(SRC,encoding='utf8'))
    out=[]
    for x in d:
        ls=x['content'].split('\n')
        r=[]
        for i,l in enumerate(ls):
            s=l.strip()
            if i==0 and s.startswith('مسند ابو ہریرہ'):
                rest=re.sub(r'^مسند ابو ہریرہ\s*(رضی\s*\S*|رضى\s*\S*)?','',s).strip()
                if rest: r.append(rest)
                continue
            if re.fullmatch(r'\d{1,3}',s) and int(s)==x['page']+2: continue
            r.append(l)
        out.append((x['page'],r))
    return out
