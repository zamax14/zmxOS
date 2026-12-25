#!/usr/bin/env python3
"""Disposable VM driver for the phase 1 spikes. Never touches a host block device.

vm.py up NAME BASE [--mem MB] [--disk GB ...]   create overlay, boot, wait for ssh
vm.py ssh NAME CMD...                           run a command as root
vm.py put NAME SRC DST                          copy a file in
vm.py down NAME                                 power off (keeps disks)
vm.py rm NAME                                   power off and delete that VM's files
"""
import argparse, json, os, shutil, signal, socket, subprocess, sys, time
from pathlib import Path

W = Path(__file__).resolve().parent.parent
RUN = W / "run"
IMG = {
    "debian": W / "img/debian/debian-13-genericcloud-amd64.qcow2",
    "fedora": W / "img/fedora/Fedora-Cloud-Base-Generic-45-1.4.x86_64.qcow2",
    "arch": W / "img/arch/Arch-Linux-x86_64-cloudimg-20261215.640028.qcow2",
}
KEY = RUN / "id"


def key():
    if not KEY.exists():
        subprocess.run(["ssh-keygen", "-qt", "ed25519", "-N", "", "-C", "spike", "-f", KEY], check=True)
    return KEY.with_suffix(".pub").read_text().strip()


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def ssh_args(name):
    port = json.loads((RUN / name / "vm.json").read_text())["port"]
    return ["-i", str(KEY), "-o", "IdentitiesOnly=yes", "-o", "IdentityAgent=none", "-F", "/dev/null", "-o", "StrictHostKeyChecking=no", "-o", "UserKnownHostsFile=/dev/null",
            "-o", "LogLevel=ERROR", "-o", "ConnectTimeout=5", "-o", "BatchMode=yes"], port


def ssh(name, cmd, **kw):
    a, port = ssh_args(name)
    return subprocess.run(["ssh", *a, "-p", str(port), "root@127.0.0.1", cmd], **kw)


def up(name, base, mem, disks):
    d = RUN / name
    if not d.exists():
        (d / "seed").mkdir(parents=True)
        subprocess.run(["qemu-img", "create", "-qf", "qcow2", "-F", "qcow2", "-b", IMG[base], d / "root.qcow2", "30G"], check=True)
        for i, gb in enumerate(disks):
            subprocess.run(["qemu-img", "create", "-qf", "qcow2", d / f"disk{i}.qcow2", f"{gb}G"], check=True)
        shutil.copy("/usr/share/OVMF/OVMF_VARS_4M.fd", d / "vars.fd")
        (d / "seed/meta-data").write_text(f"instance-id: {name}\nlocal-hostname: {name}\n")
        (d / "seed/user-data").write_text(
            f"#cloud-config\ndisable_root: false\nusers:\n  - name: root\n    ssh_authorized_keys: ['{key()}']\n"
            f"  - name: dev\n    shell: /bin/bash\n    sudo: 'ALL=(ALL) NOPASSWD:ALL'\n    ssh_authorized_keys: ['{key()}']\n")
    port = free_port()
    cmd = ["qemu-system-x86_64", "-enable-kvm", "-machine", "q35", "-cpu", "host", "-smp", "4", "-m", str(mem),
           "-display", "none", "-serial", f"file:{d}/serial.log", "-pidfile", f"{d}/pid", "-daemonize",
           "-drive", "if=pflash,format=raw,readonly=on,file=/usr/share/OVMF/OVMF_CODE_4M.fd",
           "-drive", f"if=pflash,format=raw,file={d}/vars.fd",
           "-drive", f"file={d}/root.qcow2,if=virtio,cache=unsafe,discard=unmap",
           "-blockdev", f"driver=vvfat,node-name=seed,dir={d}/seed,label=cidata,read-only=on",
           "-device", "virtio-blk-pci,drive=seed",
           "-device", "virtio-rng-pci",
           "-nic", f"user,model=virtio-net-pci,hostfwd=tcp:127.0.0.1:{port}-:22"]
    for f in sorted(d.glob("disk*.qcow2")):
        cmd += ["-drive", f"file={f},if=virtio,cache=unsafe,discard=unmap"]
    subprocess.run(cmd, check=True)
    (d / "vm.json").write_text(json.dumps({"base": base, "port": port}))
    t = time.time()
    while time.time() - t < 150:
        if ssh(name, "true", capture_output=True).returncode == 0:
            ssh(name, "cloud-init status --wait >/dev/null 2>&1; . /etc/os-release; echo \"$PRETTY_NAME $(uname -r)\"")
            print(f"{name}: up in {time.time()-t:.0f}s")
            return
        time.sleep(2)
    sys.exit(f"{name}: no ssh; see {d}/serial.log")


def down(name):
    p = RUN / name / "pid"
    if not p.exists():
        return
    pid = int(p.read_text())
    ssh(name, "systemctl poweroff", capture_output=True)
    for _ in range(40):
        if not Path(f"/proc/{pid}").exists():
            break
        time.sleep(1)
    else:
        if b"qemu-system" in Path(f"/proc/{pid}/cmdline").read_bytes():
            os.kill(pid, signal.SIGTERM)
    p.unlink(missing_ok=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("op", choices=["up", "ssh", "put", "down", "rm"])
    ap.add_argument("name")
    ap.add_argument("rest", nargs="*")
    ap.add_argument("--mem", type=int, default=2560)
    ap.add_argument("--disk", type=int, action="append", default=[])
    a = ap.parse_args() if sys.argv[1:2] != ['ssh'] else argparse.Namespace(op='ssh', name=sys.argv[2], rest=sys.argv[3:])
    if not a.name.isalnum():
        sys.exit("bad name")
    if a.op == "up":
        up(a.name, a.rest[0], a.mem, a.disk)
    elif a.op == "ssh":
        sys.exit(ssh(a.name, " ".join(a.rest)).returncode)
    elif a.op == "put":
        o, port = ssh_args(a.name)
        sys.exit(subprocess.run(["scp", "-qr", *o, "-P", str(port), a.rest[0], f"root@127.0.0.1:{a.rest[1]}"]).returncode)
    else:
        down(a.name)
        if a.op == "rm":
            shutil.rmtree(RUN / a.name)
