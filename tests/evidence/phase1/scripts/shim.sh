rm -rf /opt/cfgshim; cp -r /opt/cfg /opt/cfgshim
sed -i 's/shellprocess@finalize, umount/grubcfg, bootloader, umount/' /opt/cfgshim/settings.conf
cat > /opt/cfgshim/modules/bootloader.conf <<Y
---
efiBootLoader: "sb-shim"
kernelSearchPath: "/usr/lib/modules"
kernelPattern: "^vmlinuz.*"
grubInstall: "grub2-install"
grubMkconfig: "grub2-mkconfig"
grubCfg: "/boot/grub2/grub.cfg"
grubProbe: "grub2-probe"
efiBootMgr: "efibootmgr"
installEFIFallback: true
installHybridGRUB: false
Y
cp /opt/fix/share/calamares/modules/grubcfg.conf /opt/cfgshim/modules/ 2>/dev/null
CFG=/opt/cfgshim timeout 300 bash /root/s4_run.sh fix shim
cd /work/runs/shim; tail -2 drive.log; grep -v "filler\|list item" fail-tree.txt 2>/dev/null | cut -c1-600 | head -14; grep -n -iE "efibootmgr|grub2-mkconfig|grub2-probe|GRUB wrapper|overwrite" calamares.log | cut -c1-260 | tail; efibootmgr | tail -4
