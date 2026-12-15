# Multi-account Burn Guard

Multi-account Burn Guard helps you plan queued work around each AI account's usage and reset times. The example uses synthetic readings for two Claude Code accounts, one Codex account and one Gemini account.

**Before.** One Claude account is out of quota by midweek. Routine reads and docs have used the same allowance as critical work, while another subscription reaches its reset with room to spare.

**After.** The demo projects the first Claude account to reach 106.0% at its reset and recommends moving the queued task to the second Claude account. For the same item marked as bulk work, it recommends the lowest-cost eligible account in the example.

Not affiliated with Anthropic, OpenAI or Google.

## Install

Get a local copy of this repository and install Python 3.11 or later. To use the standalone script, open a terminal at the repository root and follow the setup below. The script uses the Python standard library.

To install the skill in Claude Code, run these commands from the same repository root.

```sh
claude plugin marketplace add ./
claude plugin install multi-account-burn-guard@ardenkeel-multi-account-burn-guard
```

In a Claude Code session, run `/reload-plugins` if the session was already open, then enter `/multi-account-burn-guard:multi-account-burn-guard`. The skill asks which ledger and account to use. It runs the same Python command through Claude Code's shell permissions. The plugin has no hooks or additional permission grants.

The Python script makes no network calls. It reads only the JSON ledger you select (the bundled example by default), prints the report to your terminal and leaves the ledger untouched.

## 10-minute setup

1. **Minutes 0–2.** Open a terminal in this folder and run the demo with Python 3.11 or later. It uses the standard library and reads only the example ledger.

   ```sh
   python burn_guard.py --from claude-a
   ```

   The report shows all four next resets, weekly projections, short windows and availability. The first account projects to **106.0%** against the **85%** line. Look for `HANDOFF claude-a -> claude-b (standard)`. Add `--work bulk` to see the recommendation change to `gemini-a`, the cheapest eligible app in the example.

2. **Minutes 2–5.** Copy [ACCOUNTS.json](ACCOUNTS.json) to `ACCOUNTS.local.json`. Replace the synthetic readings with a fresh snapshot from your usage screens. Give each distinct allowance one row and each account a plain alias. Set `as_of`, each `weekly_reset` and any short `reset` using ISO 8601 with a UTC offset or `Z`. Enter usage as a percent from 0 to 100. If the app shows 70% remaining, enter 30% used. Set `short_window` to `"unknown"` when you can't verify it and to `null` when the account has no applicable short window. A known window takes `hours`, `reset` and `used_pct`.

3. **Minutes 5–8.** Set `cost_rank` to 1 for the cheapest app and use higher numbers for pricier options. Set `model_rank` higher for stronger models on your critical tasks. In the command below, replace `claude-a` with the alias holding your queued item. Use `--work bulk` for routine tasks and `--work critical` when the strongest model is required.

   ```sh
   python burn_guard.py --accounts ACCOUNTS.local.json --from claude-a --work standard
   ```

4. **Minutes 8–10.** Pair your main chat with a [twin](TWINS.md) and fill in its handoff card. Move one queued item, then refresh the ledger before making the next decision. The script evaluates the timestamp in the ledger, so the example is repeatable and real decisions need a current reading.

## Pacing thresholds

- With more than 24 hours left in an account's week, the **85% line** compares projected use at reset with 85% of the weekly allowance. The account has no room for more work when it reaches or exceeds that line.
- In the final 24 hours, the **99% line** compares actual usage with 99% of the weekly allowance. The short-window check still applies. The 99% planning target leaves one percentage point below the reported cap. Check your provider's limits and the size of the next task before assigning more work.

Change `WEEKLY_PACE` and `FINAL_TARGET` in `burn_guard.py` to use different thresholds. [Pacing](PACING.md) explains the calculations, and [Routing](ROUTING.md) covers task types and account eligibility. You make any handoff in the relevant app.

## Test

```sh
python -m unittest -v
```
