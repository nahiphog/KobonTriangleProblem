"""Five bounded monotone-cover cases, with independent audit and proof checks."""
import concurrent.futures as futures,hashlib,json,subprocess,threading,time
from datetime import datetime,timezone
from pathlib import Path
from monotone_kernel_sat import build
from core_charge_sat import save
P=Path('/tmp/kobon-sat');O=P/'monotone-budget-cover';O.mkdir(exist_ok=True)
systems=[json.loads(x)['groups'] for x in json.loads((P/'incidence-catalog.json').read_text())['words'].splitlines()]
deadline=datetime(2026,12,10,22,0,tzinfo=timezone.utc).timestamp();results=[];lock=threading.Lock();proof_lock=threading.Lock()
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def run(index):
    row=dict(index=index);base=O/f'case{index}'
    try:
        cnf,meta=build(systems[index]);row['input']=save(cnf,meta,str(base)+'.cnf');del cnf
        for k in ('projection','monotone'):row['input'].pop(k,None)
        with Path(str(base)+'.monotone').open('w') as f:
            f.write(str(len(meta['monotone']))+'\n')
            for r in meta['monotone']:f.write(' '.join(map(str,[r['host'],*r['ends'],r['present'],*r['survival']]))+'\n')
        seconds=min(1800,max(1,int(deadline-time.time())))
        with Path(str(base)+'.log').open('w') as log:
            p=subprocess.run([str(P/'monotone-budget'),str(base),str(base),str(seconds)],stdout=log,stderr=log,timeout=seconds+15)
        rows=Path(str(base)+'.log').read_text().splitlines();assert p.returncode==0
        row['summary']=json.loads(rows[-1]);assert 'complete' in row['summary']
        row['models_sha256']=digest(Path(str(base)+'.models.jsonl'));row['blocks_sha256']=digest(Path(str(base)+'.blocks'))
        row['status']='bounded_partial'
        if row['summary']['minimum']<0:row['status']='negative_kernel';return row
        limit=0 if row['summary']['complete'] else 100
        with Path(str(base)+'.audit.log').open('w') as log:
            p=subprocess.run(['python3',str(P/'monotone_kernel_audit.py'),str(base),str(base),str(limit)],stdout=log,stderr=log,timeout=900 if not limit else 180)
        assert p.returncode==0;row['audit']=json.loads(Path(str(base)+'.audit.json').read_text())
        if row['summary']['complete']:
            assert row['audit']['checked']==row['summary']['checked']
            with proof_lock:
                lines=Path(str(base)+'.cnf').read_text().splitlines();blocks=Path(str(base)+'.blocks').read_text().splitlines();header=lines[0].split();definitions=Path(str(base)+'.definitions').read_text().splitlines()
                covered=Path(str(base)+'.covered.cnf');proof=Path(str(base)+'.covered.drat')
                variable_count=row['audit']['variables']
                covered.write_text(f'p cnf {variable_count} {int(header[3])+len(blocks)+len(definitions)}\n'+'\n'.join(lines[1:]+definitions+blocks)+'\n')
                with Path(str(base)+'.covered.log').open('w') as log:
                    p=subprocess.run(['cadical','-t','120',str(covered),str(proof)],stdout=log,stderr=log,timeout=130)
                assert p.returncode==20
                p=subprocess.run([str(P/'drat-trim'),str(covered),str(proof)],capture_output=True,text=True,timeout=120)
                assert p.returncode==0 and 'VERIFIED' in p.stdout
                row.update(status='complete_independently_checked',covered_sha256=digest(covered),proof_sha256=digest(proof),checker_tail=p.stdout[-1200:])
        return row
    except Exception as e:row['error']=repr(e);row['status']='incomplete_or_failed_audit';return row
def publish(row):
    with lock:
        results.append(row);temp=O/'results.tmp';temp.write_text(json.dumps(dict(finished=len(results)==1,deadline=deadline,results=results)));temp.replace(O/'results.json')
        print(json.dumps({k:v for k,v in row.items() if k not in ('input','checker_tail')}),flush=True)
with futures.ThreadPoolExecutor(max_workers=1) as pool:
    jobs=[pool.submit(run,i) for i in range(1)]
    for job in futures.as_completed(jobs):publish(job.result())
