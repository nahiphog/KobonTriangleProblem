"""Exact pinned-geometry and checked-UNSAT regression for sharing cuts."""
import base64,gzip,hashlib,json,subprocess
from pathlib import Path
P=Path('/tmp/kobon-sat');results=[]
for target in (71,72):
    name=f'collinear{target}-shared-pinned';cnf=P/(name+'.cnf');model=P/(name+'.model');proof=P/(name+'.drat')
    p=subprocess.run(['cadical','-w',str(model),str(cnf),str(proof)],capture_output=True,text=True,timeout=30)
    (P/(name+'.log')).write_text(p.stdout+p.stderr)
    assert p.returncode==(10 if target==71 else 20)
    row=dict(target=target,status='SAT' if target==71 else 'UNSAT',cnf_sha256=hashlib.sha256(cnf.read_bytes()).hexdigest())
    if target==71:
        values={abs(int(x)):int(x)>0 for line in model.read_text().splitlines() if line.startswith('v ') for x in line.split()[1:] if int(x)}
        def val(l):return values[abs(l)]==(l>0)
        clauses=0
        for line in cnf.read_text().splitlines():
            if line.startswith(('p','c')):continue
            assert any(val(int(x)) for x in line.split()[:-1]);clauses+=1
        meta=json.loads((P/(name+'.meta.json')).read_text())
        actual_faces=sum(val(r['variable']) for r in meta['faces']);actual_shared=sum(val(r['variable']) for r in meta['shared'])
        assert actual_faces==71 and actual_shared==4
        row.update(clauses_checked=clauses,faces=actual_faces,shared=actual_shared)
    else:
        check=subprocess.run([str(P/'drat-trim'),str(cnf),str(proof)],capture_output=True,text=True,timeout=30)
        assert check.returncode==0 and 'VERIFIED' in check.stdout
        row.update(checker_tail=check.stdout[-1200:],checker_sha256=hashlib.sha256(check.stdout.encode()).hexdigest(),
                   proof_gzip_base64=base64.b64encode(gzip.compress(proof.read_bytes())).decode())
    results.append(row)
result=dict(all_assertions_passed=True,results=results)
(P/'shared-sat-fixture-audit.json').write_text(json.dumps(result));print(json.dumps(dict(all_assertions_passed=True,targets=[r['target'] for r in results])))
