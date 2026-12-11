"""Project sign models onto labeled shared-edge deletion kernels, exactly."""
import itertools as it,json,argparse
from collections import defaultdict
from pathlib import Path
from core_charge_sat import build,save

def project(groups):
    cnf,meta=build(groups,signs_only=True);n,t=meta['n'],meta['t']
    signs={tuple(r['labels']):(r['positive'],r['negative']) for r in meta['signs']}
    cache={}
    def conjunction(lits):
        lits=set(lits);lits.discard(1)
        if -1 in lits or any(-x in lits for x in lits):return -1
        if not lits:return 1
        if len(lits)==1:return next(iter(lits))
        key=tuple(sorted(lits))
        if key in cache:return cache[key]
        z=cnf.var()
        for x in key:cnf.add(-z,x)
        cnf.add(z,*(-x for x in key));cache[key]=z;return z
    def disjunction(lits):return -conjunction([-x for x in lits])
    def chi(*args):
        pair=signs[tuple(sorted(args))]
        return pair[::-1] if sum(args[i]>args[j] for i in range(3) for j in range(i+1,3))%2 else pair
    def ev(a,b,l):return cnf.product(chi(a,b,l),chi(a,b,n))
    points=[tuple(i for i,g in enumerate(groups) if p in g) for p in range(t)]
    pairpoint={pair:p for p,triple in enumerate(points) for pair in it.combinations(triple,2)}
    for pair in it.combinations(range(n),2):
        if pair not in pairpoint:pairpoint[pair]=max(pairpoint.values())+1
    faces={};vertices={};owners=defaultdict(list)
    for tri in it.combinations(range(n),3):
        if tri in points:continue
        pairs=list(it.combinations(tri,2));bad=[]
        for l in range(n):
            if l in tri:continue
            values=[ev(*pair,l) for pair in pairs]
            for a,b in it.permutations(values,2):bad.append(conjunction((a[0],b[1])))
        face=faces[tri]=conjunction([-x for x in bad])
        vertices[tri]={pairpoint[pair] for pair in pairs}
        for h in tri:
            ends=tuple(sorted(pairpoint[pair] for pair in pairs if h in pair))
            owners[h,ends].append(tri)
    projection=[]
    for (host,ends),tris in sorted(owners.items()):
        if len(tris)<2:continue
        present=disjunction([conjunction((faces[a],faces[b])) for a,b in it.combinations(tris,2)])
        if present==-1:continue
        kills=[]
        for p,triple in enumerate(points):
            for h,direction in it.product(triple,(1,-1)):
                ref=next(i for i in triple if i!=h);terms=[]
                for tri in tris:
                    if p not in vertices[tri]:continue
                    if h not in tri:terms.append(faces[tri])
                    else:
                        closing=next(i for i in tri if i not in triple)
                        terms.append(conjunction((faces[tri],ev(h,closing,ref)[0 if direction==1 else 1])))
                kills.append(disjunction(terms))
        projection.append(dict(host=host,ends=ends,present=present,kills=kills))
    meta.update(variables=cnf.n,clauses=len(cnf.clauses),projection=projection,
                projection_kind='shared-edge presence and six deletion choices per multiple point')
    return cnf,meta

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--catalog',required=True);p.add_argument('--index',type=int,default=0);p.add_argument('--out',required=True);a=p.parse_args()
    data=json.loads(Path(a.catalog).read_text());groups=json.loads(data['words'].splitlines()[a.index])['groups']
    cnf,meta=project(groups);summary=save(cnf,meta,a.out);summary.pop('projection')
    with Path(a.out).with_suffix('.projection').open('w') as f:
        f.write(str(len(meta['projection']))+'\n')
        for row in meta['projection']:f.write(' '.join(map(str,[row['host'],*row['ends'],row['present'],*row['kills']]))+'\n')
    print(json.dumps(summary))
