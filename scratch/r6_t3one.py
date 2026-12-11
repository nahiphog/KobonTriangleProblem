import random, math
random.seed(1)
def inter(L,i,j):
    a,b=L[i],L[j]; d=a[0]*b[1]-a[1]*b[0]
    if abs(d)<1e-12: return None
    return ((a[1]*b[2]-a[2]*b[1])/d,(a[2]*b[0]-a[0]*b[2])/d)
def line_through(P,Q):
    x1,y1=P; x2,y2=Q
    return (y1-y2,x2-x1,x1*y2-x2*y1)
def norm(l):
    a,b,c=l; s=math.hypot(a,b)
    return (a/s,b/s,c/s)
P=(0.0,0.0)
angs=[0,math.pi/3,2*math.pi/3]
A=[(math.sin(t),-math.cos(t),0.0) for t in angs]  # lines through origin with direction angle t: normal (-sin,cos)? 
A=[(math.sin(t),-math.cos(t),0.0) for t in angs]
# check each passes origin: a*0+b*0+c=0 yes
def randline():
    while True:
        a=random.uniform(-1,1); b=random.uniform(-1,1); c=random.uniform(-1,1)
        if math.hypot(a,b)>0.05:
            return norm((a,b,c))
def count(L):
    n=len(L); pts={}
    for i,j in __import__('itertools').combinations(range(n),2):
        q=inter(L,i,j)
        if q is None: return None
        pts[(i,j)]=q; pts[(j,i)]=q
    tps=[]
    for a,b,c in __import__('itertools').combinations(range(n),3):
        if abs(pts[(a,b)][0]-pts[(a,c)][0])<1e-9 and abs(pts[(a,b)][1]-pts[(a,c)][1])<1e-9:
            tps.append((a,b,c))
    per={i:sorted([(pts[(i,j)],j) for j in range(n) if j!=i]) for i in range(n)}
    pos=[{} for _ in range(n)]
    for i in range(n):
        blk=-1; last=None
        for q,j in per[i]:
            if last is None or abs(q[0]-last[0])>1e-9 or abs(q[1]-last[1])>1e-9:
                blk+=1; last=q
            pos[i][j]=blk
    tri=[]
    for a,b,c in __import__('itertools').combinations(range(n),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        tri.append((a,b,c))
    return tri,tps,pts
best=0; examples=[]
for trial in range(20000):
    L=A+[randline() for _ in range(3)]
    r=count(L)
    if r is None: continue
    tri,tps,pts=r
    sec=[t for t in tri if P in [pts[(t[0],t[1])],pts[(t[0],t[2])],pts[(t[1],t[2])]]]
    if len(sec)>best:
        best=len(sec); examples=[(len(sec),len(tps),L,sec)]
        print("new best r",len(sec),"t3",len(tps),"sec",sec)
    if len(sec)==6:
        print("FOUND r=6 t3=",len(tps),"L=",L)
        break
print("best",best)
