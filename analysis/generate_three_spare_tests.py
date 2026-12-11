"""Bounded randomized prefixes, explicitly not exhaustive core catalogs."""
import concurrent.futures as futures,json,subprocess
from pathlib import Path
P=Path(__file__).parent;O=P/'out'
def generate(pair):
    n,t=pair;path=O/f'three-spare-random-{n}-{t}.jsonl';attempts=[]
    for seed in range(100,140):
        p=subprocess.run([str(P/'exploration_random_enum.exe'),str(n),str(path),'500000',str(t),str(seed)],capture_output=True,text=True)
        data=json.loads(p.stdout);data['seed']=seed;attempts.append(data)
        if data['cores']:
            rows=path.read_text().splitlines()[:2500];path.write_text('\n'.join(rows)+'\n');break
    result=dict(n=n,t=t,retained=len(path.read_text().splitlines()),attempts=attempts,exhaustive=False)
    path.with_suffix('.metadata.json').write_text(json.dumps(result,indent=2));return {k:v for k,v in result.items() if k!='attempts'}
with futures.ThreadPoolExecutor(max_workers=3) as pool:
    for result in pool.map(generate,[(13,9),(15,10),(12,9),(14,10),(16,11)]):print(json.dumps(result),flush=True)
