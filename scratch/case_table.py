from math import ceil

print("Assumes only triple points (no higher multiplicities), no parallels.")
print("S = 224 - 3*t3;  m = S + sh - 3T;  A = 16 - 3*t3 (lines avoiding all TPs);")
print("q <= m;  S_single >= A - q >= A - m;  S_single <= 2m.  Contradiction iff A - m > 2m.")
print()
for T in (73, 74):
    print("="*100)
    print("T =", T, " 3T =", 3*T)
    for t3 in range(1, 8):
        S = 224 - 3*t3
        A = 16 - 3*t3
        row = []
        for sh in range(0, 2*t3+1):
            m = S + sh - 3*T
            qmax = m
            if m < 0:
                row.append((sh, m, "m<0 IMPOSSIBLE"))
                continue
            smin = A - qmax
            smax = 2*m
            ok = smin > smax
            row.append((sh, m, smin, smax, "CONTRADICTION" if ok else "survives"))
        print("t3=%d  S=%d  A=%d" % (t3, S, A))
        for r in row:
            print("     sh=" + "  ".join(str(x) for x in r))
        # minimal sh avoiding contradiction, if any
        surv = [r[0] for r in row if len(r) == 5 and r[4] == "survives"]
        print("     sh values (<=2t3) that survive:", surv if surv else "none")
    print()
