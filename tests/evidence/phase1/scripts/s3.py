#!/usr/bin/env python3
"""S3 host side: boot the built disk on its own, type the passphrase on the serial console, wait for ssh.
s3.py boot BASEVM TARGETDISK | ssh PORTFILE CMD | off"""
import json, threading, shutil, socket, subprocess, sys, time
from pathlib import Path
import vm
def boot(name, disk, mem=1536, tmo=150, sb=False):
    code, var = ("OVMF_CODE_4M.secboot.fd", "OVMF_VARS_4M.ms.fd") if sb else ("OVMF_CODE_4M.fd", "OVMF_VARS_4M.fd")
    d = vm.RUN / name; d.mkdir(exist_ok=True)
    if not (d / "vars.fd").exists(): shutil.copy(f"/usr/share/OVMF/{var}", d / "vars.fd")
    port = vm.free_port(); s = d / "serial.sock"; s.unlink(missing_ok=True)
    (d / "vm.json").write_text(json.dumps({"port": port}))
    subprocess.run(["qemu-system-x86_64", "-enable-kvm", "-machine", "q35,smm=on", "-global", "driver=cfi.pflash01,property=secure,value=" + ("on" if sb else "off"), "-cpu", "host", "-smp", "4", "-m", str(mem), "-display", "none",
        "-chardev", f"socket,id=s,path={s},server=on,wait=off,logfile={d}/serial.log,logappend=on", "-serial", "chardev:s", "-pidfile", f"{d}/pid", "-daemonize",
        "-drive", f"if=pflash,format=raw,readonly=on,file=/usr/share/OVMF/{code}", "-drive", f"if=pflash,format=raw,file={d}/vars.fd",
        "-drive", f"file={disk},if=virtio,cache=unsafe", "-device", "virtio-rng-pci", "-nic", f"user,model=virtio-net-pci,hostfwd=tcp:127.0.0.1:{port}-:22"], check=True)
    c = socket.socket(socket.AF_UNIX); c.connect(str(s)); box = [b""]; t = time.time(); typed = 0
    def drain():  # a full, unread console socket stalls the guest
        while x := c.recv(65536): box[0] += x
    threading.Thread(target=drain, daemon=True).start()
    while time.time() - t < tmo:
        time.sleep(0.5); buf = box[0]
        low = buf.lower()
        if typed < 1 and (b"passphrase" in low or b"unlock disk" in low):
            time.sleep(1.5); c.sendall(b"spike-pass\r"); typed += 1
        if (typed or "--plain" in sys.argv) and vm.ssh(name, "true", capture_output=True).returncode == 0:
            print(f"BOOTED {name} in {time.time()-t:.0f}s"); return True
        if b"emergency mode" in low or b"kernel panic" in low: break
    print(f"NOT BOOTED {name} typed={typed}\n" + buf[-1500:].decode(errors="replace")); return False
if __name__ == "__main__":
    sys.exit(0 if boot(sys.argv[1], Path(sys.argv[2]).resolve(), sb="--sb" in sys.argv) else 1)
