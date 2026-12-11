"""Bounded Runpod sign-model census with proof checking and disk controls."""
import concurrent.futures as futures,gzip,hashlib,json,os,shutil,subprocess,threading,time
from pathlib import Path
from core_charge_sat import build,save
from sign_model_audit import audit
ROOT=Path('/tmp/kobon-sat');OUT=ROOT/'census';OUT.mkdir(exist_ok=True)
CAT=json.loads((ROOT/'incidence-catalog.json').read_text())
SYSTEMS=[json.loads(line)['groups'] for line in CAT['words'].splitlines()]
DEADLINE=1796940300 # 2026-12-10 22:05 UTC; checked against ISO below.
from datetime import datetime,timezone
DEADLINE=datetime(2026,12,10,22,5,tzinfo=timezone.utc).timestamp()
LOCK=threading.Lock();RESULTS=[];START=time.time()
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def compress(p):
    with p.open('rb') as src,gzip.open(str(p)+'.gz','wb',compresslevel=6) as dst:shutil.copyfileobj(src,dst)
    p.unlink()
def publish(row):
    with LOCK:
        RESULTS.append(row)
        state=dict(started=START,updated=time.time(),deadline=DEADLINE,planned=len(SYSTEMS),workers=3,seconds_per_case=90,
                   finished=len(RESULTS)==len(SYSTEMS),results=RESULTS)
        temp=OUT/'results.tmp';temp.write_text(json.dumps(state));temp.replace(OUT/'results.json')
        print(json.dumps(row),flush=True)
def run(index):
    row=dict(index=index)
    try:
        if time.time()>DEADLINE-30:row['status']='deadline';return row
        if shutil.disk_usage(ROOT).free<700_000_000:row['status']='disk_reserve';return row
        base=OUT/f'case{index}';cnf,meta=build(SYSTEMS[index],signs_only=True)
        row['input']=save(cnf,meta,str(base)+'.cnf');del cnf
        with Path(str(base)+'.log').open('w') as log:
            proc=subprocess.run([str(ROOT/'signenum-fixed'),str(base),str(base),str(min(90,int(DEADLINE-time.time()))),'0'],stdout=log,stderr=log,timeout=100)
        log=Path(str(base)+'.log').read_text()
        summaries=[json.loads(line) for line in log.splitlines() if line.startswith('{')]
        assert proc.returncode==0 and summaries and 'complete' in summaries[-1],(proc.returncode,log[-1000:])
        row['summary']=summaries[-1]
        models=Path(str(base)+'.models.jsonl');blocks=Path(str(base)+'.blocks')
        row['models_sha256']=digest(models);row['blocks_sha256']=digest(blocks)
        first=last=worst=None
        with models.open() as f:
            for line in f:
                rec=json.loads(line);first=first or rec;last=rec
                if worst is None or rec['margin']<worst['margin']:worst=rec
        checked=[]
        for rec in (first,worst,last):
            if rec is None or rec in checked:continue
            audit(meta,rec);checked.append(rec)
        row['semantic_samples_checked']=len(checked);row['samples']=checked
        row['status']='enumerated_complete' if row['summary']['complete'] else 'bounded_partial'
        if worst and worst['margin']<0:row['status']='negative_relaxation_model'
        if row['summary']['complete'] and time.time()<DEADLINE-30:
            whole=Path(str(base)+'.covered.cnf');proof=Path(str(base)+'.drat')
            with whole.open('w') as out,Path(str(base)+'.cnf').open() as src,blocks.open() as b:
                header=src.readline().split();out.write(f"p cnf {header[2]} {int(header[3])+row['summary']['models']}\n")
                shutil.copyfileobj(src,out);shutil.copyfileobj(b,out)
            seconds=min(120,int(DEADLINE-time.time()))
            result=subprocess.run(['cadical','-t',str(seconds),str(whole),str(proof)],capture_output=True,text=True,timeout=seconds+10)
            Path(str(base)+'.certificate.log').write_text(result.stdout+result.stderr)
            row['certificate_solver_exit']=result.returncode
            if result.returncode==20:
                result=subprocess.run([str(ROOT/'drat-trim'),str(whole),str(proof),'-t',str(seconds)],capture_output=True,text=True,timeout=seconds+10)
                Path(str(base)+'.checker.log').write_text(result.stdout+result.stderr)
                row['certificate_verified']=result.returncode==0 and 's VERIFIED' in result.stdout
                row['covered_cnf_sha256']=digest(whole);row['proof_sha256']=digest(proof)
                if row['certificate_verified']:row['status']='complete_with_checked_coverage_certificate'
            if proof.exists():compress(proof)
            compress(whole)
        compress(models)
        if row['summary']['complete']:compress(blocks)
        else:blocks.unlink() # Incomplete blocking prefixes are not proof artifacts.
        compress(Path(str(base)+'.cnf'))
    except Exception as e:
        row['status']='error';row['error']=repr(e)
    return row
if __name__=='__main__':
    # Start more constrained incidence profiles first; every type is queued.
    order=sorted(range(len(SYSTEMS)),key=lambda i:(-sum(max(0,len(g)-2) for g in SYSTEMS[i]),i))
    with futures.ThreadPoolExecutor(max_workers=3) as pool:
        for f in futures.as_completed([pool.submit(run,i) for i in order]):publish(f.result())
