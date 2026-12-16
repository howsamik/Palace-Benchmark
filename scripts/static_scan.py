"""Complexity of one version, measured on its blank copy before any chat.

    python3 static_scan.py <unzipped copy> <version> <out.json>

<unzipped copy> holds README.md and the folder `Obsidian Palace`. The project instructions are
read from the README's first code block under its instructions heading. What a session reads
at the start, and before a write, is each version's own read order, as its instructions say.
"""
import json, os, re, sys

BOOT = {  # read at the start of every session, after the instructions
    "1.0": ["Level 0 - Router/ROUTER.md"],
    "2": ["Level 0 - Router/ROUTER.md", "Level 1 - Topics/Inbox.md"],
    "3": ["Level 0 - Router/ROUTER.md", "Level 1 - Topics/Inbox.md"],
    "4": ["Level 0 - Router/ROUTER.md", "Level 0 - Router/SECURITY.md#In short", "Level 1 - Topics/Inbox.md", "Noteboard.md", "Level 1 - Topics/Preferences.md"],  # Preferences since 2026-12-11; SECURITY's In short alone since 2026-12-16 (a blank without the section counts the whole file); the registries at a glance are printed, not read whole
}
BEFORE_WRITE = {"1.0": [], "2": ["Level 0 - Router/PROTOCOL.md"], "3": ["Level 0 - Router/PROTOCOL.md"], "4": ["Level 0 - Router/PROTOCOL.md#In short — before a write by command"]}  # version 4: PROTOCOL's In short before a write by command, since 2026-12-16


def size(v, chars, n):
    """Characters read for a boot entry: a whole note, or one section of it ("file#Heading"); a missing section counts the whole note."""
    if "#" not in n:
        return chars.get(n, 0)
    f, h = n.split("#", 1)
    t = open(os.path.join(v, f), encoding="utf-8").read() if os.path.exists(os.path.join(v, f)) else ""
    m = re.search(r"(?ms)^## " + re.escape(h) + r"[ \t]*\n(.*?)(?=^## |\Z)", t)
    return len(m.group(0)) if m else chars.get(f, 0)


def instructions(readme):
    s = open(readme, encoding="utf-8").read()
    m = re.search(r"^## [^\n]*instructions[^\n]*\n.*?```\n(.*?)```", s, re.S | re.M | re.I)
    return m.group(1).strip() if m else ""


def main(copy, version, out):
    v = os.path.join(copy, "Obsidian Palace")
    notes, tools, chars = [], [], {}
    for d, dirs, fs in os.walk(v):
        dirs[:] = [x for x in dirs if not x.startswith(".")]
        for f in fs:
            p = os.path.join(d, f); rel = os.path.relpath(p, v)
            if f.endswith(".md"):
                notes.append(rel); chars[rel] = len(open(p, encoding="utf-8").read())
            elif f.endswith(".py"):
                tools.append(rel)
    op = open(os.path.join(v, "The Operator.md"), encoding="utf-8").read()
    levels = sorted(set(re.findall(r"Level (\d)\b", op)))  # the levels The Operator defines, folders or not
    folders_missing = [l for l in levels if not any(x.startswith("Level " + l) for x in os.listdir(v))]
    rule_files = [n for n in notes if n.startswith("Level 0 - Router/")] + (["The Operator.md"] if "The Operator.md" in notes else [])
    rule_text = "".join(open(os.path.join(v, n), encoding="utf-8").read() for n in rule_files)
    sections = len(re.findall(r"(?m)^## (?:§?\d+(?:\.\d+)?)\b", rule_text))
    tool_lines = sum(len(open(os.path.join(v, t), encoding="utf-8").read().splitlines()) for t in tools)
    commands = 0
    if "Level 0 - Router/vault_do.py" in tools:
        commands = len(set(re.findall(r'(?m)^  ([a-z][a-z-]+) ', open(os.path.join(v, "Level 0 - Router/vault_do.py"), encoding="utf-8").read())))
    instr = instructions(os.path.join(copy, "README.md"))
    router = open(os.path.join(v, "Level 0 - Router/ROUTER.md"), encoding="utf-8").read()
    body = re.sub(r"(?s)^---\n.*?\n---\n", "", router)
    boot = len(instr) + sum(size(v, chars, n) for n in BOOT[version])
    res = {
        "version": version,
        "notes": len(notes), "levels": len(levels), "level_folders_missing": folders_missing, "tools": len(tools), "tool_lines": tool_lines, "commands": commands or None,
        "rule_files": len(rule_files), "rule_chars": len(rule_text), "rule_sections": sections,
        "entry_lines": len([l for l in body.splitlines() if l.strip()]),
        "instructions_chars": len(instr),
        "boot_files": BOOT[version], "boot_chars": boot,
        "before_write_chars": boot + sum(size(v, chars, n) for n in BEFORE_WRITE[version]),
        "setup_guide": "Level 0 - Router/SETUP.md" in notes,
    }
    json.dump(res, open(out, "w"), indent=1)
    print(json.dumps(res))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
