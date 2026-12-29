#!/usr/bin/env python3
"""Ask real Claude Code sessions everyday requests and see which skill loads.

  python3 tests/loading/run.py                      the unseen set, on this repo
  python3 tests/loading/run.py --set tuned
  python3 tests/loading/run.py --against ../old-copy
  python3 tests/loading/run.py --budget 8000        with less room for descriptions

It needs Claude Code and your own sign-in, and costs a little: each request is one
short session. So it isn't part of the automatic tests. Answers vary, so run it
twice before you trust a small difference.
"""
import argparse
import concurrent.futures
import json
import os
import pathlib
import subprocess
import tempfile

HERE = pathlib.Path(__file__).resolve().parent


def ask(plugin, want, text, folder, model, budget):
    env = {**os.environ, **({"SLASH_COMMAND_TOOL_CHAR_BUDGET": str(budget)} if budget else {})}
    command = ["claude", "-p", text, "--plugin-dir", str(plugin), "--setting-sources", "project", "--strict-mcp-config", "--model", model,
               "--tools", "Skill", "--max-turns", "1", "--output-format", "stream-json", "--verbose", "--no-session-persistence"]
    try:
        out = subprocess.run(command, cwd=folder, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=90).stdout
    except subprocess.TimeoutExpired:
        return want, text, "no answer in time", 0
    loaded, cost, finished = [], 0, False
    for line in out.splitlines():
        try:
            m = json.loads(line)
        except ValueError:
            continue
        if m.get("type") == "assistant":
            loaded += [b["input"].get("skill", "?").split(":")[-1] for b in m["message"]["content"] if b.get("type") == "tool_use" and b.get("name") == "Skill"]
        elif m.get("type") == "result":
            cost, finished = m.get("total_cost_usd") or 0, True
    return want, text, loaded[0] if loaded else "none" if finished else "the session failed", cost


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--set", default="unseen", choices=["unseen", "tuned"])
    p.add_argument("--against", help="another copy of the plugin to compare with")
    p.add_argument("--model", default="haiku")
    p.add_argument("--budget", type=int, help="characters allowed for all descriptions together")
    a = p.parse_args()
    lines = (HERE / f"{a.set}.txt").read_text(encoding="utf-8").splitlines()
    cases = [line.split("|", 1) for line in lines if line and not line.startswith("#")]
    plugins = {"this repo": HERE.parent.parent, **({a.against: pathlib.Path(a.against).resolve()} if a.against else {})}
    with tempfile.TemporaryDirectory() as folder, concurrent.futures.ThreadPoolExecutor(6) as pool:
        jobs = {name: [pool.submit(ask, path, want, text, folder, a.model, a.budget) for want, text in cases] for name, path in plugins.items()}
        for name, waiting in jobs.items():
            results = [j.result() for j in waiting]
            right = sum(want == got for want, _, got, _ in results)
            print(f"\n{name}: {right} of {len(results)} right, cost {sum(r[3] for r in results):.2f} dollars")
            for want, text, got, _ in results:
                if want != got:
                    print(f"  wanted {want}, got {got}: {text}")


if __name__ == "__main__":
    main()
