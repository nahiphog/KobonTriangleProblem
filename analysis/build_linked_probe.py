"""Reuse the archived exact core without changing the original experiment."""
from pathlib import Path
p = Path(__file__).resolve().parent
core = (p/'runpod_exact_probe.cjs').read_text().split('function compact(r)')[0]
core = core.replace('bad,pair,pts};', 'bad,pair,pts,orders,owners,incidence};')
(p/'runpod_linked_probe.cjs').write_text(core + (p/'linked_probe_tail.cjs').read_text())
