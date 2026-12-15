---
name: multi-account-burn-guard
description: Project AI subscription usage at each account's reset and recommend where to run one queued task from a local usage ledger.
disable-model-invocation: true
---

# Multi-account Burn Guard

1. Ask for the local JSON ledger path, the source account alias and the work type if any are missing. Use `standard` by default. Use `bulk` to favor the lowest configured cost and `critical` to require the highest configured model rank.
2. Ask the operator to refresh stale usage readings and reset times from their provider screens. For ledger fields, refer to `${CLAUDE_PLUGIN_ROOT}/ACCOUNTS.json` and the setup in `${CLAUDE_PLUGIN_ROOT}/README.md`.
3. Run the bundled script with Python 3.11 or later, using the shell's normal permissions. In the command below, replace the ledger path and source alias and set the chosen work type.

   ```sh
   python "${CLAUDE_PLUGIN_ROOT}/burn_guard.py" --accounts "path/to/ACCOUNTS.local.json" --from "account-alias" --work standard
   ```

   For the synthetic demo, omit `--accounts` and use `--from claude-a`. The script reads the chosen ledger and prints its report locally.

4. Report the script's `KEEP`, `HANDOFF`, or `WAIT` recommendation and the usage or reset details that explain it. For a handoff, offer the template in `${CLAUDE_PLUGIN_ROOT}/TWINS.md` so the operator can move the task themselves. For stale or unknown readings, ask the operator to refresh the ledger before running again.
