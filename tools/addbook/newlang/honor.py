"""27-12-2026 (Nepali scholar's report): ض was written like a plain D in «رضی اللہ عنہ» («रदियल्लाहु», «રદિયલ્લાહુ»); Urdu / Nepali read it as Z.
Also the Urdu loanwords with ض (Ramadan, wudu, da'if, qadi, fard) in the Nepali layer. Used by relayer.py (coll books) and honor_data.py (data/*.js)."""
import re
RULES={
 'ne':[(r'रदि(?=[यअ]?ल्लाह)','रजि'),('रमदान','रमजान'),('वुदू','वुजू'),('दईफ','जईफ'),('अल-कादी','अल-काजी'),('फर्दुल','फर्जुल'),('इदाफा','इजाफा'),
  ('अद-दह्हाक','अज-जह्हाक'),('अद्दह्हाक','अज्जह्हाक'),('दह्हाक','जह्हाक'),('फद्ल','फज्ल'),('फदल','फज्ल'),('फदाला','फजाला'),('इयाद(?!त)','इयाज'),('हद्रम','हज्रम'),('दमरा','जमरा'),('दिरार','जिरार')],
 'hi':[(r'रदि(?=[यअ]?ल्लाह)','रज़ि'),('वुदू','वुज़ू'),('इयाद(?!त)','इयाज़'),('दह्हाक','ज़ह्हाक'),('दमरा','ज़मरा')],
 'gu':[(r'રદિ(?=[યઅ]?લ્લાહ)','રઝ઼િ'),('વુદૂ','વુઝ઼ૂ'),('ફદ્લ','ફઝ઼્લ'),('ઇયાદ(?!ત)','ઇયાઝ઼'),('દહ્હાક','ઝ઼હ્હાક')],
}

# 27-12-2026 (owner: look in ALL translations): one spelling per name inside each language (the language's own convention / majority)
RULES.update({
 'bn':[('ফাদল','ফযল'),(r'ইয়াদ(?!ত)','ইয়ায'),('ইয়াজ','ইয়ায'),('অযু','ওযু'),('উযূ','ওযু'),('কাজী','কাযী'),('কাদী','কাযী'),('ফরজ','ফরয'),('হাউজ','হাউয'),('রমজান','রমযান')],
 'ta':[('ஃபத்ல்','ஃபள்ல்'),('ஃபழ்ல்','ஃபள்ல்'),('ஃபஸ்ல்','ஃபள்ல்'),('இயாழ்','இயாள்'),('இயாத்','இயாள்'),('அத்-தஹ்ஹாக்','அள்-ளஹ்ஹாக்'),('தஹ்ஹாக்','ளஹ்ஹாக்'),('ழஹ்ஹாக்','ளஹ்ஹாக்'),('ரமதான்','ரமளான்'),('வுளூ','உளூ'),('காளி','காதி'),('காழி','காதி')],
 'ml':[('ഇയാള്','ഇയാദ്'),('ളഹ്ഹാക്','ദഹ്ഹാക്'),('റമളാൻ','റമദാൻ'),('വുളൂ','വുദൂ'),('ഖാളി','ഖാദി')],
 'ru':[('Ийад','Ияд'),('кази','кади')],
 'kk':[('Ияз','Ияд'),('қади','қазы')],
 'ckb':[('فەزل','فەزڵ'),('ئیاد','عیاز'),('دەححاک','زەححاک'),('قادی','قازی')],
 'ps':[('وظو','وضو'),('قاضی','قاضي')],
 'az':[(r'\bİyad','İyaz'),(r'\bQadi\b','Qazı'),(r'\bQazi\b','Qazı')],
 'tr':[(r'\bİyad\b','İyaz'),(r'\bIyad\b','İyaz')],
 'kmr':[(r'\bIyad(?!i)','Iyaz')],
 'rur':[(r'\bFadl','Fazl'),(r'\bfadl','fazl'),(r'\bIyad\b','Iyaz'),(r'\bad-Dahhak','az-Zahhak'),(r'\bAd-Dahhak','Az-Zahhak'),(r'\bDahhak','Zahhak'),(r'\bRamadan','Ramazan'),(r'\bQadi\b','Qazi'),(r'\bqadi\b','qazi'),(r'\bFard\b','Farz'),(r'\bfard\b','farz'),(r'\bWudu\b','Wuzu'),(r'\bFadala','Fazala'),(r'\bFudalah','Fuzalah')],
 'id':[(r'\bIyad\b','Iyadh'),(r'\bRamadan','Ramadhan'),(r'\bWudhu','Wudu'),(r'\bFadl\b','Fadhl'),(r'\bFadalah','Fadhalah'),(r'\bFadala\b','Fadhalah'),(r'\bQadi\b','Qadhi')],
 'ms':[(r'\bFadhl','Fadl'),(r'\bFardh','Fard'),(r'\bIyadh','Iyad'),(r'-Dhahhak','-Dahhak'),(r'\bQadhi','Qadi'),(r'\bFadhalah','Fadalah'),(r'adh-Dahhak','ad-Dahhak')],
 'sw':[(r'\bIyadh','Iyad'),(r'\bFadhala','Fadala'),(r'adh-Dhahhak','ad-Dahhak'),(r'Adh-Dhahhak','Ad-Dahhak'),(r'\bHawdh','Hawd')],
 'fr':[(r'\bal-Fadhl','al-Fadl'),(r'\bIyadh','Iyad')],
 'nl':[('Dahhaak','Dahhak')],
})
def fix(lang,t):
    for a,b in RULES.get(lang,[]): t=re.sub(a,b,t)
    return t

