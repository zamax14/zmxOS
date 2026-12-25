#!/usr/bin/env python3
"""S5: drive the Calamares GUI through AT-SPI. drive.py TREE OUTDIR DISK [--luks PASS]
Runs Calamares as root inside its own Xvfb and dbus session; refuses to continue on any surprise."""
import os, subprocess, sys, time
if "INNER" not in os.environ:
    os.environ.update(INNER="1", QT_QPA_PLATFORM="xcb", QT_LINUX_ACCESSIBILITY_ALWAYS_ON="1", QT_ACCESSIBILITY="1", XDG_RUNTIME_DIR="/run/user/0", LC_ALL="C.UTF-8", NO_AT_BRIDGE="0")
    os.makedirs("/run/user/0", mode=0o700, exist_ok=True)
    os.execvp("xvfb-run", ["xvfb-run", "-a", "-s", "-screen 0 1100x800x24", "dbus-run-session", "--", sys.executable, *sys.argv])
import gi
gi.require_version("Atspi", "2.0")
from gi.repository import Atspi
tree, out, disk = sys.argv[1:4]; luks = sys.argv[sys.argv.index("--luks") + 1] if "--luks" in sys.argv else None
os.makedirs(out, exist_ok=True); t0 = time.time(); shots = 0
def log(*a): print(f"{time.time()-t0:6.1f}", *a, flush=True)
def shot(n):
    global shots; shots += 1
    subprocess.run(["import", "-window", "root", f"{out}/{shots:02d}-{n}.png"], capture_output=True)
subprocess.Popen(["/usr/libexec/at-spi-bus-launcher", "--launch-immediately"]); time.sleep(1)
# SELinux blocks bus activation of the registry for root, so the harness starts it itself
subprocess.Popen(["/usr/libexec/at-spi2-registryd"]); time.sleep(1)
subprocess.Popen(["openbox"], stderr=subprocess.DEVNULL); time.sleep(1)
env = {**os.environ, "LD_LIBRARY_PATH": f"/opt/{tree}/lib64", "QML2_IMPORT_PATH": f"/opt/{tree}/lib64/qml"}
app = subprocess.Popen([f"/opt/{tree}/bin/calamares", "-D8", "-c", os.environ.get("CFG", "/opt/cfg")], env=env, stdout=open(f"{out}/calamares.log", "w"), stderr=subprocess.STDOUT)
def nodes():
    d = Atspi.get_desktop(0)
    todo = [d.get_child_at_index(i) for i in range(d.get_child_count())]
    while todo:
        n = todo.pop()
        if n is None: continue
        try:
            st = n.get_state_set()
            yield n, n.get_role_name(), (n.get_name() or "").replace("&", ""), st
            todo += [n.get_child_at_index(i) for i in range(n.get_child_count())]
        except Exception: continue
S = Atspi.StateType
def find(role, name, visible=True):
    for n, r, m, st in nodes():
        if r in role.split("|") and name.lower() in m.lower() and (not visible or st.contains(S.SHOWING)): return n
def wait(role, name, tmo=40, enabled=False):
    end = time.time() + tmo
    while time.time() < end:
        if app.poll() is not None: die(f"calamares exited {app.returncode}")
        n = find(role, name)
        if n and (not enabled or n.get_state_set().contains(S.ENABLED)): return n
        time.sleep(0.3)
    die(f"not found: {role} {name!r}")
def dump(f):
    with open(f"{out}/{f}", "w") as h:
        for _, r, m, st in nodes():
            if st.contains(S.SHOWING): print(r, repr(m), "enabled" if st.contains(S.ENABLED) else "disabled", "focus" if st.contains(S.FOCUSED) else "", file=h)
def die(why):
    log("FAIL", why); shot("fail"); dump("fail-tree.txt"); app.kill(); sys.exit(1)
def press(n):
    a = n.get_action_iface()
    for i in range(a.get_n_actions()):
        if a.get_action_name(i).lower() in ("press", "toggle", "click", "check"): return a.do_action(i)
    die("no action on " + n.get_name())
