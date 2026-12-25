#!/usr/bin/env python3
"""Quran Encyclopedia (Hindi) -> coll book `qench` (owner 24-12-2026). usage: qench.py <json>"""
import json,sys
sys.path.insert(0,'tools/addbook/newlang');import lib
sys.path.insert(0,'tools/pages')
KEY='qench'
d=json.load(open(sys.argv[1],encoding='utf8'))
rows=[];secs=[];cur=None
def new(title):
    global cur
    cur=[len(rows)+1,['§'+title]];rows.append(cur)
for hi,h in enumerate(d['hissay']):
    front=hi<6
    if secs: secs[-1][3]=len(rows)
    secs.append([len(secs)+1,h['unwan'] if front else 'अक्षर '+h['unwan'],len(rows)+1,len(rows)+1,''])
    first=True
    if front: new(h['unwan'])
    last_para=None
    for p in h['safhat']:
        for b in p['blocks']:
            if b['qism']=='surkhi':
                t=b['hindi'].strip()
                if not front and t==h['unwan'].strip() and first: first=False; last_para=None; continue
                first=False
                new(t+((' — '+b['arabic']) if b.get('arabic') else ''));last_para=None
            else:
                if cur is None: new(h['unwan'])
                m=b.get('matn') or ''
                if not m.strip(): continue
                if b.get('zaban')=='arabic': m='\ue030'+m
                if b.get('tukra') and last_para is not None and last_para[0]!='\ue030':
                    cur[1][-1]+=' '+m
                elif b['qism']=='ayat':
                    cur[1].append('\ue030'+m);cur[1].append(b.get('hawala',''))
                else: cur[1].append(m)
                last_para=cur[1][-1]
secs[-1][3]=len(rows)
out=[[r[0],'\n'.join(x for x in r[1] if x)] for r in rows]
fl=lib.write_files(KEY,'hi',out)
entry={"ar":"موسوعة القرآن (الهندية)","ur":"قرآن انسائیکلوپیڈیا (ہندی)","en":"Quran Encyclopedia (Hindi)","hi":"क़ुरआन मजीद की इन्साइक्लोपीडिया",
"sub":{"ur":"تالیف: ڈاکٹر محمد ضیاء الرحمن الاعظمی (ہندی)","ar":"تأليف: الدكتور محمد ضياء الرحمن الأعظمي (الهندية)","en":"By Dr. Muhammad Diya ar-Rahman al-A‘zami (Hindi)","hi":"प्रो. डॉ. मुहम्मद ज़ियाउर्रहमान आज़मी"},
"sections":secs,"prose":True,"langs":["hi"],"count":len(out),"grp":"ar","author":["jami","تلخيص الجامع الكامل","تلخیص الجامع الکامل اور اس سے ماخوذ کتب","Talkhis Al-Jami al-Kamil",0],
"pub":{"ur":"سوبائی جمعیت اہل حدیث، ممبئی","ar":"جمعية أهل الحديث، مومباي","en":"Subai Jamiat Ahle Hadith, Mumbai","hi":"सूबाई जमीअत अहले हदीस, मुम्बई"}}
lib.register(KEY,entry,{'hi':fl})
print(len(out),'rows',len(secs),'sections')