# ---- 27-12-2026 (owner: «all translations, every language»): one spelling per name / word with ض inside each language ----
def _ci(p,r):
    rx=re.compile(p,re.I)
    def f(m):
        s=m.group(0);o=list(rx.sub(r,s,count=1))
        if s.isupper() and len(s)>2:return ''.join(o).upper()
        for i,c in enumerate(s):
            if c.isupper() and i<len(o):o[i]=o[i].upper()
        return ''.join(o)
    return lambda t:rx.sub(f,t)
LAT={
 'rur':[r'\bhadrami\b->hazrami',r'\bhadram(aut|awt)\b->hazramaut',r'\badha\b->azha',r'\bfuzalah\b->fazalah',r'\bmudar\b->muzar',r'\bhawd(hah)?\b->hawz',r'\bramadan\b->ramazan',r'\bwudu\b->wuzu'],
 'kmr':[r'\b(el-)?f[ae]dl->\1fezl',r'\bqadî->qazî',r'\bf(?:udale|ezale)\b->fedale',r'\bd[iî]rar\b->zirar',r'\b(ed-)?(?:dehak|zehak)\b->\1dehhak'],
 'tr':[r'\b(ed-)?dahhak\b->\1dahhâk',r'\bk[aâ]d[ıi]\b->kâdî',r'\bkazı\b->kâdî',r'\bhadrami\b->hadramî',r'\bhadram[uû]t\b->hadramevt',r'\bf(?:adale|adâle|udâle|edale)\b->fedâle',r'\biyâz\b->iyâd'],
 'uz':[r'\b(al-|ibn )?fadl->\1fazl',r'\bhadrami->hazrami',r'\bhadramavt->hazramavt',r'\bmudar\b->muzar'],
 'id':[r'\bdahak\b->dhahhak',r'\bhadrami\b->hadhrami',r'\bhadramaut\b->hadhramaut',r'\bqadi\b->qadhi',r'\bwudhu(nya)?\b->wudu\1'],
 'sw':[r'\bmudhar\b->mudar',r'\bhadhrami\b->hadrami',r'\bhadhram(aut|awt)\b->hadramawt',r'\bhadramaut\b->hadramawt'],
 'ms':[r'\bmudhar\b->mudar',r'\bhadhrami\b->hadrami',r'\bhadhramaut\b->hadramaut',r'\bhadramawt\b->hadramaut',r'\bkadi\b->qadi',r'\bdhirar\b->dirar',r'\bfudalah\b->fadalah',r'\bdhahhak\b->dahhak',r'\bwudu\b->wuduk'],
 'ha':[r'\bfudalah\b->fadalah',r'\bfadhala(h)?\b->fadala\1',r'\bkadi\b->qadi',r'\bmu(?:zar|dhar)\b->mudar',r'\bhadhrami\b->hadrami',r'\bhadhramaut\b->hadramaut',r'\bhadramawt\b->hadramaut',r'\bdhahhak\b->dahhak',r'\biyadh\b->iyad'],
 'es':[r'\bdhahhak\b->dahhak',r'\bhadramí\b->hadrami',r'\bhadramaut\b->hadramawt'],
 'fr':[r'\bdhahhak\b->dahhak',r'\bdahhâk\b->dahhak',r'\biyâd\b->iyad',r'\bqâdî\b->qadi',r'\bhadram[iî]\b->hadrami',r'\bhadhrami\b->hadrami',r'\bhadram(?:aout|aut)\b->hadramawt',r'\badhâ\b->adha'],
 'pt':[r'\bfudalah\b->fadalah'],
 'de':[r'\bmuḍar\b->mudar',r'\bfaḍl\b->fadl'],
 'bs':[r'\bf(?:edala|adale|adalea|edalea)\b->fedale'],
 'sq':[r'\bdahak\b->dahhak',r'\bfadale->fedale'],
 'az':[r'\bqazi\b->qazı',r'\bmuzar\b->mudar'],
 'kmr_':[],
 'kk':[r'рамадан->рамазан'],
 'ml':[r'ഫള്ൽ->ഫദ്ൽ',r'ഫദ്ല്->ഫദ്ൽ',r'ദഹാക്->ദഹ്ഹാക്'],
}
_L={l:[_ci(*x.split('->')) for x in rs] for l,rs in LAT.items()}
_f0=fix
_NEG=re.compile(r'(वसल्लम|अन्हुमा|अन्हु|अन्हा|अलैहिस्सलाम) (ले|लाई|को|का|की|बाट|मा|सँग|कहाँ|माथि)(?![\u0900-\u097f])')
def fix(lang,t):
    t=_f0(lang,t)
    t=re.sub(r'(?<=\S)[ ]{2,}(?=\S)',' ',t)
    if lang=='ne':t=_NEG.sub(lambda m:m.group(1)+m.group(2),t)
    for g in _L.get(lang,[]): t=g(t)
    return t
