import json,subprocess
from pathlib import Path
from three_tail_sat import build
from core_charge_sat import save
P=Path('/tmp/kobon-sat');out=[]
for index,fixture in enumerate(json.loads((P/'safe-tail-fixtures.json').read_text())):
 pins={tuple(r['labels']):r['sign'] for r in fixture['pins']}
 cnf,meta=build(fixture['kind'],0,pins,cuts=False,safe=True);base=P/f'safe-internal-fixture{index}';save(cnf,meta,str(base)+'.cnf')
 p=subprocess.run(['cadical','-q','-w',str(base)+'.model',str(base)+'.cnf'],capture_output=True,text=True,timeout=60);assert p.returncode==10,(index,p.returncode,p.stdout[-500:])
 values={int(x) for line in Path(str(base)+'.model').read_text().splitlines() if line.startswith('v ') for x in line.split()[1:] if x!='0'}
 def val(x):return x in values
 assert all(any(val(x) for x in row) for row in cnf.clauses)
 got=dict(T=sum(val(r['variable']) for r in meta['faces']),shared=sum(val(r['variable']) for r in meta['shared']),external=sum(val(r['shared']) for r in meta['external_continuations'] if r['external']),safe=sum(val(r['safe']) for r in meta['external_continuations']),K=sum(val(r['tail']) for r in meta['external_continuations']),H=sum(val(r['variable']) for r in meta['continuation_hosts']))
 assert all(got[k]==fixture['expected'][k] for k in got),(got,fixture['expected'])
 out.append(dict(index=index,kind=fixture['kind'],clauses_checked=len(cnf.clauses),counts=got))
 print(json.dumps(out[-1]),flush=True)
(P/'safe-internal-fixture-audit.json').write_text(json.dumps(dict(all_passed=True,results=out)))
