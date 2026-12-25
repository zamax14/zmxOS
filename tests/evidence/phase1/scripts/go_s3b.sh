#!/bin/bash
# go_s3b.sh VM : attach a blank 12 GiB virtual disk and build the encrypted target on it
set -e; cd "$(dirname "$0")"; vm=$1
if [ ! -e ../run/$vm/disk1.qcow2 ]; then python3 vm.py down $vm; qemu-img create -qf qcow2 ../run/$vm/disk1.qcow2 12G; python3 vm.py up $vm x --mem 2560; fi
for f in s3_common.sh s3_build.sh s3_restore.sh; do python3 vm.py put $vm $f /opt/s/$f; done
python3 vm.py ssh $vm 'unshare -m --propagation private bash /opt/s/s3_build.sh'
