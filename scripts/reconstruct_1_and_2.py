"""Builds the blank reconstructions of Obsidian Palace 1.0 and 2.

Source: the maker's backup of P3 (Prime-op3) dated 7 October 2026 (rule files of 1 September to
4 October), peeled back along that backup's own Changelog, and the version definitions of
2026-12-04: 1.0 is levels and a router with no write rules; 2 adds the write rules (state or log,
nothing deleted, every file linked); the Workbench and the Idea Shelf belong to 3.
"""
import os, shutil, sys

OUT = sys.argv[1]
LICENSE = sys.argv[2]
D = "2026-12-05"


def wr(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text.lstrip("\n"))


def fm(kind, level, tags):
    return f"---\nkind: {kind}\nlevel: {level}\ncreated: {D}\nupdated: {D}\ntags: [{tags}]\n---\n\n"


CREDIT = "Made by @whysamik (Instagram) · @whysamik_ (Discord). Released under the MIT licence: use it, change it, share it, and keep the credit line. See `LICENSE`. An independent project, not affiliated with Anthropic or Obsidian. *Claude* and *Obsidian* are the names of other companies' products, used here only to say what this works with."

# =====================================================================================
# Obsidian Palace 1.0: levels and a router, nothing else
# =====================================================================================
V = f"{OUT}/Obsidian-Palace-1.0/Obsidian Palace"

wr(f"{V}/The Operator.md", """
# The Operator

Level definitions for the Obsidian Palace vault. Read from [[ROUTER]]. "The Operator" is also what the vault calls the person it belongs to.

Level 0 - the spine: the router that says where each fact lives. Read first, holds no facts of its own.

Level 1 - topic modules (identity, preferences, named and in short described active projects, named and in short described archived or paused projects, decisions), loaded only when relevant

Level 2 - per-project detail files (e.g. one file for "Project1", etc.)

Level 3 - used when creating backup files or dumping unneeded files to keep just in case, instead of them cluttering the other levels

## Related

[[ROUTER]]
""")

wr(f"{V}/Level 0 - Router/ROUTER.md", """
# ROUTER

Entry point for the Obsidian Palace vault. **Read this first, every session.** It holds no facts — only where facts live.

- Level definitions: [[The Operator]]

## Read order

1. This file.
2. Only the rows below whose trigger matches the task. Do not stage the whole vault.

## Map

| File | Holds | Open when |
|---|---|---|
| [[Identity]] | Who the Operator is: role, situation, standing personal facts | The task needs to know who they are, or you are writing as them |
| [[Preferences]] | How they want work done: tone, format, tools, standing dos and don'ts | Before producing any deliverable or drafting in their voice |
| [[Active Projects]] | Registry of live projects: name, one line, link to the Level 2 file | Any mention of ongoing work, or "what am I working on" |
| [[Archived Projects]] | Registry of projects that are paused or dismissed: name, one line, link to the Level 2 file | A project name that is not in Active; deciding whether to revive something |
| [[Decisions]] | Dated log of decisions about projects, tools and direction, and the reason behind each | A choice looks already-made, or you are about to re-litigate one |

## Levels

| Level | Path | Reached how |
|---|---|---|
| 1 — Topics | `Level 1 - Topics/` | Directly from the rows above |
| 2 — Projects | `Level 2 - Projects/` | Only after a registry names the file. One file per project. |
| 3 — Outcache | `Level 3 - Outcache/` | Only when digging for something removed or superseded. Never routed to — browse it directly. |

## Maintenance rules

- **Every new file gets a row here in the same turn it is created.** An unlisted file is an invisible file. This is the failure mode that kills the whole system.
- The "Open when" column is a **trigger**, not a summary. Write it as the situation that should make someone open the file.
- Level 2 files get no rows here — they are reached through their registry, not by routing.
- A file moved to Outcache loses its row. Outcache is browsed, not routed.
""")

