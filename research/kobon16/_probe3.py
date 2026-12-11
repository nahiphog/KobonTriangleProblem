import sys, os, faulthandler
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sharing_bound_test as S

faulthandler.dump_traceback_later(6, repeat=True)
L = S.sample_caseA()
d = S.analyze(L)
print("done", None if d is None else (d['case'], d['sh']))
