import sys, json
sys.path.insert(0, r"research/kobon16")
from kobon import parse_lean
from sweep_np import sweep_np

for name in sys.argv[1:]:
    lines, claimed = parse_lean(f"research/kobon16/{name}.lean")
    (mx, sub), hist = sweep_np(lines, 15)
    print(f"== {name}: n={len(lines)} best 15-subset {mx} lines {sub}")
    print("   top hist", sorted(hist.items(), reverse=True)[:8])
