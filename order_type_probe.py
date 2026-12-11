"""Probe the sh = 3 configuration of the Kobon triangle problem.

Six lines: A, B, C concurrent at P = (0,0), plus D_A, D_B, D_C through
Q_A on ray A+, Q_B on ray B+, Q_C on ray C+.  The six triangles are
   (A,B,D_A) (A,C,D_A) (B,A,D_B) (B,C,D_B) (C,A,D_C) (C,B,D_C).
sh = 3 needs all six empty: no other of the six lines crosses the open
triangle.  Base lines are exact rationals: A: y=0, B: y=2x, C: y=-2x;
rays A+=(1,0), B+=(1,2), C+=(1,-2) (exact, no normalisation).

Parameters (6): log |PQ_A|, log |PQ_B|, log |PQ_C| and the three
directions theta_A, theta_B, theta_C (mod pi) of D_A, D_B, D_C.
Floats drive a Nelder-Mead search of a smooth emptiness score; the best
point is reconstructed as exact rationals and recounted with Fractions.
"""
from fractions import Fraction
from math import cos, sin, pi, sqrt, tanh, exp
import random
import numpy as np

BASE = ((0, 1, 0), (2, -1, 0), (2, 1, 0))          # A, B, C
TRIS = ((0, 1, 3), (0, 2, 3), (1, 0, 4), (1, 2, 4), (2, 0, 5), (2, 1, 5))
PAIRS = ((0, 1), (0, 2), (1, 2))
TAU = 0.05                                          # sigmoid width


def lines_float(p):
    lu, lv, lw, ta, tb, tc = p
    lu = max(-4.0, min(4.0, lu))
    lv = max(-4.0, min(4.0, lv))
    lw = max(-4.0, min(4.0, lw))
    qs = ((exp(lu), 0.0), (exp(lv), 2 * exp(lv)), (exp(lw), -2 * exp(lw)))
    L = list(BASE)
    for (qx, qy), th in zip(qs, (ta, tb, tc)):
        c, s = cos(th), sin(th)
        L.append((-s, c, s * qx - c * qy))          # normal (-s,c) thru Q
    return L


def meet(a, b):
    d = a[0] * b[1] - a[1] * b[0]
    if abs(d) < 1e-14:
        return None
    return ((a[1] * b[2] - a[2] * b[1]) / d,
            (a[2] * b[0] - a[0] * b[2]) / d)


def margins(L):
    """Per-triangle margin: +1 if empty, else minus the crossing depth.

    A line crosses the OPEN interior iff min(s) < 0 < max(s) at the three
    vertices.  A zero at a vertex (every base line passes through P) is a
    boundary touch, not a crossing.
    """
    out = []
    for tri in TRIS:
        V = []
        bad = False
        for i, j in PAIRS:
            q = meet(L[tri[i]], L[tri[j]])
            if q is None:
                bad = True
                break
            V.append(q)
        if bad:
            out.append(-1000.0)
            continue
        m = 1.0
        for li, l in enumerate(L):
            if li in tri:
                continue
            nrm = sqrt(l[0] * l[0] + l[1] * l[1])
            s = [(l[0] * x + l[1] * y + l[2]) / nrm for x, y in V]
            mx, mn = max(s), min(s)
            if mn < 0 < mx:                         # crosses the interior
                m = min(m, -min(mx, -mn))           # negative depth
        out.append(m)
    return out


def score(p):
    return sum(0.5 * (1.0 + tanh(m / TAU)) for m in margins(lines_float(p)))


def count_float(p, tol=1e-9):
    return sum(1 for m in margins(lines_float(p)) if m > 0.0)


def nelder_mead(f, x0, steps, iters=900, tol=1e-12):
    n = len(x0)
    pts = [np.array(x0, dtype=float)]
    for i in range(n):
        q = pts[0].copy()
        q[i] += steps[i]
        pts.append(q)
    vals = [f(tuple(q)) for q in pts]
    for _ in range(iters):
        idx = sorted(range(n + 1), key=lambda i: -vals[i])   # best first
        pts = [pts[i] for i in idx]
        vals = [vals[i] for i in idx]
        if abs(vals[-1] - vals[0]) < tol:
            break
        c = np.mean(pts[:-1], axis=0)
        xr = c + (c - pts[-1])
        fr = f(tuple(xr))
        if fr > vals[0]:
            xe = c + 2.0 * (c - pts[-1])
            fe = f(tuple(xe))
            if fe > fr:
                pts[-1], vals[-1] = xe, fe
            else:
                pts[-1], vals[-1] = xr, fr
        elif fr > vals[-2]:
            pts[-1], vals[-1] = xr, fr
        else:
            xc = c + 0.5 * (pts[-1] - c)
            fc = f(tuple(xc))
            if fc > vals[-1]:
                pts[-1], vals[-1] = xc, fc
            else:
                for i in range(1, n + 1):
                    pts[i] = pts[0] + 0.5 * (pts[i] - pts[0])
                    vals[i] = f(tuple(pts[i]))
    i = max(range(n + 1), key=lambda k: vals[k])
    return pts[i], vals[i]


# ---------------------------------------------------------------- exact ----
def meet_exact(a, b):
    d = a[0] * b[1] - a[1] * b[0]
    if d == 0:
        return None
    return ((a[1] * b[2] - a[2] * b[1]) / d,
            (a[2] * b[0] - a[0] * b[2]) / d)


