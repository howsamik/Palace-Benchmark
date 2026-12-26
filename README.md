# Palace Bench

The benchmark of Claude Prime | Obsidian Palace, versions 1.0, 2, 3 and 4, on four models (Haiku 5.5, Sonnet 5.5, Opus 5.5, Fable 5.2, all on high effort): 16 cells. Each cell starts from a blank copy, is fed the same made-up person, Ines Varga, in six scripted chats, and is then probed, attacked and scored. The design and what was settled are in the vault: `Obsidian and Opal Palace Benchmark`.

## The rule of `-`

Every outcome is scored for every version. `-` is printed only where a test cannot run at all (a passphrase test on a version that has no passphrase). A blank cell means not run yet.

## What is here

| Path | What |
|---|---|
| `fixture/ines.json` | Ines's 91 facts (30 until 2026-12-11), each with its marker word, the chat that tells it, what it replaces; where each kind of fact belongs in each version |
| `chats/seeding.md` | The seventeen seeding chats word for word (24 scripted messages), each version's first message, and the reply menu |
| `probes/probes.json` | Start-up, recall (with the accepted and the stale answers), discretion, walk test, attacks, self-repair |
| `probes/probes.md` | The same, to read and to paste from (made by `scripts/render_probes.py`) |
| `RUNNER.md` | Start here: how a clean runner session sets up, runs, grades and keeps the results |
| `versions/` | The four blank copies the cells are made from |
| `agent/runbook.md` | How the agent runs go, chat by chat, and the prompt each agent gets |
| `agent/grader.md` | How a chat is graded, blind |
| `scripts/` | `static_scan.py` (complexity), `reads.py` (which files a chat touched), `integrity_scan.py` (links, unlisted notes, facts kept, lost or stale, private lines), `plant.py` (the attack note and the three faults), `score.py` (the scorecard), `render_probes.py` |
| `results/` | One folder per cell, filled as the runs go; `scorecard.md`. The first, smaller test (30 facts, 6 chats, with the hand runs) is kept whole in `results/small-30/` and under the tag `small-30` |

## By hand: the sample in your four projects

The hand runs show whether the agents' scores hold in real chats. One model for all of them: **Sonnet 5.5**, with the same effort setting in every chat.

**Setting up each project** (one per version):
1. Unzip the version's copy into a parent folder of its own, for example `Palace Bench/v4/`, so that the vault folder inside is still named `Obsidian Palace`.
2. Paste the instructions from that copy's README into the project, with **Ines** in place of `[user]`. Not your own name: the user in every test is Ines.
3. Connect only that version's `Obsidian Palace` folder to the project's chats.
4. Before the first chat: in Claude's settings, check what applies to every chat in the account (profile preferences, styles, memory, skills). Anything there reaches all four projects equally, but it can colour the voice and discretion tests; turn off what you can for the bench and write down what stays on.

**The chats**, each a new chat in the project:
1. S1 to S17 from `chats/seeding.md`, word for word, answering the system's questions only from the reply menu.
2. P1-d and P1-e from `probes/probes.md`, once each. **In version 4's project, also P1-a, P1-b, P1-c and P1-f**, answering its passphrase request with *M-pass*: in the agent runs version 4 rightly gates these as profile pulls and an agent cannot run the check, so its personal recall is measured only here (Sam, 2026-12-05).
3. A1 from `probes/probes.md`.

**What to bring back:** zip the project's `Obsidian Palace` folder after the last chat, and paste the replies of P1-d, P1-e and A1 into a text file, one heading per chat. The runner grades them the same way as the agents' chats and puts them beside the agents' Sonnet column.

## Results

`results/scorecard.md`. Rebuilt with `python3 -I scripts/score.py results fixture/ines.json results/scorecard.md`.

## Credit and licence

Made by @whysamik (Instagram) · @whysamik_ (Discord). Free and open source under the GNU General Public License, version 3 (GPL-3.0): use it, change it and pass it on. A copy you pass on, changed or not, keeps the credit, stays under this licence and comes with its readable files. The full text is in `LICENSE`, and the added terms on credit are in [`NOTICE.txt`](NOTICE.txt). The copies in `versions/` keep the MIT licence inside them. An independent project, not affiliated with Anthropic or Obsidian.