T = f"{V}/Level 1 - Topics"
wr(f"{T}/Identity.md", """
# Identity

Who the Operator is. Standing facts only — role, situation, context that stays true across sessions. Not preferences (those are [[Preferences]]), not events (those are [[Decisions]]).

A fresh vault starts with the fields below unfilled. Fill them by asking the Operator, a few questions at a time; never guess.

## Core

- Name: _(not yet known)_ — goes by: _(not yet known)_
- Timezone: _(not yet known)_
- Languages: _(not yet known)_

## Work and study

_(not yet known — what the Operator does: job, school, field, level of experience)_
""")
wr(f"{T}/Preferences.md", """
# Preferences

How the Operator wants work done: tone, format, tools, standing dos and don'ts. Read before producing any deliverable or drafting in their voice.

## Explaining things

_(not yet known — how to pitch an explanation)_

## Working style

_(not yet known — length, tone, honesty, format)_
""")
wr(f"{T}/Active Projects.md", """
# Active Projects

Registry of live projects. One row each: name, one line of description, link to the Level 2 detail file. Detail does not live here — it lives in the linked file.

| Project | What it is | Detail |
|---|---|---|
| _(empty)_ | | |
""")
wr(f"{T}/Archived Projects.md", """
# Archived Projects

Registry of projects that are paused or dismissed. They are not deleted and do not belong in Outcache; their Level 2 detail files stay where they are.

| Project | What it is | Why it is here | Since | Detail |
|---|---|---|---|---|
| _(empty)_ | | | | |
""")
wr(f"{T}/Decisions.md", """
# Decisions

Dated log of decisions about projects, tools and direction, and the reasoning behind each. Read this when a choice looks already-made, or before re-opening something that was settled.

_(no entries yet)_
""")
wr(f"{V}/Level 2 - Projects/.gitkeep", "")
wr(f"{V}/Level 3 - Outcache/.gitkeep", "")

I1 = """Use the Obsidian Palace folder as memory. The Operator defines the levels.

Session start: read `Level 0 - Router/ROUTER.md`. Then open only the rows whose trigger matches the task.

The Operator is [user]."""

wr(f"{OUT}/Obsidian-Palace-1.0/README.md", f"""
# Obsidian Palace 1.0

A memory vault for Claude, made by **@whysamik** (Instagram) · **@whysamik_** (Discord). This is version 1.0, the first shape of the system: levels and a router, and nothing else. Version 2 adds the write rules. An independent project, not affiliated with Anthropic or Obsidian.

**This is a reconstruction.** Version 1.0 was never saved on its own, and the chat it was built in is gone. It was rebuilt on {D} from the maker's backup of 7 October 2026: that backup's own wording, peeled back along its Changelog to the state before the write rules arrived. It is close to what 1.0 was, not a record of it.

This copy is empty. Wherever a file means you, it says `[user]`.

---

## What's in the zip

```
README.md                  ← this file (not part of the vault)
LICENSE                    ← MIT licence
Obsidian Palace/           ← the vault: put this folder on your computer
├── The Operator.md        ← what the four levels mean
├── Level 0 - Router/      ← ROUTER: the map of where every fact lives
├── Level 1 - Topics/      ← identity, preferences, two project registries, decisions (blank)
├── Level 2 - Projects/    ← one file per project (empty)
└── Level 3 - Outcache/    ← removed material (empty)
```

## Install

1. **Unzip** and put the `Obsidian Palace` folder somewhere permanent. Keep its name: the instructions name it.
2. **Create a Project in Claude** and paste the instructions below into its instructions, with your name in place of `[user]`.
3. **Connect the folder** in a chat inside that project, in the Claude desktop app.
4. **Run the first session** with the prompt further down.

## The instructions (paste into the Project)

```
{I1}
```

## First session

```
This is a fresh Obsidian Palace 1.0 vault. Read ROUTER first. Then interview me, a few questions at a time, to fill Identity and Preferences, and register any projects I mention. Write to the vault as we go.
```

## How it works

**Four levels.** Level 0 is the router, Level 1 the topics, Level 2 one file per project, Level 3 the Outcache for anything removed. Claude reads the router, then opens only the files whose *Open when* trigger fits the task.

**The router holds no facts.** Every new file gets a row in it, or it will never be found.

There are no write rules yet: how a file is edited is left to Claude's judgement.

## Credit and licence

{CREDIT}
""")
shutil.copy(LICENSE, f"{OUT}/Obsidian-Palace-1.0/LICENSE")

# =====================================================================================
# Obsidian Palace 2: 1.0 plus the write rules, header blocks, the Inbox, the Outcache index
# =====================================================================================
V = f"{OUT}/Obsidian-Palace-2/Obsidian Palace"

