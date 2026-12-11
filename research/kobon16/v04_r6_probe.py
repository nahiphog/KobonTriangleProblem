"""Find small 6-line configurations (3 concurrent at P) with r(P)=6, i.e. all six
sectors at P are triangular cells.  Exact arithmetic.  Then grow them to 16 lines
with extra lines that stay outside a disk around P, and check whether sh stays 6.
"""
import sys
from itertools import combinations
from fractions import Fraction as F

sys.path.insert(0, "research/kobon16")
from v04_engine import analyze, norm_line, inter

P = (F(0), F(0))
# three concurrent lines through the origin: y = 0, y = x, y = -x
CONC = [(0, 1, 0), (1, -1, 0), (1, 1, 0)]

print("== baseline: 3 concurrent + 3 'closing' lines ==")
def test(lines, label=""):
    r = analyze(lines)
    info = r["per_point"]
    Pt = (F(0), F(0))
    key = None
    for Q, i in info.items():
        if i["xy"] == (F(0), F(0)):
            key = i
    return r, key

# candidate closing lines: small integer a,b,c with a*x+b*y+c=0 not through origin
cands = []
for a in range(-4, 5):
    for b in range(-4, 5):
        if a == 0 and b == 0:
            continue
        for c in (-4, -3, -2, -1, 1, 2, 3, 4):
            cands.append(norm_line((a, b, c)))
cands = sorted(set(cands))
print("candidate closing lines:", len(cands))

found = []
# search triples of closing lines with r=6 (all six sectors triangular)
for t in combinations(cands, 3):
    L = CONC + list(t)
    r = analyze(L)
    if not r["ok"]:
        continue
    info = None
    for Q, i in r["per_point"].items():
        if i["xy"] == (F(0), F(0)):
            info = i
    if info is None:
        continue
    if info["r"] == 6 and r["T"] == 6:
        found.append((t, r["sh"], r["S"]))
print("triples with r(P)=6 and T=6:", len(found))
for t, sh, S in found[:12]:
    print("  closing", t, "sh", sh, "S", S)
