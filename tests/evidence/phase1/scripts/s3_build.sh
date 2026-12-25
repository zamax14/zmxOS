#!/bin/bash
. /opt/s/s3_common.sh
case $ID in
 debian) apt-get -qq update; apt-get -yqq install debootstrap cryptsetup-bin btrfs-progs gdisk dosfstools >/dev/null;;
 fedora) dnf5 -yq install cryptsetup btrfs-progs gdisk dosfstools >/dev/null;;
 arch) pacman -Sy --noconfirm --needed arch-install-scripts cryptsetup btrfs-progs gptfdisk dosfstools >/dev/null;;
esac
sgdisk -Z $DISK >/dev/null; sgdisk -n1:0:+1G -t1:ef00 -n2:0:+1536M -t2:8300 -n3:0:0 -t3:8309 $DISK >/dev/null; udevadm settle
mkfs.vfat -F32 ${DISK}1 >/dev/null; mkfs.ext4 -qF ${DISK}2
printf %s $PASS | cryptsetup -q luksFormat --type luks2 --pbkdf argon2id --pbkdf-memory 524288 ${DISK}3 --key-file -
open; mkfs.btrfs -qf /dev/mapper/t; mkdir -p /mnt/top; mount /dev/mapper/t /mnt/top
for s in @ @home @log @cache @snapshots; do btrfs -q subvolume create /mnt/top/$s; done; umount /mnt/top; mnt
LU=$(blkid -s UUID -o value ${DISK}3); BU=$(blkid -s UUID -o value /dev/mapper/t); XU=$(blkid -s UUID -o value ${DISK}2); EU=$(blkid -s UUID -o value ${DISK}1)
CMD="console=tty0 console=ttyS0,115200"
case $ID in
 debian) debootstrap --include=ca-certificates trixie $T http://deb.debian.org/debian >/dev/null;;
 fedora) dnf5 -yq --installroot=$T --use-host-config --releasever=45 --repo=fedora --setopt=install_weak_deps=False install \
   fedora-release-cloud fedora-repos dnf5 libdnf5-plugin-actions systemd kernel-core kernel-modules-core kernel-modules shim-x64 grub2-efi-x64 grub2-tools grub2-tools-minimal grubby dracut cryptsetup btrfs-progs e2fsprogs dosfstools openssh-server snapper passwd NetworkManager selinux-policy-targeted policycoreutils tar >/dev/null;;
 arch) printf '[options]\nArchitecture=x86_64\nSigLevel=Required DatabaseOptional\n[core]\nServer=https://archive.archlinux.org/repos/2026/11/20/$repo/os/$arch\n[extra]\nServer=https://archive.archlinux.org/repos/2026/11/20/$repo/os/$arch\n' >/tmp/old.conf
   pacstrap -C /tmp/old.conf $T base linux linux-lts mkinitcpio grub btrfs-progs cryptsetup openssh snapper snap-pac dosfstools >/dev/null;;
