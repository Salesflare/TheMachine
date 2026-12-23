cd /root/w
[ -d /root/today ] || git clone -q --depth 1 https://github.com/Salesflare/TheMachine /root/today
/root/llama.cpp/build/bin/llama-server -m /root/m/gemma/embeddinggemma-300M-Q8_0.gguf --alias g --embedding --host 127.0.0.1 --port 8797 -np 1 -c 2048 -b 2048 -ub 2048 -t 2 > whole-llama.log 2>&1 &
S=$!; sleep 5
taskset -c 0,1 /root/venv/bin/python whole.py /root/today /root/data/medium /root/set/vec-gemmaprog.npz today http://127.0.0.1:8797
grep -E "VmHWM|RssAnon|RssFile" /proc/$S/status
kill $S; sleep 2
taskset -c 0,1 /root/venv/bin/python whole.py /root/tree /root/data/medium /root/set/vec-gemmaprog.npz mine /root/search-core/target/release/the-machine-search /root/m/gemma-q4.tmv
echo WHOLE DONE
