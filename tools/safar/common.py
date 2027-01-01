# Safar data lives ONLY in data/safar (list.json + b<k>.json, 50 persons each, file order). The old single 26 MB file exceeded Cloudflare Pages' 25 MiB file limit.
import json,os
def load_full():
    L=[];k=0
    while os.path.exists('data/safar/b%d.json'%k):
        L+=json.load(open('data/safar/b%d.json'%k,encoding='utf-8'));k+=1
    return {'imams':L}
def save_full(cur):
    d=cur['imams'];os.makedirs('data/safar',exist_ok=True)
    for f in os.listdir('data/safar'):os.remove('data/safar/'+f)
    B=50;L=[]
    for im in d:L.append({'id':im['id'],'name':im['name'],'birth':im.get('birth'),'death':im.get('death'),'rank':im.get('rank'),'n':len(im['stops'])})
    for k in range(0,len(d),B):json.dump(d[k:k+B],open('data/safar/b%d.json'%(k//B),'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    json.dump({'b':B,'imams':L},open('data/safar/list.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
