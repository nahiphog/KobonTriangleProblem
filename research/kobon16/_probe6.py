import sys, os, math, random, time, faulthandler
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sharing_structure_probe as P

faulthandler.dump_traceback_later(10, repeat=True)
random.seed(1)
t = time.time()
ok = 0; bad = 0
for i in range(40):
    Pn = (random.uniform(-1,1), random.uniform(-1,1))
    L = [P.line_through(Pn, random.uniform(0, math.pi)) for _ in range(3)]
    L += [P.randline() for _ in range(13)]
    good, d = P.one_tp_analyze(L)
    ok += good; bad += (not good)
    print(i, good, flush=True)
print("ok", ok, "bad", bad, "elapsed", round(time.time()-t,2))
