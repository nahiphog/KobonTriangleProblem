# Necessary sharing counts for a 72-triangle three-point arrangement

For sixteen pairwise nonparallel lines with exactly three triple points,
the number of bounded elementary segments is S=16*14-9=215. If T>=72,

    3T = 215-m+s  implies  m <= s-1.

The repaired endpoint inequality gives

    3m >= 16-c-b+m_D+R_0 >= 16-c-s,

because b<=a<=s and the remaining terms are nonnegative. Therefore

    4s >= 19-c.

For the collinear and path types c=7, so s>=3. For the triangle type c=6,
so s>=4. The three-point sharing lemma independently gives s<=6. Thus a
72-triangle example must have:

| Incidence type | Shared segments s | Unused segments m=s-1 |
|---|---|---|
| Collinear or path | 3,4,5,6 | 2,3,4,5 |
| Triangle | 4,5,6 | 3,4,5 |

The equality for m uses T=72; the inequality m<=s-1 suffices for the SAT cuts.
These are necessary restrictions, not an exclusion of the remaining cases.

`analysis/three_type_shared_sat.py` strengthens the determinant SAT encoding
with face variables equivalent to actual empty-triangle predicates, shared-edge
variables equivalent to two incident triangular faces, and these cardinality
cuts. The exact 71 collinear fixture is used to check face and shared-edge
counts; its pinned 72 query is separately proof-checked. Those pinned checks
validate the encoding and do not prove the universal stronger bound.
