"""Medians and spread of profile_all.sh's runs: python3 bench/graph/table.py OUT.jsonl"""
import collections
import json
import statistics
import sys

runs = collections.defaultdict(list)
for line in open(sys.argv[1]):
    try:
        r = json.loads(line)
    except ValueError:
        continue
    f = r['found']
    runs[(f['store'], r['case'], f['version'])].append(f)
for (store, case, version), found in sorted(runs.items()):
    cpu, peak = [f['cpu_ms'] for f in found], [f['peak_mb'] for f in found]
    passes = {k: round(statistics.median(f['pass_cpu_ms'][k] for f in found)) for k in found[0]['pass_cpu_ms']}
    top = ' '.join(f'{k}={v}' for k, v in sorted(passes.items(), key=lambda p: -p[1])[:7])
    held = {k: round(statistics.median(f['held_mb'][k] for f in found)) for k in ('setup', 'identities', 'strength', 'rows')}
    print(f"{store:6} {case:7} {version:9} n={len(found)} cpu {statistics.median(cpu):6.0f} ({min(cpu)}-{max(cpu)}) wall {statistics.median(f['wall_ms'] for f in found):6.0f} "
          f"peak {statistics.median(peak):4.0f} MB | {top} | held {held}")
