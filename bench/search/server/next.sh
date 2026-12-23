#!/bin/bash
# 1: a whole search over all 99,122 vectors beside a real Gateway; 2: the app's pages during the fill
cd /root/w
P=/root/search-core/target/release/the-machine-search; M=/root/m/gemma-q4.tmv
swapon /swap 2>/dev/null
export PATH=/root/node/bin:$PATH
HOME=/root/oc-home openclaw gateway --allow-unconfigured --port 18999 > gateway.log 2>&1 & sleep 45
W="/root/venv/bin/python whole.py /root/tree /root/data/medium /root/set/vec-gemmaprog.npz mine $P $M"
echo "== beside a Gateway at rest"; free -m | sed -n 2,3p; $W; free -m | sed -n 2,3p
for total in 2535 3415; do
  used=$(free -m | awk '/Mem:/{u=$2-$7} /Swap:/{print u+$3}')
  python3 ballast.py $((total - used)) & B=$!; sleep 25
  echo "== beside a Gateway, $total MB in use before it"; free -m | sed -n 2,3p; $W; free -m | sed -n 2,3p
  kill $B; sleep 5
done
rm -rf /root/w/run-app /root/w/fill-data /root/w/whole-mine; cp -r /root/data/medium /root/w/run-app
used=$(free -m | awk '/Mem:/{u=$2-$7} /Swap:/{print u+$3}'); python3 ballast.py $((2535 - used)) & B=$!; sleep 20
echo "== pages"; /root/venv/bin/python /root/tree/bench/core/appfill.py /root/w/run-app $P $M 100 'a Gateway, 2,535 MB in use before it'
kill $B
for p in $(pgrep -f 'openclaw'); do kill $p; done
echo NEXT DONE
