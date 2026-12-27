import json,re,collections,os
UR=os.environ.get('HAQ_UR','/tmp/us/urdu sharah')
PS=os.environ.get('HAQ_PS','/tmp/ps/pashto sharah')
D=str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789')
def load(base):
    out=[];fm=[]
    for v in range(1,12):
        d=json.load(open(base%v,encoding='utf8'))
        for x in d['hadith']:x['_v']=v;out.append(x)
        for x in d['front_matter']:x['_v']=v;fm.append(x)
    return out,fm
U,UF=load(UR+'/Al_Haq_Ul_Sareeh_Vol__%d_Urdu_Final.json')
P,PF=load(PS+'/Al_Haq_Ul_Sareeh_Vol__%d_Pashto_Final.json')
