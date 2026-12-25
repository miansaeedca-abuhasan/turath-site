#!/usr/bin/env python3
"""Owner files roman-Urdu_1/2, Tamil_1/2, Indonesian_1/2 (25-12-2026): complete Roman-Urdu (`rur`) / Tamil (`ta`) / Indonesian (`id`) translations -> language layers of the existing coll books.
Also tr/de/bs from Turki_1-3, German_1-2, Bosnian_1-2 (25-12-2026, second batch). Same alignment as newlang_merge.py (Arabic 3-word shingles, printed numbers, never guessing). usage: lang3_merge.py <rur|ta|id> <dir with all the json files> [keys]"""
import sys;sys.path.insert(0,'tools/addbook/newlang')
import newlang_merge as nm,ncl3
nm.LANGNAME.update({'rur':'Roman_Urdu','ta':'Tamil','id':'Indonesian','tr':'Turkish','de':'German','bs':'Bosnian'});nm.FIELD.update({'rur':'roman_urdu','ta':'tamil','id':'indonesian','tr':'turkish','de':'german','bs':'bosnian'})
nm.MAP.update({'Mishkat_Al_Masabih':'mishkat','Sahih_Al_Jami_Al_Saghir':'sahihjamiur'})
class _N:
    L=None
    @staticmethod
    def clean(t): return ncl3.clean(t,_N.L)
nm.ncl=_N
if __name__=='__main__':
    _N.L=sys.argv[1];nm.main(sys.argv[1],sys.argv[2],set(sys.argv[3:]) or None)
