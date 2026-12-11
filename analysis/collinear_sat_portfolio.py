"""Bounded discovery runs. An UNSAT answer here is explicitly uncertified."""
import concurrent.futures as futures,json,subprocess,time
from datetime import datetime,timezone
from pathlib import Path
P=Path('/tmp/kobon-sat');deadline=datetime(2026,12,10,21,50,tzinfo=timezone.utc).timestamp()
def run(mode,seed):
    name=f'collinear72-{mode}-{seed}';seconds=max(1,int(deadline-time.time()))
    with (P/(name+'.log')).open('w') as f:
        start=time.time()
        try:
            proc=subprocess.run(['cadical','--'+mode,'--seed='+str(seed),'-t',str(seconds),'-w',str(P/(name+'.model')),str(P/'collinear72.cnf')],stdout=f,stderr=f,timeout=seconds+10)
            code=proc.returncode
        except subprocess.TimeoutExpired:code=None
    row=dict(name=name,exit_code=code,seconds=time.time()-start,status='SAT_needs_audit' if code==10 else 'UNSAT_uncertified' if code==20 else 'UNKNOWN',proof_emitted=False)
    (P/(name+'.result.json')).write_text(json.dumps(row));print(json.dumps(row),flush=True)
with futures.ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(lambda x:run(*x),[('sat',101),('unsat',0)]))
