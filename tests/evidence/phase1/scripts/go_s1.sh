#!/bin/bash
set -e; cd "$(dirname "$0")"; vm=$1 b=$2
python3 vm.py put $vm ../img/mise/mise-v2026.12.18-linux-x64 /opt/s/mise
for f in adapters.py s1one.py s1.py; do python3 vm.py put $vm $f /opt/s/$f; done
python3 vm.py put $vm s1-$b.json /opt/s/s1.json
python3 vm.py ssh $vm "chmod +x /opt/s/mise; cd /opt/s && rm -f s1.jsonl; JOBS=4 python3 s1.py" >/dev/null
python3 vm.py ssh $vm cat /opt/s/s1.jsonl > ../run/s1-$b.jsonl
