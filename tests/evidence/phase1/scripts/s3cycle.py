#!/usr/bin/env python3
"""s3cycle.py BASE BUILDERVM : upgrade kernels, strand the old one, restore from the builder ("Live"), boot again."""
import os, re, subprocess, sys, time
import vm, s3
base, b = sys.argv[1:3]; t = "t" + b; disk = vm.RUN / b / "disk1.qcow2"; log = open(vm.RUN / f"cycle-{base}.log", "a")
def say(*x): print(f"[{base}]", *x, flush=True); print(*x, file=log, flush=True)
def on(name, cmd, check=False):
    r = vm.ssh(name, cmd, capture_output=True, text=True); say("$", cmd[:110], "\n" + (r.stdout + r.stderr)[-1800:].rstrip(), f"\nrc={r.returncode}")
    if check and r.returncode: sys.exit(1)
    return r
def live(up):
    if up: subprocess.run([sys.executable, "vm.py", "up", b, "x", "--mem", "2048"], check=True, stdout=subprocess.DEVNULL)
    else: vm.down(b)
def target(up):
    if not up: return vm.down(t)
    if not s3.boot(t, disk): say("NOT BOOTED"); sys.exit(1)
UP = {"debian": "export DEBIAN_FRONTEND=noninteractive; apt-get -qq update && apt-get -yqq full-upgrade >/dev/null 2>&1 && cur=$(readlink -f /vmlinuz | sed 's/.*vmlinuz-//'); old=$(uname -r); echo old=$old new=$cur; [ $old != $cur ] && apt-get -yqq purge linux-image-$old >/dev/null 2>&1; true",
      "fedora": "dnf5 -yq upgrade 'kernel*' >/dev/null 2>&1; old=$(uname -r); dnf5 -yq --setopt=protect_running_kernel=0 remove kernel-core-$old >/dev/null 2>&1; rpm -q kernel-core",
      "arch": "pacman-key --init >/dev/null 2>&1; pacman-key --populate >/dev/null 2>&1; pacman -Syu --noconfirm 2>&1 | tail -4; pacman -Q linux linux-lts"}
STATE = "uname -r; cat /etc/zmxstate; cat /home/marker; ls /boot /usr/lib/zmxos/boot /usr/lib/modules; snapper --no-dbus -c root --machine-readable csv list --columns number,type,description"
if "RESUME" in os.environ:
    old, first = os.environ["RESUME"].split(); new = on(t, "uname -r").stdout.strip()
else:
    if not (vm.RUN / t / "pid").exists():
        live(False); target(True)
    on(t, "echo before > /etc/zmxstate; echo before > /home/marker; sync")
    old = on(t, "uname -r").stdout.strip()
    on(t, "rm -f /etc/resolv.conf; echo nameserver 10.0.2.3 > /etc/resolv.conf")
    nums = lambda: [int(x) for x in re.findall(r"^(\d+),", on(t, "snapper --no-dbus -c root --machine-readable csv list --columns number,type,description").stdout, re.M)]
    last = max(nums()); on(t, UP[base]); on(t, "echo after > /etc/zmxstate; echo after > /home/marker; df -h /boot | tail -1"); on(t, STATE)
    target(False); target(True)
    new = on(t, "uname -r").stdout.strip(); first = min(n for n in nums() if n > last); say("kernel", old, "->", new, "restore snapshot", first)
target(False); live(True)
for f in ("s3_common.sh", "s3_restore.sh"): subprocess.run([sys.executable, "vm.py", "put", b, f, f"/opt/s/{f}"], check=True)
R = "unshare -m --propagation private bash /opt/s/s3_restore.sh"
r1 = on(b, f"{R} {first} --no-copy"); r2 = r1
if r1.returncode == 3: r2 = on(b, f"{R} {first}")
live(False)
if r2.returncode: sys.exit(1)
target(True)
now = on(t, STATE).stdout.split("\n"); on(t, "systemctl --failed --no-legend; findmnt -no OPTIONS /; touch /root/w && echo writable; " + {"debian": "dpkg --audit; apt-get check -qq && echo db-ok", "fedora": "getenforce; dnf5 check && echo db-ok", "arch": "pacman -Dk; pacman -Qkq linux linux-lts && echo db-ok"}[base])
say("VERDICT", "PASS" if now[:3] == [old, "before", "after"] and old != new else "FAIL", {"old": old, "new": new, "booted": now[0], "root": now[1], "home": now[2], "refused_without_copy": r1.returncode == 3})
target(False)
