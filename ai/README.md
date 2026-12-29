# pninefive skills reference

Read [AGENTS.md](../AGENTS.md) for the workflow and [HANDOFF.md](../HANDOFF.md) for current work. Keep each installed skill self-contained. A client may only have that single file.

| Change | Source of truth | Check |
| --- | --- | --- |
| IDs, manifests and catalog | [Skills](../skills) and [install examples](../README.md) | [Fresh and upgraded copies](../tests/continuity.md) |
| Permission and recovery | [Access scenarios](../tests/access.md) and [MCP tools](https://github.com/shady-labs/downbad-infra/tree/master/internal/mcp) | Test each changed skill alone, including denied or revoked access. |
| CLI changes | [Go CLI](https://github.com/shady-labs/downbad-infra/tree/master/cmd/downbad) | [Disposable rehearsal](../tests/onboarding.md), including an unconfirmed target change |
| Host and endpoint setup | [Live guide](https://pninefive.xyz/get-started.md) and [updater](https://github.com/shady-labs/downbad-agent#agent-updates) | [Synthetic prompts](../tests/quality.md) and [combined setup](../tests/onboarding.md#combined-host-and-uptime-rehearsal) |
| GitHub import | [Dashboard](https://pninefive.xyz/app#monitors?github) | [Two service folders and a repeat](../tests/onboarding.md#github-import) in setup and monitoring separately |
| Community probes | [New Delhi](https://pninefive.xyz/delhi) and the matching signed Windows build | Rehearse refusal, trial expiry, ongoing consent and local removal separately. |

For changes spanning products, compare the deployed labels and permissions before publishing. A mock reading cannot verify a live deployment. See [testing](../README.md#testing) for the commands.
