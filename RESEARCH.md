# Research

Reviewed 14 December 2026. The use case is a person with several separately metered AI subscriptions who can move queued work between accounts and apps. The comparison covers documented behavior.

| Tool | What it does | Gap for this workflow |
| --- | --- | --- |
| ccswap | Shows quota and reset times for multiple Claude Code, Codex and Google Antigravity accounts. It can switch before a cap and pick an account by remaining quota or next reset. | Its decisions select logins within a tool. The documented strategies don't compare week-end projections across apps or tell a person where to send a particular queued task. [Project README](https://github.com/errhythm/ccswap#readme) |
| ZeroSub | Runs multiple subscription logins in Paseo, switches accounts when a limit is hit, and can continue a conversation. Its Codex Fast mode pauses at 90% weekly usage. | The 90% setting controls Fast mode. The documented account rotation doesn't use elapsed time to pace each subscription toward its own reset. [Project README](https://github.com/kapybara-org/zerosub#readme) |
| CodexBar | Shows usage and reset windows across apps including Claude, Codex and Gemini, and includes pacing displays for supported windows. | Its meter can supply the readings for this workflow. The app's documented features leave task placement and the handoff decision to the user or an integration. [Project README](https://github.com/steipete/CodexBar#readme) |
| AI Account Tracker | Tracks multiple Claude accounts, weekly and five-hour windows, assignments and billing in a shared dashboard. | Its documented workflow updates readings and assignments. It doesn't prescribe a weekly reserve that opens on the final day or a choice between cheap bulk work and a strongest-model task. [Project README](https://github.com/Deepak-kP07/AI-subscription-tracker#readme) |
| LiteLLM | Routes API calls by criteria including price and deployment utilization. Its usage-based strategy uses short request and token rate counters. | It chooses API deployments. It doesn't use readings from separately metered chat subscriptions to decide when to move queued human work. [Routing strategies](https://docs.litellm.ai/docs/router/learn/strategies) |
| OpenRouter | Routes API requests across providers using cost and availability and offers explicit price sorting and fallbacks. | It chooses an endpoint for an API request. It doesn't pace several independently reset app logins or transfer their work context. [Provider routing](https://openrouter.ai/blog/announcements/how-we-rebuilt-provider-routing/) |

This draft ties three decisions to the same account ledger. It shows the projected use at each reset, picks an eligible destination for one queued task, and gives the operator a handoff card for a chat on that destination. The demo needs only Python and a local snapshot of the numbers. An existing meter can supply those readings.

## Licence

MIT is the provisional draft choice. It permits reuse of the demo and documentation with the copyright and licence notice preserved. Confirm the single-account draft's licence when it is available and align the two before release. [MIT licence](https://choosealicense.com/licenses/mit/)
