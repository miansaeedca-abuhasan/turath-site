# 01-01-2027: splits data/imams_journeys.json (22 MB) into data/safar/list.json (light list) + data/safar/b<k>.json (50 persons each, file order)
import json,os
d=json.load(open('data/imams_journeys.json',encoding='utf-8'))['imams']
os.makedirs('data/safar',exist_ok=True)
for f in os.listdir('data/safar'):os.remove('data/safar/'+f)
B=50;L=[]
for i,im in enumerate(d):
    L.append({'id':im['id'],'name':im['name'],'birth':im.get('birth'),'death':im.get('death'),'rank':im.get('rank'),'n':len(im['stops'])})
for k in range(0,len(d),B):
    json.dump(d[k:k+B],open('data/safar/b%d.json'%(k//B),'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
json.dump({'b':B,'imams':L},open('data/safar/list.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(d),os.path.getsize('data/safar/list.json'))
