"""Bounded exact-coordinate plateau search; sign-pattern pruning is heuristic.

Every retained 71/72 candidate is independently verified before queueing.
This is not an exhaustive search of realizations or a global bound proof.
"""
import concurrent.futures as futures,hashlib,itertools as it,json,random,subprocess,time
from datetime import datetime,timezone
from pathlib import Path
from line_cell_simplify import simplify,cross,sign
from verify_linked72_certificate import analyze,primitive
ROOT=Path('/tmp/kobon-sat');OUT=ROOT/'plateau-projective';OUT.mkdir(exist_ok=True)
DEADLINE=datetime(2026,12,10,22,5,tzinfo=timezone.utc).timestamp()
RNG=random.Random(20261210)

def signature(lines):
    lines=[primitive(l) for l in lines]
    signs=[sign(sum(a*b for a,b in zip(lines[k],cross(lines[i],lines[j])))) for i,j,k in it.combinations(range(16),3)]
    signs += [sign(a[0]*b[1]-a[1]*b[0]) for a,b in it.combinations(lines,2)]
    return hashlib.sha256(bytes(v+1 for v in signs)).hexdigest()

def verified(lines,expected):
    r=analyze(lines);assert r['T']==expected
    groups=[s for s in r['incident'].values() if len(s)>2]
    assert len(groups)==3 and all(len(s)==3 for s in groups)
    links=sum(bool(a&b) for a,b in it.combinations(groups,2));assert links>=2
    return 'collinear' if set.intersection(*groups) else 'triangle' if links==3 else 'path'

def run(task):
    index,seed=task;base=OUT/f'seed{index}'
    Path(str(base)+'.txt').write_text('\n'.join(' '.join(map(str,l)) for l in seed['lines'])+'\n')
    row=dict(index=index,depth=seed['depth'],parent=seed.get('parent'),kind=seed['kind'],lines=seed['lines'],searches=[])
    candidates=[]
    for name in ('chart-plateau','triple-plateau','dual-plateau'):
        if time.time()>DEADLINE-10:break
        records=Path(str(base)+f'.{name}.records');log=Path(str(base)+f'.{name}.log')
        start=time.time()
        with log.open('w') as f:
            try:
                p=subprocess.run([str(ROOT/name),str(base)+'.txt',str(records)],stdout=f,stderr=f,timeout=min(240,max(1,DEADLINE-time.time())))
                status='finished' if p.returncode==0 else 'error'
            except subprocess.TimeoutExpired:status='timeout'
        lines=log.read_text().splitlines();summary=json.loads(lines[-1]) if status=='finished' else None
        row['searches'].append(dict(program=name,status=status,seconds=time.time()-start,summary=summary))
        if status=='error':raise RuntimeError(log.read_text()[-1000:])
        for line in records.read_text().splitlines() if records.exists() else []:
            rec=json.loads(line)
            if rec['T']<71:continue
            new=[list(l) for l in seed['lines']]
            if 'infinity' in rec:
                w=rec['infinity'];k=next(i for i,x in enumerate(w) if x);u=[0,0,0];v=[0,0,0];u[(k+1)%3]=1;v[(k+2)%3]=1
                columns=[cross(v,w),cross(w,u),cross(u,v)]
                new=[list(primitive(tuple(sum(a*b for a,b in zip(l,c)) for c in columns))) for l in new];removed=-1
            else:new[rec['removed']]=rec['line'];removed=rec['removed']
            candidates.append((new,removed,rec['T']))
        if summary and (summary.get('found72') or summary.get('maximum',0)>=72):break
    return row,candidates

while True:
    previous=json.loads((ROOT/'plateau/results.json').read_text())
    if previous['status']!='running':break
    time.sleep(2)
seeds=previous['results']
queue=[dict(lines=s['lines'],kind=s['kind'],depth=0) for s in seeds]
seen={signature(s['lines']) for s in queue};results=[];counter=0;found=None;checked=0;skipped_large=0
with futures.ThreadPoolExecutor(max_workers=2) as pool:
    while queue and time.time()<DEADLINE-10 and counter<1000 and found is None:
        batch=queue[:2];queue=queue[2:];tasks=[(counter+i,s) for i,s in enumerate(batch)];counter+=len(batch)
        for row,candidates in pool.map(run,tasks):
            results.append(row);RNG.shuffle(candidates)
            for lines,removed,T in candidates:
                if T>=72:
                    kind=verified(lines,T);found=dict(lines=lines,T=T,kind=kind,parent=row['index']);break
                sig=signature(lines)
                if sig in seen:continue
                seen.add(sig);kind=verified(lines,T);checked+=1
                if removed>=0:lines[removed]=simplify(lines,removed)
                verified(lines,T)
                if max(abs(x) for l in lines for x in l)>10**30:skipped_large+=1;continue
                queue.append(dict(lines=lines,kind=kind,depth=row['depth']+1,parent=row['index']))
            state=dict(status='found' if found else 'running',updated=time.time(),deadline=DEADLINE,
                       searched=len(results),queued=len(queue),seen_signatures=len(seen),independently_checked=checked,
                       skipped_large=skipped_large,found=found,results=results,
                       limitation='Sign-pattern pruning and representative sampling are heuristic across different coordinate realizations.')
            temp=OUT/'results.tmp';temp.write_text(json.dumps(state));temp.replace(OUT/'results.json')
            print(json.dumps({k:v for k,v in state.items() if k!='results'}),flush=True)
state['status']='found' if found else 'bounded_finished';state['finished']=time.time()
(OUT/'results.json').write_text(json.dumps(state))
