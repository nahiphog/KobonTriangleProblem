from pathlib import Path
p=Path(__file__).resolve().parent
core=(p/'runpod_exact_probe.cjs').read_text().split('function compact(r)')[0]
core=core.replace('bad,pair,pts};','bad,pair,pts,orders,owners,incidence};')
(p/'four_triple_probe.cjs').write_text(core+(p/'four_triple_tail.cjs').read_text())