esac
cat > $T/etc/fstab <<F
UUID=$BU / btrfs $O,subvol=@ 0 0
UUID=$BU /home btrfs $O,subvol=@home 0 0
UUID=$BU /var/log btrfs $O,subvol=@log 0 0
UUID=$BU /var/cache btrfs $O,subvol=@cache 0 0
UUID=$BU /.snapshots btrfs $O,subvol=@snapshots 0 0
UUID=$XU /boot ext4 defaults 0 2
UUID=$EU /boot/efi vfat umask=0077 0 2
F
echo spike > $T/etc/hostname; mkdir -p $T/root/.ssh; cp /root/.ssh/authorized_keys $T/root/.ssh/; chmod 700 $T/root/.ssh
mkdir -p $T/etc/systemd/network; printf '[Match]\nName=en* eth*\n[Network]\nDHCP=yes\n' > $T/etc/systemd/network/80.network
binds
cat > $T/usr/local/sbin/zmx-copyboot <<'F'
#!/bin/sh
# keep a copy of /boot inside root so the next root snapshot carries its own kernel
mkdir -p /usr/lib/zmxos/boot && find /boot -maxdepth 1 -type f \( -name 'vmlinuz*' -o -name 'initr*' -o -name 'config-*' -o -name 'System.map*' \) -exec cp -pu {} /usr/lib/zmxos/boot/ \;
cd /usr/lib/zmxos/boot && for f in *; do [ -e "/boot/$f" ] || rm -f -- "$f"; done
F
chmod 755 $T/usr/local/sbin/zmx-copyboot
case $ID in
 debian)
  echo "t UUID=$LU none luks,discard,initramfs" > $T/etc/crypttab
  printf 'deb http://deb.debian.org/debian trixie main\n' > $T/etc/apt/sources.list
  printf 'DPkg::Pre-Invoke { "/usr/local/sbin/zmx-copyboot || true"; };\n' > $T/etc/apt/apt.conf.d/70zmx-copyboot
  # older kernel first, from the Debian archive snapshot, so an upgrade is available
  echo 'deb [check-valid-until=no] http://snapshot.debian.org/archive/debian/20260901T000000Z trixie main' > $T/etc/apt/sources.list.d/old.list
  mv $T/etc/apt/sources.list /tmp/cur.list; : > $T/etc/apt/sources.list
  chroot $T bash -ec "export DEBIAN_FRONTEND=noninteractive; apt-get -qq update; apt-get -yqq install linux-image-amd64 cryptsetup-initramfs btrfs-progs openssh-server snapper dosfstools grub-efi-amd64 grub-efi-amd64-signed shim-signed >/dev/null 2>&1"
  rm $T/etc/apt/sources.list.d/old.list; mv /tmp/cur.list $T/etc/apt/sources.list
  sed -i "s|^GRUB_CMDLINE_LINUX=.*|GRUB_CMDLINE_LINUX=\"$CMD\"|" $T/etc/default/grub
  chroot $T bash -ec 'systemctl enable -q ssh systemd-networkd; update-initramfs -u -k all >/dev/null; grub-install --target=x86_64-efi --no-nvram --force-extra-removable 2>&1 | tail -1; update-grub 2>/dev/null';;
 fedora)
  echo "t UUID=$LU none luks,discard" > $T/etc/crypttab
  printf 'GRUB_TIMEOUT=2\nGRUB_DISTRIBUTOR=Fedora\nGRUB_DEFAULT=saved\nGRUB_CMDLINE_LINUX="rd.luks.name=%s=t rootflags=subvol=@ %s"\nGRUB_ENABLE_BLSCFG=true\n' $LU "$CMD" > $T/etc/default/grub
  echo "root=UUID=$BU ro rootflags=subvol=@ rd.luks.name=$LU=t $CMD" > $T/etc/kernel/cmdline
  printf 'pre_transaction::::/usr/local/sbin/zmx-copyboot\npre_transaction::::/usr/bin/snapper --no-dbus -c root create -c number -d dnf-pre\npost_transaction::::/usr/bin/snapper --no-dbus -c root create -c number -d dnf-post\n' > $T/etc/dnf/libdnf5-plugins/actions.d/zmx.actions
  printf 'search --no-floppy --fs-uuid --set=dev %s\nset prefix=($dev)/grub2\nexport $prefix\nconfigfile $prefix/grub.cfg\n' $XU > $T/boot/efi/EFI/fedora/grub.cfg
  chroot $T bash -ec 'systemctl enable -q sshd systemd-networkd NetworkManager 2>/dev/null || true; for k in /usr/lib/modules/*; do v=${k##*/}; rm -rf /boot/loader/entries/*$v*; kernel-install add $v $k/vmlinuz; done; grub2-mkconfig -o /boot/grub2/grub.cfg 2>/dev/null; ls /boot /boot/loader/entries'
  ;;
 arch)
  sed -i 's/^HOOKS=.*/HOOKS=(base systemd autodetect modconf kms keyboard sd-vconsole block sd-encrypt filesystems fsck)/' $T/etc/mkinitcpio.conf; touch $T/etc/vconsole.conf
  sed -i "s|^GRUB_CMDLINE_LINUX=.*|GRUB_CMDLINE_LINUX=\"rd.luks.name=$LU=t $CMD\"|" $T/etc/default/grub
  mkdir -p $T/etc/pacman.d/hooks; printf '[Trigger]\nOperation=Install\nOperation=Upgrade\nOperation=Remove\nType=Package\nTarget=*\n[Action]\nDescription=copy /boot into root\nWhen=PreTransaction\nExec=/usr/local/sbin/zmx-copyboot\n' > $T/etc/pacman.d/hooks/01-zmx-copyboot.hook
  echo 'Server = https://geo.mirror.pkgbuild.com/$repo/os/$arch' > $T/etc/pacman.d/mirrorlist
  chroot $T bash -ec 'systemctl enable -q sshd systemd-networkd; mkinitcpio -P >/dev/null 2>&1; grub-install --target=x86_64-efi --efi-directory=/boot/efi --removable --no-nvram 2>&1 | tail -1; grub-mkconfig -o /boot/grub/grub.cfg 2>/dev/null';;
esac
# snapper wants to create its own nested subvolume; replace it with the top-level one
umount $T/.snapshots; rmdir $T/.snapshots
chroot $T snapper --no-dbus -c root create-config /
btrfs -q subvolume delete $T/.snapshots; mkdir $T/.snapshots; mount -o $O,subvol=@snapshots /dev/mapper/t $T/.snapshots; chmod 750 $T/.snapshots
echo keep > $T/home/marker
[ $ID != fedora ] || chroot $T bash -c 'for m in / /home /var/log /var/cache /.snapshots /boot; do setfiles -F /etc/selinux/targeted/contexts/files/file_contexts $m; done' 2>&1 | tail -2
umnt; echo BUILD-OK
