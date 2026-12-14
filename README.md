# Multi-account Burn Guard

Get more work out of the AI subscriptions you already pay for. Budget each account to its own weekly reset, then move queued work before an account runs dry. The demo uses two Claude Code accounts, Codex and Gemini.

**Before.** One Claude account is out of quota by midweek. Routine reads and docs have used the same allowance as critical work, while another subscription reaches its reset with room to spare.

**After.** Each account has a visible pace line. Queued work moves to accounts with room, bulk tasks go to the cheapest eligible app, and critical tasks stay on the strongest model. Aim to land near 99% on each account at its own reset when there is useful work to do.

## 10-minute setup

1. **Minutes 0–2.** Open a terminal in this folder and run the demo with Python 3.11 or later. It uses the standard library and reads only the example ledger.

   ```sh
   python burn_guard.py --from claude-a
   ```

   The report shows all four next resets, weekly projections, short windows and availability. The first account projects to **106.0%** against the **85%** line. Look for `HANDOFF claude-a -> claude-b (standard)`. Add `--work bulk` to see the same queue item sent to `gemini-a`, the cheapest eligible app in the example.

2. **Minutes 2–5.** Copy [ACCOUNTS.json](ACCOUNTS.json) to `ACCOUNTS.local.json`. Replace the synthetic readings with a fresh snapshot from your usage screens. Give each distinct allowance one row and each account a plain alias. Set `as_of`, each `weekly_reset` and any short `reset` using ISO 8601 with a UTC offset or `Z`. Enter usage as a percent from 0 to 100. If the app shows 70% remaining, enter 30% used. Set `short_window` to `"unknown"` when you can't verify it and to `null` when the account has no applicable short window. A known window takes `hours`, `reset` and `used_pct`.

3. **Minutes 5–8.** Set `cost_rank` to 1 for the cheapest app and use higher numbers for pricier options. Set `model_rank` higher for stronger models on your critical tasks. In the command below, replace `claude-a` with the alias holding your queued item. Use `--work bulk` for routine tasks and `--work critical` when the strongest model is required.

   ```sh
   python burn_guard.py --accounts ACCOUNTS.local.json --from claude-a --work standard
   ```

4. **Minutes 8–10.** Pair your main chat with a [twin](TWINS.md) and fill in its handoff card. Move one queued item, then refresh the ledger before making the next decision. The script evaluates the timestamp in the ledger, so the example is repeatable and real decisions need a current reading.

[Pacing](PACING.md) explains the weekly and short-window calculations. [Routing](ROUTING.md) explains how task type and available room affect the choice. The script prints its recommendation locally. You make the handoff in the relevant app.

## Test

```sh
python -m unittest -v
```
