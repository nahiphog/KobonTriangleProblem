"""Three-triple SAT model with exact face variables and proved sharing cuts."""
import argparse,itertools as it,json,math
from collections import defaultdict
from pathlib import Path
from three_type_sat import encode
from core_charge_sat import save

def strengthen(kind,threshold,pins=None):
    cnf,meta=encode(kind,threshold,pins);n=16;cache={}
    def conjunction(lits):
        values=set(lits);values.discard(1)
        if -1 in values or any(-x in values for x in values):return -1
        if not values:return 1
        if len(values)==1:return next(iter(values))
        key=tuple(sorted(values))
        if key in cache:return cache[key]
        z=cnf.var()
        for x in key:cnf.add(-z,x)
        cnf.add(z,*(-x for x in key));cache[key]=z;return z
    def disjunction(lits):return -conjunction([-x for x in lits])
    signs={tuple(r['labels']):(r['positive'],r['negative']) for r in meta['signs']}
    def chi(*args):
        pair=signs[tuple(sorted(args))]
        return pair[::-1] if sum(args[i]>args[j] for i in range(3) for j in range(i+1,3))%2 else pair
    def ev(a,b,l):return cnf.product(chi(a,b,l),chi(a,b,n))
    triples=[tuple(i for i,g in enumerate(meta['groups']) if p in g) for p in range(3)]
    pairpoint={pair:p for p,tri in enumerate(triples) for pair in it.combinations(tri,2)}
    for pair in it.combinations(range(n),2):
        if pair not in pairpoint:pairpoint[pair]=max(pairpoint.values())+1
    owners=defaultdict(list)
    for row in meta['faces']:
        tri=tuple(row['lines']);f=row['variable'];pairs=list(it.combinations(tri,2));bad=[]
        for l in range(n):
            if l in tri:continue
            values=[ev(a,b,l) for a,b in pairs]
            for a,b in it.permutations(values,2):bad.append(conjunction((a[0],b[1])))
        actual=conjunction([-x for x in bad]);cnf.add(-f,actual);cnf.add(f,-actual)
        for h in tri:
            ends=tuple(sorted(pairpoint[pair] for pair in pairs if h in pair));owners[h,ends].append(f)
    shared=[]
    for (host,ends),fs in sorted(owners.items()):
        if len(fs)<2:continue
        present=disjunction([conjunction((a,b)) for a,b in it.combinations(fs,2)])
        if present==-1:continue
        shared.append(dict(host=host,ends=ends,variable=present))
    count=cnf.counter([r['variable'] for r in shared],7)
    lower=4 if kind=='triangle' else 3
    if threshold>=72:cnf.add(count[lower])
    cnf.add(-count[7])
    meta.update(shared=shared,face_variables_exact=True,sharing_upper=6,
                sharing_lower=lower if threshold>=72 else 0,variables=cnf.n,clauses=len(cnf.clauses),
                cuts='s<=6; for T>=72, 4s>=19-c from endpoint parity and 3T=215-m+s')
    return cnf,meta

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('kind');p.add_argument('--triangles',type=int,default=72);p.add_argument('--out',required=True);p.add_argument('--pins');a=p.parse_args()
    pins={tuple(r['labels']):r['sign'] for r in json.loads(Path(a.pins).read_text())} if a.pins else None
    cnf,meta=strengthen(a.kind,a.triangles,pins);print(json.dumps(save(cnf,meta,a.out)))
