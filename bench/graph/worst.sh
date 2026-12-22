#!/bin/bash
# worst.sh STORE WORK OUT.jsonl REPEATS: many people who all write to each other (stores.py p 60000 5000), full builds and
# builds after 20 new history rows, each version on a fresh copy, so an update never passes for a full build.
here=$(dirname "$(readlink -f "$0")")
rm -f "$3"
for n in $(seq "$4"); do
  for version in today onepass live live:0 days:rust; do
    rm -rf "${2:?}/worst"
    cp -r "$1" "$2/worst"
    python3 "$here/profile_build.py" "$2/worst" --with=$version | sed 's/^{/{"what": "full", /' >> "$3"
    python3 "$here/change.py" "$2/worst" new 20 > /dev/null 2>&1
    python3 "$here/profile_build.py" "$2/worst" --with=$version | sed 's/^{/{"what": "after 20 new", /' >> "$3"
  done
done
rm -rf "${2:?}/worst"
python3 - "$3" << 'END'
import json, statistics, sys
rows = [json.loads(line) for line in open(sys.argv[1])]
for key in dict.fromkeys((r['what'], r['version']) for r in rows):
    mine = [r for r in rows if (r['what'], r['version']) == key]
    cpu = [r['cpu_ms'] / 1000 for r in mine]
    print(f"{key[0]:13} {key[1]:10} n={len(mine)} cpu {statistics.median(cpu):5.1f} s ({min(cpu):.1f}-{max(cpu):.1f}) peak {statistics.median(r['peak_mb'] for r in mine):.0f} MB days {mine[-1]['days'].get('again')} of {mine[-1]['days'].get('days')}")
END
