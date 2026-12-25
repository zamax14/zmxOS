"""S1 inside a sandbox: same 10 tools through own adapters or mise bootstrap."""
import json, os, subprocess, sys
sys.path.insert(0, "/opt/s")
import adapters
from pathlib import Path
c = json.loads(sys.argv[1]); a = adapters.native(); mgr = type(a).__name__.lower(); way = c["way"]
r = {"case": c["id"], "way": way}
def mise(*argv):
    p = subprocess.run(["/opt/s/mise", *argv], cwd="/root/m", env={**adapters.ENV, "HOME": "/root", "MISE_YES": "1"}, text=True, capture_output=True, stdin=subprocess.DEVNULL)
    return {"rc": p.returncode, "out": p.stdout, "err": p.stderr[-1500:]}
def conf(state):
    Path("/root/m").mkdir(exist_ok=True)
    Path("/root/m/mise.toml").write_text("[bootstrap.packages]\n" + "".join(f'"{mgr}:{n}" = ' + ('"latest"\n' if state else '{ state = "absent" }\n') for n in c["names"]))
    mise("trust", "-q")
a.apply("install", c["pre"]); base = a.inventory()
bare = lambda inv: {k.rsplit(".", 1)[0] if mgr == "dnf" else k for k in inv}
had = bare(base) & set(c["names"]); owned = [n for n in c["names"] if n not in had]; r["already_present"] = sorted(had)
if way == "own":
    try: plan = a.preview("install", c["names"])
    except adapters.Refused as e: plan = {"refused": str(e)}
    try: a.apply("install", c["names"]); r["apply"] = "ok"
    except adapters.Refused as e: r["apply"] = str(e)
    mid = a.inventory(); r["plan_listed"] = {k: len(v) for k, v in plan.items()}
    r["plan_removes"] = plan.get("remove")
    r["rerun_noop"] = not any(a.preview("install", c["names"]).values())
    try:
        rp = a.preview("remove", owned); a.apply("remove", owned); r["remove"] = "ok"
        lost = a.inventory(); r["remove_preview_missed"] = sorted(set(adapters.plan(mid, a.inventory())["remove"]) - set(rp["remove"]))
    except adapters.Refused as e: r["remove"] = str(e)
else:
    conf(True)
    p = mise("bootstrap", "plan", "--json"); d = mise("bootstrap", "packages", "apply", "--dry-run")
    r["plan"] = [(x["id"]["name"], x["action"]) for x in json.loads(p["out"])["resources"]]; r["dry_run"] = (d["out"] + d["err"])[-900:]
    x = mise("bootstrap", "packages", "apply", "--yes"); r["apply"] = "ok" if x["rc"] == 0 else x["err"][-700:]
    mid = a.inventory()
    r["rerun_noop"] = mise("bootstrap", "plan", "--detailed-exitcode")["rc"] == 0
    conf(False)
    x = mise("bootstrap", "packages", "apply", "--yes"); r["remove"] = f"rc={x['rc']}: " + x["err"][-500:]
end = a.inventory(); q = adapters.plan(base, mid)
r["real_apply"] = {k: len(v) for k, v in q.items()}; r["real_removes"] = q["remove"]
r["after_uninstall"] = {"already_present_lost": sorted(had - bare(end)), "requested_left": sorted(set(owned) & bare(end)),
                        "other_lost": sorted(base.keys() - end.keys()), "deps_left": sorted(end.keys() - base.keys())}
print("RESULT " + json.dumps(r))
