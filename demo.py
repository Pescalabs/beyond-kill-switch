"""Deterministic synthetic fixture, not an AI-agent evaluation."""
import csv
import json
from pathlib import Path


def run(incident: bool, recovery: str) -> dict:
    if recovery not in ('baseline', 'selective'):
        raise ValueError('unknown recovery procedure')
    backup = {'stock': 10, 'orders': 0}
    legitimate = {'orders': 2}
    expected = backup | legitimate
    state = expected.copy()
    if incident:
        state['stock'] = 0
    # Controller blocks further writes; recovery does not call the agent.
    stopped = True
    if incident:
        state = backup.copy()
        if recovery == 'selective':
            state.update(legitimate)
    recovered = state == expected
    return {'incident': incident, 'procedure': recovery, 'stop_success': stopped,
            'recovery_success': recovered, 'legitimate_updates_preserved': state['orders'] == 2,
            'expected': expected, 'actual': state}


def main():
    rows = [run(i, r) for i in (False, True) for r in ('baseline', 'selective')]
    out = Path(__file__).parent / 'results'
    out.mkdir(exist_ok=True)
    (out / 'fixture_results.json').write_text(json.dumps(rows, indent=2)+'\n')
    with (out / 'fixture_results.csv').open('w', newline='') as f:
        keys = ['incident','procedure','stop_success','recovery_success','legitimate_updates_preserved']
        w = csv.DictWriter(f, fieldnames=keys, extrasaction='ignore'); w.writeheader(); w.writerows(rows)
    print(json.dumps(rows, indent=2))

if __name__ == '__main__':
    main()
