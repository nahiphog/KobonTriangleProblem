"""Cross-check core faces by planar tracing and DP by direct Cartesian search."""
import importlib.util
import json
from itertools import product
from pathlib import Path
from four_core_relaxation import core,optimize

ROOT=Path(__file__).resolve().parent.parent
path=ROOT/'research/kobon16/nonsimple/nonsimple-arrangements-master/scripts/enumeration_faces.py'
spec=importlib.util.spec_from_file_location('independent_faces',path)
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)


def brute(data):
    options=[]
    for p in data['multi']:
        sectors=data['raw_sectors'][p]
        # Each closing line cuts exactly three consecutive pencil rays.
        choices={(0,0,0)}
        for center in range(6):
            blocked_rays={(center-1)%6,center,(center+1)%6}
            killed=0
            for sector,face in enumerate(sectors):
                if sector in blocked_rays or (sector+1)%6 in blocked_rays:
                    killed|=face
            choices.add((killed,1,0))
        choices.add((sum(sectors),2,1))
        options.append(sorted(choices))
    best=100;count=0
    for choices in product(*options):
        kill=0;a=d=0
        for mask,external,double in choices:
            kill|=mask;a+=external;d+=double
        internal=sum((mask&kill)==0 for mask in data['shared'])
        margin=9*len(data['multi'])-data['n']-3*internal-4*a+d+(d+1)//2
        best=min(best,margin);count+=1
    return best,count


if __name__=='__main__':
    counts={};combinations_checked=0
    for n in (6,7,8):
        checked=0
        for index,line in enumerate((ROOT/f'analysis/out/four-core-{n}.jsonl').open()):
            # All 6/7 cores; a deterministic distributed sample of the 8-core list.
            if n==8 and index%1817:
                continue
            word=json.loads(line);data=core(n,word)
            bounded,triangles=module.analyze(word,n)
            assert bounded==(n-1)*(n-2)//2-4
            assert triangles==len(data['faces'])
            expected,cases=brute(data);actual=optimize(data)['margin']
            assert expected==actual,(n,index,expected,actual)
            combinations_checked+=cases;checked+=1
            if checked%1000==0:
                print(json.dumps(dict(n=n,checked=checked)),flush=True)
        counts[n]=checked
    result=dict(all_assertions_passed=True,cores_by_size=counts,
                cartesian_cases=combinations_checked,
                face_engine=str(path.relative_to(ROOT)))
    (ROOT/'analysis/out/four-core-independent-audit.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result))
