#!/bin/bash
cd /root/w
while ! grep -q "WARM DONE" warmtime.log; do sleep 5; done
rm -rf run-warm run-load; cp -r /root/data/medium run-load
swapon /swap 2>/dev/null; export PATH=/root/node/bin:$PATH
HOME=/root/oc-home openclaw gateway --allow-unconfigured --port 18999 > gateway.log 2>&1 & sleep 45
used=$(free -m | awk '/Mem:/{u=$2-$7} /Swap:/{print u+$3}'); python3 ballast.py $((2535 - used)) & B=$!; sleep 20
/root/venv/bin/python /root/tree/bench/core/appload.py /root/w/run-load /root/search-core/target/release/the-machine-search /root/m/gemma-q4.tmv 100 'a Gateway, 2,535 MB in use before it'
free -m
kill $B; for p in $(pgrep -f 'openclaw'); do kill $p; done
echo LOAD DONE