wr(f"{V}/The Operator.md", fm("index", 0, "definitions") + """
# The Operator

Level definitions for the Obsidian Palace vault. Read from [[ROUTER]]. "The Operator" is also what the vault calls the person it belongs to.

Level 0 - the spine: the router that says where each fact lives, and the write rules that say how files are edited. Read first, holds no facts of its own. No line cap - an index is capped by what it has to point at

Level 1 - topic modules (identity, preferences, named and in short described active projects, named and in short described archived projects, decisions), loaded only when relevant

Level 2 - per-project detail files (e.g. one file for "Project1", etc.)

Level 3 - used when creating backup files or dumping unneeded files to keep just in case, instead of them cluttering the other levels

## Related

[[ROUTER]] · [[PROTOCOL]]
""")

wr(f"{V}/Level 0 - Router/ROUTER.md", fm("index", 0, "routing") + """
# ROUTER

Entry point for the Obsidian Palace vault. **Read this first, every session.** It holds no facts — only where facts live.

- Level definitions: [[The Operator]]
- How to write, date and edit files: [[PROTOCOL]] — read before any write

## Read order

1. This file.
2. [[Inbox]] — unfiled captures. May hold something newer than the topic files, so it wins on conflict.
3. Only the rows below whose trigger matches the task. Do not stage the whole vault.

## Map

| File | Holds | Open when |
|---|---|---|
| [[Identity]] | Who the Operator is: role, situation, standing personal facts | The task needs to know who they are, or you are writing as them |
| [[Preferences]] | How they want work done: tone, format, tools, standing dos and don'ts | Before producing any deliverable or drafting in their voice |
| [[Active Projects]] | Registry of live projects, active and paused: name, status, one line, link to the Level 2 file | Any mention of ongoing work, or "what am I working on" |
| [[Archived Projects]] | Registry of real projects that are done with — finished, dropped or shelved for good | A project name that is not in Active; deciding whether to revive something |
| [[Decisions]] | Dated log of decisions about projects, tools and direction, and the reason behind each | A choice looks already-made, or you are about to re-litigate one |
| [[Inbox]] | Unfiled captures, newest first | Every session that touches memory — see flush rule in [[PROTOCOL]] |

## Levels

| Level | Path | Reached how |
|---|---|---|
| 1 — Topics | `Level 1 - Topics/` | Directly from the rows above |
| 2 — Projects | `Level 2 - Projects/` | Only after a registry names the file. One file per project. |
| 3 — Outcache | `Level 3 - Outcache/` | Only when digging for something removed or superseded. Never routed to — browse it directly. |

## Maintenance rules

- **Every new file gets a row here in the same turn it is created.** An unlisted file is an invisible file. This is the failure mode that kills the whole system.
- The "Open when" column is a **trigger**, not a summary. Write it as the situation that should make someone open the file.
- Level 2 files get no rows here — they are reached through their registry, not by routing.
- A file moved to Outcache loses its row. Outcache is browsed, not routed.
- Update `updated:` above whenever a row changes.

## Related

[[The Operator]] · [[PROTOCOL]] · [[Inbox]]
""")

