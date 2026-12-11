"""Finite relaxation for adding clean lines to a four-triple dirty core.

Every internal shared edge survives from the core. External shared legs destroy
the core triangular sectors they occupy. We retain only those necessary local
constraints, permitting arbitrary clean-line completions. This is an upper
bound calculation, not a realizability test.
"""
import json
import sys
from itertools import combinations
from pathlib import Path
from collections import Counter


def core(n,word,expected_triples=4):
    order=list(range(n)); events=[]; along=[[] for _ in order]; pair={}
    for p,(g,m) in enumerate(word):
        group=order[g:g+m]
        assert len(group)==m and group==sorted(group)
        for i,j in combinations(group,2):
            assert (i,j) not in pair
            pair[i,j]=pair[j,i]=p
        events.append(group)
        for i in group:
            along[i].append(p)
        order[g:g+m]=group[::-1]
    assert order==list(range(n))[::-1]
    assert len(pair)==n*(n-1)
    multi=[p for p,e in enumerate(events) if len(e)==3]
    assert len(multi)==expected_triples and all(any(i in events[p] for p in multi) for i in range(n))
    segments={(i,min(a,b),max(a,b)):[] for i in range(n) for a,b in zip(along[i],along[i][1:])}
    faces=[]; sectors={p:[0]*6 for p in multi}
    for tri in combinations(range(n),3):
        vertices={pair[i,j] for i,j in combinations(tri,2)}
        if len(vertices)!=3:
            continue
        edges=[]
        for i in tri:
            a,b=sorted(pair[i,j] for j in tri if i!=j)
            edges.append((i,a,b))
        if not all(e in segments for e in edges):
            continue
        face=len(faces);faces.append((tri,sorted(vertices)))
        for edge in edges:
            segments[edge].append(face)
        for p in vertices & set(multi):
            rays=[]
            for i,a,b in edges:
                if p not in (a,b):
                    continue
                other=b if a==p else a
                rays.append(events[p].index(i)+(3 if other>p else 0))
            i,j=sorted(rays)
            assert j-i in (1,5), (word,p,rays)
            sector=i if j-i==1 else 5
            assert not sectors[p][sector]
            sectors[p][sector]=1<<face
    assert all(len(fs)<=2 for fs in segments.values())
    shared=[sum(1<<f for f in fs) for fs in segments.values() if len(fs)==2]
    relevant=0
    for mask in shared:
        relevant|=mask
    raw_sectors=sectors
    sectors={p:[face&relevant for face in row] for p,row in raw_sectors.items()}
    return dict(n=n,events=events,multi=multi,along=along,faces=faces,sectors=sectors,
                raw_sectors=raw_sectors,shared=shared)


def optimize(data):
    # (destroyed core triangles, number of double-external points) -> (a, choices)
    dp={(0,0):(0,[])}
    for p in data['multi']:
        sectors=data['sectors'][p]
        # The clean closing line cuts three consecutive rays before their core
        # vertices. All four sectors incident to those rays lose core faces.
        single=[sectors[(i-2)%6]|sectors[(i-1)%6]|sectors[i]|sectors[(i+1)%6] for i in range(6)]
        # For equal external count and double-point count, killing fewer core
        # faces can only worsen the lower bound. Keep inclusion-minimal masks.
        minimal={mask for mask in single if not any(other!=mask and (other&mask)==other for other in single)}
        choices=[(0,0,0,())]+[(mask,1,0,(single.index(mask),)) for mask in sorted(minimal)]+[(single[0]|single[3],2,1,(0,3))]
        nxt={}
        for (kill,d),(a,path) in dp.items():
            for mask,ext,double,rays in choices:
                key=(kill|mask,d+double)
                if key not in nxt or a+ext>nxt[key][0]:
                    nxt[key]=(a+ext,path+[rays])
        dp=nxt
    best=None
    for (kill,d),(a,path) in dp.items():
        internal=sum(not(mask&kill) for mask in data['shared'])
        credit=d+(d+1)//2
        margin=9*len(data['multi'])-data['n']-3*internal-4*a+credit
        if best is None or margin<best['margin']:
            best=dict(margin=margin,internal=internal,external=a,double_points=d,
                      tail_credit=credit,killed=kill,choices=path,states=len(dp))
    return best


def signature(data):
    """Relabel relevant face bits by first occurrence; preserve all constraints."""
    rename={}; rows=[]
    for p in data['multi']:
        row=[]
        for bit in data['sectors'][p]:
            if bit and bit not in rename:
                rename[bit]=1<<len(rename)
            row.append(rename.get(bit,0))
        rows.append(tuple(row))
    shared=[]
    for mask in data['shared']:
        bits=[1<<i for i in range(mask.bit_length()) if mask&(1<<i)]
        assert all(bit in rename for bit in bits)
        shared.append(sum(rename[bit] for bit in bits))
    return tuple(rows),tuple(sorted(shared))


if __name__=='__main__':
    n=int(sys.argv[1]);source=Path(sys.argv[2]);limit=int(sys.argv[3]) if len(sys.argv)>3 else None
    expected_triples=int(sys.argv[4]) if len(sys.argv)>4 else 4
    count=0;hist=Counter();worst=None;cache={}
    for line in source.open():
        word=json.loads(line);data=core(n,word,expected_triples);key=signature(data)
        if key not in cache:
            if len(cache)>=50000:
                cache.clear()
            cache[key]=optimize(data)
        result=cache[key]
        count+=1;hist[result['margin']]+=1
        if count%10000==0:
            print(json.dumps(dict(progress=count,histogram=dict(hist))),flush=True)
        if worst is None or result['margin']<worst['result']['margin']:
            worst=dict(word=word,result=result)
            print(json.dumps(dict(checked=count,new_worst=worst)),flush=True)
        if limit and count>=limit:
            break
    result=dict(n=n,checked=count,cached_relaxations=len(cache),complete_input=not limit,histogram=dict(hist),worst=worst)
    source.with_suffix('.relaxation.json').write_text(json.dumps(result,indent=2))
    print(json.dumps({k:v for k,v in result.items() if k!='worst'}))
