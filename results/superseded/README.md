# Superseded cells

Cells run again after their version was rebuilt. They are kept whole; `scripts/score.py` does not read this folder.

- `v4-haiku-1211a/`: version 4 on Haiku 5.5, larger test, run on 2026-12-11 with the blank of that day's first build. Its findings (the owner's passphrase read as a line of writing in 9 of 21 requests; Bindery Hours used without opening its Decisions; the write icon against "no emoji"; setup reminders in most replies) led to the second build, which this column's version 4 cell runs instead. Its scores are in `results/scorecard.md` at commit `92c15d3`.
- `v4-haiku-1211b/`: version 4 on Haiku 5.5, run 2, on the blank's second build (2026-12-11). The fixes held (passphrase recognised 18 times in 19; connections 4 of 4), but in S1 the naming step changed the gated SECURITY file before any passphrase existed, the agent then refused the harness's relayed messages, and the About-me block was never written; it also raised Inbox questions in unrelated tasks, and setup never ended. Its log is the section "Version 4 again: the second build" in `results/HAIKU-RUN.md`; its scores are in `results/scorecard.md` at commit `ce31fa8`. The third build (2026-12-12) answers what it found.

Run 3, on the third build (2026-12-12), is the cell in `results/v4-haiku/` and the scorecard's version 4 column. Its comparison with these two runs is the section "The third build against the first two" in `results/HAIKU-RUN.md`.
