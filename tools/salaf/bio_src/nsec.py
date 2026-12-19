import json
P='tools/salaf/new_sections.json'
def nsec(ur,ar,grp=0):
    n=json.load(open(P,encoding='utf8'))
    for i,x in enumerate(n):
        if x['ur']==ur: return 910+i+1
    n.append({'ur':ur,'ar':ar,'grp':grp})
    json.dump(n,open(P,'w',encoding='utf8'),ensure_ascii=False,indent=1)
    return 910+len(n)
