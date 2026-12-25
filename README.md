# down bad skills

## Browser enrollment · v1.2.1

Native enrollment requests the default browser. Leave the private terminal visible for the verification code and progress. Use the displayed link on headless hosts.

## Assistant approvals

All seven skills prefer native approval choices. Chat is the fallback only when interactive choices are unavailable. Declining stops the action.

## Monitor a machine

Give the assistant on the target host the prompt “Monitor this machine using https://cockblock.vercel.app/get-started.md”. The [setup skill](skills/downbad-setup/SKILL.md) uses a private terminal and browser approval on Windows, macOS or Linux with local Docker. The native agent handles browser enrollment. Windows runs the verified EXE as Administrator without a PowerShell script. No CLI login or MCP connection is needed.

## First project

Use [setup](skills/downbad-setup/SKILL.md) to compare public routes with existing checks. Browser sign-in starts read-only. Review the workspace and every proposed change before enabling monitor writes. Try the [disposable rehearsal](tests/onboarding.md).

## Working on a sprint

Review the [synthetic access walkthrough](tests/access.md) before using a skill with a new client. Each skill includes its own stop conditions.

Ask your agent for the sprint goal and epic summaries. Ask for a breakdown of any epic when you need its tasks. See [team updates](AGENTS.md#team-updates).

[Sprint epics](https://github.com/orgs/shady-labs/projects/1/views/1) · [All issues](https://github.com/orgs/shady-labs/projects/1/views/2)

Choose an epic for a coordinated release or pick an unblocked child issue to contribute independently. Follow the [sprint delivery procedure](AGENTS.md#sprint-delivery) and link your PR to the relevant issues across repositories.

## Continuous integration

[GitHub Actions](.github/workflows/ci.yml) runs on pull requests to master, pushes to master and manual runs. A pinned skills CLI lists the catalog. The validator compares discovery with each skill directory, YAML name, description, heading and README link. Run `npx --yes skills@1.12.2 add . --list > /tmp/downbad-discovery` and `python3 .github/validate.py /tmp/downbad-discovery` with PyYAML installed.

Seven small workflows for coding assistants using [down bad](https://cockblock.vercel.app). Each skill works independently. Inspect the files before installing them.

```sh
npx skills add shady-labs/downbad-skills --list
npx skills add shady-labs/downbad-skills --skill downbad-investigate
```

Run `npx skills add shady-labs/downbad-skills` to choose skills and installation targets interactively.

| Skill | Example request |
| --- | --- |
| [downbad-setup](skills/downbad-setup/SKILL.md) | Find a stable endpoint in this repo and propose a monitoring plan. |
| [downbad-monitoring](skills/downbad-monitoring/SKILL.md) | Review changes to my existing checks before applying them. |
| [downbad-investigate](skills/downbad-investigate/SKILL.md) | Did API failures begin before or after the release? |
| [downbad-infrastructure](skills/downbad-infrastructure/SKILL.md) | Check memory pressure and Docker reporting on my server. |
| [downbad-incident](skills/downbad-incident/SKILL.md) | Draft an update from the verified recovery timeline. |
| [downbad-status-page](skills/downbad-status-page/SKILL.md) | Which components will be visible if I publish this page? |
| [downbad-reliability](skills/downbad-reliability/SKILL.md) | Report seven-day uptime and gaps for each monitor. |

## Access

Installation provides instructions only. Connect the [read-only MCP service](https://cockblock.vercel.app/docs#mcp) for investigations or use the [Go CLI](https://github.com/shady-labs/cockblock-api/blob/master/docs/cli.md) for scoped operations. Use one short-lived developer credential for the intended workspace. Keep keys outside chats and project files. Review proposed changes before granting write access. Revoke credentials in [Developers](https://cockblock.vercel.app/app#developers).

[Onboarding](https://cockblock.vercel.app/get-started.md) · [REST API](https://cockblock.vercel.app/openapi.json) · [MIT license](LICENSE)
