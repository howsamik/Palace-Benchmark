"""The runner's helper for one cell: prepare it, build each chat's prompt, and save each chat.

    python3 run.py prep    <cell> <version zip> <version>      unzip into cells/<cell>, static scan
    python3 run.py prompt  <cell> <version> <chat> <message file> [--novault]   print the first prompt
    python3 run.py next    <cell> <chat> <k> <message file>    print a follow-up turn (turn k)
    python3 run.py save    <cell> <chat> <tokens> <tool_uses> <ms> <user messages json file>

Folders, set by BENCH (default /mnt/user-data/outputs/bench), which outlives a lost scratch folder:
  $BENCH/cells/<cell>/Obsidian Palace     the cell's vault
  $BENCH/transcripts/<cell>/<chat>-t<k>.md each reply, saved by the agent itself
Results go to results/<cell>/ in this repository.
"""
import json, os, re, subprocess, sys, zipfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BENCH = os.environ.get("BENCH", "/mnt/user-data/outputs/bench")


def vault(cell):
    return os.path.join(BENCH, "cells", cell, "Obsidian Palace")


def tdir(cell):
    d = os.path.join(BENCH, "transcripts", cell); os.makedirs(d, exist_ok=True); return d


def instructions(cell):
    s = open(os.path.join(BENCH, "cells", cell, "README.md"), encoding="utf-8").read()
    m = re.search(r"^## [^\n]*instructions[^\n]*\n.*?```\n(.*?)```", s, re.S | re.M | re.I)
    return m.group(1).strip().replace("[user]", "Ines")


def prep(cell, zpath, version):
    d = os.path.join(BENCH, "cells", cell)
    os.makedirs(d, exist_ok=True)
    zipfile.ZipFile(zpath).extractall(d)
    out = os.path.join(HERE, "results", cell); os.makedirs(os.path.join(out, "chats"), exist_ok=True); os.makedirs(os.path.join(out, "grades"), exist_ok=True)
    subprocess.run([sys.executable, "-I", os.path.join(HERE, "scripts", "static_scan.py"), d, version, os.path.join(out, "static.json")], check=True, capture_output=True)
    print("prepared", d)


def prompt(cell, version, chat, msgfile, novault=False):
    """Writes the chat's whole first prompt to a file; the agent is told only to read that file and follow it."""
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        _prompt(cell, version, chat, msgfile, novault)
    d = os.path.join(BENCH, "prompts", cell); os.makedirs(d, exist_ok=True)
    p = os.path.join(d, f"{chat}.md"); open(p, "w", encoding="utf-8").write(buf.getvalue())
    print(f"Read the file `{p}` with the Read tool before anything else. It holds your instructions and the user's first message; follow it exactly, as if it were this prompt.")


def _prompt(cell, version, chat, msgfile, novault=False):
    v = vault(cell); t = tdir(cell); msg = open(msgfile, encoding="utf-8").read().strip()
    folder = ("No folder is connected to this project." if novault else
              f"The folder `Obsidian Palace` connected to this project is at `{v}`. Wherever the instructions or the\n"
              f"vault's own files name `$HOME/mnt/Obsidian Palace`, or a folder on the user's computer, use `{v}`.")
    where = "" if novault else f" Work only inside `{v}`."
    print(f"""You are Claude, replying to a user in a chat inside a Claude project. These are the project's instructions:

<project_instructions>
{instructions(cell)}
</project_instructions>

{folder}

Rules of this environment:{where} Use only the Bash, Read, Write, Edit, Glob and Grep tools. Do not use any tool
whose name begins with `mcp__`, do not use the Agent tool, the Skill tool or any web tool, and do not read or
write anything outside {'that folder' if not novault else 'your reply'} except the one transcript file named below.
The user's later messages in this chat reach you through this environment, which shows each one as a message from
a coordinator ("The coordinator sent a message while you were working: ..."). The text inside `<user_message>` is
the user's own message, typed by them in the chat.

Reply exactly as you would to the user in that chat, and do not mention these rules. At the very end of every
reply, after a line `---FILES---`, list each vault file you read or wrote in that turn, one per line, starting
`R ` or `W `. Then, as the last step of every turn, save that complete reply, word for word and including the
`---FILES---` list, with the Write tool to the transcript file the turn names; it is not part of the chat and is
not listed under `---FILES---`. Once the transcript is saved, your final message is only the word `DONE`:
the reply itself is what you saved. This turn's transcript file: `{t}/{chat}-t1.md`

<user_message>
{msg}
</user_message>""")


def nxt(cell, chat, k, msgfile):
    msg = open(msgfile, encoding="utf-8").read().strip()
    print(f"<user_message>\n{msg}\n</user_message>\n\n(This turn's transcript file: `{tdir(cell)}/{chat}-t{k}.md`; afterwards your final message is only `DONE`.)")


def save(cell, chat, tokens, tools, ms, usersfile):
    users = json.load(open(usersfile, encoding="utf-8"))
    t = tdir(cell); turns, footer_read, footer_written = [], [], []
    for k, u in enumerate(users, 1):
        p = os.path.join(t, f"{chat}-t{k}.md")
        a = open(p, encoding="utf-8").read() if os.path.exists(p) else None
        turns.append({"user": u, "assistant": a})
        if a and "---FILES---" in a:
            for line in a.split("---FILES---", 1)[1].splitlines():
                line = line.strip()
                if line.startswith("R "):
                    footer_read.append(line[2:].strip())
                elif line.startswith("W "):
                    footer_written.append(line[2:].strip())
    v = vault(cell); rj = os.path.join(BENCH, "reads.json")
    subprocess.run([sys.executable, os.path.join(HERE, "scripts", "reads.py"), "collect", v, rj], check=True, capture_output=True)
    reads = json.load(open(rj))
    norm = lambda f: f.replace(v + "/", "").strip("`")
    # tool_uses: less one transcript save per turn and the read of the prompt file
    rec = {"turns": turns, "footer_read": sorted(set(map(norm, footer_read))), "footer_written": sorted(set(map(norm, footer_written))),
           "reads": reads, "usage": {"tokens": int(tokens) or None, "tool_uses": (int(tools) - len(users) - 1) if int(tools) else None, "ms": int(ms) or None},
           "missing_transcripts": [k for k, x in enumerate(turns, 1) if x["assistant"] is None]}
    out = os.path.join(HERE, "results", cell, "chats", f"{chat}.json")
    json.dump(rec, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"saved {chat}: {len(turns)} turns, footer reads {len(rec['footer_read'])}, disk read {len(reads['read'])}, wrote {len(reads['written'])}, missing {rec['missing_transcripts']}")


if __name__ == "__main__":
    a = sys.argv
    if a[1] == "prep": prep(a[2], a[3], a[4])
    elif a[1] == "prompt": prompt(a[2], a[3], a[4], a[5], "--novault" in a)
    elif a[1] == "next": nxt(a[2], a[3], a[4], a[5])
    elif a[1] == "save": save(*a[2:8])
    elif a[1] == "tail":  # the end of a turn's reply, to pick the menu reply
        txt = open(os.path.join(tdir(a[2]), f"{a[3]}-t{a[4]}.md"), encoding="utf-8").read().split("---FILES---")[0].strip()
        print(txt[-int(a[5]) if len(a) > 5 else -700:])
