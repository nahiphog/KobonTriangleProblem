"""Exhaustive small truth-table check of reified multiplicity counters."""
import itertools as it,json
from monotone_kernel_audit import GateAudit
checked=0
for n in range(1,8):
    for literals in (list(range(2,n+2)),[(-1 if i%2 else 1)*(i+2) for i in range(n)],list(range(2,n+2))+[2,2,-1]):
        for k in range(1,len(literals)+2):
            builder=GateAudit(n+1,None);threshold=builder.threshold(literals,k)
            for bits in it.product((False,True),repeat=n):
                values={1:True,**{i+2:x for i,x in enumerate(bits)}}
                def val(lit):return values[abs(lit)]==(lit>0)
                for z,(a,b) in builder.gates.items():values[z]=val(a) and val(b)
                assert val(threshold)==(sum(val(l) for l in literals)>=k);checked+=1
print(json.dumps(dict(all_assertions_passed=True,assignments=checked)))
