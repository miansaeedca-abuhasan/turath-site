# data/safar is the only copy now; this just re-creates list.json/buckets from itself (use after hand edits of a bucket)
import sys;sys.path.insert(0,'tools/safar')
from common import *
save_full(load_full())
