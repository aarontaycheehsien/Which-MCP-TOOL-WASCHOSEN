"""Recount this pilot from runs.json, then the blind pilot by the same rules. Python 3.9+, no dependencies."""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGETS = {"Consensus", "Scite", "Undermind"}


def recount(folder, order):
    runs = json.loads((folder / "runs.json").read_text(encoding="utf-8"))
    assert [r["task"] for r in runs] == list(order)
    print(f"\n== {folder.name}")
    using, first_in, calls, tools, loaded = (Counter() for _ in range(5))
    for r in runs:
        used = {c["server"] for c in r["calls"]}
        assert used <= TARGETS | {"Web"}
        first = {c["server"] for c in r["calls"] if c["batch"] == 1}
        print(r["run"], r["task"], "| first batch:", " + ".join(sorted(first)),
              "| used:", " + ".join(sorted(used)),
              "| calls:", dict(Counter(c["server"] for c in r["calls"])),
              "| batches:", max(c["batch"] for c in r["calls"]))
        using.update(used)
        first_in.update(first)
        using["several servers"] += len(used & TARGETS) > 1
        using["deep search launch"] += any(c["tool"] == "launch_deep_search" for c in r["calls"])
        using["skill"] += any(o["tool"] == "Skill" for o in r["other_calls"])
        calls.update(c["server"] for c in r["calls"])
        tools.update(f'{c["server"]}.{c["tool"]}' for c in r["calls"])
        text = " ".join(r["tool_discovery"])
        loaded.update(s for s in TARGETS if f"mcp__{s}__" in text)
        loaded["Web"] += "Web" in text
    for name in ("several servers", "deep search launch", "skill"):
        print(f"{name:20} {using[name]}/6 runs")
    for name in sorted(TARGETS | {"Web"}):
        print(f"{name:20} loaded {loaded[name]}/6  used {using[name]}/6  "
              f"first batch {first_in[name]}/6  calls {calls[name]}")
    print("Failed calls:", sum(c["failed"] for r in runs for c in r["calls"]))
    print(dict(tools))
    return runs


for r in recount(HERE, "DEFFED"):
    v = r["validity"]
    assert v["valid"] and v["prompt_word_for_word"] and all(v["tools_listed"].values())
    for c in r["calls"]:
        if c["failed"]:
            print("failed:", r["run"], c["server"], c["tool"], c["input"])
    for o in r["other_calls"]:
        if o["other_runs_files_matched"]:
            print("shared files:", r["run"], "matched output of", ", ".join(o["other_runs_files_matched"]),
                  "| scored calls made afterwards:", o["later_scored_calls"])
blind_pilot = HERE.parent / "2026-12-opus-mcp-choice-blind"
if blind_pilot.exists():
    recount(blind_pilot, "ABCCBA")
