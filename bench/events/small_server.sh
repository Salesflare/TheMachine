#!/bin/bash
# small_server.sh <folder with the made-up store>: all measurements one after the other on a quiet small server (about 8 minutes).
# Expects /root/events with three checkouts: old and new (the versions to compare) and core (this branch, reader built).
cd /root/events || exit 1
echo "stream E, $(date -u +%H:%M) UTC, about 45 minutes" > /root/IN_USE
systemctl stop apt-daily.timer apt-daily-upgrade.timer sysstat-collect.timer 2>/dev/null
O=/root/events/out; mkdir -p $O /root/events/tmp; new=/root/events/new; old=/root/events/old
cp -r core/bench/events/. $new/bench/events 2>/dev/null || { mkdir -p $new/bench; cp -r core/bench/events $new/bench/; }
{ uname -m; nproc; free -m | sed -n 2p; cat /sys/block/sda/queue/scheduler; python3 --version; } > $O/machine.txt
(cd $new && python3 bench/events/steps.py 1000 5) > $O/steps.txt 2>&1
(cd $new && python3 bench/events/reader_same.py 1000 100000) > $O/reader.txt 2>&1
python3 core/bench/events/lockhold.py /root/events/tmp 100 0.1 > $O/lock-quiet.txt 2>&1
python3 core/bench/events/lockhold.py /root/events/tmp 60 0.1 busy > $O/lock-busy.txt 2>&1
rm -f tmp/*
(cd $new && python3 bench/events/commit.py /root/events/tmp 20000 100) > $O/commit.txt 2>&1
rm -rf tmp/*
for v in old new; do
  mkdir -p tmp/$v; cp $1/events.sqlite $1/message-content.key tmp/$v/
  python3 core/bench/events/graph_lock.py /root/events/$v /root/events/tmp/$v/events.sqlite cold 5 > $O/graph-$v.txt 2>&1
  rm -rf tmp/$v
done
echo DONE > $O/done
