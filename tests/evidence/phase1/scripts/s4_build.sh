#!/bin/bash
# build unpatched (base) and patched (fix) Calamares 3.4.3 into /opt/base and /opt/fix
set -e; umount /work 2>/dev/null || true; cd /root; mkfs.ext4 -qF /dev/$(lsblk -bdno NAME,SIZE | awk '$2==60*2^30{print $1}'); mkdir -p /work; mount /dev/$(lsblk -bdno NAME,SIZE | awk '$2==60*2^30{print $1}') /work
umount /work 2>/dev/null || true; mount /dev/$(lsblk -bdno NAME,SIZE | awk '$2==60*2^30{print $1}') /work; dnf5 -yq builddep calamares >/work/bd.log 2>&1
dnf5 -yq install ninja-build python3-devel kpmcore-devel squashfs-tools rsync xorg-x11-server-Xvfb at-spi2-core python3-dogtail python3-pyatspi xdotool ImageMagick xprop dbus-daemon cryptsetup lvm2 btrfs-progs dosfstools gdisk parted efibootmgr dracut google-noto-sans-fonts tar openbox >/work/dnf.log 2>&1
dnf5 -yq install polkit-qt6-1-devel >/dev/null 2>&1
for t in base fix; do tar -C /work -xf $t.tar; cmake -S /work/cala$t -B /work/b$t -G Ninja -DCMAKE_BUILD_TYPE=RelWithDebInfo -DCMAKE_INSTALL_PREFIX=/opt/$t -DCMAKE_INSTALL_SYSCONFDIR=/opt/$t/etc -DBUILD_TESTING=ON -DWITH_QT6=ON -DINSTALL_CONFIG=ON -DSKIP_MODULES="webview interactiveterminal plasmalnf tracking" > /work/cfg-$t.log 2>&1; ninja -C /work/b$t install > /work/build-$t.log 2>&1 && echo built $t; done