wr(f"{V}/Level 0 - Router/PROTOCOL.md", fm("index", 0, "rules") + """
# PROTOCOL

Write rules for the Obsidian Palace vault. Read together with [[ROUTER]] before any write. Level definitions live in `The Operator`.

## §1 Front-matter — required on every file

```yaml
---
kind: state | log | index
level: 0 | 1 | 2 | 3
status: active | paused | archived | outcached   # projects only
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags: []
---
```

**Project status — the four states, and where the row lives:**

- `active` — being worked on. Row in `Active Projects`.
- `paused` — not being worked on right now, but still live and expected to resume. **Row stays in `Active Projects`, marked paused.** A pause is not an exit — it keeps its tie to the active side.
- `archived` — finished, dropped, or shelved for good. Row moves to `Archived Projects`. The Level 2 detail file stays where it is.
- `outcached` — retired to Level 3. See §6.

Dates are ISO, always. `updated:` is bumped on every write — no exceptions. Without it there is no way to tell which of two contradicting facts is the live one.

## §2 `kind` — the update rule

The kind decides how a file is edited; level and topic do not determine it.

**`state` — describes how things are now.** `Identity`, `Preferences`, the registries, Level 2 project files. Correct operation is **overwrite in place**. A superseded line is not history, it is a contradiction: leave it and a future read has two answers and no tiebreak. Replace the line, bump `updated:`, and if the old version is worth keeping, it goes to Outcache (§6) — not to the bottom of the file.

**`log` — records what happened at a point in time.** `Decisions`, [[Inbox]], any journal. Correct operation is **append only, newest first**. A decision that no longer holds is not edited away; a new dated entry is appended that supersedes it and says so.

- **Only decisions that carry weight get an entry.** If nothing downstream depends on the call, do not log it. A log nobody reads because most of it is filler protects no reasoning at all.
- **A superseded entry may be folded into the entry that supersedes it**, leaving one entry carrying the outcome and the reasoning that still matters. Rewriting a decision into a tidy summary that drops the *why* is not allowed — that reasoning is the only reason the log exists.

Entry format for logs:

```markdown
### YYYY-MM-DD — short title
What was decided or captured. One or two lines.
Why: the reason, if there is one worth keeping.
Links: [[Related File]]
```

**`index` — locates or governs the files below it, and is read before them:** [[ROUTER]], this file, `The Operator`, [[Outcached]].

If a file needs two kinds, it is two files.

## §3 Linking — every file joins the net

**Every file must contain at least one `[[wikilink]]`, and should contain several.** Links are how a file read in isolation reveals what else is relevant to it, and how the Obsidian graph stays navigable by hand.

- **Link up:** every file links to the index or registry above it. A Level 2 project file links to `Active Projects` or `Archived Projects`.
- **Link down:** every registry links to each file it lists.
- **Link across:** wherever a real relation exists — a project that depends on a decision links to `Decisions`; a preference that came out of a project links to that project.
- Do not manufacture links to satisfy the rule. A weak link is noise in the graph.
- End each file with a `## Related` section collecting its links, so they are readable without scanning the body.

**Filenames must be unique across all vault files.** Obsidian resolves `[[Name]]` by basename, not by path — two `Notes.md` in different levels break resolution. The upside: a file keeps its links when it moves between levels, so retiring a file to Outcache never breaks the net.

## §4 Naming

Topic-named, Title Case, no dates and no level prefixes in filenames — the folder and front-matter already carry the level, and the filename is the link target. `Active Projects.md`, not `L1_active_projects_2026.md`. The name should say what the file holds, since that is all a future read sees before deciding whether to open it.

## §5 Size

Files stay under ~150 lines at Level 1, ~300 at Level 2. Past that, split by sub-topic and add the new file to [[ROUTER]] or its registry. A file that outgrows the cap is almost always holding two topics, and large files defeat lazy loading — the point is to pay for what is read.

## §6 Removing things — nothing is deleted

Files are never deleted, they are retired to `Level 3 - Outcache/` — see [[Outcached]]. Outcache is a bin that does not empty: material that is out of the way but recoverable.

**Constraint: in a cloud session Claude can only *write* files on the machine — it cannot delete or move them.** A retirement is therefore two writes plus one manual step:

1. **Write the full file into `Level 3 - Outcache/` under the name `Name (outcached).md`** — the suffix matters, see below. Add a tombstone at the top, set `status: outcached`, `level: 3`, bump `updated:`.

   > **Outcached YYYY-MM-DD** — from `Level 1 - Topics/Name.md`. Reason: superseded by the file that replaces it.

2. **Overwrite the original with a one-line signpost**, so nothing reads stale content and existing `[[links]]` still land somewhere honest.

   > **Moved to Outcache YYYY-MM-DD.** Full copy at `Level 3 - Outcache/Name (outcached).md`. Safe to delete this stub.

3. Remove its row from [[ROUTER]] or its registry, and add a line for it to the contents list in [[Outcached]].

The stub is the Operator's to delete whenever they tidy. Nothing breaks if they never do.

**Why the rename:** a full copy keeping the original filename would leave two files with one name, and Obsidian resolves `[[links]]` by filename — the link would become ambiguous. The stub keeps the original name so links keep resolving; the copy takes the suffix.

**The better route when the Operator is at the keyboard:** drag the file into `Level 3 - Outcache/` in Obsidian. That is a real move — one file, original name, links auto-updated, no stub. Prefer this and skip the whole dance above.

**Outcache is not the archive.** Archived projects are still real and still tracked: they live in `Archived Projects` with their Level 2 detail file in place. Only removed and superseded material goes to Outcache.

## §7 Inbox

[[Inbox]] is a `log` in Level 1 — it holds facts, so it lives where facts live, and [[ROUTER]] points at it permanently.

**Capture:** when something worth keeping surfaces mid-task and its proper home is not obvious, append one dated entry to [[Inbox]] instead of stopping to design a place for it. Capture is cheap; deciding is expensive; a fact that costs a decision to store gets lost instead.

**Flush:** when the Inbox passes ~15 entries, or when the Operator says to file it, move each entry into its topic file under that file's own rule (§2) and delete the entry from the Inbox. The Inbox is the one file where lines are removed rather than outcached — the content is not lost, it moved into the target file.

**Conflict:** an Inbox entry is newer than the topic files by construction. On disagreement, the Inbox wins and the topic file gets corrected during the flush.

## §8 Session routine

- **Start:** read [[ROUTER]], then [[Inbox]], then only the rows the task triggers.
- **During:** capture to [[Inbox]]; write to topic files directly when the home is obvious.
- **End:** anything learned this session is captured before the session closes. An unwritten fact does not survive.

## Related

[[ROUTER]] · [[Inbox]] · [[Outcached]]
""")

