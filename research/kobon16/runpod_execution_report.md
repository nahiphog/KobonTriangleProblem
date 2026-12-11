# Runpod execution and cleanup

Runpod was used for the calculations, including exact C++ enumeration,
independent JavaScript coverage counts, exact coordinate searches, and CaDiCaL
SAT experiments. These were CPU workloads; a GPU was not needed.

The last pod had 16 vCPUs, 32 GB RAM, and a quoted compute rate of $0.48/hour.
It ran from 18:49:47 UTC until deletion was confirmed by 22:14:37 UTC on
10 December 2026. All task-created pods are deleted. The final delete returned
204 and the subsequent get returned 404. Unrelated account resources were
left untouched.

| Task pod | Compute rate/hour | Status |
|---|---:|---|
| `34p2v7okv649t4` | $0.24 | Deleted |
| `ysrol3mksxxh9y` | $0.24 | Deleted |
| `5x7mtm15y2pp93` | $0.24 | Deleted; 404 confirmed |
| `txmiflyyeswqm5` | $0.24 | Deleted; 404 confirmed |
| `0b1fi39g7cjqie` | $0.48 | Deleted; 404 confirmed |
| `nsb1sx9bqj4c61` | $0.48 | Deleted; 404 confirmed |

Posted charges for the first five total $0.9447800266625563. At final cleanup,
posted charges across all six total $2.105933687684228, but the latest pod's
billing has not caught up with its full runtime. The elapsed-runtime estimate
including storage is about **$2.59 total**, against the original **$10 budget**.
Rounding the last runtime up to a minute and allowing $0.01 for its storage
gives a conservative total allowance of $2.594780026662556, leaving $7.4052
of the authorization. These estimates are distinguished from posted billing
in `analysis/out/runpod-budget-ledger.json`.

The three retrieved archives total 83,072,008 bytes. Their outer SHA-256 hashes
and all 6,148 manifest entries passed local verification before final pod
deletion. Exact coordinates were transferred without conversion through
floating-point JSON numbers. Sources, logs, models, blocking clauses, and
metadata are retained; incomplete large DRAT streams are explicitly not proof
certificates. See `reproduce_session.md` and
`analysis/out/runpod-archive-integrity.json`.

The final unrestricted equality/tail SAT searches all returned UNKNOWN.
The two final construction walks stopped after 456 and 236 neighborhoods,
with 6,601 and 3,364 new candidates independently checked. Neither
found a 72-triangle three-linked construction. These are bounded search results,
not global impossibility proofs.
