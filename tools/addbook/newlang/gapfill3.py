#!/usr/bin/env python3
"""gapfill.py for the Roman-Urdu / Tamil / Indonesian layers (same equal-gap ordered pairing, Jaccard >= 0.8). usage: gapfill3.py <rur|ta|id> <dir> [keys]"""
import sys;sys.path.insert(0,'tools/addbook/newlang')
import lang3_merge as L3,gapfill as G
G.ncl=L3._N
if __name__=='__main__':
    L3._N.L=sys.argv[1];G.main(sys.argv[1],sys.argv[2],sys.argv[3:] or None)
