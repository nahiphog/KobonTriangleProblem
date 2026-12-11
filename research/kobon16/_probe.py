import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sharing_bound_test as S

t = time.time()
for name, gen in (('A', S.sample_caseA), ('B', S.sample_caseB)):
    ok = 0; fail = 0
    for _ in range(40):
        L = gen()
        if L is None:
            continue
        d = S.analyze(L)
        if d is None:
            fail += 1
        else:
            ok += 1
    print(name, 'ok', ok, 'fail', fail, 'elapsed', round(time.time() - t, 2), flush=True)
