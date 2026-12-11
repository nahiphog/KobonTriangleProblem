# Reproducing and continuing this session

The mathematical status is in `current_status.md`. Run these from the repository
root with a working Python 3 interpreter:

```text
python analysis/verify_three71_certificates.py
python analysis/three_shared_equality_audit.py
python analysis/safe_tail_audit.py
python analysis/safe_tail_forest.py
python analysis/safe_tail_bound.py analysis/out/three71-path-certificate.json
python analysis/verify_runpod_archives.py
```

These use exact arithmetic. The last command verifies each cloud archive and
every member listed in its manifest without extracting files.

To regenerate the strongest three-point SAT relaxation, for example:

```text
python analysis/three_tail_sat.py collinear --pairing --out collinear-safe-pairing.cnf
python analysis/three_tail_sat.py path --pairing --out path-safe-pairing.cnf
python analysis/three_tail_sat.py triangle --pairing --out triangle-safe-pairing.cnf
```

The output includes metadata and a CNF hash. Run a proof-producing solver and
independently verify any complete UNSAT proof against that exact CNF. An UNKNOWN
answer, an incomplete DRAT stream, or a SAT sign model without straight-line
realization does not settle the geometric problem. The added geometric cuts
also depend on the written lemmas; DRAT checks the encoded formula, not those
mathematical premises.

For the smaller equality branch, use `three_shared_equality_sat.py` with kind
`collinear` or `path` and `--out`. This fixes the necessary three-shared-edge
structure rather than the coordinates of a known construction.

## Cloud archives

The following files are under `analysis/out`:

* `runpod-completed-research.tar.gz`: projected kernel census records, bounded
  pilot records, and the executed sources captured at that point in the run.
* `runpod-kernel-covers.tar.gz`: all five partial slack covers and the partial
  budgeted cover, including emitted models, learned clauses, gate definitions,
  CNFs, metadata, and independent sample-audit results.
* `runpod-final-research.tar.gz`: final construction-search coordinates, chart
  and line-move records, solver results/logs/metadata, and executed sources.

Each has a corresponding `runpod-*-archive.json` with its byte count and SHA-256.
The embedded manifest hashes individual files. Final unrestricted SAT CNFs can
be regenerated from the preserved executed sources; their build hashes are
recorded. Incomplete large proof streams were not retained as certificates.

Several cloud manager scripts contain this session's absolute paths and fixed
deadlines. Do not rerun them unchanged expecting a new full experiment. Prefer
the individual encoders/checkers, choose an explicit new deadline, and preserve
the original artifacts. The visited kernels and learned blocks can support a
resume implementation, but they are not themselves a serialized solver state.

The compiler/library versions and binary hashes are in `execution-environment.json`
inside the final archive. Exact sources in the archives may precede later local
CLI or reporting improvements; use the archived version when reproducing a
recorded source or CNF hash.
