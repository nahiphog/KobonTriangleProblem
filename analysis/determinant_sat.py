"""Necessary determinant identities and exact face predicates, proof-ready CNF.

UNSAT excludes the specified real line arrangements. SAT alone is not a
realizability certificate. Infinity is the last label; finite labels are
ordered so chi(i,j,infinity)>0 for i<j.
"""
import argparse, hashlib, itertools as it, json
from fractions import Fraction
from pathlib import Path


class CNF:
    def __init__(self, known=None):
        self.values = {1: True} if known is not None else None
        self.n = 1
        self.clauses = [[1]]
        self.products = {}

    def var(self, value=None):
        self.n += 1
        if self.values is not None:
            assert value is not None
            self.values[self.n] = bool(value)
        return self.n

    def value(self, lit):
        return self.values[abs(lit)] == (lit > 0)

    def add(self, *lits):
        s = set(lits)
        if 1 in s or any(-x in s for x in s):
            return
        s.discard(-1)
        row = sorted(s, key=lambda x: (abs(x), x))
        if self.values is not None:
            assert any(self.value(x) for x in row), ('false clause', row)
        self.clauses.append(row)

    def product(self, a, b):
        if a == (1, -1): return b
        if b == (1, -1): return a
        if a == (-1, 1): return b[::-1]
        if b == (-1, 1): return a[::-1]
        if a == (-1, -1) or b == (-1, -1): return (-1, -1)
        if a[1] == -a[0] and b[1] == -b[0]:
            x,y=sorted((abs(a[0]),abs(b[0])))
            flip=(a[0]<0) != (b[0]<0)
            if x==y:return (-1,1) if flip else (1,-1)
            key=('nonzero',x,y)
            if key not in self.products:
                v=self.value(x)==self.value(y) if self.values is not None else None
                p=self.var(v)
                self.add(-x,-y,p);self.add(x,y,p)
                self.add(-x,y,-p);self.add(x,-y,-p)
                self.products[key]=(p,-p)
            pair=self.products[key]
            return pair[::-1] if flip else pair
        key = tuple(sorted((a, b)))
        if key in self.products: return self.products[key]
        value = lambda x: int(self.value(x[0]))-int(self.value(x[1]))
        v = value(a)*value(b) if self.values is not None else None
        p, n = self.var(v == 1), self.var(v == -1)
        self.add(-a[0], -b[0], p)
        self.add(-a[1], -b[1], p)
        self.add(-a[0], -b[1], n)
        self.add(-a[1], -b[0], n)
        self.add(-p, -n)
        for x in (a, b):
            self.add(x[0], x[1], -p)
            self.add(x[0], x[1], -n)
        self.products[key] = (p, n)
        return (p, n)

    def counter(self, xs, cap):
        prev = [1] + [-1]*cap
        for i, x in enumerate(xs, 1):
            row = [1] + [-1]*cap
            for j in range(1, min(i, cap)+1):
                a, b, c = prev[j], x, prev[j-1]
                v = (self.value(a) or (self.value(b) and self.value(c))) if self.values is not None else None
                z = self.var(v)
                self.add(-a, z)
                self.add(-b, -c, z)
                self.add(-z, a, b)
                self.add(-z, a, c)
                row[j] = z
            prev = row
        return prev

    def exact(self, xs, count):
        row = self.counter(xs, count+1)
        self.add(row[count])
        self.add(-row[count+1])


def det(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            -a[1]*(b[0]*c[2]-b[2]*c[0])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))


def normalized(lines):
    # An invertible coordinate shear avoids vertical lines, then positive b.
    k = next(k for k in range(len(lines)+1) if all(b+k*a for a,b,c in lines))
    lines = [(a, b+k*a, c) for a,b,c in lines]
    lines = [tuple(-x for x in l) if l[1]<0 else l for l in lines]
    lines.sort(key=lambda l: Fraction(l[0], l[1]), reverse=True)
    assert all(a[0]*b[1]-a[1]*b[0]>0 for a,b in it.combinations(lines,2))
    return lines