def count_exact(L):
    """Exact empty count (Fraction arithmetic)."""
    empt, ok = [], True
    for ti, tri in enumerate(TRIS):
        V = []
        for i, j in PAIRS:
            q = meet_exact(L[tri[i]], L[tri[j]])
            if q is None:
                ok = False
                V = None
                break
            V.append(q)
        if V is None:
            continue
        empty = True
        for li, l in enumerate(L):
            if li in tri:
                continue
            s = [l[0] * x + l[1] * y + l[2] for x, y in V]
            if min(s) < 0 < max(s):
                empty = False
                break
        if empty:
            empt.append(ti)
    return len(empt), empt, ok


def build_exact(pe):
    """pe = (u,v,w,pa,qa,pb,qb,pc,qc) as Fractions."""
    u, v, w, pa, qa, pb, qb, pc, qc = pe
    Q = ((u, 0), (v, 2 * v), (w, -2 * w))
    L = [tuple(Fraction(x) for x in l) for l in BASE]
    for (qx, qy), (p, q) in zip(Q, ((pa, qa), (pb, qb), (pc, qc))):
        L.append((-q, p, q * qx - p * qy))
    return L


def reconstruct(p, D):
    lu, lv, lw, ta, tb, tc = p
    fr = lambda x: Fraction(x).limit_denominator(D)
    pe = [fr(exp(lu)), fr(exp(lv)), fr(exp(lw))]
    for th in (ta, tb, tc):
        pe += [fr(cos(th)), fr(sin(th))]
    return pe


def close_enough(pe, p, tol=1e-7):
    lu, lv, lw, ta, tb, tc = p
    vals = (exp(lu), exp(lv), exp(lw), cos(ta), sin(ta),
            cos(tb), sin(tb), cos(tc), sin(tc))
    return all(abs(float(x) - y) < tol for x, y in zip(pe, vals))


def stable(pe, target):
    """Exact count unchanged by tiny rational kicks (certification)."""
    for s in (1, -1):
        q = list(pe)
        for i in range(len(q)):
            q[i] += Fraction(s, 10 ** 9)
        c, _, _ = count_exact(build_exact(q))
        if c != target:
            return False
    return True


def main():
    random.seed(20261207)
    np.random.seed(20261207)
    steps = (0.5, 0.5, 0.5, 0.4, 0.4, 0.4)

    def randp():
        return (random.uniform(-0.7, 0.7), random.uniform(-0.7, 0.7),
                random.uniform(-0.7, 0.7), random.uniform(0, pi),
                random.uniform(0, pi), random.uniform(0, pi))

    # 1. screen
    pool = []
    best_screen = -1e9
    for _ in range(20000):
        p = randp()
        s = score(p)
        if s > best_screen:
            best_screen = s
        pool.append((s, p))
    pool.sort(key=lambda t: -t[0])
    print("screen: best score %.4f  (best float count %d)"
          % (best_screen, count_float(pool[0][1])))

    # 2. targeted search
    starts = [p for _, p in pool[:8]] + [randp() for _ in range(32)]
    results = []
    for k, p0 in enumerate(starts):
        x, v = nelder_mead(score, p0, steps, iters=900)
        p = tuple(float(z) for z in x)
        results.append((v, count_float(p), p))
        if k % 10 == 0:
            print("  restart %2d: score %.3f float %d/6"
                  % (k, v, count_float(p)), flush=True)
    results.sort(key=lambda t: (-t[1], -t[0]))
    best_f, best_float, best_p = results[0]
    print("float search: best count %d/6, score %.4f" % (best_float, best_f))

    # 3. exact reconstruction + certification
    cand = []
    for v, c, p in results[:12]:
        for D in (10 ** 6, 10 ** 9, 10 ** 12):
            pe = reconstruct(p, D)
            if not close_enough(pe, p):
                continue
            L = build_exact(pe)
            ec, empt, ok = count_exact(L)
            cand.append((ec, v, p, pe, L, empt, ok, D))
            break
    cand.sort(key=lambda t: (-t[0], -t[1]))
    ec, v, p, pe, L, empt, ok, D = cand[0]
    st = stable(pe, ec) if ok else False

    lu, lv, lw, ta, tb, tc = p
    print("\n=== RESULT ===")
    print("best exact count: %d/6   (float %d/6, %s)"
          % (ec, best_float, "stable" if st else "UNSTABLE"))
    print("empty triangles:", [TRIS[i] for i in empt])
    print("all triples proper:", ok)
    print("float params: log u=%.9f log v=%.9f log w=%.9f"
          % (lu, lv, lw))
    print("              thetaA=%.9f thetaB=%.9f thetaC=%.9f" % (ta, tb, tc))
    print("              u=%.9f v=%.9f w=%.9f" % (exp(lu), exp(lv), exp(lw)))
    print("exact params (denominator cap %d):" % D)
    print("   u=%s v=%s w=%s" % (pe[0], pe[1], pe[2]))
    print("   (pA,qA)=(%s,%s) (pB,qB)=(%s,%s) (pC,qC)=(%s,%s)"
          % (pe[3], pe[4], pe[5], pe[6], pe[7], pe[8]))
    print("exact line coefficients (a,b,c):")
    for name, l in zip(("A", "B", "C", "D_A", "D_B", "D_C"), L):
        print("   %-3s (%s, %s, %s)" % (name, l[0], l[1], l[2]))
    print("6/6 reached:", "YES" if ec == 6 else "NO")


if __name__ == "__main__":
    main()