def fill(n, v):
    # accessibility set_text does not emit the signal Calamares listens to, so type like a person
    e = n.get_component_iface().get_extents(0)
    subprocess.run(["xdotool", "mousemove", str(e.x + e.width // 2), str(e.y + e.height // 2), "click", "1"]); time.sleep(0.25)
    subprocess.run(["xdotool", "key", "ctrl+a"]); subprocess.run(["xdotool", "type", "--delay", "25", v]); time.sleep(0.3)
    if n.get_text_iface().get_character_count() != len(v): die(f"field holds {n.get_text_iface().get_character_count()} characters, expected {len(v)}")
def nxt(): press(wait("button|push button", "Next", enabled=True)); time.sleep(0.7)
try:
    wait("button|push button", "Next", 60, enabled=True); shot("welcome"); dump("welcome.txt"); log("welcome"); nxt()
    shot("keyboard"); log("keyboard"); nxt()
    wait("radio button", "Manual partitioning", 60); time.sleep(1); shot("partition"); dump("partition.txt")
    combo = next((n for n, r, m, st in nodes() if r == "combo box" and st.contains(S.SHOWING) and "/dev/" in m), None) or die("no disk selector")
    log("preselected", combo.get_name())
    def items():
        todo = [combo.get_child_at_index(i) for i in range(combo.get_child_count())]
        while todo:
            n = todo.pop(0)
            if n.get_role_name() == "list item": yield n
            else: todo += [n.get_child_at_index(i) for i in range(n.get_child_count())]
    names = [n.get_name() for n in items()]; log("disks", names)
    hit = [i for i, m in enumerate(names) if f"({disk})" in m]
    if len(hit) != 1: die(f"{disk} not offered exactly once")
    row = list(items())[hit[0]]
    sel = row.get_parent().get_selection_iface() or combo.get_selection_iface()
    if sel: sel.select_child(row.get_index_in_parent()); time.sleep(1)
    if f"({disk})" not in combo.get_name():  # keyboard route, one step at a time, checking the name after each
        a = combo.get_action_iface(); log("combo actions", [a.get_action_name(i) for i in range(a.get_n_actions())])
        e = combo.get_component_iface().get_extents(0)
        subprocess.run(["xdotool", "mousemove", str(e.x + 20), str(e.y + e.height // 2), "click", "1"]); time.sleep(0.8)
        subprocess.run(["xdotool", "key", "--delay", "120", "Home", *["Down"] * hit[0], "Return"]); time.sleep(1.2)
    if f"({disk})" not in combo.get_name(): die("could not select the disk, still " + combo.get_name())
    press(wait("radio button", "Erase disk", enabled=True)); time.sleep(1)
    if luks:
        press(wait("check box", "Encrypt", enabled=True)); time.sleep(0.6)
        pw = [n for n, r, m, st in nodes() if r == "password text" and st.contains(S.SHOWING)]
        if len(pw) != 2: die(f"{len(pw)} passphrase fields")
        for n in pw: fill(n, luks)
        time.sleep(0.6)
    chosen = combo.get_name(); log("chosen", chosen); shot("partition-chosen"); dump("partition-chosen.txt")
    nxt()
    time.sleep(1); shot("users"); dump("users.txt")
    ed = [n for n, r, m, st in nodes() if r in ("text", "password text", "entry") and st.contains(S.SHOWING) and st.contains(S.EDITABLE)]
    ed.sort(key=lambda n: (n.get_component_iface().get_extents(0).y, n.get_component_iface().get_extents(0).x)); log("user fields", [(n.get_role_name(), n.get_name()) for n in ed])
    txt = [n for n in ed if n.get_role_name() != "password text"]; pw = [n for n in ed if n.get_role_name() == "password text"]
    for n, v in zip(txt, ["Spike User", "spike", "spikehost"]): fill(n, v)
    for n in pw: fill(n, "spikeuserpw")
    time.sleep(1); shot("users-filled"); nxt()
    time.sleep(1); shot("summary"); dump("summary.txt")
    s = open(f"{out}/summary.txt").read()
    if disk not in s: die("summary does not name the chosen disk")
    press(wait("button|push button", "Install", enabled=True)); time.sleep(1); shot("confirm"); dump("confirm.txt")
    press(wait("button|push button", "Install Now", enabled=True)); log("installing")
    end = time.time() + 420
    while time.time() < end:
        if app.poll() is not None: die(f"calamares exited {app.returncode}")
        if find("dialog|alert", "Installation Failed") or find("label", "Installation Failed"): die("installation failed")
        if find("label", "All done"): break
        time.sleep(1.5)
    else: die("timeout while installing")
    shot("finished"); dump("finished.txt"); log("DONE"); app.terminate(); app.wait(10)
except SystemExit: raise
except Exception as e: die(repr(e))
