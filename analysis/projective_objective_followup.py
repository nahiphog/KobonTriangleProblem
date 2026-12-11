"""Independently audit high projective-face candidates, then optimize infinity."""
import concurrent.futures as futures,hashlib,itertools as it,json,subprocess,time
from pathlib import Path
from projective_geometry import faces,transform,cross
from verify_linked72_certificate import analyze,primitive
P=Path('/tmp/kobon-sat');O=P/'projective-objective';O.mkdir(exist_ok=True)
while (P/'projective-objective-manager.log').read_text().strip()!='completed':time.sleep(2)
seeds={kind:[[int(x) for x in row.split()] for row in (P/name).read_text().splitlines() if row.strip()] for kind,name in [('path','linked71-three.txt'),('triangle','triangle71-three.txt'),('collinear','collinear71-simple.txt')]}
seen=set();candidates=[]
for kind in seeds:
    for mode in ('multiple','generic'):
        for row in (P/f'{kind}-projective-{mode}.records').read_text().splitlines():
            rec=json.loads(row)
            if rec['F']<74:continue
            lines=[list(l) for l in seeds[kind]];lines[rec['removed']]=rec['line']
            normalized=[primitive(l) for l in lines]
            sig=tuple((lambda x:(x>0)-(x<0))(sum(a*b for a,b in zip(normalized[k],cross(normalized[i],normalized[j])))) for i,j,k in it.combinations(range(16),3))
            if sig in seen:continue
            seen.add(sig)
            actual=len(faces(lines));assert actual==rec['F'],(kind,mode,rec,actual)
            candidates.append(dict(source=kind,mode=mode,projective_faces=actual,lines=lines,initial=analyze(lines)['T']))
(O/'candidates.json').write_text(json.dumps(candidates))
def run(task):
    index,candidate=task;stem=O/f'case{index}'
    Path(str(stem)+'.txt').write_text('\n'.join(' '.join(map(str,l)) for l in candidate['lines'])+'\n')
    with Path(str(stem)+'.log').open('w') as log:
        p=subprocess.run([str(P/'chart-search'),str(stem)+'.txt',str(stem)+'.records'],stdout=log,stderr=log,timeout=180)
    assert p.returncode==0;summary=json.loads(Path(str(stem)+'.log').read_text());assert summary['projective_triangles']==candidate['projective_faces']
    records=[json.loads(x) for x in Path(str(stem)+'.records').read_text().splitlines()]
    for rec in records:
        changed=transform(candidate['lines'],rec['infinity']);assert analyze(changed)['T']==rec['T']
        if rec['T']>=72:(O/f'candidate72-{index}.json').write_text(json.dumps(dict(lines=changed,triangles=rec['T'],chart=rec['infinity'])))
    return dict(index=index,**candidate,summary=summary,records=records)
results=[]
with futures.ThreadPoolExecutor(max_workers=2) as pool:
    for row in pool.map(run,enumerate(candidates)):
        results.append(row);(O/'results.json').write_text(json.dumps(dict(finished=len(results)==len(candidates),candidate_count=len(candidates),results=results)))
        print(json.dumps(dict(index=row['index'],F=row['projective_faces'],maximum=row['summary']['maximum'])),flush=True)
