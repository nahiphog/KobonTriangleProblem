"""Bounded exact greedy clean-line improvements, retaining integer coefficients."""
import json,subprocess,time
from pathlib import Path
ROOT=Path('/tmp/kobon-sat');lines=[list(map(int,row.split())) for row in (ROOT/'collinear-seed.txt').read_text().splitlines() if row.strip()]
assert len(lines)==16 and all(len(line)==3 for line in lines)
best=69;results=[]
for iteration in range(4):
    stem=ROOT/f'collinear-greedy-{iteration}'
    stem.with_suffix('.txt').write_text('\n'.join(' '.join(map(str,l)) for l in lines)+'\n')
    with stem.with_suffix('.log').open('w') as log:
        proc=subprocess.run([str(ROOT/'dual-cells'),str(stem.with_suffix('.txt')),str(stem.with_suffix('.records.jsonl'))],stdout=log,stderr=log,timeout=600)
    assert proc.returncode==0
    summaries=[json.loads(x) for x in stem.with_suffix('.log').read_text().splitlines() if x.startswith('{')]
    summary=summaries[-1];records=[json.loads(x) for x in stem.with_suffix('.records.jsonl').read_text().splitlines()]
    record=max(records,key=lambda r:r['T']);results.append(dict(iteration=iteration,before=best,summary=summary,best=record))
    (ROOT/'collinear-greedy-results.json').write_text(json.dumps(dict(results=results,finished=False)))
    print(json.dumps(results[-1]),flush=True)
    if record['T']<=best:break
    best=record['T'];lines[record['removed']]=record['line']
    if best>=72:break
(ROOT/'collinear-greedy-results.json').write_text(json.dumps(dict(results=results,finished=True,best=best,lines=lines)))