def build(n, triples, dirty, triangles, lines=None):
    if lines is not None:
        lines = normalized(lines)
        assert n == len(lines)
    cnf = CNF(lines)
    signs, zeros, faces, dirt = {}, {}, {}, {}
    for key in it.combinations(range(n), 3):
        v = det(*(lines[i] for i in key)) if lines is not None else None
        p, m, z = (cnf.var(v>0 if v is not None else None),
                   cnf.var(v<0 if v is not None else None),
                   cnf.var(v==0 if v is not None else None))
        signs[key], zeros[key] = (p,m), z
        cnf.add(p,m,z)
        for a,b in it.combinations((p,m,z),2): cnf.add(-a,-b)

    def chi(*args):
        assert len(set(args)) == 3
        parity = sum(args[i]>args[j] for i in range(3) for j in range(i+1,3))%2
        key = tuple(sorted(args))
        result = (1,-1) if n in key else signs[key]
        return result[::-1] if parity else result

    for a in range(n+1):
        for b,c,d,e in it.combinations([x for x in range(n+1) if x!=a],4):
            terms = [cnf.product(chi(a,b,c),chi(a,d,e)),
                     cnf.product(chi(a,b,d),chi(a,c,e))[::-1],
                     cnf.product(chi(a,b,e),chi(a,c,d))]
            for p,m in terms:
                cnf.add(-p, *(x[1] for x in terms))
                cnf.add(-m, *(x[0] for x in terms))
    for four in it.combinations(range(n),4):
        for a,b in it.combinations(it.combinations(four,3),2):
            cnf.add(-zeros[a],-zeros[b])
    cnf.exact(list(zeros.values()), triples)
    for i in range(n):
        zs = [z for key,z in zeros.items() if i in key]
        value = any(cnf.value(z) for z in zs) if lines is not None else None
        d = dirt[i] = cnf.var(value)
        for z in zs: cnf.add(-z,d)
        cnf.add(-d,*zs)
    cnf.exact(list(dirt.values()), dirty)
    for key in signs:
        pairs = list(it.combinations(key,2))
        tests = [[chi(*pair,l) for pair in pairs] for l in range(n) if l not in key]
        value = (not cnf.value(zeros[key]) and all(
            not (any(cnf.value(p) for p,m in row) and any(cnf.value(m) for p,m in row))
            for row in tests)) if lines is not None else None
        t = faces[key] = cnf.var(value)
        cnf.add(-t,-zeros[key])
        for row in tests:
            for a,b in it.permutations(row,2): cnf.add(-t,-a[0],-b[1])
    cnf.add(cnf.counter(list(faces.values()),triangles)[triangles])
    metadata = dict(n=n,triples=triples,dirty=dirty,triangles_at_least=triangles,
        variables=cnf.n,clauses=len(cnf.clauses),
        signs=[dict(lines=k,positive=v[0],negative=v[1],zero=zeros[k],face=faces[k]) for k,v in signs.items()],
        dirty_variables=dirt,
        interpretation='Necessary conditions only; SAT is not geometric realizability.')
    if lines is not None:
        from canon import stats
        exact = stats(lines)
        counted = sum(cnf.value(t) for t in faces.values())
        assert counted == exact['T'], (counted,exact)
        metadata['validated_known_triangles'] = counted
        metadata['validated_all_clauses'] = True
    return cnf, metadata


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--n',type=int,default=16)
    p.add_argument('--triples',type=int,default=7)
    p.add_argument('--dirty',type=int,default=10)
    p.add_argument('--triangles',type=int,default=73)
    p.add_argument('--fixture')
    p.add_argument('--out',required=True)
    a=p.parse_args()
    lines=json.loads(Path(a.fixture).read_text())['lines'] if a.fixture else None
    cnf,meta=build(a.n,a.triples,a.dirty,a.triangles,lines)
    path=Path(a.out)
    with path.open('w',newline='\n') as f:
        f.write(f'p cnf {cnf.n} {len(cnf.clauses)}\n')
        for row in cnf.clauses:f.write(' '.join(map(str,row))+' 0\n')
    meta['cnf_sha256']=hashlib.sha256(path.read_bytes()).hexdigest()
    path.with_suffix('.meta.json').write_text(json.dumps(meta,indent=2))
    print(json.dumps({k:v for k,v in meta.items() if k not in ('signs','dirty_variables')}))
