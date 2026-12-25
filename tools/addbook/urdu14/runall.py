import subprocess,json,re
U='/mnt/user-data/uploads/'
M=dict(sh21108='c3b05542-Sharh_Maani_Al_Athar_Urdu.json',sh22547='114f944c-Sharh_Mushkil_Al_Athar_Urdu.json',sh22804='1e50f56c-Al_Matalib_Al_Aliyah_Urdu.json',sh10480='f73b990e-Al_Ahadith_Al_Mukhtarah_Urdu.json',sh13071='879791a6-Al_Muntaqa_Urdu.json',kubranasai='8972cd09-Sunan_Al_Kubra_Nasai_Urdu.json',bazzar='5f984999-Musnad_Al_Bazzar_Urdu.json',bulugh='31283cf0-Bulugh_Al_Maram_Urdu.json',tayalisi='def7bb47-Musnad_Abi_Dawud_Tayalisi'.replace('Musnad_Abi_Dawud_Tayalisi','Musnad_Al_Tayalisi_Urdu.json'),hakim='105ec3ff-Al_Mustadrak_Urdu.json',sh9771='7104a267-Sunan_Al_Daraqutni_Urdu.json',sh13122='6e548e84-Sunan_Said_Ibn_Mansur_Urdu.json',sh12520='8c2fa487-Musnad_Abi_Yala_Urdu.json',sh13170='7330d74f-Musnad_Abd_Ibn_Humayd_Urdu.json',marasilabudawud='8b770488-Al_Marasil_Urdu.json',lulumarjan='5ef9bceb-Al_Lulu_Wal_Marjan_Urdu.json')
src=open('/tmp/align3.py').read();exec(src[src.index("FW=set"):src.index("out={i:fixv")])
def rev(t):
    pairs=[];op=False;cand=None
    for i,ch in enumerate(t):
        if ch=='﴿':
            if cand is not None:pairs.append((cand,i));cand=None
            else:op=True
        elif ch=='﴾':
            if op:op=False
            else:cand=i
    for a,b in reversed(pairs):
        if b-a<120:t=t[:a]+'«'+t[a+1:b].strip()+'»'+t[b+1:]
    return t
m={}
for k,f in M.items():
    r=subprocess.run(['python3','/tmp/align3.py',k,U+f],capture_output=True,text=True);print(k,(r.stdout.strip().splitlines() or ['ERR '+r.stderr[-200:]])[-1][:200],flush=True)
    d=json.load(open('/tmp/res3_%s.json'%k))
    for r in d[k]:r[1]=rev(fixv(r[1]))
    m.update(d)
json.dump(m,open('/tmp/res3_all.json','w'),ensure_ascii=False)
