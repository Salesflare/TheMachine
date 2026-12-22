#!/bin/bash
# profile_all.sh DATA OUT.jsonl REPEATS VERSION...: each store's cold build (an empty Graph) and a repeat build after
# 20 new rows, each version on its own fresh copy. One JSON line per run (profile_build.py).
here=$(dirname "$(readlink -f "$0")")
data=$1 out=$2 repeats=$3
shift 3
for run in $(seq 1 "$repeats"); do
  for store in h10k h60k g60k p60k h240k; do
    for version in "$@"; do
      rm -rf "$data/copy"
      mkdir -p "$data/copy/$store"
      cp -r "$data/$store/store" "$data/copy/$store/store"
      echo "{\"run\": $run, \"case\": \"cold\", \"found\": $(python3 "$here/profile_build.py" "$data/copy/$store" --with="$version")}" >> "$out"
      python3 "$here/change.py" "$data/copy/$store" new 20
      echo "{\"run\": $run, \"case\": \"repeat\", \"found\": $(python3 "$here/profile_build.py" "$data/copy/$store" --with="$version")}" >> "$out"
    done
  done
done
rm -rf "$data/copy"
