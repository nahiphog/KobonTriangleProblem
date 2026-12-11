print("Parallel-corrected case check (T=73): B=16-3t3-2P, m=5-3t3-2P+sh, contradiction if B>3m")
for t3 in range(1, 8):
    for P in range(0, 9):
        B = 16 - 3*t3 - 2*P
        if B <= 0:
            continue
        worst = None
        for sh in range(0, 2*t3+1):
            m = 5 - 3*t3 - 2*P + sh
            if m < 0:
                continue
            ok = B > 3*m
            if not ok:
                worst = (sh, m)
        if worst is None:
            print("t3=%d P=%d B=%d : all sh in [0,2t3] contradict (or m<0)" % (t3, P, B))
        else:
            print("t3=%d P=%d B=%d : SURVIVES at sh,m=%s" % (t3, P, B, worst))
print()
print("Same for T=74: m=2-3t3-2P+sh")
for t3 in range(1, 8):
    for P in range(0, 9):
        B = 16 - 3*t3 - 2*P
        if B <= 0:
            continue
        worst = None
        for sh in range(0, 2*t3+1):
            m = 2 - 3*t3 - 2*P + sh
            if m < 0:
                continue
            ok = B > 3*m
            if not ok:
                worst = (sh, m)
        if worst is not None:
            print("t3=%d P=%d : T=74 SURVIVES at sh,m=%s" % (t3, P, worst))
