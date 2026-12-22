#!/bin/bash
# final.sh MADE_DATA WORK OUT [large]: every timing of 02-graph.md on one bench server, five repeats (large: two).
# MADE_DATA holds stream M's small, medium and large (bench/core/data.py); nothing there is opened, only copied.
here=$(dirname "$(readlink -f "$0")")
data=$1 work=$2 out=$3
mkdir -p "$work" "$out"
{
  date -u +%FT%TZ; uname -mr; nproc; free -m | sed -n 2p; python3 --version; cargo --version
  python3 -c 'import sqlite3; print("SQLite", sqlite3.sqlite_version)'
  git -C "$here" rev-parse HEAD 2> /dev/null || cat "$here/COMMIT"
} > "$out/machine.txt" 2>&1
copy() { rm -rf "${work:?}/$2"; cp -r "$data/$1" "$work/$2"; }
python3 "$here/versions.py" "$data/medium" "$work/versions" 5 today onepass days days:rust > "$out/versions-medium.txt" 2>&1
copy medium kernels
python3 "$here/kernels_same.py" "$work/kernels" 5 > "$out/kernels.txt" 2>&1
python3 "$here/kernels_same.py" "$work/kernels" 5 --no-gc >> "$out/kernels.txt" 2>&1
python3 "$here/connect.py" "$work/kernels" 5 > "$out/connect.txt" 2>&1
copy medium lock
for n in 1 2 3 4 5; do
  python3 "$here/lock_time.py" "$work/lock"
done > "$out/lock.txt" 2>&1
for n in 1 2 3 4 5; do
  python3 "$here/profile_build.py" "$work/lock"
  python3 "$here/profile_build.py" "$work/lock" --no-gc
done > "$out/gc.jsonl" 2>&1
copy medium mature
python3 "$here/mature.py" "$work/mature" > "$out/mature.txt" 2>&1
for n in 1 2 3 4 5; do
  for version in today onepass days days:rust; do
    python3 "$here/profile_build.py" "$work/mature" --with=$version
  done
done > "$out/mature.jsonl" 2>&1
python3 "$here/during.py" "$data/medium" "$work/during" 5 none today days days:rust > "$out/during.txt" 2>&1
if [ "$4" = large ]; then
  python3 "$here/versions.py" "$data/large" "$work/versions" 2 today onepass days days:rust > "$out/versions-large.txt" 2>&1
fi
rm -rf "${work:?}/versions" "${work:?}/kernels" "${work:?}/lock" "${work:?}/mature" "${work:?}/during"
date -u +%FT%TZ >> "$out/machine.txt"
echo FINAL DONE
