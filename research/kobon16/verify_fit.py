import sys, numpy as np
sys.path.insert(0, r"research/kobon16")
from augment import base_triangles, inter, crosses

arr = np.load(r"research/kobon16/hit9_lines.npy")
lines = []
for x1, y1, x2, y2 in arr:
    A = y2 - y1; B = x1 - x2; C = -(A*x1 + B*y1)
    lines.append((A, B, C))
print("n", len(lines))
T = len(base_triangles(lines))
print("float triangle count", T)

# pairwise concurrency checks for nested multiline points from the table
groups = [[1,5,8],[2,4,6,9],[3,5,9],[3,4,6],[2,5,8],[2,6,9],[2,4,9],[3,7],[3,6],[2,5],[2,6],[2,4,6],[3,5]]
def inter2(L1,L2):
    a1,b1,c1=L1; a2,b2,c2=L2
    D=a1*b2-a2*b1
    if abs(D)<1e-12: return None
    return ((b1*c2-b2*c1)/D,(c1*a2-c2*a1)/D)
for g in groups:
    P = inter2(lines[g[0]-1], lines[g[1]-1])
    if P is None: continue
    errs = []
    for h in g[2:]:
        A,B,C = lines[h-1]
        errs.append(abs(A*P[0]+B*P[1]+C))
    if max(errs) < 1e-3:
        print("concurrent", g, "max residual", max(errs))
