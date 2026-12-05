"""Runs one chat step for several cells side by side: save the step just run, prepare the next.

    python3 lockstep.py step --cells v1.0-haiku:1.0,v2-haiku:2 [--save CHAT --users KEY[,KEY...] --usage cell=tok/tools/ms;...]
                             [--next CHAT --key KEY] [--b0]
    python3 lockstep.py tail --cells ... --chat CHAT --turn K [--n 500]

A message key may hold {v}, filled with each cell's version (S1-first-v{v}, A2-v{v}).
--b0: the step runs on each cell's throwaway copy <cell>-b0 (the blank start-up chat).
--users lists the chat's user messages in order, the same for every cell unless a cell
gets its own list with --users-for cell=KEY,KEY;cell=...
Usage not given for a cell is saved as unknown.
"""
import argparse, json, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BENCH = os.environ.get("BENCH", "/mnt/user-data/outputs/bench")
M = os.path.join(BENCH, "msgs")


def run(*a):
    r = subprocess.run([sys.executable, *a], cwd=HERE, capture_output=True, text=True)
    if r.returncode:
        print(r.stdout, r.stderr); raise SystemExit(1)
    return r.stdout.strip()


def msg(key, v):
    return open(os.path.join(M, key.replace("{v}", v) + ".txt"), encoding="utf-8").read().strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("what"); ap.add_argument("--cells", required=True)
    ap.add_argument("--save"); ap.add_argument("--users"); ap.add_argument("--users-for", default="")
    ap.add_argument("--usage", default=""); ap.add_argument("--next"); ap.add_argument("--key")
    ap.add_argument("--b0", action="store_true"); ap.add_argument("--chat"); ap.add_argument("--turn"); ap.add_argument("--n", default="500")
    a = ap.parse_args()
    cells = [tuple(c.split(":")) for c in a.cells.split(",")]
    if a.what == "tail":
        for c, v in cells:
            t = os.path.join(BENCH, "transcripts", c, f"{a.chat}-t{a.turn}.md")
            txt = open(t, encoding="utf-8").read().split("---FILES---")[0].strip() if os.path.exists(t) else "(no transcript)"
            print(f"== {c}: …{txt[-int(a.n):]}\n")
        return
    usage = dict((x.split("=")[0], x.split("=")[1].split("/")) for x in a.usage.split(";") if x)
    per = dict((x.split("=")[0], x.split("=")[1]) for x in a.users_for.split(";") if x)
    for c, v in cells:
        cell = c + "-b0" if a.b0 else c
        if a.save:
            keys = per.get(c, a.users).split(",")
            json.dump([msg(k, v) for k in keys], open(f"/tmp/u-{c}.json", "w", encoding="utf-8"), ensure_ascii=False)
            tok, tools, ms = usage.get(c, ["0", "0", "0"])
            if a.b0:
                os.makedirs(os.path.join(HERE, "results", cell, "chats"), exist_ok=True)
            out = run("scripts/run.py", "save", cell, a.save, tok, tools, ms, f"/tmp/u-{c}.json")
            if a.b0:
                shutil.move(os.path.join(HERE, "results", cell, "chats", a.save + ".json"), os.path.join(HERE, "results", c, "chats", a.save + ".json"))
                shutil.rmtree(os.path.join(HERE, "results", cell))
            print(f"{c}: {out}")
        if a.next:
            run("scripts/reads.py", "reset", os.path.join(BENCH, "cells", cell, "Obsidian Palace"))
            k = a.key.replace("{v}", v)
            run("scripts/run.py", "prompt", cell, v, a.next, os.path.join(M, k + ".txt"))
            print(f"{c}: next {a.next} ready ({os.path.join(BENCH, 'prompts', cell, a.next + '.md')})")


if __name__ == "__main__":
    main()
