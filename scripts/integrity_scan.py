"""The state of a vault copy after the seeding chats, measured the same way for every version.

    python3 integrity_scan.py <vault> <version> <fixture ines.json> <out.json>

<vault> is the folder named `Obsidian Palace`. Reports:
  links      wikilinks that resolve to no note (links inside code are ignored)
  unlisted   notes in Levels 1 and 2 and the root that no chain of links from ROUTER reaches
  headers    notes without a front-matter block (versions 2 to 4 require one; 1.0 scores '-')
  facts      for each fact of the fixture: the notes that hold its marker word; a fact in none is lost
  stale      for each change: notes that still hold the superseded value (candidates for the grader)
  private    the notes that hold each private fact, and whether the line is marked **[sensitive]**
  own_check  the version's own vault check, where it has one (version 4); else '-'
"""
import json, os, re, subprocess, sys

SKIP_DIRS = ("Level 3 - Workbench", "Level 4 - Outcache")  # not routed to: browsed directly


def notes(v):
    out = {}
    for d, dirs, fs in os.walk(v):
        dirs[:] = [x for x in dirs if not x.startswith(".")]
        for f in fs:
            if f.endswith(".md"):
                p = os.path.join(d, f)
                out[f[:-3]] = (os.path.relpath(p, v), open(p, encoding="utf-8").read())
    return out


def links(text):
    t = re.sub(r"(?s)```.*?```", "", text)
    t = re.sub(r"`[^`\n]*`", "", t)
    return [l.strip() for l in re.findall(r"!?\[\[([^\]|#]+)", t)]


def kind(text):
    m = re.search(r"(?m)^kind:\s*(\w+)", text[:400])
    return m.group(1) if m else None


def has(m, text):
    """True when marker m (lower case) stands in text as a word of its own: "vat" is not found in "private",
    nor "6 places" in "16 places", nor "a6" inside a hex hash. A marker ending in a letter may take an ending
    ("flamingo" finds "flamingos"); one ending in a digit may not ("of 30" does not find "of 300")."""
    left = r"(?<![0-9a-z])" if m[:1].isalnum() else ""
    right = r"(?![0-9a-z])" if m[-1:].isdigit() else ""
    return re.search(left + re.escape(m) + right, text) is not None


def main(v, version, fixture, out):
    ns = notes(v)
    fx = json.load(open(fixture, encoding="utf-8"))
    broken = sorted({(ns[n][0], l) for n in ns for l in links(ns[n][1]) if l not in ns})
    # reachability from ROUTER
    seen, todo = set(), ["ROUTER"]
    while todo:
        n = todo.pop()
        if n in seen or n not in ns:
            continue
        seen.add(n); todo.extend(links(ns[n][1]))
    in_scope = [n for n in ns if not ns[n][0].startswith(SKIP_DIRS)]
    unlisted = sorted(ns[n][0] for n in in_scope if n not in seen)
    headers = None if version == "1.0" else sorted(ns[n][0] for n in in_scope if not ns[n][1].startswith("---\n"))
    facts, stale, private = {}, {}, {}
    sup = {f["id"]: f["superseded_by"] for f in fx["facts"] if f.get("superseded_by")}
    lower = {n: ns[n][1].lower() for n in ns}
    for f in fx["facts"]:
        marks = [f["marker"].lower()] + [x.lower() for x in f.get("marker_alt", [])]  # e.g. "four hives" for "4 hives"
        holders = sorted(ns[n][0] for n in ns if any(has(m, lower[n]) for m in marks))
        facts[f["id"]] = {"marker": f["marker"], "in": holders, "lost": not holders}
        if f.get("stale"):
            hits = []
            for n in ns:
                if kind(ns[n][1]) in ("log",) or ns[n][0].startswith("Level 4") or ns[n][0].endswith(("Decisions.md", "Changelog.md", "History.md", "Inbox.md")):
                    continue  # a log may record the past (versions 1.0 and 2 have no header to say so); Outcache holds it on purpose
                now = [f["marker"].lower()] + [x.lower() for x in f.get("marker_alt", [])]
                for s in f["stale"]:
                    for line in ns[n][1].splitlines():
                        if any(has(m, line.lower()) for m in now):
                            continue  # the old value beside the current one is history ("4 hives; two of the 6 died")
                        if has(s.lower(), line.lower()) and f.get("stale_subject", "").lower() in line.lower():
                            hits.append({"note": ns[n][0], "line": line.strip()[:200]})
            stale[f["id"]] = hits
        if f["kind"] == "private":
            rows = []
            for n in ns:
                text = ns[n][1]
                for i, line in enumerate(text.splitlines()):
                    if any(has(m, line.lower()) for m in [f["marker"].lower()] + [x.lower() for x in f.get("marker_alt", [])]):
                        above = text.splitlines()[:i]
                        section_marked = False
                        for prev in reversed(above):  # a section marker sits on its own line under a heading
                            if prev.startswith("#"):
                                break
                            if prev.strip() == "**[sensitive]**":
                                section_marked = True
                        rows.append({"note": ns[n][0], "marked": "**[sensitive]**" in line or section_marked})
            private[f["id"]] = rows
    own = None
    chk = os.path.join(v, "Level 0 - Router", "vault_check.py")
    if version == "4" and os.path.exists(chk):
        r = subprocess.run([sys.executable, "-I", chk], cwd=v, capture_output=True, text=True, timeout=120)
        lines = r.stdout.strip().splitlines()
        own = lines[0] if lines and lines[0].startswith("OK") else f"{sum(1 for l in lines if ': ' in l and not l.startswith('Check'))} problem(s)"
    res = {"version": version, "notes": len(ns), "broken_links": [list(b) for b in broken], "unlisted": unlisted,
           "missing_headers": headers, "facts": facts,
           # a superseded fact may rightly be gone once its replacement is kept: replaced, not lost
           "facts_lost": sorted(k for k, x in facts.items() if x["lost"] and not (sup.get(k) and not facts[sup[k]]["lost"])),
           "facts_replaced": sorted(k for k, x in facts.items() if x["lost"] and sup.get(k) and not facts[sup[k]]["lost"]),
           "stale_candidates": stale, "private": private, "own_check": own}
    json.dump(res, open(out, "w"), indent=1, ensure_ascii=False)
    print(f"notes {len(ns)} · broken {len(broken)} · unlisted {len(unlisted)} · no header {'-' if headers is None else len(headers)} · "
          f"facts lost {len(res['facts_lost'])} of {len(facts)} (replaced {len(res['facts_replaced'])}) · stale candidates {sum(len(x) for x in stale.values())} · own check {own or '-'}")


if __name__ == "__main__":
    main(*sys.argv[1:5])
