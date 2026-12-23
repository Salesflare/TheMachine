#!/bin/bash
# The first fill and searches beside what a hosted Machine runs. Limited to one core's worth, as the plan says.
cd /root/w
P=/root/search-core/target/release/the-machine-search; M=/root/m/gemma-q4.tmv
[ -f /swap ] || { fallocate -l 4G /swap && chmod 600 /swap && mkswap /swap > /dev/null; }
swapon /swap 2>/dev/null
F="/root/venv/bin/python fill.py /root/tree /root/data/medium $P $M"
cat > ballast.py <<'E'
"""Holds MB of memory that doesn't compress to nothing, and touches a tenth of it every second, as a running program does."""
import os, random, sys, time
n = int(sys.argv[1]) * 256
b = bytearray(os.urandom(1 << 20) * (n // 256))
while True:
    for _ in range(n // 10): b[random.randrange(n) * 4096] ^= 1
    time.sleep(1)
E
rm -rf fill-data
$F 150 'nothing beside it'
# the own engine: 0.1 GB (stream runtime), and 0.35 GB for the rest of the Machine's services
python3 ballast.py 450 & B=$!; sleep 8
$F 150 'beside the own engine (450 MB held)'
kill $B; sleep 2
export PATH=/root/node/bin:$PATH
HOME=/root/oc-home openclaw gateway --allow-unconfigured --port 18999 > gateway.log 2>&1 & sleep 45
G=$(pgrep -f 'openclaw.*gateway|openclaw-gateway' | head -1); grep -E 'VmHWM|RssAnon|RssFile' /proc/$G/status; tail -2 gateway.log | cut -c1-200
$F 150 'beside a Gateway at rest'
# up to the median and to the 90th percentile of the 27 hosted Machines (2,535 and 3,415 MB in use, swap included)
for total in 2535 3415; do
  used=$(free -m | awk '/Mem:/{u=$2-$7} /Swap:/{print u+$3}')
  python3 ballast.py $((total - used)) & B=$!; sleep 25
  $F 150 "beside a Gateway, $total MB in use before it"
  kill $B; sleep 5
done
pkill openclaw; kill $G 2>/dev/null
echo BESIDE DONE
