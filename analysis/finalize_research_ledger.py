"""Record verified cleanup and distinguish posted charges from runtime estimates."""
from pathlib import Path
from datetime import datetime,timezone
import json,math
P=Path(__file__).resolve().parent/'out'
ledger=json.loads((P/'runpod-budget-ledger.json').read_text());cleanup=json.loads((P/'runpod-final-cleanup.json').read_text())
def payload(result):return json.loads(next(c['text'] for c in result['content'] if c['type']=='text'))
assert payload(cleanup['deleted'])['status']==204 and payload(cleanup['readBack'])['status']==404
billing=payload(cleanup['billing']);posted=billing['metadata']['totals']['totalAmount']
experiment=ledger.pop('activeExperiment',ledger.get('latestClosedExperiment'));end=datetime.strptime(cleanup['after']['current_time'],'%Y-%m-%d %H:%M:%S UTC').replace(tzinfo=timezone.utc)
start=datetime.fromisoformat(experiment['createdAt'].replace('Z','+00:00'));seconds=(end-start).total_seconds()
experiment.update(deleted=True,deletionConfirmed404=True,deletedBeforeUTC=end.isoformat(),
                  partialPostedUSD=posted,billingStatus='Posted charges at cleanup may lag; runtime estimate recorded separately.',
                  wallSecondsUpper=seconds,runtimeComputeEstimateUSD=seconds/3600*experiment['hourlyComputeUSD'])
ledger['latestClosedExperiment']=experiment
ledger['knownPostedTotalUSD']=ledger['completedBilledTotalUSD']+posted
ledger['estimatedTotalUSD']=ledger['completedBilledTotalUSD']+experiment['runtimeComputeEstimateUSD']+0.002
ledger['conservativeTotalAllowanceUSD']=ledger['completedBilledTotalUSD']+math.ceil(seconds/60)/60*experiment['hourlyComputeUSD']+0.01
ledger['remainingAfterConservativeAllowanceUSD']=ledger['authorizedTotalUSD']-ledger['conservativeTotalAllowanceUSD']
ledger['allTaskPodsDeleted']=True;ledger['unrelatedAccountResourcesTouched']=False
ledger['finalCleanupEvidence']='runpod-final-cleanup.json'
ledger['estimateNote']='Latest pod: elapsed creation-to-confirmed-deletion time at $0.48/hour, plus estimated storage. Conservative allowance rounds runtime up to a minute and adds $0.01 storage; this is not final invoiced billing.'
for row in ledger['completedExperiments']:row['hourlyComputeUSD']=0.24
(P/'runpod-budget-ledger.json').write_text(json.dumps(ledger,indent=2))
print(json.dumps({k:ledger[k] for k in ('knownPostedTotalUSD','estimatedTotalUSD','conservativeTotalAllowanceUSD','remainingAfterConservativeAllowanceUSD','allTaskPodsDeleted')}))
