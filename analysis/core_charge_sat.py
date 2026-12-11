"""Incidence-specific necessary sign relaxation of the finite core charge.

Arbitrary line labels; infinity determinants encode the affine chart. Selected
faces need only imply face conditions, because the objective maximizes surviving
shared edges. A certified UNSAT excludes the queried low charge margin.
"""
import argparse,itertools as it,json,hashlib
from collections import defaultdict,Counter
from pathlib import Path
from determinant_sat import CNF

def word_fixture(n,word):
    order=list(range(n));signs={};triples=[]
    for g,m in word:
        group=order[g:g+m]
        assert group==sorted(group)
        if m==3:triples.append(tuple(group));signs[tuple(group)]=0
        for a,b in it.combinations(group,2):
            for c in range(n):
                if c in group:continue
                args=(a,b,c);key=tuple(sorted(args))
                v=1 if order.index(c)>g else -1
                if sum(args[i]>args[j] for i in range(3) for j in range(i+1,3))%2:v=-v
                assert key not in signs or signs[key]==v
                signs[key]=v
        order[g:g+m]=group[::-1]
    assert order==list(range(n))[::-1]
    signs.update({(i,j,n):1 for i,j in it.combinations(range(n),2)})
    groups=[[p for p,triple in enumerate(triples) if i in triple] for i in range(n)]
    return groups,signs

def binary_sum(cnf,weights):
    def gate(lits,kind):
        free=sorted({abs(x) for x in lits if abs(x)!=1})
        outcomes=[]
        for values in it.product((False,True),repeat=len(free)):
            assignment=dict(zip(free,values));assignment[1]=True
            inputs=[assignment[abs(x)]==(x>0) for x in lits]
            value=(sum(inputs)%2==1) if kind=='xor' else sum(inputs)>=2 if kind=='maj' else all(inputs) if kind=='and' else any(inputs)
            outcomes.append((values,value))
        if all(v==outcomes[0][1] for _,v in outcomes):return 1 if outcomes[0][1] else -1
        z=cnf.var()
        for values,value in outcomes:
            cnf.add(*( -x if v else x for x,v in zip(free,values)),z if value else -z)
        return z
    rows=[[lit if w>>j&1 else -1 for j in range(w.bit_length())] for lit,w in Counter(weights).items()]
    while len(rows)>1:
        nextrows=[]
        for index in range(0,len(rows),2):
            if index+1==len(rows):nextrows.append(rows[index]);continue
            a,b=rows[index:index+2];carry=-1;row=[]
            for j in range(max(len(a),len(b))):
                ins=(a[j] if j<len(a) else -1,b[j] if j<len(b) else -1,carry)
                row.append(gate(ins,'xor'));carry=gate(ins,'maj')
            if carry!=-1:row.append(carry)
            nextrows.append(row)
        rows=nextrows
    bits=rows[0]
    def threshold(k):
        if k>=1<<len(bits):return -1
        ge=1
        for j,bit in enumerate(bits):ge=gate((bit,ge),'and' if k>>j&1 else 'or')
        return ge
    return threshold

