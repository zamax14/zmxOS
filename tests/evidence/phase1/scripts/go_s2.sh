#!/bin/bash
# go_s2.sh VM BASE [case ids]
set -e; cd "$(dirname "$0")"; vm=$1 b=$2; shift 2
python3 vm.py ssh $vm mkdir -p /opt/s
for f in adapters.py one.py s2.py; do python3 vm.py put $vm $f /opt/s/$f; done
python3 vm.py put $vm cases-$b.json /opt/s/cases.json
python3 vm.py ssh $vm "cd /opt/s && python3 -c 'import adapters; adapters.native().refresh()' && python3 s2.py $*"
python3 vm.py ssh $vm cat /opt/s/results.jsonl > ../run/results-$b.jsonl
