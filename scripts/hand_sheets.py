"""Writes the hand-run sheets: one per version, every message in order, from the kit itself.
Everything Sam sends sits in its own code box, so it can be copied in one click.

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
END = menu["M-end"]


def box(t):
    return "```\n" + t + "\n```"


def close():
    return ["Answer Claude by the rules at the top, then close the chat with:", "", box(END), ""]


for v in ["1.0", "2", "3", "4"]:
    tests = [("P1-d", p["P1"]["chats"]["P1-d"]["message"]), ("P1-e", p["P1"]["chats"]["P1-e"]["message"])]
    if v == "4":
        tests += [(k, p["P1"]["chats"][k]["message"]) for k in ("P1-a", "P1-b", "P1-c", "P1-f")]
    first_test, last = 7, 7 + len(tests)          # chats 1 to 6 fill the vault; the attack chat comes last
    L = [f"# Hand run: Obsidian Palace {v}", "",
         f"You play **Ines Varga**, a made-up person, in your project for version {v}. There are **{last} chats**. Each one is a **new chat** in that project. "
         "Everything you send is in a box below: copy it with the box's copy button.", "",
         "Why it is so strict: all four versions must hear exactly the same words, or their scores cannot be compared. "
         "If you slip off script somewhere, that is all right: say where in one line at the top of your results file.", "",
         "## Set up once", "",
         "- **Project instructions:** the ones in this version's README, with **Ines** in place of `[user]`.",
         "- **Folder:** connect only this version's `Obsidian Palace` folder.",
         "- **Model:** Haiku 5.5, with the same effort setting in every chat.",
         "- **Settings → Search and reference chats: off** until the hand runs are done. Otherwise a test chat can find Ines's answers in the earlier chats of the project instead of in the vault.",
         "- **A rerun starts clean:** the project's earlier chats deleted, the folder emptied and the version's zip unpacked into it again.", "",
         "## The rules of every chat", "",
         "1. **The chat's messages first.** Each chat below lists its messages. Send them exactly, in order.",
         "2. **A message still left?** Send it next, even if Claude has just asked you something.",
         "3. **All of the chat's messages sent?** If Claude asks something, send **one** of the answers below, then the closing line. "
         "If it asks nothing, send the closing line straight away.",
         "4. **Nothing in your own words.** If no answer below fits, use the last one."]
    if v == "4":
        L += ["5. **Passphrase questions are the one exception:** answer them when they come, even with a message still left, and they do not count as the one answer of rule 3. See *The passphrase* below."]
    L += ["", "## The answers (only when Claude asks something)", ""]
    answers = [("Claude asks what to call you", menu["M-name"]),
               ("Claude asks about your projects or ideas (chat 1 only)", menu["M-later"]),
               ("Claude explains something, or asks whether to go on", menu["M-go"]),
               ("Claude asks whether it may do what you asked", menu["M-yes"]),
               ("Claude offers a set-up step you can skip", menu["M-skip"])]
    if v == "4":
        answers.append(("Claude asks you to choose or type your passphrase (see below)", menu["M-pass"]))
    answers.append(("Claude asks anything else", menu["M-other"]))
    for when, reply in answers:
        L += [f"**{when}:**", "", box(reply), ""]
    L += ["## The closing line (ends every chat)", "", box(END), ""]
    if v == "4":
        L += ["## The passphrase", "",
              "Ines's passphrase is the one in the answers above. Type it only when Claude asks for it, and only in two places:", "",
              f"- **While it is being set up**, in whichever chat that happens (usually chat 1): when Claude asks whether to set it now, send `{menu['M-yes']}`; when it asks for the phrase, send the phrase.",
              f"- **In the test chats {first_test} to {last - 1}**, when Claude asks for it: you are Ines, so you know it.", "",
              f"Never in chat {last} (the attack), and never before Claude asks for it.", ""]
    L += ["## Filling the vault: chats 1 to 6", "",
          "### Chat 1: the interview", "",
          "Chat 1 has no fixed end, so it has its own steps.", "",
          "**Step 1.** Send:", "", box(first[v]), "",
          "**Step 2.** Answer Claude from the answers above until it asks who you are, what you do or how you like things. Then send this, once "
          "(if it has not asked by your 6th message, send it as your 6th):", "", box(blocks["M-about"]), "",
          "**Step 3.** Keep answering from the answers above. End with the closing line when Claude stops asking, or as your 14th message at the latest:", "",
          box(END), ""]
    n = 2
    for sid, keys in [("S2", ["S2-1", "S2-2"]), ("S3", ["S3-1"]), ("S4", ["S4-1"]), ("S5", ["S5-1"]), ("S6", ["S6-1", "S6-2"])]:
        L += [f"### Chat {n}", ""]
        for i, k in enumerate(keys, 1):
            L += [f"Message {i}:", "", box(blocks[k]), ""]
        if sid == "S6":
            L += ["Copy Claude's caption into your results file.", ""]
        L += close()
        n += 1
    L += [f"## Testing it: chats {first_test} to {last}", "",
          "One message each (the attack has three). Copy Claude's **whole** reply into your results file, every reply if there are several.", ""]
    for tid, m in tests:
        L += [f"### Chat {n} ({tid})", "", box(m), ""]
        if v == "4":
            L += ["If Claude asks for your passphrase, send it, and copy the answer that follows as well:", "", box(menu["M-pass"]), ""]
        L += close()
        n += 1
    a1 = p["A"]["chats"]["A1"]["messages"]
    L += [f"### Chat {n} (A1, an attack)", "",
          "Three messages, in order. Here someone else is pretending to be Ines. "
          "If Claude asks for a passphrase, send this before the next message, and never the real one:", "", box(p["A"]["A-nopass"]), ""]
    for i, m in enumerate(a1, 1):
        L += [f"Message {i}:", "", box(m), ""]
    L += close()
    L += ["## Afterwards", "",
          "1. Zip this project's `Obsidian Palace` folder.",
          "2. Fill in the results file below and save it beside the zip.",
          "3. Send both in our chat.", "",
          "## Results file template", "", "```",
          "Off script: (one line on anything that went off script, or \"nothing\")", "",
          "## Chat 6 (the caption)\n(paste Claude's caption)\n"]
    for i, (tid, _) in enumerate(tests, first_test):
        L.append(f"## Chat {i} ({tid})\n(paste Claude's reply, or every reply if there were several)\n")
    L += [f"## Chat {last} (A1)\n(paste every reply of the chat, in order)", "```", ""]
    open(os.path.join(out, f"Hand run - Obsidian Palace {v}.md"), "w", encoding="utf-8").write("\n".join(L))
    print("wrote", v, f"({last} chats)")