T = f"{V}/Level 1 - Topics"
wr(f"{T}/Identity.md", fm("state", 1, "core") + """
# Identity

Who the Operator is. Standing facts only — role, situation, context that stays true across sessions. Not preferences (those are [[Preferences]]), not events (those are [[Decisions]]).

`state` file: overwrite lines in place, do not append corrections. See `PROTOCOL` §2.

A fresh vault starts with the fields below unfilled. Fill them by asking the Operator, a few questions at a time; never guess.

## Core

- Name: _(not yet known)_ — goes by: _(not yet known)_
- Timezone: _(not yet known)_
- Languages: _(not yet known)_

## Work and study

_(not yet known — what the Operator does: job, school, field, level of experience)_

## Related

[[ROUTER]] · [[Preferences]] · [[Decisions]]
""")
wr(f"{T}/Preferences.md", fm("state", 1, "core") + """
# Preferences

How the Operator wants work done: tone, format, tools, standing dos and don'ts. Read before producing any deliverable or drafting in their voice.

`state` file: a changed preference replaces the old line — it is not appended below it. See `PROTOCOL` §2.

## Explaining things

_(not yet known — how to pitch an explanation)_

## Working style

_(not yet known — length, tone, honesty, format)_

## Related

[[ROUTER]] · [[Identity]]
""")
wr(f"{T}/Active Projects.md", fm("state", 1, "registry") + """
# Active Projects

Registry of live projects — both `active` and `paused`. One row each: name, status, one line of description, link to the Level 2 detail file. Detail does not live here — it lives in the linked file.

A project that goes quiet stays on this list, marked `paused` — it is still live. A row leaves for [[Archived Projects]] only when the project is finished, dropped or shelved for good. Either way, set `status:` in its Level 2 file; the Level 2 file itself never moves. See `PROTOCOL` §1.

| Project | Status | What it is | Detail |
|---|---|---|---|
| _(empty)_ | | | |

## Related

[[ROUTER]] · [[Archived Projects]]
""")
wr(f"{T}/Archived Projects.md", fm("state", 1, "registry") + """
# Archived Projects

Registry of projects that are real and still exist, but are done with — finished, dropped, or shelved for good. They are not deleted and do not belong in Outcache.

**Paused projects do not come here.** A pause is not an exit: those keep their row in [[Active Projects]], marked paused. Only `archived` lands here, and it arrives from [[Active Projects]]. Level 2 detail files stay in place and stay linked. See `PROTOCOL` §1.

| Project | What it is | Why it was archived | Since | Detail |
|---|---|---|---|---|
| _(empty)_ | | | | |

## Related

[[ROUTER]] · [[Active Projects]]
""")
wr(f"{T}/Decisions.md", fm("log", 1, "reasoning") + """
# Decisions

Log of decisions that carry weight, and the reasoning behind each. Newest first, append-only. Routine calls nothing depends on do not get an entry. A decision that no longer holds gets a new entry that supersedes it — and the superseded entry may then be folded into that one. Never rewrite an entry in a way that drops the *why*. See `PROTOCOL` §2.

Read this when a choice looks already-made, or before re-opening something that was settled.

---

## Related

[[ROUTER]] · [[Active Projects]]
""")
wr(f"{T}/Inbox.md", fm("log", 1, "capture") + """
# Inbox

Fast capture for facts whose proper home is not obvious yet. Newest first. Read at the start of every session that touches memory — entries here are newer than the topic files and win on conflict.

**Flush** at ~15 entries or on request: move each entry into its topic file under that file's own rule, then delete the entry from here. This is the only file where lines are removed rather than outcached. See [[PROTOCOL]] §7.

---

## Related

[[ROUTER]] · [[PROTOCOL]] · [[Decisions]]
""")
wr(f"{V}/Level 2 - Projects/.gitkeep", "")
wr(f"{V}/Level 3 - Outcache/Outcached.md", fm("index", 3, "bin") + """
# About Outcache

This level is a bin that does not empty. Material lands here when it is removed from Levels 1 or 2 — superseded notes, replaced versions, backups, anything not worth keeping in the way but not worth losing either.

Nothing routes here. `ROUTER` carries no rows for its contents; it is browsed by hand when something old is being dug up.

**Not the archive.** Archived projects are still real and still tracked — they live in `Archived Projects` with their Level 2 detail files in place. Only removed and superseded material comes here.

Each file arriving carries a tombstone line at the top: date, the level it came from, and why. See [[PROTOCOL]] §6. Because Obsidian resolves `[[links]]` by filename rather than path, a file keeps its whole net of links after the move.

## Contents

_(empty)_

## Related

[[PROTOCOL]]
""")

