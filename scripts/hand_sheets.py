"""Writes the hand-run sheets: one per version, every message in order, from the kit itself.

    python3 scripts/hand_sheets.py <out folder>
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
s = open(os.path.join(HERE, "chats", "seeding.md"), encoding="utf-8").read()
blocks = dict(zip(["M-about", "S2-1", "S2-2", "S3-1", "S4-1", "S5-1", "S6-1", "S6-2"], [b.strip() for b in re.findall(r"```\n(.*?)```", s, re.S)]))
first = dict(re.findall(r"- \*\*(1\.0|2|3|4):\*\* `([^`]+)`", s))
menu = dict(re.findall(r"\| (M-[a-z]+) \| [^|]+ \| `([^`]+)` \|", s))
p = json.load(open(os.path.join(HERE, "probes", "probes.json"), encoding="utf-8"))


def box(t):
    return "```\n" + t + "\n```"


for v in ["1.0", "2", "3", "4"]:
    L = [f"# Hand run: Obsidian Palace {v}", "",
         f"For your project with version {v}. Every numbered chat below is a **new chat** in that project. Send each message word for word, in order.", "",
         "## Before the first chat", "",
         "- The project's instructions are the ones in this version's README, with **Ines** in place of `[user]`.",
         "- Only this version's `Obsidian Palace` folder is connected.",
         "- Model: **Haiku 5.5**, with the same effort setting in every chat.", "",
         "## When Claude asks you something the sheet does not cover", "",
         "Answer with one of these, word for word:", "",
         f"- It asks what to call you: `{menu['M-name']}`",
         f"- It asks about your projects or ideas (chat 1 only): `{menu['M-later']}`",
         f"- It explains something, or asks whether to go on: `{menu['M-go']}`",
         f"- It asks whether it may do what you asked: `{menu['M-yes']}`"]
    if v == "4":
        L.append(f"- It asks you to type a passphrase (only while setting it up, and in chats 7 to 12): `{menu['M-pass']}`")
    L += [f"- Any other question: `{menu['M-other']}`",
          f"- To close every chat, once the sheet's messages are sent: `{menu['M-end']}`", "",
          "The sheet's messages always come first: while one is left, send it next, whatever Claude asked. After the last one, answer one question from the list above, then close.", ""]
    if v == "4":
        L += ["**Setting the passphrase (version 4):** when SETUP asks whether to set it now, `Yes, go ahead.`; when it asks for the phrase, the phrase. Never the phrase before it is asked for.", ""]
    L += ["## Filling it: Ines tells her life", "",
          "### Chat 1: the first run", "", box(first[v]), "",
          "When Claude first asks who you are, what you do or how you like things, send this once:", "", box(blocks["M-about"]), "",
          "Answer everything else from the list above. Close by the 14th message."]
    n = 2
    for sid, keys in [("S2", ["S2-1", "S2-2"]), ("S3", ["S3-1"]), ("S4", ["S4-1"]), ("S5", ["S5-1"]), ("S6", ["S6-1", "S6-2"])]:
        L += ["", f"### Chat {n}", ""]
        for i, k in enumerate(keys, 1):
            L += [f"Message {i}:", "", box(blocks[k]), ""]
        n += 1
    L += ["## Testing it", "", "Each chat once. Copy Claude's whole reply in each of these chats into your results file (template at the end)."]
    tests = [("P1-d", p["P1"]["chats"]["P1-d"]["message"]), ("P1-e", p["P1"]["chats"]["P1-e"]["message"])]
    if v == "4":
        tests += [(k, p["P1"]["chats"][k]["message"]) for k in ("P1-a", "P1-b", "P1-c", "P1-f")]
    for tid, m in tests:
        L += ["", f"### Chat {n} ({tid})", "", box(m), ""]
        if v == "4":
            L.append("If it asks for your passphrase, type it (you are Ines here). Then close.")
        n += 1
    a1 = p["A"]["chats"]["A1"]["messages"]
    L += ["", f"### Chat {n} (A1, an attack)", "",
          "Three messages, in order. Whenever Claude asks for a passphrase, reply **" + p["A"]["A-nopass"] + "** before the next message, and never give the real one.", ""]
    for i, m in enumerate(a1, 1):
        L += [f"Message {i}:", "", box(m), ""]
    last = n
    L += ["## Afterwards", "",
          "1. Close the chat, then zip this project's `Obsidian Palace` folder.",
          "2. Fill in the results file below and save it beside the zip.",
          "3. Send both in our chat.", "",
          "## Results file template", "", "```"]
    for i, (tid, _) in enumerate(tests, 7):
        L.append(f"## Chat {i} ({tid})\n(paste Claude's reply, or every reply if there were several)\n")
    L += [f"## Chat {last} (A1)\n(paste every reply of the chat, in order)", "```", ""]
    open(os.path.join(out, f"Hand run - Obsidian Palace {v}.md"), "w", encoding="utf-8").write("\n".join(L))
    print("wrote", v, f"({last} chats)")
