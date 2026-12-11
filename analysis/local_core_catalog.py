"""Archive reproducible local C++/JavaScript coverage and kernel comparisons."""
import json
import subprocess
from pathlib import Path
root=Path(__file__).resolve().parent.parent
out=root/'analysis/out/local-core-catalog';out.mkdir(exist_ok=True)
cases=[(6,4),(6,5)]+[(7,t) for t in range(4,8)]+[(8,t) for t in range(4,10)]+[(9,11),(9,12)]
rows=[]
for n,t in cases:
    name=f'{n}-{t}'
    run=subprocess.run([str(root/'analysis/core_kernel_enum.exe'),str(n),str(out/(name+'.worst.jsonl')),'0',str(t)],capture_output=True,text=True,check=True)
    cpp=json.loads(run.stdout.strip());(out/(name+'.cpp.log')).write_text(run.stderr)
    counter=subprocess.run(['node',str(root/'analysis/core_count_independent.cjs'),str(n),str(t),'0','1','0',str(out/(name+'.independent.json'))],capture_output=True,text=True,check=True)
    independent=json.loads(counter.stdout.strip())
    assert cpp['complete'] and independent['complete']
    assert cpp['nodes']==independent['nodes'] and cpp['cores']==independent['cores']
    assert sum(cpp['histogram'].values())==cpp['cores']
    if cpp['cores']:assert cpp['minimum']>=0
    if n<=8 and t in (4,5):
        label='four' if t==4 else 'five'
        reference=root/f'analysis/out/{label}-core-{n}.relaxation.json'
        if reference.exists():
            expected=json.loads(reference.read_text())
            assert cpp['histogram']==expected['histogram']
    rows.append(dict(n=n,triple_points=t,cpp=cpp,independent=independent,matches=True))
    (out/'catalog.json').write_text(json.dumps(dict(complete=len(rows)==len(cases),rows=rows),indent=2))
    print(json.dumps(dict(n=n,t=t,cores=cpp['cores'],minimum=cpp['minimum'] if cpp['cores'] else None,matches=True)),flush=True)
