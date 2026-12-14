"""Read a local usage snapshot and recommend where to run one queued task."""

import argparse
import json
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path


WEEK = timedelta(days=7)
FINAL_DAY = timedelta(days=1)
WEEKLY_PACE = 85
FINAL_TARGET = 99
SHORT_LIMIT = 100


@dataclass(frozen=True)
class Window:
    reset: datetime
    used: float
    duration: timedelta

    def elapsed_fraction(self, as_of):
        remaining = self.reset - as_of
        if timedelta(0) < remaining < self.duration:
            return (self.duration - remaining) / self.duration
        return None


@dataclass(frozen=True)
class Account:
    id: str
    app: str
    weekly: Window
    short: Window | str | None
    cost_rank: int
    model_rank: int


@dataclass(frozen=True)
class Status:
    account: Account
    weekly_summary: str
    short_summary: str
    room: float
    reasons: tuple[str, ...]


def utc_timestamp(value):
    stamp = datetime.fromisoformat(value)
    if stamp.utcoffset() is None:
        raise ValueError("timestamps need a UTC offset or Z")
    return stamp.astimezone(timezone.utc)


def display_timestamp(stamp):
    return stamp.isoformat().replace("+00:00", "Z")


def percentage(value):
    if type(value) not in (int, float) or not 0 <= value <= 100:
        raise ValueError("used percentages must be numbers between 0 and 100")
    return value


def load_accounts(path):
    ledger = json.loads(path.read_text(encoding="utf-8-sig"))
    as_of = utc_timestamp(ledger["as_of"])
    accounts = {}
    for entry in ledger["accounts"]:
        account_id = entry["id"]
        app = entry["app"]
        if not isinstance(account_id, str) or not account_id.strip() or account_id in accounts:
            raise ValueError("account IDs must be nonempty and unique")
        if not isinstance(app, str) or not app.strip():
            raise ValueError(f"{account_id}: app must be a nonempty name")
        cost_rank, model_rank = entry["cost_rank"], entry["model_rank"]
        if any(type(rank) is not int or rank < 1 for rank in (cost_rank, model_rank)):
            raise ValueError(f"{account_id}: ranks must be positive integers")
        weekly = Window(utc_timestamp(entry["weekly_reset"]), percentage(entry["weekly_used_pct"]), WEEK)
        short = entry["short_window"]
        if short is not None and short != "unknown":
            hours = short["hours"]
            if type(hours) not in (int, float) or not 0 < hours < 168:
                raise ValueError(f"{account_id}: short-window hours must be between 0 and 168")
            short = Window(utc_timestamp(short["reset"]), percentage(short["used_pct"]), timedelta(hours=hours))
        accounts[account_id] = Account(account_id, app, weekly, short, cost_rank, model_rank)
    if not accounts:
        raise ValueError("add at least one account")
    return as_of, accounts


def assess(account, as_of):
    weekly = account.weekly
    fraction = weekly.elapsed_fraction(as_of)
    weekly_room = 0.0
    reasons = []
    if fraction is None:
        weekly_summary = f"{weekly.used:g}% used | projection unavailable"
        reasons.append("refresh weekly window")
    else:
        projected = weekly.used / fraction
        final_day = weekly.reset - as_of <= FINAL_DAY
        line = f"{FINAL_TARGET}% used target" if final_day else f"{WEEKLY_PACE}% projection line"
        allowed_now = FINAL_TARGET if final_day else WEEKLY_PACE * fraction
        weekly_room = allowed_now - weekly.used
        weekly_summary = f"{weekly.used:g}% used | {projected:.1f}% projected | {line}"
        if weekly_room <= 0:
            reasons.append(f"at or above the weekly {line}")

    short = account.short
    short_summary = "no applicable limit"
    if short == "unknown":
        short_summary = "usage unknown"
        reasons.append("refresh short window")
    elif isinstance(short, Window):
        fraction = short.elapsed_fraction(as_of)
        if fraction is None:
            short_summary = f"{short.used:g}% used | projection unavailable"
            reasons.append("refresh short window")
        else:
            projected = short.used / fraction
            short_summary = f"{short.used:g}% used | {projected:.1f}% projected"
            if short.used >= SHORT_LIMIT or projected > SHORT_LIMIT:
                reasons.append("short window exceeds its pace line or is full")

    return Status(account, weekly_summary, short_summary, max(0.0, weekly_room), tuple(reasons))


def recommend(statuses, source_id, work):
    source = statuses[source_id]
    candidates = [status for status in statuses.values() if not status.reasons]
    if work == "critical":
        strongest = max(status.account.model_rank for status in statuses.values())
        candidates = [status for status in candidates if status.account.model_rank == strongest]
    if work != "bulk" and source in candidates:
        return f"KEEP {source_id} ({work}) | within the applicable lines"
    if not candidates:
        detail = "strongest-model account" if work == "critical" else "account"
        return f"WAIT {source_id} ({work}) | no eligible {detail} has room"

    def priority(status):
        cost = status.account.cost_rank if work == "bulk" else 0
        return cost, -status.room, status.account.weekly.reset, status.account.id

    destination = min(candidates, key=priority)
    reason = f"{destination.room:.1f} percentage points of weekly room"
    if work == "bulk":
        reason = f"cheapest eligible tier, {reason}"
    if destination is source:
        return f"KEEP {source_id} ({work}) | {reason}"
    return f"HANDOFF {source_id} -> {destination.account.id} ({work}) | {reason}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--accounts", type=Path, default=Path(__file__).with_name("ACCOUNTS.json"))
    parser.add_argument("--from", dest="source", required=True, help="account ID holding the queued item")
    parser.add_argument("--work", choices=("standard", "bulk", "critical"), default="standard")
    args = parser.parse_args()
    try:
        as_of, accounts = load_accounts(args.accounts)
    except (OSError, ValueError, TypeError, KeyError) as error:
        parser.error(f"invalid account ledger: {error}")
    if args.source not in accounts:
        parser.error(f"unknown source account: {args.source}")

    statuses = {account.id: assess(account, as_of) for account in accounts.values()}
    print(f"Usage snapshot {display_timestamp(as_of)}")
    for status in statuses.values():
        account = status.account
        decision = "; ".join(status.reasons) or f"ready, {status.room:.1f} points of weekly room"
        print(f"{account.id} ({account.app}) | resets {display_timestamp(account.weekly.reset)}")
        print(f"  Weekly: {status.weekly_summary}\n  Short:  {status.short_summary}\n  {decision}")
    print(f"\n{recommend(statuses, args.source, args.work)}")


if __name__ == "__main__":
    main()
