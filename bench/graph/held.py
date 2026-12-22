"""Memory held at the end of each pass, from profile_build.py's lines: python3 bench/graph/held.py FILE.jsonl"""
import json
import sys

for line in open(sys.argv[1]):
    r = json.loads(line)
    print(f"{r.get('what', '')} {r['store']} {r['version']} cpu {r['cpu_ms']} peak {r['peak_mb']}:", ' '.join(f'{k}={v}' for k, v in r['held_mb'].items()))
