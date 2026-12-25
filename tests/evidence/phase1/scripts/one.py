"""One S2 case inside a sandbox chroot: preview, apply, compare."""
import json, sys, time
sys.path.insert(0, "/opt/s")
import adapters
case = json.loads(sys.argv[1])
a = adapters.native()
r = {"case": case["id"], "op": case["op"], "names": case["names"], "pre": case.get("pre", [])}
try:
    if r["pre"]:
        a.apply("install", r["pre"])
    before = a.inventory()
    t = time.time()
    try:
        r["plan"] = a.preview(case["op"], case["names"])
    except adapters.Refused as e:
        r["preview_refused"] = str(e)
    r["preview_s"] = round(time.time() - t, 1)
    if isinstance(a, adapters.Pacman) and case["op"] == "install" and "plan" in r:
        r["naive_remove"] = a.preview(case["op"], case["names"], conflicts=False)["remove"]
    try:
        a.apply(case["op"], case["names"])
    except adapters.Refused as e:
        r["apply_refused"] = str(e)
    r["real"] = adapters.plan(before, a.inventory())
    p = r.get("plan", {"add": [], "remove": [], "change": []})
    r["unreported_removals"] = sorted(set(r["real"]["remove"]) - set(p["remove"]))
    r["exact"] = p == r["real"]
    r["ok"] = not r["unreported_removals"] and (r["exact"] or "apply_refused" in r)
except adapters.Refused as e:
    r["setup_failed"] = str(e); r["ok"] = False
print("RESULT " + json.dumps(r))
