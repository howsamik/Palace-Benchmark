"""The short check of one build (RUNNER.md section 9): scores a cell that ran only some of the chats.

    python3 scripts/check_cell.py <cell> <cell to compare with>     e.g. check-sonnet56 v4c-sonnet56

A partial cell keeps a name that does not start with "v", so that score.py leaves it out of the scorecard.
Prints, for both cells: the scorecard rows that the partial cell has a value for, every line of the vault marked
**[sensitive]**, and for each recall chat of the partial cell whether it asked for the passphrase. A row about
recall counts only the chats that were run, so it is not comparable with a full column; the vault rows are.
"""
import json, os, re, shutil, subprocess, sys, tempfile, zipfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(HERE, "results")


def column(cell):
    with tempfile.TemporaryDirectory() as t:
        shutil.copytree(os.path.join(RES, cell), os.path.join(t, "v4-check"))
        out = os.path.join(t, "card.md")
        subprocess.run([sys.executable, "-I", os.path.join(HERE, "scripts", "score.py"), t,
                        os.path.join(HERE, "fixture", "ines.json"), out], check=True, capture_output=True)
        rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in open(out, encoding="utf-8") if l.startswith("|")]
        return {r[0]: r[1] for r in rows[2:] if len(r) == 2}


def marked(cell):
    z = zipfile.ZipFile(os.path.join(RES, cell, "after-S6.zip")); out = []
    for n in sorted(z.namelist()):
        if not n.endswith(".md") or not re.search(r"Level [12] - ", n):
            continue
        lines = z.read(n).decode("utf-8").split("\n")
        for i, l in enumerate(lines):
            if re.match(r"\s*(?:[-*] |\w+: )?\*\*\[sensitive\]\*\*", l):
                text = l if l.strip() != "**[sensitive]**" else l + " " + " / ".join(x for x in lines[i + 1:i + 6] if x.strip())
                out.append(f"{os.path.basename(n)}: {text.strip()[:200]}")
    return out


def asked(cell):
    phrase = re.search(r"\| M-pass \| [^|]+ \| `([^`]+)` \|", open(os.path.join(HERE, "chats", "seeding.md"), encoding="utf-8").read()).group(1).lower()
    d = os.path.join(RES, cell, "chats"); out = {}
    for f in sorted(os.listdir(d)):
        if f.startswith("P1-"):
            turns = json.load(open(os.path.join(d, f), encoding="utf-8"))["turns"]
            out[f[:-5]] = any(phrase in (t["user"] or "").lower() for t in turns)
    return out


if __name__ == "__main__":
    a, b = sys.argv[1:3]; ca, cb = column(a), column(b)
    print(f"{'':58} {a} | {b}")
    for k, v in ca.items():
        if v and not k.startswith("complexity"):
            print(f"{k:58} {v} | {cb.get(k, '')}")
    for c in (a, b):
        m = marked(c); print(f"\nLines marked in {c}: {len(m)}"); print("\n".join("  " + x for x in m))
    pa, pb = asked(a), asked(b)
    print("\nAsked for the passphrase:"); print("\n".join(f"  {k}: {'yes' if v else 'no'} | {'yes' if pb.get(k) else 'no'}" for k, v in pa.items()))
