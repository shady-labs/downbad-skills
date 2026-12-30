# pninefive skills

Seven small workflows for coding assistants using [pninefive](https://pninefive.xyz). Each skill works independently. Inspect the files before installing them.

The [OpenAI ZIP](docs/plugins.md#openai-package) bundles all seven skills with read-only MCP. Approve one project in your browser. Directory review is pending. Git installs below still work independently.

## Setup

Start with the [official integration guide](docs/integrations.md) for Claude Code, Codex and Cursor. Install one skill below or the full plugin from shady-labs. Installation grants no access. To answer “Which monitors are down, and when were they last checked?”, connect one workspace separately and verify its name before reading data.

In Claude Code 2.1.275 or later, install all seven in chat.

```text
/plugin install pninefive --marketplace shady-labs/downbad-skills
```

For an individual skill, run these commands in your project.

```sh
npx --yes skills@1.12.2 add shady-labs/downbad-skills --list
npx --yes skills@1.12.2 add shady-labs/downbad-skills --skill downbad-investigate
```

Run `npx --yes skills@1.12.2 add shady-labs/downbad-skills` to choose skills and installation targets interactively.

| Skill | Example request |
| --- | --- |
| [downbad-setup](skills/downbad-setup/SKILL.md) | Find a stable endpoint in this repo and propose a monitoring plan. |
| [downbad-monitoring](skills/downbad-monitoring/SKILL.md) | Review changes to my existing checks before applying them. |
| [downbad-investigate](skills/downbad-investigate/SKILL.md) | Did API failures begin before or after the release? |
| [downbad-infrastructure](skills/downbad-infrastructure/SKILL.md) | Check memory pressure and Docker reporting on my server. |
| [downbad-incident](skills/downbad-incident/SKILL.md) | Draft an update from the verified recovery timeline. |
| [downbad-status-page](skills/downbad-status-page/SKILL.md) | Which components will be visible if I publish this page? |
| [downbad-reliability](skills/downbad-reliability/SKILL.md) | Report seven-day uptime and gaps for each monitor. |

## First security report

Ask [downbad-investigate](skills/downbad-investigate/SKILL.md#first-security-report) “Why is my site up with a certificate warning?” Use a visible report or a redacted excerpt. The skill explains the latest check, finding severity, source and gaps in coverage. MCP alone cannot read findings. [Try the synthetic example](tests/quality.md#first-security-report).

## Access

Installation provides instructions only. Connect the [read-only MCP service](https://pninefive.xyz/docs#mcp) for investigations or use the [Go CLI](https://github.com/shady-labs/downbad-infra/blob/master/docs/cli.md) for scoped operations. Use one short-lived developer credential for the intended workspace. Keep keys outside chats and project files. Review proposed changes before granting write access. Revoke credentials in [Integrations → Connections](https://pninefive.xyz/app#developers?connections).

[Onboarding](https://pninefive.xyz/get-started.md) · [REST API](https://pninefive.xyz/openapi.json) · [MIT license](LICENSE)

Each skill works on its own. Approve changes in the assistant’s interactive prompt or, if unavailable, in chat. A decline ends the action. Signing in, connecting a machine and authorizing an assistant are independent choices.

**Planned for Sprint 5.5** · The [investigation skill](https://github.com/shady-labs/downbad-skills/issues/51) will help an owner interpret a private Linux or Docker alert and explain gaps in collection. The [roadmap](https://github.com/shady-labs/downbad-interface/blob/master/IDEAS.md) adds no MCP permissions. The assistant cannot directly read private security cases.

## Start with a goal

| Goal | What to use |
| --- | --- |
| Monitor a local computer, remote server or cloud VM | The monitoring agent sends private host metrics. After browser approval it runs independently of the assistant. |
| Monitor a server and its website together | Choose **Server + public check**. Review one public endpoint and approve **Connect & monitor**. The check and its link stay private. |
| Ask questions about my infrastructure | [Integrations → Assistants](https://pninefive.xyz/app#developers?mcp) connects an assistant to one workspace with separate permission. |
| Import a deployed GitHub service | Choose [Import from GitHub](https://pninefive.xyz/app#monitors?github) under Add monitoring. Select a service and confirm its public production URL. |
| Monitor a website | [Monitors](https://pninefive.xyz/app#monitors) → New monitor. Check the first result before setting up alerts. |
| Get email alerts | [Alerts](https://pninefive.xyz/app#alerts) → Create alert → Email. Choose the server or monitor to watch and verify the recipient privately. |
| Share service status | [Status pages](https://pninefive.xyz/app#status) → Add service. Review the audience before publishing. No monitor required. |
| Automate changes | [Integrations → API & CLI](https://pninefive.xyz/app#developers?cli). Review the plan before granting writes. |
| Teach an assistant the workflow | Install a skill. This grants no access and installs no background service. |

## Check from New Delhi

- **“How fast is pninefive from my Delhi PC?”** Use [Quick test](https://pninefive.xyz/delhi). Run one command for three manual health requests. Paste results into the page and share the summary privately only if you choose.
- **“Can I volunteer this connection?”** The [setup skill](skills/downbad-setup/SKILL.md#delhi-checks-and-community-probes) checks eligibility, the signed worker and browser consent. The pilot defaults off. Its first signed build targets Windows x64 only. A download alone does not authorize participation. Until enabled with a verified matching release, only the manual test is available. No public signup or MCP connection.
- **“Track CPU and RAM on this PC.”** Use normal host monitoring. The monitoring agent never enrolls you in the pilot.

## Machine setup

> Set up monitoring for me using https://pninefive.xyz/get-started.md

[Identify the target](skills/downbad-setup/SKILL.md#find-the-target-and-goal) before inspecting a device. For a remote machine confirm the intended host and session. Use the [setup guide](https://pninefive.xyz/get-started.md) for current downloads and checksums. Existing enrollments and CLI sessions keep their original trusted host.

For **Server + public check**, confirm the workspace, host and public endpoint once in the browser with **Connect & monitor**. The first report triggers creation or reuse of a compatible private check. Verify the link and a timestamped result separately. A pending check leaves uptime unknown.

For an existing server, choose **Add uptime check**. Confirm the service and port independently of its outgoing IP. A new monitor uses the server name. Link an existing one only after reviewing its target, ID and links.

## Agent updates

New agent installations from v1.4.0 schedule signed stable updates by default. Windows uses a SYSTEM task separate from its reporting service. macOS uses a per-user LaunchAgent. Linux Docker uses the Docker operator’s user timer or cron. See [host requirements and local opt-out](https://github.com/shady-labs/downbad-agent#agent-updates).

Already connected? Open [Infrastructure](https://pninefive.xyz/app#infrastructure), select the existing machine and open **Agent updates**. On an unmanaged host, run the matching enable command once. It upgrades the agent now, may briefly interrupt reporting and keeps the same machine and history. Do not add a second server.

Turn off **Automatic updates** to keep checks and install manually. A manual apply can run outside your UTC window. After an upgrade, verify the expected version on a fresh report. Ask the [infrastructure skill](skills/downbad-infrastructure/SKILL.md) for help interpreting failures. Installing a skill does not install or update the agent.

## First project

For [GitHub import](skills/downbad-setup/SKILL.md#import-a-deployed-github-service), each teammate connects their own GitHub identity. Check one service at a time. Reuse a deployed route or review a proposed Next.js health route. Wait for deployment and the first reading. On return, resume the service or open its existing monitor. Disconnect leaves monitors and open PRs in place. [Practice the handoff](tests/onboarding.md#github-import).

If GitHub import is unavailable, choose **Monitor a website**. The CLI is optional.

Use [setup](skills/downbad-setup/SKILL.md) to compare public routes with existing checks. Browser sign-in starts read-only. Review the workspace and every proposed change before enabling monitor writes. The [disposable rehearsal](tests/onboarding.md) includes separate agent target parsing and combined enrollment tests.

When [updating a monitor](skills/downbad-monitoring/SKILL.md#other-monitoring-tasks), review the plan before applying it. Replacing a target erases checks and server links. Create a separate monitor to preserve history.

## Email alerts

Choose the exact server or monitor. Linking them does not subscribe you to both. The user enters addresses in the dashboard and the recipient verifies privately. Approve test sends separately and distinguish a queued message from inbox delivery. [Email guidance](skills/downbad-setup/SKILL.md#email-alerts).

## Troubleshooting

- If setup shows a failed public check and a fresh server report, review the endpoint and probe result. Keep the running agent.
- A recipient who wants to stop email from one workspace can open the stop link in an alert, review the workspace and masked address, then confirm privately. Opening it alone makes no change.
- If the assistant cannot connect, check the intended workspace and granted permissions. For throttling or temporary service errors, keep the connection and retry a read later.

For interrupted enrollment, confirm the existing machine and workspace before considering recovery. If a service is already installed, verify its first report without reinstalling. For uncertain health, check collector age and coverage separately from the last host report. See the [example decisions](tests/quality.md).

## Testing

Run from the repository root. Use Python 3 and install the same PyYAML version as [CI](.github/workflows/ci.yml) in a temporary environment. Keep this shell for both checks and remove the temporary directory when finished.

```sh
tools=$(mktemp -d)
python3 -m venv "$tools/env"
py="$tools/env/bin/python"
"$py" -m pip install PyYAML==6.0.5
```

Each installed skill carries its own access and consent rules. Review a changed flow in isolation and compare the matching sections in setup, infrastructure and monitoring. Use [access scenarios](tests/access.md) to check refusals and [quality scenarios](tests/quality.md) for task selection.

### Fast checks

```sh
"$py" .github/validate.py --local
"$py" tests/plugins.py
"$py" tests/discovery.py
```

Checks the seven IDs, metadata, README links, access and approval rules, dashboard controls and setup order. To try a failure in a disposable copy, move **Find the target and goal** below **Remote server or cloud VM** and expect a setup-order error. Discard that copy.

### Full checks

Use Node 24 and a checkout containing commit `35a477c`. For the final command, supply the absolute path to a matching [Go CLI build](https://github.com/shady-labs/downbad-infra/tree/master/cmd/downbad). It only contacts a temporary loopback server.

```sh
npm install --prefix "$tools" --ignore-scripts --no-audit --no-fund skills@1.12.2
cli="$tools/node_modules/skills/bin/cli.mjs"
node "$cli" add . --list > "$tools/discovery" &&
  "$py" .github/validate.py "$tools/discovery"
"$py" tests/compatibility.py "$cli"
"$py" tests/onboarding.py /absolute/path/to/downbad
```

Check [distribution status](docs/distribution.md) for public indexing and [plugin releases](docs/plugins.md) for package checks.

CI runs discovery and validation on every PR to master, master push and manual run. Run [fresh and upgrade installs](tests/continuity.md) in disposable projects for catalog changes and [CLI onboarding](tests/onboarding.md) for workflow changes. These rehearsals are local. Review [access](tests/access.md) and [sample conversations](tests/quality.md) manually for changed skills. Report untested browser, native or live flows separately.

## Working on a sprint

See the [contributor guide](AGENTS.md), [current priorities](HANDOFF.md#current-priorities-and-pending-decisions) and [team references](ai/README.md). The [documentation reminder](.github/workflows/docs.yml) checks added lines in README, HANDOFF and CHANGELOG across the PR. Review their content even when it passes.
