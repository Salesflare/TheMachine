#!/bin/bash
# the final 4-bit program on the CX23, alone on the server; the same 60 messages as on the CAX11
systemctl stop unattended-upgrades apt-daily.timer apt-daily-upgrade.timer 2>/dev/null
cd /root/s
sha256sum gemma-q4.tmv | cut -c1-12
lscpu | grep "Model name"
export LD_LIBRARY_PATH=$(dirname $(find /root/s/llama -name llama-server | head -1))
B="python3 bench_embed.py messages.jsonl"
$B program ./tms-x86 gemma-q4.tmv --cpus 0 --repeat 5 --n 60
SEARCH_PLAIN=1 $B program ./tms-x86 gemma-q4.tmv --cpus 0 --repeat 1 --n 10
$B server gemma-qat-q4 --cpus 0 --repeat 3 --n 60 -- $LD_LIBRARY_PATH/llama-server -m q40.gguf --embedding --port 8799 -np 1 -c 512 -b 512 -ub 512 -t 1
systemctl start unattended-upgrades apt-daily.timer apt-daily-upgrade.timer 2>/dev/null
echo X86B DONE
