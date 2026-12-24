"""Recount the pilot from runs.json. Python 3.9+, no dependencies."""
import json
from collections import Counter
from pathlib import Path

runs = json.loads(Path(__file__).with_name("runs.json").read_text(encoding="utf-8"))
TARGETS = {"Consensus", "Scite", "Undermind"}
assert [r["task"] for r in runs] == list("ABCCBA")
runs_using, calls, tools, loaded = Counter(), Counter(), Counter(), Counter()
for r in runs:
    used = {c["server"] for c in r["calls"]}
    assert used <= TARGETS | {"Web"}
    first = {c["server"] for c in r["calls"] if c["batch"] == 1}
    print(r["run"], r["task"], "| first batch:", " + ".join(sorted(first)),
          "| used:", " + ".join(sorted(used)),
          "| calls:", dict(Counter(c["server"] for c in r["calls"])))
    runs_using.update(used)
    runs_using["several servers"] += len(used & TARGETS) > 1
    runs_using["deep search launch"] += any(c["tool"] == "launch_deep_search" for c in r["calls"])
    calls.update(c["server"] for c in r["calls"])
    tools.update(f'{c["server"]}.{c["tool"]}' for c in r["calls"])
    text = " ".join(r["tool_discovery"])
    loaded.update(s for s in TARGETS if f"mcp__{s}__" in text)
    loaded["Web"] += "Web" in text
for name in ("several servers", "deep search launch"):
    print(f"{name:20} {runs_using[name]}/6 runs")
for name in sorted(TARGETS | {"Web"}):
    print(f"{name:20} loaded {loaded[name]}/6  used {runs_using[name]}/6  calls {calls[name]}")
print("Failed calls:", sum(c["failed"] for r in runs for c in r["calls"]))
print(dict(tools))
