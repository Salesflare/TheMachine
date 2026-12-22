#!/bin/bash
# verify_all.sh OUT_FOLDER VERSION STEPS SEED...: verify.py on h, g and p for each seed, four at a time; the last lines
# say how many changes came out equal to today's build from scratch.
here=$(dirname "$(readlink -f "$0")")
out=$1 version=$2 steps=$3
shift 3
mkdir -p "$out"
for seed in "$@"; do
  echo "h 1500 $seed"
  echo "g 1000 $seed"
  echo "p 250 $seed"
  echo "c 800 $seed"
done | xargs -P 4 -L 1 bash -c 'python3 "$0"/verify.py "$1/$3-$5" "$3" "$4" "$2" "$5" '"$steps"' > "$1/$3-$5.log" 2>&1' "$here" "$out" "$version"
grep -h "DIFFERS\|EMPTY\|failed\|Error" "$out"/*.log | head -20
grep -h "seed.*equal" "$out"/*.log
