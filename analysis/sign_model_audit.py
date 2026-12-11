"""Independent face-mask DP audit of enumerated determinant sign patterns."""
import itertools as it,json,sys
from collections import defaultdict,Counter
from pathlib import Path

def audit(meta,record):
    n,t=meta['n'],meta['t'];groups=meta['groups'];text=record['signs']
    assert len(text)==len(meta['signs'])
    signs={tuple(r['labels']):{'+':1,'-':-1,'0':0}[s] for r,s in zip(meta['signs'],text)}
    def chi(*args):
        v=signs[tuple(sorted(args))]
        return -v if sum(args[i]>args[j] for i in range(3) for j in range(i+1,3))%2 else v
    def ev(a,b,l):return chi(a,b,l)*chi(a,b,n)
    points=[tuple(i for i,g in enumerate(groups) if p in g) for p in range(t)]
    assert {k for k,v in signs.items() if not v}==set(points)
    assert all(signs[0,j,n]==1 for j in range(1,n))
    assert signs[tuple(meta['anchor'])]==1
    for a in range(n+1):
        for b,c,d,e in it.combinations([x for x in range(n+1) if x!=a],4):
            terms={chi(a,b,c)*chi(a,d,e),-chi(a,b,d)*chi(a,c,e),chi(a,b,e)*chi(a,c,d)}
            assert terms=={0} or {-1,1}<=terms
    pairpoint={pair:p for p,triple in enumerate(points) for pair in it.combinations(triple,2)}
    for pair in it.combinations(range(n),2):
        if pair not in pairpoint:pairpoint[pair]=max(pairpoint.values())+1
    faces=[];owners=defaultdict(int);incident=defaultdict(list)
    for tri in it.combinations(range(n),3):
        if not signs[tri]:continue
        if any({-1,1}<={ev(a,b,l) for a,b in it.combinations(tri,2)} for l in range(n) if l not in tri):continue
        f=len(faces);faces.append(tri)
        for p in {pairpoint[pair] for pair in it.combinations(tri,2)}:
            if p<t:incident[p].append(f)
        for h in tri:
            ends=tuple(sorted(pairpoint[pair] for pair in it.combinations(tri,2) if h in pair))
            owners[h,ends]|=1<<f
    assert all(mask.bit_count()<=2 for mask in owners.values())
    shared=[mask for mask in owners.values() if mask.bit_count()==2]
    dp={(0,0):0}
    for p,triple in enumerate(points):
        singles=set()
        for h,direction in it.product(triple,(1,-1)):
            ref=next(i for i in triple if i!=h);kill=0
            for f in incident[p]:
                tri=faces[f]
                if h not in tri or ev(h,next(i for i in tri if i not in triple),ref)==direction:kill|=1<<f
            singles.add(kill)
        allfaces=sum(1<<f for f in incident[p])
        options=[(0,0,0),(allfaces,2,1)]+[(mask,1,0) for mask in singles]
        new={}
        for (killed,d),a in dp.items():
            for mask,ext,doub in options:
                key=killed|mask,d+doub;new[key]=max(new.get(key,-1),a+ext)
        dp=new
    margin=min(9*t-n-3*sum(not(mask&kill) for mask in shared)-4*a+d+(d+1)//2 for (kill,d),a in dp.items())
    assert margin==record['margin'],(margin,record)
    return margin

if __name__=='__main__':
    meta=json.loads(Path(sys.argv[1]).read_text());path=Path(sys.argv[2]);limit=int(sys.argv[3]) if len(sys.argv)>3 else 0
    seen=set();hist=Counter()
    with path.open() as f:
        for line in f:
            rec=json.loads(line);assert rec['signs'] not in seen;seen.add(rec['signs']);hist[audit(meta,rec)]+=1
            if len(seen)%100==0:print(json.dumps(dict(checked=len(seen),minimum=min(hist))),flush=True)
            if limit and len(seen)>=limit:break
    result=dict(all_assertions_passed=True,checked=len(seen),histogram=hist)
    path.with_suffix('.audit.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
