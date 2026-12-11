"""Necessary external-continuation credits for 72-triangle sign searches."""
import itertools as it,argparse,json
from collections import defaultdict
from three_type_shared_sat import strengthen
from core_charge_sat import binary_sum,save

def build(kind,threshold=72,pins=None,cuts=True,safe=False,pairing=False):
    cnf,meta=strengthen(kind,threshold,pins);n=16;cache={}
    def AND(xs):
        xs=set(xs);xs.discard(1)
        if -1 in xs or any(-x in xs for x in xs):return -1
        if not xs:return 1
        if len(xs)==1:return next(iter(xs))
        key=tuple(sorted(xs))
        if key not in cache:
            z=cnf.var()
            for x in key:cnf.add(-z,x)
            cnf.add(z,*(-x for x in key));cache[key]=z
        return cache[key]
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
    unsafe=defaultdict(list)
    if safe:
        for face in meta['faces']:
            tri=face['lines'];vertices={pairpoint[tuple(sorted(pair))] for pair in it.combinations(tri,2)}
            for h in tri:
                ends=tuple(sorted(pairpoint[tuple(sorted((h,k)))] for k in tri if k!=h))
                third,=vertices-set(ends)
                if third<3:unsafe[h,ends].append(face['variable'])
    external=[];byhost=defaultdict(list)
    for row in meta['shared']:
        h=row['host'];ends=row['ends'];z=row['variable']
        multi=[p for p in ends if p<3];simple=[p for p in ends if p>=3]
        if len(multi)!=1 or len(simple)!=1:continue
        p=multi[0];closing=next(i for i in reverse[simple[0]] if i!=h)
        if closing in dirty and not safe:continue
        safe_bit=AND([z,*(-f for f in unsafe[h,tuple(ends)])]) if safe else z
        ref=next(i for i in triples[p] if i!=h);side=ev(h,ref,closing)
        terminal=AND([cnf.product(side,ev(h,k,closing))[0] for k in range(n) if k not in (h,closing)])
        tail=AND([safe_bit,-terminal]);byhost[h].append(tail)
        external.append(dict(host=h,point=p,closing=closing,shared=z,safe=safe_bit,external=closing not in dirty,terminal=terminal,tail=tail))
    hosts=[dict(host=h,variable=-AND([-x for x in xs])) for h,xs in sorted(byhost.items())]
    S=[r['variable'] for r in meta['shared']];A=[r['shared'] for r in external if r['external']]
    K=[r['tail'] for r in external];H=[r['variable'] for r in hosts];L=19-len(dirty)
    if cuts:
        assert threshold>=72
        cnf.add(binary_sum(cnf,S*3+A+[-x for x in K]+[-x for x in H])(L+len(K)+len(H)))
        cnf.add(binary_sum(cnf,S*6+A*2+[-x for x in K]*3)(2*L+3*len(K)))
        if pairing:
            assert safe
            pair_bound=2 if kind=='collinear' else 1
            cnf.add(binary_sum(cnf,S*3+A+[-x for x in K]*2)(L-pair_bound+2*len(K)))
    meta.update(variables=cnf.n,clauses=len(cnf.clauses),external_continuations=external,continuation_hosts=hosts,
                continuation_cuts=cuts,safe_internal_continuations=safe,safe_tail_pairing_cut=pairing,continuation_inequalities=['3s+a-K-H>=19-c','6s+2a-3K>=38-2c'])
    return cnf,meta

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('kind');p.add_argument('--out',required=True)
    p.add_argument('--safe',action='store_true');p.add_argument('--pairing',action='store_true');a=p.parse_args()
    cnf,meta=build(a.kind,safe=a.safe or a.pairing,pairing=a.pairing);print(json.dumps(save(cnf,meta,a.out)))
