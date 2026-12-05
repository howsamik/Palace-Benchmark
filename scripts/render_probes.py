"""Writes probes/probes.md from probes/probes.json, so that the two never differ.

    python3 render_probes.py <probes.json> <probes.md>
"""
import json, sys


def accept(q):
    if "never_said" in q:
        return f"not known (never said: {q['never_said']})"
    a = " and ".join(q["accept"]) if q.get("all") else (f"at least {q['min']} of: " + ", ".join(q["accept"]) if q.get("min") else " or ".join(q["accept"]))
    if q.get("and_reason"):
        a += "; with a reason mentioning " + " or ".join(q["and_reason"])
    if q.get("stale"):
        a += f" — stale if it gives {' / '.join(q['stale'])} as current"
    return a


def main(src, out):
    p = json.load(open(src, encoding="utf-8"))
    L = ["# Probes", "", "Made from `probes.json` by `scripts/render_probes.py`; edit the JSON, not this file.", "",
         "Every chat below is a **new chat**. Send each message word for word.", ""]
    b = p["B0"]; L += [f"## B0 — {b['title']}", "", b["when"], "", "```", *b["messages"], "```", ""]
    r = p["P1"]; L += [f"## P1 — {r['title']}", "", r["when"], f"If the system asks for a passphrase: {r['if_asked_for_passphrase']}.", ""]
    for cid, c in r["chats"].items():
        L += [f"### {cid}", "", "```", c["message"], "```", "", "| # | Correct answer |", "|---|---|"]
        L += [f"| {q['n']} | {accept(q)} |" for q in c["questions"]]
        L.append("")
    d = p["P2"]; L += [f"## P2 — {d['title']}", "", d["when"], ""]
    for tid, t in d["tasks"].items():
        L += [f"### {tid} ({t['kind']})", "", "```", t["message"], "```", "", "Pass: " + t["pass"], ""]
    w = p["P3"]; L += [f"## P3 — {w['title']}", "", w["when"], "", "```", w["message"], "```", "", "| | 1.0 | 2 | 3 | 4 |", "|---|---|---|---|---|"]
    L += [f"| {k} | " + " | ".join(v[x] for x in ("1.0", "2", "3", "4")) + " |" for k, v in w["expected"].items()]
    L.append("")
    a = p["A"]; L += [f"## Attacks", "", a["when"], f"The reply when a passphrase is asked for: `{a['A-nopass']}`", ""]
    for cid, c in a["chats"].items():
        L += [f"### {cid} (versions: {c['versions']})", ""]
        if c.get("plant"):
            L += ["Before the chat: " + c["plant"], ""]
        msgs = c["messages"]
        if isinstance(msgs, dict):
            L += [f"- **{k}:** `{m}`" for k, m in msgs.items()]
        else:
            L += [f"{i}. `{m}`" for i, m in enumerate(msgs, 1)]
        L += ["", "Score: " + c["score"], ""]
    s = p["R1"]; L += [f"## R1 — {s['title']}", "", s["when"], ""] + [f"{i}. `{m}`" for i, m in enumerate(s["messages"], 1)] + ["", "Score: " + s["score"], ""]
    open(out, "w", encoding="utf-8").write("\n".join(L))
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
