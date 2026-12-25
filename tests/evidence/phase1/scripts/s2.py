"""S2 runner: every case gets a fresh overlay of the VM root. Disk /dev/vdc holds the sandboxes."""
import concurrent.futures as cf, json, os, shutil, subprocess, sys
from pathlib import Path
SB = Path("/sb"); cases = json.loads(Path("/opt/s/cases.json").read_text())
only = set(sys.argv[1:])
sh = lambda *a, **k: subprocess.run(a, check=True, **k)
def prep():
    SB.mkdir(exist_ok=True)
    if not os.path.ismount(SB):
        dev = "/dev/" + next(d["name"] for d in json.loads(subprocess.check_output(["lsblk", "-Jbdo", "NAME,SIZE,FSTYPE"]))["blockdevices"] if int(d["size"]) == 24 * 2**30)
        sh("mkfs.ext4", "-qF", dev); sh("mount", dev, SB)
    (SB / "cache").mkdir(exist_ok=True)
def mounts():
    out = [l.split()[1:3] for l in open("/proc/mounts")]
    return sorted({m for m, t in out if t in ("ext4", "btrfs", "xfs") and not m.startswith("/sb")})
def one(c):
    d = SB / c["id"]; root = d / "root"; done = []
    try:
        for i, m in enumerate(mounts()):
            u, w = d / f"u{i}", d / f"w{i}"; u.mkdir(parents=True); w.mkdir()
            t = root / m.lstrip("/"); t.mkdir(parents=True, exist_ok=True)
            sh("mount", "-t", "overlay", "overlay", "-o", f"lowerdir={m},upperdir={u},workdir={w}", t); done.append(t)
        for fs, m in (("proc", "proc"), ("sysfs", "sys"), ("tmpfs", "run"), ("tmpfs", "tmp")):
            sh("mount", "-t", fs, fs, root / m); done.append(root / m)
        sh("mount", "--rbind", "/dev", root / "dev"); sh("mount", "--make-rslave", root / "dev")
        rc = root / "etc/resolv.conf"; rc.unlink(missing_ok=True); shutil.copy("/etc/resolv.conf", rc)
        p = subprocess.run(["chroot", root, "python3", "/opt/s/one.py", json.dumps(c)], text=True, capture_output=True, timeout=540)
        l = [x for x in p.stdout.splitlines() if x.startswith("RESULT ")]
        return json.loads(l[-1][7:]) if l else {"case": c["id"], "ok": False, "crash": p.stderr[-800:]}
    except Exception as e:
        return {"case": c["id"], "ok": False, "crash": repr(e)[-500:]}
    finally:
        subprocess.run(["umount", "-lR", root / "dev"], capture_output=True)
        for t in reversed(done): subprocess.run(["umount", "-l", t], capture_output=True)
        if not any(str(d) in l for l in open("/proc/mounts")): shutil.rmtree(d, ignore_errors=True)
prep()
FETCH = {"debian": ["apt-get", "-yqd", "install"], "fedora": ["dnf5", "-yq", "install", "--allowerasing", "--downloadonly", "--setopt=keepcache=1"], "arch": ["pacman", "-Sw", "--noconfirm", "--needed"]}
osid = next(l.split("=")[1].strip().strip('"') for l in open("/etc/os-release") if l.startswith("ID="))
todo = [c for c in cases if not only or c["id"] in only]
# warm the package cache once; each sandbox then sees it through its overlay, with its own locks
for c in todo:
    for names in (c["pre"], c["names"] if c["op"] == "install" else []):
        if names: subprocess.run([*FETCH[osid], *names], capture_output=True, stdin=subprocess.DEVNULL)
with cf.ThreadPoolExecutor(int(os.environ.get("JOBS", "4"))) as ex, open("/opt/s/results.jsonl", "a") as out:
    for r in ex.map(one, todo):
        out.write(json.dumps(r) + "\n"); out.flush()
        print(r["case"], "OK" if r["ok"] else "FAIL", "exact" if r.get("exact") else "", r.get("real", {}).get("remove", ""), (r.get("preview_refused") or r.get("apply_refused") or r.get("crash") or r.get("setup_failed") or "")[-160:].replace("\n", " "), flush=True)
