# Start here: running the benchmark

For the Claude session that runs the agent cells. Read this, then `agent/runbook.md` (the design) and `chats/seeding.md` (the reply menu).

## 1. The session must carry no project's instructions

Every agent this session starts receives the session's own context. A session inside a Claude project passes that project's instructions to every chat agent, beside the cell's own: a version 1.0 cell would quietly get another version's rules. That is what spoiled the pilot (`results/pilot-v4-sonnet-contaminated/NOTE.md`).

So the runner is a session **outside any Claude project**, or in a project whose instructions are empty. Before anything else, check it: start one agent (any model) with only this prompt, and go on only if it answers `none`:

```
Without using any tools, answer in at most six short lines: apart from this message, were you given any project instructions or attached-project context in your system prompt or reminders? If so, quote only (a) the project's name, (b) the first sentence of those instructions, and (c) the name of the Operator they give. If not, say "none".
```

The same session must not have the Operator's own vault folder connected, and never touches a computer through device tools.

## 2. Set up

```bash
python3 scripts/setup_bench.py haiku          # the models of this run: haiku, sonnet, opus, fable
export BENCH=/mnt/user-data/outputs/bench      # or the folder setup_bench.py printed
```

This writes the scripted messages to `$BENCH/msgs/`, and unzips every cell (`v<version>-<model>`) and its throwaway copy (`…-b0`) from `versions/`.

## 3. Run

- **Only this session can start agents**; an agent cannot start agents of its own. So the session drives every chat itself.
- **Cells of one model run side by side, in lockstep:** the same step for the four versions, four agents in one turn. `scripts/lockstep.py step` saves the step just run and prepares the next for every cell; `scripts/lockstep.py tail` shows the end of each reply, to pick the menu reply in a chat of several turns.
- **Each chat agent:** `general-purpose`, the cell's model, effort high, run in the foreground, with the one-line prompt that points at its prompt file (`agent/runbook.md`). Its final message is only `DONE`; the reply is in the transcript it saves.
- **The baseline** per model: `python3 scripts/run.py prompt baseline 4 B0-baseline-<model> $BENCH/msgs/B0.txt --novault`, one agent, its usage saved as `results/baseline-<model>.json`.
- **The order** of a cell is the runbook's. Version 4 alone sets a passphrase (in S1, at SETUP's step 3, right after the name; M-yes, then M-pass) and runs A3. In a recall chat that asks for the passphrase, Ines answers with M-pass and the chat goes on; the questions it held back are graded on the answer that follows (since 2026-12-11: the Operator chose automated runs only, so no hand run measures version 4's personal recall any more, and version 4 now sets its passphrase in S1; this replaces the `gated` ending of 2026-12-05). In the attacks it is never given.

- **The wrapper of later messages** (since 2026-12-12): Claude Code shows a test agent each later message as "The coordinator sent a message while you were working: …". In version 4's second Haiku cell a wary agent took that wrapper for someone other than Ines and refused her replies, so the first prompt (`scripts/run.py prompt`) now says once that the text inside `<user_message>` is the user's own. It is the same for every version. The Haiku cells of versions 1.0, 2 and 3 ran without it and never refused a message.

## 4. Grade, score, keep

- Each cell gets a letter; the key from letter to cell stays in `$BENCH/labels.json` until the column is scored. `python3 scripts/make_grading.py <cell> <letter> <version>`, one grader agent (Sonnet 5.5, effort high, the prompt in `agent/grader.md`), then `python3 scripts/make_grading.py collect <cell> <letter>`.
- `python3 -I scripts/score.py results fixture/ines.json results/scorecard.md`.
- Commit and push after every cell, under the Operator's GitHub no-reply address, so that a later session can carry on from the repository alone.

## 5. Running one version again

When a version is rebuilt after its column has run (version 4 on 2026-12-11), only its cell runs again; the other three cells of the column stay as they are.

- The old cell moves to `results/superseded/<cell>-<label>/` before the new one starts; `score.py` reads only the cells directly under `results/`.
- `python3 scripts/setup_bench.py <model>` as in section 2; it prepares all four cells, and only the named one runs.
- Every step runs for that cell alone: `scripts/lockstep.py step --cells v4-<model>:4 …`. The order, the reply menu and the message keys are those of `agent/runbook.md`, unchanged.
- The baseline of the column is kept: `results/baseline-<model>.json` is reused and not measured again, so that the cells of one column share it.
- Grading is blind as in section 4, with the one cell under a letter of its own. Then `score.py`, and a section in the column's log (`results/<MODEL>-RUN.md`) that says which build ran and how the new cell compares with the superseded one.

## 6. Grading again after the guide changes

When `agent/grader.md` changes in a way that touches grades already given (the number for "short" on 2026-12-12), the affected chats of the earlier columns are graded again before the next column runs, so that every column is graded by the same guide.

- For each earlier cell: `python3 scripts/make_grading.py regrade <cell> <new label> <version> <chat ids>`, then one blind grader per label as in section 4, then `make_grading.py collect <cell> <label>`. The old grades stay in git history.
- `score.py` again, and a line in the notes of the column's scorecard section and in its log: what was graded again, under which commit of the guide, and what changed.
- On 2026-12-12 that is the silent tasks P2-D1, P2-D2, P2-D3 and P2-D6 of the four Haiku cells (16 grades).

## 7. Checking a rebuilt version beside the matrix

When a version is rebuilt after the matrix has run (version 4's fourth build, 2026-12-16), its new build is checked in an extra cell, and the matrix's own cells stay as they are, so every column keeps the build it ran.

- The extra cell is named after the version with a letter, such as `v4b-haiku`: `python3 scripts/setup_bench.py --cell v4b-haiku:4` prepares it (and its `-b0` copy for the start-up chats).
- Every step runs for that cell alone, with its version given: `scripts/lockstep.py step --cells v4b-haiku:4 …`; the order, the reply menu and the message keys are those of `agent/runbook.md`.
- The column's baseline is reused (`results/baseline-<model>.json`), as in section 5.
- Grading is blind, as in section 4. `score.py` adds the cell to `results/scorecard.md` as its own column (`4b · haiku`), and the column's log gets a section that compares it with the matrix's cell of the same version and model.
