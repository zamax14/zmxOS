#!/bin/bash
# s3_restore.sh SNAPSHOT_NUMBER [--no-copy]   restore root from "Live", following ADR 006
. /opt/s/s3_common.sh
N=$1; mkdir -p /mnt/top; open; mount /dev/mapper/t /mnt/top; mount ${DISK}2 /mnt/top/@/boot 
S=/mnt/top/@snapshots/$N/snapshot; B=/mnt/top/@/boot; C=$S/usr/lib/zmxos/boot; found=
fail() { echo "REFUSED: $*"; umount $B /mnt/top; cryptsetup close t; exit 3; }
[ -d $S ] || fail "no snapshot $N"
kver() { file -bL "$1" | grep -oP 'version \K\S+'; }
command -v file >/dev/null || { case $ID in debian) apt-get -yqq install file;; fedora) dnf5 -yq install file;; arch) pacman -S --noconfirm --needed file;; esac; } >/dev/null 2>&1
for m in $(ls $S/usr/lib/modules 2>/dev/null | sort -rV); do
  [ -e $S/usr/lib/modules/$m/modules.dep ] || continue
  for src in $B $C $S/usr/lib/modules/$m; do
    [ "${2:-}" = --no-copy ] && [ $src != $B ] && continue
    for k in $src/vmlinuz*; do [ -f "$k" ] && [ "$(kver $k)" = "$m" ] && { found="$found $m|$k"; break 2; }; done
  done
done
[ -n "$found" ] || fail "snapshot $N has modules [$(ls $S/usr/lib/modules | xargs)] but no matching kernel in /boot [$(for k in $B/vmlinuz*; do kver $k; done | xargs)] or in the snapshot"
echo "matches:$found"
umount $B; mv /mnt/top/@ /mnt/top/@replaced-$(date +%s); btrfs -q subvolume snapshot $S /mnt/top/@; umount /mnt/top; mnt; binds
first=
for f in $found; do m=${f%%|*}; k=${f#*|}; first=${first:-$m}
  case $ID in
   arch) p=$(cat $T/usr/lib/modules/$m/pkgbase); cp $T/usr/lib/modules/$m/vmlinuz $T/boot/vmlinuz-$p;;
   *) [ -e $T/boot/vmlinuz-$m ] || for x in $T/usr/lib/zmxos/boot/*$m*; do cp -p $x $T/boot/; done;;
  esac; done
case $ID in
 debian) for f in $found; do chroot $T update-initramfs -c -k ${f%%|*} >/dev/null; done
   for k in $T/boot/vmlinuz-*; do v=${k##*vmlinuz-}; [ -d $T/usr/lib/modules/$v ] || { mkdir -p $T/boot/unmatched; mv $T/boot/*-$v $T/boot/unmatched/; }; done; chroot $T update-grub 2>/dev/null;;
 fedora) for f in $found; do chroot $T kernel-install add ${f%%|*} /usr/lib/modules/${f%%|*}/vmlinuz; done
   for e in $T/boot/loader/entries/*.conf; do v=$(awk '$1=="version"{print $2}' $e); [ -d $T/usr/lib/modules/$v ] || rm $e; done
   chroot $T grub2-mkconfig -o /boot/grub2/grub.cfg 2>/dev/null; chroot $T grub2-set-default 0; chroot $T setfiles -F /etc/selinux/targeted/contexts/files/file_contexts /boot;;
 arch) chroot $T mkinitcpio -P >/dev/null 2>&1 || true; chroot $T grub-mkconfig -o /boot/grub/grub.cfg 2>/dev/null;;
esac
umnt; echo "RESTORE-OK default=$first"
