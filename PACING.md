# Pacing

Use the next weekly reset from each account's usage screen. Compute the start by subtracting seven days from that reset. At the ledger's `as_of` time, divide the elapsed time by seven days, then divide the account's used percentage by that fraction. At halfway through the week, 53% used projects to 106% at reset. The estimate assumes the same average pace through the rest of the week.

**More than 24 hours left.** Hand off queued work if the weekly projection exceeds 85%. Room is `85 × fraction elapsed − weekly percent used`, with a floor of zero. This is how many percentage points of that account's weekly allowance you could use now while staying on the line. A queue at the line needs a destination with positive room.

**24 hours or less.** Keep showing the projection and compare actual usage with a 99% target for routing. Room is `99 − weekly percent used`, with a floor of zero. Use that room for eligible work, checking the provider meter between batches. Treat 99% as a target and allow for rounding and variable task size.

**Short window.** If the app reports a short window, project it independently using its own duration, start and reset. Hand off if the short-window projection exceeds 100% or the short window is already 100% used. This check applies on the final weekly day too. Recheck a missing, expired or newly opened window before assigning more work. Use `null` in the ledger only when there is no applicable short-window limit.

Refresh the snapshot when a reset passes. Copy both the updated usage and the new reset from the app. If several surfaces share an allowance, use a single row for that allowance. Check any model-specific caps in the app before moving the task.
