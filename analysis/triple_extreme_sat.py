"""Equivalent determinant predicates for triple points extreme on a support."""
import itertools as it

def extreme_variables(cnf,meta):
    n=meta['n'];groups=meta['groups'];cache={}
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
    signs={tuple(r['labels']):(r['positive'],r['negative']) for r in meta['signs']}
    def chi(*args):
        row=signs[tuple(sorted(args))]
        return row[::-1] if sum(args[i]>args[j] for i in range(3) for j in range(i+1,3))%2 else row
    out=[]
    for p in range(meta['t']):
        tri=[i for i,g in enumerate(groups) if p in g]
        for h in tri:
            ref=next(i for i in tri if i!=h)
            values=[cnf.product(chi(h,k,ref),chi(h,k,n)) for k in range(n) if k not in tri]
            pos=AND(v[0] for v in values);neg=AND(v[1] for v in values)
            out.append(dict(point=p,host=h,variable=-AND([-pos,-neg])))
    return out
