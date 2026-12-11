"""Check every CNF clause and independently inspect a determinant sign model."""
import argparse,itertools as it,json
from pathlib import Path

def audit(cnf, model):
    meta=json.loads(cnf.with_suffix('.meta.json').read_text())
    text=model.read_text();assert 's SATISFIABLE' in text
    vals={abs(v):v>0 for line in text.splitlines() if line.startswith('v ')
          for v in map(int,line[2:].split()) if v}
    checked=0
    for line in cnf.read_text().splitlines():
        if line.startswith(('c','p')):continue
        row=list(map(int,line.split()));assert row[-1]==0
        assert any(vals.get(abs(v))==(v>0) for v in row[:-1]),checked
        checked+=1
    n=meta['n'];sgn={tuple(r['lines']):int(vals[r['positive']])-int(vals[r['negative']]) for r in meta['signs']}
    def chi(a,b,c):
        args=(a,b,c);key=tuple(sorted(args))
        v=1 if n in key else sgn[key]
        return -v if sum(args[i]>args[j] for i in range(3) for j in range(i+1,3))%2 else v
    identity_checks=0
    for a in range(n+1):
        for b,c,d,e in it.combinations([x for x in range(n+1) if x!=a],4):
            values={chi(a,b,c)*chi(a,d,e),-chi(a,b,d)*chi(a,c,e),chi(a,b,e)*chi(a,c,d)}
            assert values=={0} or {-1,1}<=values
            identity_checks+=1
    zeros=[key for key,v in sgn.items() if v==0]
    for a,b in it.combinations(zeros,2):assert len(set(a)&set(b))<=1
    dirty=set().union(*map(set,zeros)) if zeros else set()
    faces=[]
    for key,v in sgn.items():
        if not v:continue
        if all(not ({-1,1}<={chi(a,b,l) for a,b in it.combinations(key,2)})
               for l in range(n) if l not in key):faces.append(key)
    assert len(zeros)==meta['triples'] and len(dirty)==meta['dirty']
    assert len(faces)>=meta['triangles_at_least']
    return dict(all_clauses_passed=True,clauses_checked=checked,identity_checks=identity_checks,
                triple_points=zeros,dirty_lines=sorted(dirty),triangles=len(faces),faces=faces,
                geometric_realizability='not established')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('cnf',type=Path);p.add_argument('model',type=Path)
    a=p.parse_args();result=audit(a.cnf,a.model)
    a.model.with_suffix('.audit.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result))
