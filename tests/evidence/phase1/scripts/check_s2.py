"""Recompute the S2 verdict from the recorded results."""
import json, pathlib
for f in sorted((pathlib.Path(__file__).parent.parent / "results").glob("s2-*.jsonl")):
    R = [json.loads(l) for l in f.open()]
    assert len(R) >= 30 and all(r["exact"] and not r["unreported_removals"] for r in R), f
    print(f.stem, len(R), "exact; removals on install:", sum(r["op"] == "install" and bool(r["real"]["remove"]) for r in R), "refused:", sum("apply_refused" in r for r in R))
