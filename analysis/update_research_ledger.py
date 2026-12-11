"""Record posted research-only billing without treating active partials as final."""
import json
from pathlib import Path
p=Path(__file__).parent/'out/runpod-budget-ledger.json';d=json.loads(p.read_text())
for row in d['completedLaterBilling']:
    if row['podId']=='0b1fi39g7cjqie':
        row['billedUSD']=0.7787622932301019
        row['billingStatus']='posted full runtime at 2026-12-10 20:02 UTC read'
        row.pop('partialPostedUSD',None)
d['completedBilledTotalUSD']=0.9447800266625563
d['remainingBeforeLatestUnbilledExperimentUSD']=9.055219973337444
d['activeExperiment']['partialPostedUSD']=0.11977048853441374
d['activeExperiment']['billingStatus']='partial posting at 20:02 UTC; active runtime not fully billed yet'
p.write_text(json.dumps(d,indent=2))
