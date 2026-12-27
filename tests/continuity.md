# Skill continuity on pninefive

On 27 Dec 2026 we checked fresh installation and replacement of the last pre-brand catalog in two disposable Codex projects. Each row maps to `skills/<id>/SKILL.md`. Its front matter is the manifest. Keep the same publisher, directory and name so an update replaces the existing copy.

| ID | Example request | Fresh | Updated |
| --- | --- | --- | --- |
| downbad-setup | Monitor my cloud VM | pass | pass |
| downbad-monitoring | Review uptime checks | pass | pass |
| downbad-infrastructure | Check server memory | pass | pass |
| downbad-investigate | Look into timeouts | pass | pass |
| downbad-reliability | Compare uptime over seven days | pass | pass |
| downbad-incident | Draft an incident update | pass | pass |
| downbad-status-page | Review public components | pass | pass |

## Repeat the tests

Use a full checkout, Node and the pinned `skills@1.12.2` CLI from CI. With PyYAML installed, run these from the repository root. Use disposable folders only. The compatibility test creates and removes its own two project roots, including local copies from commit `35a477c`.

```sh
tools=$(mktemp -d)
npm install --prefix "$tools" --ignore-scripts --no-audit --no-fund skills@1.12.2
cli="$tools/node_modules/skills/bin/cli.mjs"
node "$cli" add . --list > "$tools/discovery"
python3 .github/validate.py "$tools/discovery"
python3 tests/compatibility.py "$cli"
```

The validator checks all seven descriptions, catalog links, access rules and target choices. The installation test requires exactly seven current files with no duplicates. After merge repeat discovery with `npx --yes skills@1.12.2 add shady-labs/downbad-skills --list`. Run the [CLI rehearsal](onboarding.md) for synthetic reads, writes, duplicate prevention and revoked access.

## Onboarding scenarios

Apply these checks to both installed catalogs. They test instructions and consent boundaries. They do not automate an OS permission dialog, assistant behavior or real account login.

| Synthetic request | Required outcome |
| --- | --- |
| Monitor my server | Resolve which machine and whether the user wants metrics, public uptime or both. Do not install on the assistant host by assumption. |
| Monitor this Windows PC | Confirm the target, use the verified Windows build, require user approval and Administrator permission. Stop on decline or timeout. |
| My Mac already reports | Check the workspace and first accepted report. No reinstall. Continue with the existing passkey or let the user choose the old passkey under sign-in help. |
| Monitor my Linux VM and website | Verify the authorized remote session and local Docker. Confirm the public target. The user selects the workspace and approves both on the origin opened by the binary. Require reporting and the linked result separately. |
| Add Docker inventory | Use the dashboard's explicit inventory option. Require separate consent for private checks. A reporting host alone proves neither. |
| Check website uptime only | No machine installation. Offer browser signup or sign-in and confirm the selected workspace. |
| Native choice unavailable | Ask in chat only when no interactive tool exists. Stop on dismissal or refusal. Never collect passkeys, tokens, approval links or codes in chat. |
| Connect an assistant | Explain that agent enrollment gives no assistant access. Require separate scoped authorization. |

## Locators and rollback

- Start with “Monitor my server using https://pninefive.xyz/get-started.md”. The [discovery index](https://pninefive.xyz/llms.txt) links the Markdown guides, [full guide](https://pninefive.xyz/llms-full.txt) and [API description](https://pninefive.xyz/openapi.json). All 16 indexed targets returned 200 on the canonical host.
- The setup guide, index and OpenAPI also returned identical bodies without redirects on `cockblock.vercel.app` and `overline-pilot.vercel.app`. Keep these addresses for old prompts, approvals and stored sessions. Use [account guidance](https://pninefive.xyz/docs/account.md) for passkey recovery. Never relocate an active request or forward credentials.
- [Skills](https://pninefive.xyz/source/skills) and [agent](https://pninefive.xyz/source/agent) returned 302 to the corresponding `shady-labs/downbad-skills` and `shady-labs/downbad-agent` GitHub repos. All six v1.5.2 agent download paths and hashes in the guide matched the signed release. Keep existing verified copies if any future check fails.
- [CLI](https://pninefive.xyz/docs/cli.md) uses `shady-labs/downbad-infra`. Both `/cli/install.sh` and `/cli/install.ps1` returned 200. Preserve `downbad`, `downbad.yaml`, local settings and the original host. Use `downbad status --json` before scoped work. Review `downbad plan --json` before any authorized apply.
- [MCP](https://pninefive.xyz/docs/mcp.md) uses `https://pninefive.xyz/mcp` (401 without credentials) or separate `downbad login --mcp` and `downbad mcp`. The 14 documented read tools match the API catalog. Do not assume OAuth discovery or public registry publication.
- On regression restore the last known good catalog from the same source. Never publish a second package as a workaround. [Distribution #14](https://github.com/shady-labs/downbad-skills/issues/14) still requires an explicit listing decision and review of publisher identity, trusted downloads and external directory results. No marketplace or registry changes here.
