import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sharing_structure_probe as P

t = time.time()
P.one_tp_probe(300)
print("elapsed", round(time.time() - t, 1))
