#!/bin/bash
# shards.sh <name> <requests file> [more for run.py]: one round in four parts at once; PAGES_ENGINE, PAGES_DATA and PAGES_OUT name where things are
set -u
NAME=$1; FILE=$2; shift 2
HERE=$(cd "$(dirname "$0")" && pwd)
OUT=${PAGES_OUT:-/root/work/pages-kept-out}/$NAME
mkdir -p "$OUT"
NUMBERS=$(python3 -c "import json,sys; n=[str(x['n']) for x in json.load(open(sys.argv[1]))]; print(*[','.join(n[i::4]) for i in range(4)])" "$HERE/$FILE")
for ONLY in ${PAGES_ONLY:-$NUMBERS}; do
  ENGINE=${PAGES_ENGINE:-/root/work/pages-engine/the-machine-engine} PYTHONPATH=$HERE/../.. timeout 2400 python3 "$HERE/run.py" --relay http://127.0.0.1:18090 --out "$OUT" \
    --only "$ONLY" --requests "$FILE" --data "${PAGES_DATA:-/root/work/pages-data}" "$@" > "$OUT.${ONLY%%,*}.log" 2>&1 &
done
wait
cat "$OUT".*.log | grep -E "^ ?[0-9]+ |Error|STOPPED" | sort -n
cat "$OUT".*.log | grep "^LOG page" | sort | uniq -c
cat "$OUT".*.log | grep "^GOOD"
rm -f "$OUT".*.log
