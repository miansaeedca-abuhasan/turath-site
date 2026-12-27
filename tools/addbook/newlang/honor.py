"""27-12-2026 (Nepali scholar's report): ض was written like a plain D in «رضی اللہ عنہ» («रदियल्लाहु», «રદિયલ્લાહુ»); Urdu / Nepali read it as Z.
Also the Urdu loanwords with ض (Ramadan, wudu, da'if, qadi, fard) in the Nepali layer. Used by relayer.py (coll books) and honor_data.py (data/*.js)."""
import re
RULES={
 'ne':[(r'रदि(?=[यअ]?ल्लाह)','रजि'),('रमदान','रमजान'),('वुदू','वुजू'),('दईफ','जईफ'),('अल-कादी','अल-काजी'),('फर्दुल','फर्जुल'),('इदाफा','इजाफा')],
 'hi':[(r'रदि(?=[यअ]?ल्लाह)','रज़ि'),('वुदू','वुज़ू')],
 'gu':[(r'રદિ(?=[યઅ]?લ્લાહ)','રઝ઼િ'),('વુદૂ','વુઝ઼ૂ')],
}
def fix(lang,t):
    for a,b in RULES.get(lang,[]): t=re.sub(a,b,t)
    return t
