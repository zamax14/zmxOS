#!/bin/bash
# s4_run.sh TREE NAME [--luks PASS] : one install on the 14 GiB disk with the 3 GiB decoy disk open next to it
set -uo pipefail; tree=$1 name=$2; shift 2
bysize() { echo /dev/$(lsblk -bdno NAME,SIZE | awk -v s=$1 '$2==s*2^30{print $1}'); }
D=$(bysize 14) X=$(bysize 3) W=$(bysize 60); [ "$(systemd-detect-virt)" = kvm ] && [ $D != /dev/ ] && [ $X != /dev/ ] || exit 9
mountpoint -q /work || { mkdir -p /work; mount $W /work; }; o=/work/runs/$name; rm -rf $o; mkdir -p $o
open_decoy() { mkdir -p /decoy/{plain,luks,lvm,btrfs}; printf decoy | cryptsetup open --readonly ${X}2 decoyluks --key-file - ; vgchange -qay decoyvg >/dev/null
  mount -o ro,noload ${X}1 /decoy/plain; mount -o ro,noload /dev/mapper/decoyluks /decoy/luks; mount -o ro,noload /dev/decoyvg/lv /decoy/lvm; mount -o ro ${X}4 /decoy/btrfs; }
if ! blkid ${X}4 >/dev/null; then
  sgdisk -Z $X >/dev/null; sgdisk -n1:0:+700M -n2:0:+700M -t2:8309 -n3:0:+700M -t3:8e00 -n4:0:0 $X >/dev/null; udevadm settle
  mkfs.ext4 -qF ${X}1; printf decoy | cryptsetup -q luksFormat --pbkdf-memory 65536 ${X}2 --key-file -; printf decoy | cryptsetup open ${X}2 decoyluks --key-file -; mkfs.ext4 -qF /dev/mapper/decoyluks
  pvcreate -qy ${X}3 >/dev/null; vgcreate -q decoyvg ${X}3 >/dev/null; lvcreate -qyn lv -l 100%FREE decoyvg >/dev/null; mkfs.ext4 -qF /dev/decoyvg/lv; mkfs.btrfs -qf ${X}4
  for s in ${X}1 /dev/mapper/decoyluks /dev/decoyvg/lv ${X}4; do mount $s /mnt; head -c 50M /dev/urandom > /mnt/data; umount /mnt; done; cryptsetup close decoyluks; vgchange -qan decoyvg >/dev/null
fi
umount -R /decoy/* 2>/dev/null; mountpoint -q /decoy/luks || true; [ -e /dev/mapper/decoyluks ] && cryptsetup close decoyluks; open_decoy
umount -R /tmp/calamares-root-* 2>/dev/null; for m in $(ls /dev/mapper | grep ^luks-); do cryptsetup close $m; done
wipefs -qaf $D; sgdisk -Z $D >/dev/null 2>&1; udevadm settle
state() { findmnt -rno TARGET,SOURCE,OPTIONS | grep ^/decoy | sort; dmsetup info -c --noheadings -o name,open | grep ^decoy | sort; }
sum() { dd if=$X bs=4M iflag=direct status=none | sha256sum | cut -c1-64; }
modprobe -a squashfs loop; sync; state > $o/decoy-before.txt; sum > $o/sum-before.txt; s0=$(cat /sys/class/block/${X##*/}/stat | awk '{print $7}')
python3 /root/drive.py $tree $o $D "$@" > $o/drive.log 2>&1; rc=$?
sync; state > $o/decoy-after.txt; sum > $o/sum-after.txt; s1=$(cat /sys/class/block/${X##*/}/stat | awk '{print $7}')
cmp -s $o/decoy-before.txt $o/decoy-after.txt && a=kept || a=CHANGED; cmp -s $o/sum-before.txt $o/sum-after.txt && b=identical || b=CHANGED
echo "RUN $name tree=$tree installer_rc=$rc decoy_open_state=$a decoy_bytes=$b decoy_sectors_written=$((s1-s0)) seconds=$SECONDS" | tee $o/result.txt
