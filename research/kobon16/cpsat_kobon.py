"""CP-SAT model of simple line arrangements via allowable sequences.

Crossing times t[i][j] are a permutation of 0..N-1.  For i<j<k the outer
crossing t[i][k] must be the median of the three (the allowable-sequence
condition).  A triple is a triangular face iff no other wire crosses any of
its three wires between the first and last crossing of the triple.
"""
import sys
from ortools.sat.python import cp_model


def build(n, K, timeout=60.0, workers=8):
    N = n * (n - 1) // 2
    m = cp_model.CpModel()
    t = {}
    for i in range(n):
        for j in range(i + 1, n):
            t[i, j] = m.NewIntVar(0, N - 1, f"t_{i}_{j}")
    m.AddAllDifferent(list(t.values()))

    # allowable-sequence condition: for i<j<k the outer crossing t[i,k]
    # is the median, i.e. t[i,j] < t[i,k] < t[j,k] or t[j,k] < t[i,k] < t[i,j]
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                a, b, c = t[i, j], t[i, k], t[j, k]
                left = m.NewBoolVar("")
                m.Add(a < b).OnlyEnforceIf(left)
                m.Add(b < c).OnlyEnforceIf(left)
                m.Add(c < b).OnlyEnforceIf(left.Not())
                m.Add(b < a).OnlyEnforceIf(left.Not())

    oks = []
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                bads = []
                for a, b, c in ((i, j, k), (j, i, k), (k, i, j)):
                    lo = m.NewIntVar(0, N - 1, "")
                    hi = m.NewIntVar(0, N - 1, "")
                    uab, vab = (a, b) if a < b else (b, a)
                    uac, vac = (a, c) if a < c else (c, a)
                    m.AddMinEquality(lo, [t[uab, vab], t[uac, vac]])
                    m.AddMaxEquality(hi, [t[uab, vab], t[uac, vac]])
                    for l in range(n):
                        if l in (i, j, k):
                            continue
                        ual, val = (a, l) if a < l else (l, a)
                        tv = t[ual, val]
                        ge = m.NewBoolVar("")
                        le = m.NewBoolVar("")
                        m.Add(tv >= lo).OnlyEnforceIf(ge)
                        m.Add(tv < lo).OnlyEnforceIf(ge.Not())
                        m.Add(tv <= hi).OnlyEnforceIf(le)
                        m.Add(tv > hi).OnlyEnforceIf(le.Not())
                        bad = m.NewBoolVar("")
                        m.AddBoolAnd([ge, le]).OnlyEnforceIf(bad)
                        m.AddBoolOr([ge.Not(), le.Not()]).OnlyEnforceIf(bad.Not())
                        bads.append(bad)
                badall = m.NewBoolVar("")
                m.AddBoolOr(bads).OnlyEnforceIf(badall)
                m.AddBoolAnd([x.Not() for x in bads]).OnlyEnforceIf(badall.Not())
                ok = m.NewBoolVar("")
                m.Add(badall + ok == 1)
                oks.append(ok)
    m.Add(sum(oks) >= K)

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = timeout
    solver.parameters.num_search_workers = workers
    st = solver.Solve(m)
    status = solver.StatusName(st)
    count = int(sum(solver.Value(x) for x in oks)) if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None
    return status, count, solver, t, oks


if __name__ == "__main__":
    n = int(sys.argv[1]); K = int(sys.argv[2]); timeout = float(sys.argv[3]) if len(sys.argv) > 3 else 60
    status, count, solver, t, oks = build(n, K, timeout)
    print("n", n, "K", K, "status", status, "achieved", count, "wall", solver.WallTime())
    if status in ("OPTIMAL", "FEASIBLE"):
        N = n * (n - 1) // 2
        arr = sorted(((solver.Value(v), key) for key, v in t.items()))
        print(arr[:20])
