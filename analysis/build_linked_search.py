from pathlib import Path
p = Path(__file__).resolve().parent
core = (p/'runpod_exact_probe.cjs').read_text().split('function compact(r)')[0]
(p/'add_linked_line.cjs').write_text(core + (p/'add_linked_line_tail.cjs').read_text())
