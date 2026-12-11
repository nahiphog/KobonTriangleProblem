import concurrent.futures as f,json,subprocess,time,hashlib
from pathlib import Path
from datetime import datetime,timezone
from three_tail_sat import build
from core_charge_sat import save
P=Path('/tmp/kobon-sat');D=datetime(2026,12,10,22,10,tzinfo=timezone.utc).timestamp()
while time.time()<datetime(2026,12,10,21,50,tzinfo=timezone.utc).timestamp():time.sleep(5)
def run(kind):
 base=P/('safe-tail72-'+kind);cnf,meta=build(kind,safe=True);data=save(cnf,meta,str(base)+'.cnf');del cnf
 (Path(str(base)+'.build.json')).write_text(json.dumps(data))
 start=time.time();seconds=max(1,int(D-start))
 with Path(str(base)+'.log').open('w') as log:
  p=subprocess.run(['cadical','--unsat','-t',str(seconds),'-w',str(base)+'.model',str(base)+'.cnf'],stdout=log,stderr=log,timeout=seconds+15)
 row=dict(kind=kind,seconds=time.time()-start,exit_code=p.returncode,status='SAT_needs_audit' if p.returncode==10 else 'UNSAT_uncertified' if p.returncode==20 else 'UNKNOWN',cnf_sha256=hashlib.sha256(Path(str(base)+'.cnf').read_bytes()).hexdigest())
 Path(str(base)+'.result.json').write_text(json.dumps(row));print(json.dumps(row),flush=True)
with f.ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(run,['collinear','path','triangle']))
