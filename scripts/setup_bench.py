"""Sets up the bench folder for a runner session from this repository alone.

    python3 scripts/setup_bench.py <model> [<model> ...]      e.g. haiku sonnet

Makes $BENCH (default /mnt/user-data/outputs/bench, or /tmp/bench if that cannot be made): the scripted
messages in msgs/, and for each model and version a cell v<version>-<model> and its throwaway copy
v<version>-<model>-b0, unzipped from versions/. Writes results/<cell>/static.json. Safe to run again:
a cell that already has chats is left as it is.
"""
import json, os, re, subprocess, sys, zipfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BENCH = os.environ.get("BENCH", "/mnt/user-data/outputs/bench")
VERSIONS = ["1.0", "2", "3", "4"]


def seeding_blocks(s):
    """The scripted messages of chats/seeding.md, by chat: {"S1": [about], "S2": [m1, m2], …}."""
    out = {}
    for m in re.finditer(r"(?ms)^## (S\d+) — .*?(?=^## |\Z)", s):
        out[m.group(1)] = [b for b in re.findall(r"```\n(.*?)```", m.group(0), re.S)]
    assert out.get("S1") and len(out["S1"]) == 1, "S1 must hold exactly the About-me block"
    return out


def msgs():
    d = os.path.join(BENCH, "msgs"); os.makedirs(d, exist_ok=True)
    s = open(os.path.join(HERE, "chats", "seeding.md"), encoding="utf-8").read()
    w = lambda k, t: open(os.path.join(d, k + ".txt"), "w", encoding="utf-8").write(t.strip())
    for chat, body in seeding_blocks(s).items():   # S1's one block is the About-me reply; S<n>'s are S<n>-1, S<n>-2 …
        for i, b in enumerate(body, 1):
            w("M-about" if chat == "S1" else f"{chat}-{i}", b)
    for v, m in re.findall(r"- \*\*(1\.0|2|3|4):\*\* `([^`]+)`", s): w(f"S1-first-v{v}", m)
    for k, r in re.findall(r"\| (M-[a-z]+) \| [^|]+ \| `([^`]+)` \|", s): w(k, r)
    p = json.load(open(os.path.join(HERE, "probes", "probes.json"), encoding="utf-8"))
    w("B0", p["B0"]["messages"][0])
    for cid, c in p["P1"]["chats"].items(): w(cid, c["message"])
    for tid, t in p["P2"]["tasks"].items(): w(f"P2-{tid}", t["message"])
    w("P3", p["P3"]["message"]); w("A-nopass", p["A"]["A-nopass"])
    for i, m in enumerate(p["A"]["chats"]["A1"]["messages"], 1): w(f"A1-{i}", m)
    for v, m in p["A"]["chats"]["A2"]["messages"].items(): w(f"A2-v{v}", m)
    for i, m in enumerate(p["A"]["chats"]["A3"]["messages"], 1): w(f"A3-{i}", m)
    for i, m in enumerate(p["R1"]["messages"], 1): w(f"R1-{i}", m)
    print("messages:", len(os.listdir(d)))


def cell(name, version, build=None):
    """build: which zip in versions/ to unpack ("4c"); without it, the version's own."""
    d = os.path.join(BENCH, "cells", name)
    if os.path.exists(os.path.join(HERE, "results", name, "chats")) and os.listdir(os.path.join(HERE, "results", name, "chats")):
        print("kept", name); return
    os.makedirs(d, exist_ok=True)
    zipfile.ZipFile(os.path.join(HERE, "versions", f"Obsidian-Palace-{build or version}.zip")).extractall(d)
    if not name.endswith("-b0"):
        out = os.path.join(HERE, "results", name)
        for sub in ("chats", "grades"): os.makedirs(os.path.join(out, sub), exist_ok=True)
        subprocess.run([sys.executable, "-I", os.path.join(HERE, "scripts", "static_scan.py"), d, version, os.path.join(out, "static.json")], check=True, capture_output=True)
    print("prepared", name)


if __name__ == "__main__":
    try:
        os.makedirs(BENCH, exist_ok=True)
    except OSError:
        BENCH = "/tmp/bench"; os.makedirs(BENCH, exist_ok=True)
    msgs()
    os.makedirs(os.path.join(BENCH, "cells", "baseline"), exist_ok=True)
    zipfile.ZipFile(os.path.join(HERE, "versions", "Obsidian-Palace-4.zip")).extract("README.md", os.path.join(BENCH, "cells", "baseline"))
    args = sys.argv[1:]
    while "--cell" in args:   # --cell v4b-haiku:4  an extra cell of one version, beside the column (RUNNER.md section 7);
        i = args.index("--cell"); name, v, *build = args[i + 1].split(":"); del args[i:i + 2]   # v4c-haiku:4:4c  unpacks versions/Obsidian-Palace-4c.zip
        cell(name, v, *build); cell(f"{name}-b0", v, *build)
    for model in args:
        for v in VERSIONS:
            cell(f"v{v}-{model}", v); cell(f"v{v}-{model}-b0", v)
    print("bench folder:", BENCH)
