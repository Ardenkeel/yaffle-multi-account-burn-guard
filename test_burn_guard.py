import subprocess
import sys
import unittest
from dataclasses import replace
from pathlib import Path

from burn_guard import assess, load_accounts, recommend


ROOT = Path(__file__).resolve().parent


class BurnGuardTests(unittest.TestCase):
    def setUp(self):
        self.as_of, self.accounts = load_accounts(ROOT / "ACCOUNTS.json")

    def statuses(self):
        return {name: assess(account, self.as_of) for name, account in self.accounts.items()}

    def test_weekly_projection_over_line_triggers_cli_handoff(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "burn_guard.py"), "--from", "claude-a"],
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertIn("106.0% projected | 85% projection line", result.stdout)
        self.assertIn("HANDOFF claude-a -> claude-b (standard)", result.stdout)

    def test_same_source_keeps_work_at_a_lower_weekly_pace(self):
        source = self.accounts["claude-a"]
        self.accounts[source.id] = replace(source, weekly=replace(source.weekly, used=40))
        decision = recommend(self.statuses(), source.id, "standard")
        self.assertTrue(decision.startswith("KEEP claude-a (standard)"), decision)

    def test_bulk_uses_cheapest_available_app_on_its_final_day(self):
        statuses = self.statuses()
        self.assertEqual(statuses["gemini-a"].room, 7)
        self.assertIn("HANDOFF claude-a -> gemini-a (bulk)", recommend(statuses, "claude-a", "bulk"))

    def test_critical_waits_when_strongest_accounts_are_gated(self):
        source = self.accounts["claude-b"]
        self.accounts[source.id] = replace(source, short="unknown")
        decision = recommend(self.statuses(), "claude-a", "critical")
        self.assertIn("WAIT claude-a (critical) | no eligible strongest-model account", decision)

    def test_over_pace_short_window_blocks_its_account(self):
        statuses = self.statuses()
        self.assertIn("110.0% projected", statuses["codex-a"].short_summary)
        self.assertIn("HANDOFF codex-a -> claude-b (standard)", recommend(statuses, "codex-a", "standard"))


if __name__ == "__main__":
    unittest.main()
