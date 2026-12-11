"""Add monotone survival projections to the exact shared-edge kernel encoding."""
import argparse,json
from pathlib import Path
from kernel_projection_sat import project
from core_charge_sat import save

def build(groups):
    cnf,meta=project(groups);rows=[]
    for row in meta['projection']:
        alive=[]
        for kill in row['kills']:
            a,b=row['present'],-kill
            if a==-1 or b==-1 or a==-b:z=-1
            elif a==1:z=b
            elif b==1 or a==b:z=a
            else:
                z=cnf.var();cnf.add(-z,a);cnf.add(-z,b);cnf.add(z,-a,-b)
            alive.append(z)
        rows.append(dict(host=row['host'],ends=row['ends'],present=row['present'],survival=alive))
    meta.update(monotone=rows,variables=cnf.n,clauses=len(cnf.clauses))
    return cnf,meta

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--catalog',required=True);p.add_argument('--index',type=int,default=0);p.add_argument('--out',required=True);a=p.parse_args()
    groups=json.loads(json.loads(Path(a.catalog).read_text())['words'].splitlines()[a.index])['groups']
    cnf,meta=build(groups);summary=save(cnf,meta,a.out)
    with Path(a.out).with_suffix('.monotone').open('w') as f:
        f.write(str(len(meta['monotone']))+'\n')
        for row in meta['monotone']:f.write(' '.join(map(str,[row['host'],*row['ends'],row['present'],*row['survival']]))+'\n')
    for key in ('projection','monotone'):summary.pop(key,None)
    print(json.dumps(summary))
