"""A structural upper-bound certificate from the safe-tail forest lemma.

This checks a specified arrangement; it does not assert the margin is
nonnegative for every possible arrangement.
"""
import argparse,json,hashlib,re
from pathlib import Path
import canon
from safe_tail_forest import check as forest

def certificate(lines):
    if any(len(l)!=3 or not (l[0] or l[1]) for l in lines):return dict(supported=False,reason='invalid affine line')
    if len({canon.norm(l) for l in lines})!=len(lines):return dict(supported=False,reason='coincident lines')
    r=canon.stats(lines,want_detail=True);n=r['n']
    if n<4 or n%2 or r['p']:return dict(supported=False,reason='requires even n>=4 and no parallel lines')
    at=r['_at'];points=[p for p in at if len(at[p])>2]
    if any(len(at[p])!=3 for p in points):return dict(supported=False,reason='requires only triple multiple points')
    dirty={h for p in points for h in at[p]};a=0;hosts=set()
    for host,ends in r['shared']:
        multiple=[p for p in ends if len(at[p])>2];simple=[p for p in ends if len(at[p])==2]
        if len(multiple)!=1 or len(simple)!=1:continue
        p,v=multiple[0],simple[0];closing,=at[v]-{host};a+=closing not in dirty
        safe=True
        for tri in r['_owner'][host,ends]:
            vertices={r['_pts'][i,j] for i in tri for j in tri if i!=j};q,=vertices-ends
            if len(at[q])>2:safe=False
        if safe:
            block=r['_blocks'][host];i,j=block.index(p),block.index(v)
            if 0<=2*j-i<len(block):hosts.add(host)
    f=forest(lines);K,t,tau=f['safe_tails'],f['t'],f['cover']
    lower=max(len(hosts),(K+1)//2,K-t+tau)
    margin=9*t-len(dirty)-3*r['sh']-a+K+lower
    upper=(3*n*(n-2)-n-margin)//9
    assert r['T']<=upper
    return dict(supported=True,n=n,triple_points=t,dirty_lines=len(dirty),shared=r['sh'],external=a,
                safe_tail_incidences=K,safe_tail_hosts=len(hosts),line_cover=tau,
                forced_dirty_lower=lower,structural_margin=margin,certified_upper=upper,
                exact_triangles=r['T'],certifies_72_at_n16=n==16 and upper<=72,
                input_sha256=hashlib.sha256(json.dumps(lines,separators=(',',':')).encode()).hexdigest())

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input');p.add_argument('--out');args=p.parse_args()
    data=json.loads(Path(args.input).read_text());lines=data['lines'] if isinstance(data,dict) else data
    def exact_integer(x):
        if type(x) is int:return x
        if isinstance(x,str) and re.fullmatch(r'[+-]?\d+',x):return int(x)
        raise ValueError('Line coefficients must be exact integers or integer strings; floating-point input is not rounded.')
    result=certificate([[exact_integer(x) for x in l] for l in lines]);text=json.dumps(result,indent=2)
    if args.out:Path(args.out).write_text(text)
    print(text)