def build(groups,margin=-1,pins=None,binary=False,signs_only=False):
    n=len(groups);t=max(p for g in groups for p in g)+1
    points=[tuple(i for i,g in enumerate(groups) if p in g) for p in range(t)]
    assert all(len(p)==3 for p in points)
    assert len(set(points))==t
    zeros=set(points);cnf=CNF();signs={};faces={};virtual={};shared={}
    for key in it.combinations(range(n+1),3):
        fixed=0 if key in zeros else 1 if key[0]==0 and key[2]==n else None
        if pins is not None:
            assert key in pins
            if fixed is not None:assert pins[key]==fixed
            fixed=pins[key]
        if fixed is not None:signs[key]=(1,-1) if fixed>0 else (-1,1) if fixed<0 else (-1,-1)
        else:
            p=cnf.var();signs[key]=(p,-p)
    def chi(*args):
        pair=signs[tuple(sorted(args))]
        return pair[::-1] if sum(args[i]>args[j] for i in range(3) for j in range(i+1,3))%2 else pair
    def evaluate(pair,line):
        return cnf.product(chi(*pair,line),chi(*pair,n))
    for a in range(n+1):
        for b,c,d,e in it.combinations([x for x in range(n+1) if x!=a],4):
            terms=[cnf.product(chi(a,b,c),chi(a,d,e)),
                   cnf.product(chi(a,b,d),chi(a,c,e))[::-1],
                   cnf.product(chi(a,b,e),chi(a,c,d))]
            for p,m in terms:
                cnf.add(-p,*(x[1] for x in terms));cnf.add(-m,*(x[0] for x in terms))
    if signs_only:
        # Simultaneously reversing all finite line equations negates finite
        # determinants and preserves infinity determinants and all geometry.
        anchor=next(k for k in signs if n not in k and k not in zeros)
        cnf.add(signs[anchor][0])
        return cnf,dict(n=n,t=t,groups=groups,variables=cnf.n,clauses=len(cnf.clauses),
            signs_only=True,anchor=anchor,
            signs=[dict(labels=k,positive=v[0],negative=v[1]) for k,v in signs.items()])
    pairpoint={pair:p for p,triple in enumerate(points) for pair in it.combinations(triple,2)}
    nextpoint=t
    for pair in it.combinations(range(n),2):
        if pair not in pairpoint:pairpoint[pair]=nextpoint;nextpoint+=1
    edges=defaultdict(list);atpoint=defaultdict(list)
    for tri in it.combinations(range(n),3):
        if tri in zeros:continue
        f=faces[tri]=cnf.var()
        pairs=list(it.combinations(tri,2))
        vertices={pairpoint[pair] for pair in pairs};assert len(vertices)==3
        for p in vertices:
            if p<t:atpoint[p].append(tri)
        for h in tri:
            ends=tuple(sorted(pairpoint[pair] for pair in pairs if h in pair))
            edges[h,ends].append(f)
        for l in range(n):
            if l in tri:continue
            values=[evaluate(pair,l) for pair in pairs]
            for a,b in it.permutations(values,2):cnf.add(-f,-a[0],-b[1])
    weights=[];doubles=[]
    for p,triple in enumerate(points):
        options=[cnf.var() for _ in range(8)]
        cnf.add(*options)
        for a,b in it.combinations(options,2):cnf.add(-a,-b)
        virtual[p]=dict(none=options[0],singles=[],double=options[7])
        doubles.append(options[7]);weights.extend([options[7]]*8)
        for index,(h,direction) in enumerate(it.product(triple,(1,-1)),1):
            v=options[index];weights.extend([v]*4)
            virtual[p]['singles'].append(dict(host=h,direction=direction,variable=v))
            ref=next(i for i in triple if i!=h)
            for tri in atpoint[p]:
                f=faces[tri]
                if h not in tri:cnf.add(-v,-f)
                else:
                    closing=next(i for i in tri if i not in triple)
                    side=evaluate((h,closing),ref)
                    cnf.add(-v,-f,-side[0 if direction==1 else 1])
        for tri in atpoint[p]:cnf.add(-options[7],-faces[tri])
    for edge,fs in edges.items():
        if len(fs)<2:continue
        e=shared[edge]=cnf.var();pairs=[]
        for a,b in it.combinations(fs,2):
            both=cnf.var();cnf.add(-both,a);cnf.add(-both,b);pairs.append(both)
        cnf.add(-e,*pairs);weights.extend([e]*3)
    base=9*t-n
    cap=base-margin+t+(t+1)//2
    if binary:threshold_variable=binary_sum(cnf,weights)
    else:
        weighted=cnf.counter(weights,cap)
        threshold_variable=lambda k:weighted[k]
    dc=cnf.counter(doubles,t+1)
    for d in range(t+1):
        threshold=base-margin+d+(d+1)//2
        cnf.add(-dc[d],dc[d+1],threshold_variable(threshold))
    meta=dict(n=n,t=t,groups=groups,margin_at_most=margin,base=base,
              variables=cnf.n,clauses=len(cnf.clauses),pinned=pins is not None,binary_sum=binary,
              signs=[dict(labels=k,positive=v[0],negative=v[1]) for k,v in signs.items()],
              faces=[dict(lines=k,variable=v) for k,v in faces.items()],virtual=virtual,
              shared=[dict(host=k[0],ends=k[1],variable=v) for k,v in shared.items()],
              interpretation='UNSAT excludes this core-charge margin; SAT needs independent sign/charge audit.')
    return cnf,meta

def save(cnf,meta,path):
    path=Path(path)
    with path.open('w',newline='\n') as f:
        f.write(f'p cnf {cnf.n} {len(cnf.clauses)}\n')
        for row in cnf.clauses:f.write(' '.join(map(str,row))+' 0\n')
    meta['sha256']=hashlib.sha256(path.read_bytes()).hexdigest()
    path.with_suffix('.meta.json').write_text(json.dumps(meta,indent=2))
    if meta.get('signs_only'):
        points=[tuple(i for i,g in enumerate(meta['groups']) if p in g) for p in range(meta['t'])]
        with path.with_suffix('.config').open('w',newline='\n') as f:
            f.write(f"{meta['n']} {meta['t']}\n")
            for triple in points:f.write(' '.join(map(str,triple))+'\n')
            for row in meta['signs']:f.write(' '.join(map(str,[*row['labels'],row['positive'],row['negative']]))+'\n')
    return {k:v for k,v in meta.items() if k not in ('signs','faces','virtual','shared','groups')}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--catalog');p.add_argument('--index',type=int,default=0)
    p.add_argument('--word');p.add_argument('--n',type=int,default=10);p.add_argument('--margin',type=int,default=-1)
    p.add_argument('--out',required=True);p.add_argument('--binary',action='store_true');p.add_argument('--signs-only',action='store_true');a=p.parse_args()
    if a.word:
        word=json.loads(Path(a.word).read_text().splitlines()[a.index]);groups,pins=word_fixture(a.n,word)
    else:
        data=json.loads(Path(a.catalog).read_text());groups=json.loads(data['words'].splitlines()[a.index])['groups'];pins=None
    cnf,meta=build(groups,a.margin,pins,a.binary,a.signs_only);print(json.dumps(save(cnf,meta,a.out)))
