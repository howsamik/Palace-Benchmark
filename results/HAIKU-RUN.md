# The automated Haiku column: run log

The four Haiku 5.5 cells (`v1.0-haiku`, `v2-haiku`, `v3-haiku`, `v4-haiku`), run in lockstep from a Claude Code cloud session as `RUNNER.md` says. Updated and pushed after every step.

## Before the first chat (2026-12-07)

- **Context check:** one agent (Haiku 5.5) given only RUNNER.md's question answered `none`. The session is outside any Claude project; no vault folder of the Operator is connected; no device tools are used.
- **Guard snapshot** (runbook, "Once" step 4): not taken. This session has no access to the Operator's computer or live vault, and was told never to use device tools, so no agent can reach the live vault either.
- **Setup:** `python3 scripts/setup_bench.py haiku`, bench folder `/mnt/user-data/outputs/bench` (the scripts' default, so `BENCH` needs no export).
- **Baseline:** `results/baseline-haiku.json`.
- **Blind labels:** the key from letter to cell is in `$BENCH/labels.json` only, as RUNNER.md says.
- Chat agents: `general-purpose`, model `haiku`, effort `high`, foreground. Follow-up turns go by `SendMessage` with `scripts/run.py next`.

## Steps done

| Step | Chat | Notes |
|---|---|---|
| 0 | baseline | done |
| 1 | B0-blank | done, on the throwaway copies (discarded) |

## Where to carry on

Next: step 2, S1.

The vaults live outside the repository, in `$BENCH/cells/`. If this session is gone, they are lost with it. A later session then starts again from `python3 scripts/setup_bench.py haiku`. That script keeps a cell whose `results/<cell>/chats/` already has chats and does not unzip it again. Restore those vaults from the newest `results/<cell>/vault-*.zip` snapshot in this repository, if there is one, before going on.
