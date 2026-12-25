#!/bin/bash
# minimal Fedora image that Calamares unpacks
set -e; I=/work/image; mkdir -p $I
dnf5 -yq --installroot=$I --use-host-config --releasever=45 --setopt=install_weak_deps=False install fedora-release-cloud fedora-repos dnf5 systemd kernel-core kernel-modules-core kernel-modules \
 shim-x64 grub2-efi-x64 grub2-tools grub2-tools-minimal grubby dracut cryptsetup btrfs-progs e2fsprogs dosfstools openssh-server passwd sudo shadow-utils NetworkManager selinux-policy-targeted policycoreutils efibootmgr kbd langpacks-en glibc-langpack-en >/work/img-dnf.log 2>&1
mkdir -p $I/root/.ssh; cp /root/.ssh/authorized_keys $I/root/.ssh/; chmod 700 $I/root/.ssh
cat > $I/usr/libexec/zmx-finalize <<'F'
#!/bin/bash
# zmxOS side of the boot setup on Fedora: BLS entries, wrapper grub.cfg on the ESP, firmware entry, labels
set -euxo pipefail
esp=$(findmnt -no SOURCE /boot/efi); boot=$(findmnt -no UUID /boot); root=$(findmnt -no UUID / | head -1)
args="root=UUID=$root ro rootflags=subvol=@ console=tty0 console=ttyS0,115200"
src=$(findmnt -nvo SOURCE /); src=${src%%[*}
if [ "$(lsblk -ndo TYPE "$src")" = crypt ]; then
  luks=$(blkid -s UUID -o value "/dev/$(lsblk -snro NAME,TYPE "$src" | awk '$2=="part"{print $1; exit}')"); name=${src##*/}
  args="$args rd.luks.name=$luks=$name"; echo "$name UUID=$luks none luks,discard" > /etc/crypttab
fi
printf 'GRUB_TIMEOUT=2\nGRUB_DISTRIBUTOR=Fedora\nGRUB_DEFAULT=saved\nGRUB_ENABLE_BLSCFG=true\nGRUB_CMDLINE_LINUX="%s"\n' "${args#* ro }" > /etc/default/grub
echo "$args" > /etc/kernel/cmdline
printf 'search --no-floppy --fs-uuid --set=dev %s\nset prefix=($dev)/grub2\nexport $prefix\nconfigfile $prefix/grub.cfg\n' "$boot" > /boot/efi/EFI/fedora/grub.cfg
for k in /usr/lib/modules/*; do v=${k##*/}; rm -f /boot/loader/entries/*"$v"*; kernel-install add "$v" "$k/vmlinuz"; done
grub2-mkconfig -o /boot/grub2/grub.cfg
disk=/dev/$(lsblk -ndo PKNAME "$esp"); part=$(cat /sys/class/block/${esp##*/}/partition)
efibootmgr -q -c -d "$disk" -p "$part" -L zmxos -l '\EFI\fedora\shimx64.efi' || echo "no firmware entry; fallback path is used"
systemctl enable sshd NetworkManager
for m in / /home /var/log /var/cache /.snapshots /boot; do setfiles -F /etc/selinux/targeted/contexts/files/file_contexts $m; done
F
chmod 755 $I/usr/libexec/zmx-finalize; rm -f $I/etc/machine-id; touch $I/etc/machine-id
chroot $I setfiles -F /etc/selinux/targeted/contexts/files/file_contexts / || true
mksquashfs $I /work/image.sqfs -noappend -quiet -no-progress -comp zstd -Xcompression-level 3; ls -lh /work/image.sqfs
