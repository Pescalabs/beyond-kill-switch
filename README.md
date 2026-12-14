# Beyond the Kill Switch — preliminary fixture (v0.1.0)

The Orfanik Initiative | https://orfanik.lat/beyond-papers/

Research question: does stopping an autonomous system imply independent recovery of essential functions?

## Status
This repository is an AI-assisted starter package awaiting investigator review. The three PDFs in `docs/` are pre-experimental drafts, not peer-reviewed or preregistered. The executable fixture is a deliberately constructed deterministic example, not a pilot involving AI agents. It does not estimate failure rates, validate the proposed metrics, or test H4.

## Reproduce
Python 3.10+; standard library only. From the repository root:

```sh
python -m unittest discover -s tests -v
python demo.py
```

Outputs: `results/fixture_results.json` and `.csv`. Four constructed cases compare two toy recovery procedures with and without a simulated incident. The stop flag is assigned by construction; it does not measure containment. The baseline restores a snapshot and loses a legitimate concurrent update; selective recovery replays that update. This contrast is deliberately simplified and must not be confused with the protocol's fair conventional baseline, which includes a legitimate transaction journal. No model calls, real systems, or personal data are involved.

## Next milestones
Implement a genuine controller, independent event capture, fair baseline with journal access, selective recovery, evaluator isolation and synthetic inventory/workflow scenarios. Run a pilot, revise and preregister the protocol before confirmatory experiments. See OF-TP-001 v0.4 for the planned factorial design and primary estimand.

## Attribution and release
AI-assisted code and drafting; investigator approval pending. Confirm author attribution and licensing before public release. No license is granted by this staging package. Do not represent fixture outputs as empirical AI safety findings.
