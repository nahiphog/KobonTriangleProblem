"""Compare sign predicates and virtual deletions to the separate wiring engine."""
import itertools as it,json,sys
from pathlib import Path
from core_charge_sat import word_fixture
from four_core_relaxation import core

def check(n,word,t):
    groups,sgn=word_fixture(n,word);data=core(n,word,t)
    def chi(*args):
        v=sgn[tuple(sorted(args))]
        return -v if sum(args[i]>args[j] for i in range(3) for j in range(i+1,3))%2 else v
    def ev(a,b,l):return chi(a,b,l)*chi(a,b,n)
    faces=[]
    for tri in it.combinations(range(n),3):
        if not sgn[tri]:continue
        if all(not ({-1,1}<={ev(a,b,l) for a,b in it.combinations(tri,2)})
               for l in range(n) if l not in tri):faces.append(tri)
    assert set(faces)=={tuple(tri) for tri,vertices in data['faces']}
    for p in data['multi']:
        triple=tuple(data['events'][p]);actual=set()
        for h,direction in it.product(triple,(1,-1)):
            ref=next(i for i in triple if i!=h);mask=0
            for f,(tri,vertices) in enumerate(data['faces']):
                if p not in vertices:continue
                if h not in tri:mask|=1<<f
                else:
                    closing=next(i for i in tri if i not in triple)
                    if ev(h,closing,ref)==direction:mask|=1<<f
            actual.add(mask)
        sectors=data['raw_sectors'][p];expected=set()
        for ray in range(6):
            mask=0
            for delta in range(-2,2):mask|=sectors[(ray+delta)%6]
            expected.add(mask)
        assert actual==expected,(p,actual,expected)
    return len(faces)

if __name__=='__main__':
    n,t=int(sys.argv[1]),int(sys.argv[2]);source=Path(sys.argv[3]);limit=int(sys.argv[4])
    checked=faces=0
    with source.open() as f:
        for line in f:
            faces+=check(n,json.loads(line),t);checked+=1
            if checked>=limit:break
    result=dict(all_assertions_passed=True,n=n,t=t,words=checked,faces=faces,
                predicates='all face predicates and all six single-virtual-leg deletion masks at each point')
    source.with_suffix('.sat-geometry-audit.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result))
