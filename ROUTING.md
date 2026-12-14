# Routing

Run the guard for one queued item. Start with accounts that can do the work. Room is measured in percentage points of each account's own allowance, so confirm that the batch fits the destination's quota and tools before moving it.

| Work | Decision |
| --- | --- |
| Standard | Keep it on the current account if both window checks pass and there is weekly room. Otherwise use the eligible account with the most room. |
| Bulk | Try the cheapest eligible app first for reads, surveys, documentation, QA fan-out and routine research. Within that cost tier, pick the account with the most room. Set `cost_rank` from cheapest (1) upward based on your own plans. |
| Critical | Keep it on the strongest configured model. An account that uses the same strongest model can take the handoff if it has room. If every strongest-model account is gated, defer the item until one is ready. Set `model_rank` higher for stronger models and give equivalent choices the same rank. |

An eligible account has positive weekly room and passes the short-window check. Use the earlier weekly reset to break equal-room ties, then sort by account ID. When the guard finds no eligible destination, wait and refresh the ledger. Run the guard again after each handoff so several queued items don't all use the same usage reading.

Move unstarted work first. If work is already underway, stop at a checkpoint and pass the [handoff card](TWINS.md) to the twin. Keep one active owner for the work item.
