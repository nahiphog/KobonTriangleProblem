"""Fixed-incidence SAT tests for 72 triangles with three linked triple points."""
import argparse,itertools as it,json
from pathlib import Path
from core_charge_sat import build,binary_sum,save

def encode(kind,threshold,pins=None):
    triples={'collinear':[(0,1,2),(0,3,4),(0,5,6)],
             'path':[(0,1,2),(0,3,4),(3,5,6)],
             'triangle':[(0,1,3),(0,2,4),(1,2,5)]}[kind]
    dirty=max(max(x) for x in triples)+1;n=16
    groups=[[p for p,tri in enumerate(triples) if i in tri] for i in range(n)]
    cnf,meta=build(groups,signs_only=True,pins=pins)
    signs={tuple(r['labels']):(r['positive'],r['negative']) for r in meta['signs']}
    def chi(*args):
        row=signs[tuple(sorted(args))]
        return row[::-1] if sum(args[i]>args[j] for i in range(3) for j in range(i+1,3))%2 else row
    def ev(a,b,l):return cnf.product(chi(a,b,l),chi(a,b,n))
    # Clean lines are interchangeable, so sort their directions within the
    # half-circle fixed by chi(0,j,infinity)>0. No dirty-line ordering is assumed.
    for i,j in it.combinations(range(dirty,n),2):cnf.add(chi(i,j,n)[0])
    if kind=='collinear':
        # Swap the two private lines at each point to sort their directions.
        for i,j in ((1,2),(3,4),(5,6)):cnf.add(chi(i,j,n)[0])
        # Relabel the three point pairs in order along the common line.
        # The existing anchor is chi(0,1,3)>0 and fixes the global reversal.
        for i,j in ((1,3),(1,5),(3,5)):cnf.add(chi(0,i,j)[0])
    faces=[]
    for tri in it.combinations(range(n),3):
        if tri in triples:continue
        f=cnf.var();faces.append(dict(lines=tri,variable=f))
        for l in range(n):
            if l in tri:continue
            values=[ev(a,b,l) for a,b in it.combinations(tri,2)]
            for a,b in it.permutations(values,2):cnf.add(-f,-a[0],-b[1])
    cnf.add(binary_sum(cnf,[r['variable'] for r in faces])(threshold))
    meta.update(kind=kind,triangles_at_least=threshold,faces=faces,variables=cnf.n,clauses=len(cnf.clauses),pinned=pins is not None,
                qualification='necessary determinant-sign model; SAT alone does not establish straight-line realizability')
    return cnf,meta

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('kind',choices=['collinear','path','triangle']);p.add_argument('--triangles',type=int,default=72);p.add_argument('--out',required=True);p.add_argument('--pins');a=p.parse_args()
    pins={tuple(r['labels']):r['sign'] for r in json.loads(Path(a.pins).read_text())} if a.pins else None
    cnf,meta=encode(a.kind,a.triangles,pins);summary=save(cnf,meta,a.out);print(json.dumps(summary))
