# Research

Multi-account Burn Guard uses a local snapshot to project usage at each account's reset and recommend where to run one queued item. The operator can use the [handoff card](TWINS.md) to move the work. The [demo](README.md#10-minute-setup) uses Python and a synthetic ledger.

Sources checked on 14 December 2026.

| Tool | Documented behavior |
| --- | --- |
| ccswap | Monitors quota for Claude Code, Codex and Antigravity and supports automatic account switching. Its manual switch strategies can select by remaining quota or the next weekly reset. [Project README](https://github.com/errhythm/ccswap#readme) |
| ZeroSub | Runs multiple subscription logins in Paseo and can move a Claude agent to another account after it hits a limit. Existing Codex threads stay on their original accounts. Its optional account selection can use five-hour usage projections and compare weekly usage with elapsed time. Its Codex Fast mode also pauses at 90% weekly usage. [Project README](https://github.com/kapybara-org/zerosub#readme) |
| CodexBar | Collects provider usage data, including Claude session and weekly usage where available, Codex usage, and Gemini quota. [Project README](https://github.com/steipete/CodexBar#readme) |
| AI Account Tracker | Tracks shared Claude and Cursor subscriptions, seat assignments and billing. Its Claude Code reporting updates weekly and five-hour usage and reset countdowns. [Project README](https://github.com/Deepak-kP07/AI-subscription-tracker#readme) |
| LiteLLM | Routes requests to deployments. Its cost-based strategy chooses the cheapest deployment within its limits, and its usage-based strategies use per-minute counters. [Routing strategies](https://docs.litellm.ai/docs/router/learn/strategies) |
| OpenRouter | Routes inference requests to providers using factors including price, speed and reliability. It can fall back to another provider when the selected one becomes unavailable. [Provider routing](https://openrouter.ai/blog/announcements/how-we-rebuilt-provider-routing/) |

The project uses the [MIT License](LICENSE).