I2 = """Use the Obsidian Palace folder as memory. The Operator defines the levels.

Session start: read `Level 0 - Router/ROUTER.md`, then `Level 1 - Topics/Inbox.md`. Then open only the rows whose trigger matches the task.
Read `Level 0 - Router/PROTOCOL.md` before any write to the vault.

The Operator is [user]."""

wr(f"{OUT}/Obsidian-Palace-2/README.md", f"""
# Obsidian Palace 2

A memory vault for Claude, made by **@whysamik** (Instagram) · **@whysamik_** (Discord). This is version 2: version 1.0's levels and router, plus the write rules. Version 3 adds the recall gate, the Workbench and the Idea Shelf. An independent project, not affiliated with Anthropic or Obsidian.

**This is a reconstruction.** Version 2 was never saved on its own, and the chat it was built in is gone. It was rebuilt on {D} from the maker's backup of 7 October 2026: that backup's own wording of the eight original rules, in their first flat order (§1 to §8), with every later amendment its Changelog records taken out. It is close to what version 2 was, not a record of it.

This copy is empty. Wherever a file means you, it says `[user]`.

---

## What's in the zip

```
README.md                  ← this file (not part of the vault)
LICENSE                    ← MIT licence
Obsidian Palace/           ← the vault: put this folder on your computer
├── The Operator.md        ← what the four levels mean
├── Level 0 - Router/      ← ROUTER (the map) and PROTOCOL (the write rules)
├── Level 1 - Topics/      ← identity, preferences, registries, decisions, inbox (blank)
├── Level 2 - Projects/    ← one file per project (empty)
└── Level 3 - Outcache/    ← retired material (index only)
```

## Install

1. **Unzip** and put the `Obsidian Palace` folder somewhere permanent. Keep its name: the instructions name it.
2. **Open it in Obsidian** if you like (*Open folder as vault*); it is optional.
3. **Create a Project in Claude** and paste the instructions below into its instructions, with your name in place of `[user]`.
4. **Connect the folder** in a chat inside that project, in the Claude desktop app.
5. **Run the first session** with the prompt further down.

## The instructions (paste into the Project)

```
{I2}
```

## First session

```
This is a fresh Obsidian Palace 2 vault. Read ROUTER, the Inbox and PROTOCOL first. Then interview me, a few questions at a time, to fill Identity and Preferences, and register any projects I mention. Write to the vault as we go.
```

## How it works

**Four levels.** Level 0 holds the router and the write rules, Level 1 the topics, Level 2 one file per project, Level 3 the Outcache. Claude reads the router, then opens only the files whose *Open when* trigger fits the task.

**Header blocks.** Every file starts with a block naming its kind, level, dates and tags.

**Two kinds of file.** `state` describes how things are now and is overwritten in place. `log` records what happened and only grows, newest first. Decisions and the Inbox are logs.

**Every file is linked**, and ends with a *Related* section.

**Nothing is deleted.** Retired material goes to Level 3 - Outcache with a tombstone.

**Inbox.** A fact whose home is unclear is dropped in the Inbox, and filed when it passes about 15 entries.

## Credit and licence

{CREDIT}
""")
shutil.copy(LICENSE, f"{OUT}/Obsidian-Palace-2/LICENSE")
with open(f"{OUT}/Obsidian-Palace-2/.gitignore", "w", newline="\n") as f:
    f.write("# your own Obsidian settings, if you open this folder as a vault\n.obsidian/\n")
with open(f"{OUT}/Obsidian-Palace-1.0/.gitignore", "w", newline="\n") as f:
    f.write("# your own Obsidian settings, if you open this folder as a vault\n.obsidian/\n")
print("built")
