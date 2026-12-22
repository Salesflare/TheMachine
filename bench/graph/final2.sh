#!/bin/bash
# final2.sh MADE_DATA WORK OUT [large]: the final Python versions (onepass with compact data, live) against today, on the medium
# store as made (most of it history) and as a mature Machine has it (everything came in live); with large: 600,000 too.
here=$(dirname "$(readlink -f "$0")")
data=$1 work=$2 out=$3
mkdir -p "$work" "$out"
rm -rf "${work:?}/mature-medium" "${work:?}/versions"
cp -r "$data/medium" "$work/mature-medium"
python3 "$here/mature.py" "$work/mature-medium"
python3 "$here/versions.py" "$data/medium" "$work/versions" 5 today onepass live > "$out/final-medium.txt" 2>&1
python3 "$here/versions.py" "$work/mature-medium" "$work/versions" 5 today onepass live > "$out/final-mature-medium.txt" 2>&1
bash "$here/parts.sh" "$work/mature-medium" "$out/final-parts.jsonl" 5 > "$out/final-parts.txt" 2>&1
rm -rf "${work:?}/mature-medium"
if [ "$4" = large ]; then
  python3 "$here/versions.py" "$data/large" "$work/versions" 3 today onepass live live:0 > "$out/final-large.txt" 2>&1
  cp -r "$data/large" "$work/mature-large"
  python3 "$here/mature.py" "$work/mature-large"
  python3 "$here/versions.py" "$work/mature-large" "$work/versions" 3 today onepass live live:8 live:0 > "$out/final-mature-large.txt" 2>&1
  rm -rf "${work:?}/mature-large"
fi
echo FINAL2 DONE
