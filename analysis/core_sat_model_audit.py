"""Independent semantic audit of a SAT core-charge model."""
import itertools as it,json,sys
from collections import defaultdict
from pathlib import Path

def audit(path,model):
    meta=json.loads(path.with_suffix('.meta.json').read_text());text=model.read_text()
    assert 's SATISFIABLE' in text
    vals={abs(v):v>0 for line in text.splitlines() if line.startswith('v ')
          for v in map(int,line[2:].split()) if v}
    def truth(lit):return vals[abs(lit)]==(lit>0)
    clauses=0
    for line in path.read_text().splitlines():
        if line.startswith(('c','p')):continue
        row=list(map(int,line.split()));assert row[-1]==0
        assert any(truth(v) for v in row[:-1]);clauses+=1
    n,t=meta['n'],meta['t'];groups=meta['groups']
    signs={tuple(r['labels']):int(truth(r['positive']))-int(truth(r['negative'])) for r in meta['signs']}
    def chi(*args):
        v=signs[tuple(sorted(args))]
        return -v if sum(args[i]>args[j] for i in range(3) for j in range(i+1,3))%2 else v
    def ev(a,b,l):return chi(a,b,l)*chi(a,b,n)
    for a in range(n+1):
        for b,c,d,e in it.combinations([x for x in range(n+1) if x!=a],4):
            terms={chi(a,b,c)*chi(a,d,e),-chi(a,b,d)*chi(a,c,e),chi(a,b,e)*chi(a,c,d)}
            assert terms=={0} or {-1,1}<=terms
    triples=[tuple(i for i,g in enumerate(groups) if p in g) for p in range(t)]
    assert {k for k,v in signs.items() if not v}==set(triples)
    pairpoint={pair:p for p,triple in enumerate(triples) for pair in it.combinations(triple,2)}
    for pair in it.combinations(range(n),2):
        if pair not in pairpoint:pairpoint[pair]=max(pairpoint.values())+1
    allfaces={tri for tri in it.combinations(range(n),3) if signs[tri] and all(
        not ({-1,1}<={ev(a,b,l) for a,b in it.combinations(tri,2)}) for l in range(n) if l not in tri)}
    surviving=set(allfaces);a=d=0;chosen=[]
    for p,row in meta['virtual'].items():
        p=int(p);single=[x for x in row['singles'] if truth(x['variable'])]
        double=truth(row['double']);none=truth(row['none'])
        assert int(none)+len(single)+int(double)==1
        a+=len(single)+2*double;d+=double
        if none:continue
        triple=triples[p]
        for tri in list(surviving):
            if p not in {pairpoint[pair] for pair in it.combinations(tri,2)}:continue
            if double:surviving.remove(tri);continue
            h=single[0]['host'];direction=single[0]['direction'];ref=next(i for i in triple if i!=h)
            if h not in tri or ev(h,next(i for i in tri if i not in triple),ref)==direction:surviving.remove(tri)
        chosen.append(dict(point=p,choice='double' if double else single[0]))
    selected={tuple(r['lines']) for r in meta['faces'] if truth(r['variable'])}
    assert selected<=surviving
    owners=defaultdict(list)
    for tri in surviving:
        for h in tri:
            ends=tuple(sorted(pairpoint[pair] for pair in it.combinations(tri,2) if h in pair))
            owners[h,ends].append(tri)
    J=sum(len(fs)>=2 for fs in owners.values());bad_edges=sum(len(fs)>2 for fs in owners.values())
    for row in meta['shared']:
        if truth(row['variable']):assert len(owners[row['host'],tuple(row['ends'])])>=2
    margin=9*t-n-3*J-4*a+d+(d+1)//2
    assert margin<=meta['margin_at_most']
    result=dict(all_clauses_passed=True,clauses=clauses,sign_identities_passed=True,
                core_faces=len(allfaces),surviving_faces=len(surviving),shared=J,external=a,double_points=d,
                margin=margin,edges_with_more_than_two_faces=bad_edges,choices=chosen,
                geometric_realizability='not established')
    return result

if __name__=='__main__':
    path,model=map(Path,sys.argv[1:]);result=audit(path,model)
    model.with_suffix('.audit.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
