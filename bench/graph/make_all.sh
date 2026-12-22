#!/bin/bash
# The experiment's stores: h small, medium, large; g and p medium. bash make_all.sh OUT_FOLDER
set -e
here=$(dirname "$(readlink -f "$0")")
make() { [ -f "$1/$2/store/events.sqlite" ] || python3 "$here/stores.py" "$1/$2" "$3" "$4" "$5"; }
make "$1" h10k h 10000 1000
make "$1" h60k h 60000 5000
make "$1" g60k g 60000 5000
make "$1" p60k p 60000 5000
make "$1" h240k h 240000 20000
