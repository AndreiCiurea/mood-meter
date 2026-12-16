#!/usr/bin/env python3
"""One line for Claude Code's status bar. Only reads what `mood.py live` last wrote: no Claude calls."""
import json, os, time

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "now.json")
try:
    with open(path) as f:
        state = json.load(f)
    if time.time() - state["at"] > 120:
        raise ValueError("stale")
    r = state["now"]
    if not r:
        print("\U0001FAD6 Fume is resting")
    else:
        hits = r["upset"] + r["angry"]
        level = 3 if r["last"] == "angry" else min(hits, 3)
        dot, word = [("\U0001F7E2", "chilling"), ("\U0001F7E1", "simmering"),
                     ("\U0001F7E0", "steaming"), ("\U0001F534", "boiling over")][level]
        print("\U0001FAD6 %s Fume is %s · %d of your last %d" % (dot, word, hits, hits + r["calm"]))
except (OSError, ValueError, KeyError, TypeError):
    print("\U0001FAD6 Fume is off (ask Claude to start the mood meter)")
