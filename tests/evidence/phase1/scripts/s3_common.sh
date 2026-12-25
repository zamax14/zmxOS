# sourced by the S3 scripts; only ever touches the 12 GiB virtual disk of the spike VM
set -euo pipefail
PASS=spike-pass; T=/mnt/t; . /etc/os-release
DISK=/dev/$(lsblk -bdno NAME,SIZE | awk '$2==12884901888{print $1}')
[ "$(systemd-detect-virt)" = kvm ] && [ "$DISK" != /dev/ ] || { echo "no spike disk"; exit 1; }
O=compress=zstd:1,noatime
open() { [ -e /dev/mapper/t ] || printf %s $PASS | cryptsetup open ${DISK}3 t --key-file -; }
mnt() { open; mkdir -p $T; mount -o $O,subvol=@ /dev/mapper/t $T; mkdir -p $T/{home,var/log,var/cache,.snapshots,boot}
  for p in home:home log:var/log cache:var/cache snapshots:.snapshots; do mount -o $O,subvol=@${p%%:*} /dev/mapper/t $T/${p#*:}; done
  mount ${DISK}2 $T/boot; mkdir -p $T/boot/efi; mount ${DISK}1 $T/boot/efi; }
binds() { for d in proc sys dev; do mount --rbind /$d $T/$d; mount --make-rslave $T/$d; done; mount -t tmpfs tmpfs $T/run; rm -f $T/etc/resolv.conf; cp -L /etc/resolv.conf $T/etc/resolv.conf; }
umnt() { sync; umount -R $T 2>/dev/null || { fuser -vm $T 2>&1 | head -5 || true; umount -lR $T; }; for i in 1 2 3 4 5; do cryptsetup close t 2>/dev/null && return; sleep 1; done; cryptsetup close t; }
