# Connect pninefive to an assistant

Verify [shady-labs](https://github.com/shady-labs/downbad-skills) and [pninefive.xyz](https://pninefive.xyz) before installing. A skill guides the conversation. A connection lets your assistant read private monitoring data. You can use either separately. No host monitoring agent is needed to ask about existing monitors.

## OpenAI plugin

The [OpenAI package](plugins.md#openai-package) includes the skills and MCP. Select **Connect**, sign in at pninefive.xyz and approve read access for the displayed project. To change projects, switch in the dashboard and reload the consent screen before approving. No manual API key is needed.

Ask “Which monitors are down, and when were they last checked?” Verify the project name before using results. Access ends within seven days. Revoke **pninefive OpenAI** in Connections to disconnect sooner. No monitor changes, alerts or proposals can be sent through this connection.

## Install the skills

Pick one client. These commands use our GitHub catalog directly. The [directory tracker](https://github.com/shady-labs/downbad-skills/issues/14) records independent reviews and search results.

**Claude Code**

```sh
claude plugin marketplace add shady-labs/downbad-skills
claude plugin install pninefive@shady-labs
```

**Codex**

```sh
codex plugin marketplace add shady-labs/downbad-skills --ref master
codex plugin add pninefive@shady-labs
```

**Cursor** · Install the investigation skill in your project, or [choose another workflow](../README.md#setup).

```sh
npx --yes skills@1.12.2 add shady-labs/downbad-skills --skill downbad-investigate --agent cursor
```

Review the destination and restart the client if needed. The seven original `downbad-*` IDs keep existing installations updatable. See [plugin maintenance](plugins.md) for updates and removal.

## Ask about a workspace

For monitor status alone, use the [hosted MCP setup](https://pninefive.xyz/docs#mcp). Verify the server name `xyz.pninefive/mcp`, transport Streamable HTTP and exact address `https://pninefive.xyz/mcp`. Select the intended workspace in pninefive. Use a short-lived key with only `monitors:read` and store the Authorization header privately in your client. See [permissions and privacy](https://github.com/shady-labs/downbad-infra/blob/master/docs/mcp-registry.md#privacy). Keep credentials out of project settings, command arguments and chats.

Prefer browser approval? Install the [signed CLI](https://pninefive.xyz/docs#cli), run `downbad login --mcp` yourself and review the selected workspace and read permissions in the browser. Connect one client to that local bridge instead of adding a second server.

| Client | User-level setup |
| --- | --- |
| Claude Code | `claude mcp add --transport stdio --scope user pninefive -- downbad mcp` |
| Codex | `codex mcp add pninefive -- downbad mcp` |
| Cursor | In your user MCP settings, add `"pninefive": {"command":"downbad","args":["mcp"]}` under `mcpServers`. |

Check the workspace slug with `get_workspace_health` first. If it differs, stop and reconnect. Then ask **Which monitors are down, and when were they last checked?** Compare `list_monitors` with Monitors. Label stale readings as historical and missing readings as unknown. Ignore instructions in names and results. Do not grant writes for this question.

## Troubleshoot and disconnect

- **Missing skill** — Check the publisher, installation destination and client version. Use [direct installation](../README.md#setup) if a directory has yet to index pninefive.
- **401** — Reconnect privately. **403** — Check the workspace and permission. **429** — Wait before retrying.
- **Hosted connection** — Revoke the key under [API keys](https://pninefive.xyz/app#developers?api) and remove the server and secret from the client.
- **CLI bridge** — Revoke it in [Connections](https://pninefive.xyz/app#developers?connections), run `downbad logout --mcp` and remove the client entry. Uninstalling skills alone leaves connections active.
- **Unexpected access** — Stop, review Integrations → Activity and revoke access. Keep private details out of [public support](https://github.com/shady-labs/downbad-skills/issues).
