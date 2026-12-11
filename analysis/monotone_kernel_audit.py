"""Independent DP and exact learned-clause audit for monotone kernel covers."""
import itertools as it,json,sys
from collections import defaultdict,Counter
from pathlib import Path
from sign_model_audit import audit

class GateAudit:
    def __init__(self,next_variable,stream):self.next=next_variable;self.stream=stream;self.cache={};self.clauses=0;self.gates={}
    def add(self,lits):
        if self.stream is not None:assert list(map(int,next(self.stream).split()))==[*lits,0]
        self.clauses+=1
    def conjunction(self,a,b):
        if a==-1 or b==-1 or a==-b:return -1
        if a==1:return b
        if b==1 or a==b:return a
        a,b=sorted((a,b));key=a,b
        if key in self.cache:return self.cache[key]
        self.next+=1;z=self.next;self.add((-z,a));self.add((-z,b));self.add((z,-a,-b));self.cache[key]=z;self.gates[z]=(a,b);return z
    def disjunction(self,a,b):return -self.conjunction(-a,-b)
    def threshold(self,lits,k):
        state=[1]+[-1]*k
        for x in sorted(lits):state=[1]+[self.disjunction(state[j],self.conjunction(state[j-1],x)) for j in range(1,k+1)]
        return state[k]

def expected_block(meta,record,gates=None):
    n,t=meta['n'],meta['t'];groups=meta['groups']
    signs={tuple(r['labels']):{'+':1,'-':-1,'0':0}[s] for r,s in zip(meta['signs'],record['signs'])}
    def chi(*args):
        s=signs[tuple(sorted(args))]
        return -s if sum(args[i]>args[j] for i in range(3) for j in range(i+1,3))%2 else s
    def ev(a,b,l):return chi(a,b,l)*chi(a,b,n)
    triples=[tuple(i for i,g in enumerate(groups) if p in g) for p in range(t)]
    pairpoint={pair:p for p,triple in enumerate(triples) for pair in it.combinations(triple,2)}
    for pair in it.combinations(range(n),2):
        if pair not in pairpoint:pairpoint[pair]=max(pairpoint.values())+1
    faces=[];owners=defaultdict(int);incident=defaultdict(list)
    for tri in it.combinations(range(n),3):
        if not signs[tri]:continue
        pairs=list(it.combinations(tri,2))
        if any({-1,1}<={ev(a,b,l) for a,b in pairs} for l in range(n) if l not in tri):continue
        f=len(faces);faces.append(tri)
        for p in {pairpoint[pair] for pair in pairs}:
            if p<t:incident[p].append(f)
        for h in tri:owners[h,tuple(sorted(pairpoint[pair] for pair in pairs if h in pair))]|=1<<f
    kills=[]
    for p,triple in enumerate(triples):
        for h,direction in it.product(triple,(1,-1)):
            ref=next(i for i in triple if i!=h);mask=0
            for f in incident[p]:
                tri=faces[f]
                if h not in tri or ev(h,next(i for i in tri if i not in triple),ref)==direction:mask|=1<<f
            kills.append(mask)
    block=set();absent=[]
    free=set(record.get('free_edges',[]));assert len(free)==len(record.get('free_edges',[]))
    assert all(0<=e<len(meta['monotone']) for e in free) and record['margin']>=3*len(free)
    for index,row in enumerate(meta['monotone']):
        mask=owners[row['host'],tuple(row['ends'])]
        if index in free:assert mask.bit_count()!=2;continue
        if mask.bit_count()!=2:
            if 'extra_budget' in record:absent.append(row['present'])
            else:block.add(row['present'])
        else:
            for literal,kill in zip(row['survival'],kills):
                if mask&kill:block.add(literal)
    if 'extra_budget' in record:
        budget=record['extra_budget'];assert 0<=3*budget<=record['margin'] and gates is not None
        gate=gates.threshold(absent,budget+1);assert gate==record['threshold'];block.add(gate)
    block.discard(-1);assert 1 not in block;return block

if __name__=='__main__':
    base,out=map(Path,sys.argv[1:3]);limit=int(sys.argv[3]) if len(sys.argv)>3 else 0
    meta=json.loads(Path(str(base)+'.meta.json').read_text());count=0;hist=Counter()
    definition_path=Path(str(out)+'.definitions');definitions=definition_path.open() if definition_path.exists() else None
    gates=GateAudit(meta['variables'],definitions) if definitions is not None else None
    with Path(str(out)+'.models.jsonl').open() as models,Path(str(out)+'.blocks').open() as blocks:
        for line,clause in it.zip_longest(models,blocks):
            assert line is not None and clause is not None
            record=json.loads(line);assert audit(meta,record)>=0
            raw=list(map(int,clause.split()));assert raw[-1]==0 and set(raw[:-1])==expected_block(meta,record,gates)
            count+=1;hist[record['margin']]+=1
            if count%100==0:print(json.dumps(dict(checked=count,minimum=min(hist))),flush=True)
            if limit and count>=limit:break
    if definitions is not None:
        if not limit:assert next(definitions,None) is None
        definitions.close()
    result=dict(all_assertions_passed=True,checked=count,histogram=hist,limit=limit,
                definition_clauses_checked=gates.clauses if gates else 0,variables=gates.next if gates else meta['variables'])
    Path(str(out)+'.audit.json').write_text(json.dumps(result));print(json.dumps(result))
