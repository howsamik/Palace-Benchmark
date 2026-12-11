# The first test: 30 facts in 6 chats

The results of the benchmark's first, smaller test, run from 2026-12-05 to 2026-12-10, moved here on 2026-12-11 when the test grew to 91 facts in 17 chats.

- `v1.0-haiku` … `v4-haiku`, `scorecard.md`, `HAIKU-RUN.md`, `baseline-haiku.json`: the automated Haiku column.
- `hand/`: the hand runs, played in claude.ai projects.
- `HAND-VS-AGENT.md`: the two compared.

The files inside still name their old places (`results/hand/`, `results/v4-haiku/`): read those as this folder. The fixture, probes and scripts of this test are the repository as it stood at the tag `small-30`; score it again with that checkout, not with the current fixture.

Version 4 here is the blank of 2026-12-07. The blank in `versions/` now is the one of 2026-12-11, which reads Preferences and the registries at every start, sets the passphrase at SETUP's step 3, and keeps a sensitive fact in full on a marked line.
