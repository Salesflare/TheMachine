#!/bin/bash
# start.sh ARM OUT [run.py arguments] : one arm on the server under test, its clock at Thursday 2026-12-10 10:00 in Ghent.
B=/opt/own-loop
export TZ=Europe/Brussels PYTHONDONTWRITEBYTECODE=1 FAKETIME_DONT_FAKE_MONOTONIC=1 FAKETIME_NO_CACHE=1
export FAKETIME="-$(( $(date +%s) - $(date -d '2026-12-10 10:00' +%s) ))"
export LD_PRELOAD=$(find $B/faketime -name libfaketimeMT.so.1)
arm=$1 out=$2; shift 2
exec python3 $B/app/evals/own-loop/run.py --arm "$arm" --relay http://127.0.0.1:18080 --home $B/home-"$arm" --openclaw $B/openclaw/lib/node_modules/openclaw --out "$out" "$@"
