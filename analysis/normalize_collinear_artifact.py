"""Drop a trailing empty input row; C++ read exactly the sixteen valid lines."""
import json
from pathlib import Path
p=Path(__file__).parent/'out/collinear-greedy-runpod.json';d=json.loads(p.read_text())
empty=sum(not line for line in d['lines']);d['lines']=[line for line in d['lines'] if line]
assert len(d['lines'])==16 and all(len(line)==3 for line in d['lines'])
d['blank_input_rows_discarded']=empty
d['normalization_note']='The C++ searches read exactly sixteen coefficient triples; the Python manager retained one trailing blank row only in its final metadata.'
p.write_text(json.dumps(d,indent=2))
