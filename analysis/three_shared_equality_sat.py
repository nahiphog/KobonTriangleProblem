"""Necessary equality conditions for T=72 and exactly three shared edges.

Only collinear/path incidence. SAT remains a sign relaxation.
"""
import itertools as it,json,argparse
from collections import defaultdict
from three_type_shared_sat import strengthen
from core_charge_sat import save
from triple_extreme_sat import extreme_variables

def build(kind):
    assert kind in ('collinear','path')
    cnf,meta=strengthen(kind,72);n=16
    groups=meta['groups'];dirty={i for i,g in enumerate(groups) if g}
    triples=[tuple(i for i,g in enumerate(groups) if p in g) for p in range(3)]
    pairpoint={pair:p for p,tri in enumerate(triples) for pair in it.combinations(tri,2)}
    for pair in it.combinations(range(n),2):
        if pair not in pairpoint:pairpoint[pair]=max(pairpoint.values())+1
    reverse={p:pair for pair,p in pairpoint.items() if p>=3}
    signs={tuple(r['labels']):(r['positive'],r['negative']) for r in meta['signs']}
    def chi(*args):
        row=signs[tuple(sorted(args))]
        return row[::-1] if sum(args[i]>args[j] for i in range(3) for j in range(i+1,3))%2 else row
    def ev(a,b,l):return cnf.product(chi(a,b,l),chi(a,b,n))
    atpoint=defaultdict(list);atclean=defaultdict(list);external=[]
    for row in meta['shared']:
        h=row['host'];ends=row['ends'];z=row['variable']
        multi=[p for p in ends if p<3];simple=[p for p in ends if p>=3]
        if len(multi)!=1 or len(simple)!=1:cnf.add(-z);continue
        p=multi[0];closing=next(i for i in reverse[simple[0]] if i!=h)
        if closing in dirty:cnf.add(-z);continue
        atpoint[p].append(z);atclean[closing].append(z)
        ref=next(i for i in triples[p] if i!=h);side=ev(h,ref,closing)
        for k in range(n):
            if k in (h,closing):continue
            value=ev(h,k,closing)
            cnf.add(-z,-side[0],value[0]);cnf.add(-z,-side[1],value[1])
        external.append(dict(variable=z,host=h,point=p,closing=closing))
    for p in range(3):
        xs=atpoint[p];cnf.add(*xs)
        for a,b in it.combinations(xs,2):cnf.add(-a,-b)
    for xs in atclean.values():
        for a,b in it.combinations(xs,2):cnf.add(-a,-b)
    extreme=extreme_variables(cnf,meta)
    for p in range(3):
        xs=[r['variable'] for r in extreme if r['point']==p];cnf.add(*xs)
        for a,b in it.combinations(xs,2):cnf.add(-a,-b)
    meta.update(variables=cnf.n,clauses=len(cnf.clauses),equality_external_legs=external,
                triple_extremes=extreme,equality_scope='T=72,s=3: three external legs, one per point, distinct clean closing lines, terminal leg endpoints; each triple extreme on exactly one non-host support')
    return cnf,meta

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('kind');p.add_argument('--out',required=True);a=p.parse_args()
    cnf,meta=build(a.kind);print(json.dumps(save(cnf,meta,a.out)))
