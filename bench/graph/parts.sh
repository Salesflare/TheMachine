#!/bin/bash
# parts.sh STORE_COPY OUT.jsonl [REPEATS]: what each change of onepass.py gives alone, and all together, in turns.
here=$(dirname "$(readlink -f "$0")")
rm -f "$2"
for n in $(seq "${3:-5}"); do
  for part in none once header known gc pairs compact once,compact once,header,known,gc,pairs once,header,known,gc,pairs,compact; do
    ONEPASS=$part python3 "$here/profile_build.py" "$1" --with=onepass | sed "s/\"version\": \"onepass\"/\"version\": \"$part\"/" >> "$2"
  done
done
python3 - "$2" << 'END'
import json, statistics, sys
rows = [json.loads(line) for line in open(sys.argv[1])]
for part in dict.fromkeys(r['version'] for r in rows):
    cpu = [r['cpu_ms'] for r in rows if r['version'] == part]
    print(f"{part:36} cpu {statistics.median(cpu):6.0f} ({min(cpu)}-{max(cpu)}) peak {statistics.median(r['peak_mb'] for r in rows if r['version'] == part):.0f} MB")
END
