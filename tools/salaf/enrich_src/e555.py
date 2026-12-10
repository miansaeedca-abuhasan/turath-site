import sys,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'));sys.path.insert(0,'tools/salaf')
from xadd import add
add(555,'دیگر کتب میں ان کا ذکر',[
('ابن سعد لکھتے ہیں: قرہ بن خالد سدوسی کی کنیت ابو خالد تھی اور وہ ثقہ تھے۔','sh146',6018),
])
