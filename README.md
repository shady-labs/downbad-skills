# pninefive skills

[Start with the target](skills/downbad-setup/SKILL.md#find-the-target-and-goal). Choose a website, project or machine. For servers, identify the local, remote or cloud host before installation. Verify the latest host report separately from the public check. Volunteer instructions apply only to explicit probe requests.

**Monitoring a Windows PC?** [Choose the host](skills/downbad-setup/SKILL.md#enroll-a-new-host) and keep the browser handoff with its owner. For a delayed report or high traffic, [check the last reading](skills/downbad-infrastructure/SKILL.md#network-readings) before proposing any change.

**Windows volunteers** · A 24-hour trial runs in the foreground. **Skip trial** offers ongoing hosting immediately. An existing volunteer can also accept or decline a later offer. The browser and Windows approvals belong to the volunteer.

**Invited to contribute a Delhi reading?** Open your private link on Windows x64. The [guided setup](skills/downbad-setup/SKILL.md#delhi-checks-and-community-probes) covers local verification, automatic pairing and withdrawal. The three-request quick test is optional.

Use the [pninefive setup guide](https://pninefive.xyz/get-started.md) for the current platform download and checksum. Existing CLI sessions and agent enrollments stay on their original trusted host. Keep using the installed skill IDs.

Use `shady-labs/downbad-skills` for both fresh installs and updates. [Check the seven skill IDs and upgrade paths](tests/continuity.md) before changing an installation locator.

[Current priorities and pending decisions](HANDOFF.md#current-priorities-and-pending-decisions) · [Live delivery board](https://github.com/orgs/shady-labs/projects/1/views/2) · [Roadmap](https://github.com/shady-labs/downbad-interface/blob/master/IDEAS.md)

For work still on a branch, check the [open PRs](https://github.com/shady-labs/downbad-skills/pulls) and their [parallel work notes](AGENTS.md#keep-parallel-work-visible).

On PRs to master, **Check handoff and docs (advisory)** warns in the Checks tab if HANDOFF.md, README.md or CHANGELOG.md lacks added lines. Opening, reopening or pushing to the PR runs it. Description edits alone do not. The check reviews the cumulative diff and leaves merging available.

## Start with a goal

| Goal | What to use |
| --- | --- |
| Monitor a local computer, remote server or cloud VM | The monitoring agent sends private host metrics. After browser approval it runs independently of the assistant. |
| Monitor a server and its website together | Choose **Server + public check**. Review one public endpoint and approve **Connect & monitor**. The check and its link stay private. |
| Ask questions about my infrastructure | [Integrations → Assistants](https://pninefive.xyz/app#developers?mcp) connects an assistant to one workspace with separate permission. |
| Import a deployed GitHub service | Where enabled, choose [Import from GitHub](https://pninefive.xyz/app#monitors?github) under Add monitoring. Select a service and confirm its public production URL. |
| Monitor a website | [Monitors](https://pninefive.xyz/app#monitors) → New monitor. Check the first result before setting up alerts. |
| Get email alerts | [Alerts](https://pninefive.xyz/app#alerts) → Create alert → Email. Choose the server or monitor to watch and verify the recipient privately. |
| Share service status | [Status pages](https://pninefive.xyz/app#status) → Add service. Review the audience before publishing. No monitor required. |
| Automate changes | [Integrations → API & CLI](https://pninefive.xyz/app#developers?cli). Review the plan before granting writes. |
| Teach an assistant the workflow | Install a skill. This grants no access and installs no background service. |

## Check from New Delhi

- **“How fast is pninefive from my Delhi PC?”** Use [Quick test](https://pninefive.xyz/delhi). Run one command for three manual health requests. Paste results into the page and share the summary privately only if you choose.
- **“Can I volunteer this connection?”** The [setup skill](skills/downbad-setup/SKILL.md#delhi-checks-and-community-probes) checks eligibility, the signed worker and browser consent. The pilot defaults off. Its first signed build targets Windows x64 only. A download alone does not authorize participation. Until enabled with a verified matching release, only the manual test is available. No public signup or MCP connection.
- **“Track CPU and RAM on this PC.”** Use normal host monitoring. The monitoring agent never enrolls you in the pilot.

## Combined enrollment

The [setup guide](https://pninefive.xyz/get-started.md) lists the verified downloads. Agent v1.5.0 adds endpoint prefill to **Connect & monitor**. Review the exact machine, workspace and public endpoint. If the endpoint field is empty, choose **Server + public check** and fill it in before approval. Already connected servers use **Add uptime check**.

## Email alerts

> Help me get an email if my production server stops reporting or recovers.

In the signed-in workspace, open **Alerts → Create alert → Email** when available. Choose the exact server for host health or the monitor for endpoint availability. A link between the two does not subscribe you to both. Review thresholds and recovery options.

Enter each new address in the dashboard, expanding **Add recipient** if needed, and choose **Send verification**. The recipient confirms privately in their inbox. Select verified recipients and choose **Save email alert**. **Send test** sends a real message. Check delivery history and confirm receipt before relying on the rule. If delivery is unavailable, check with the workspace operator.

The [setup skill](skills/downbad-setup/SKILL.md) can guide you without MCP, a CLI login or another agent install. Keep addresses, verification links and credentials out of chat.

## Troubleshooting

- If setup shows a failed public check and a fresh server report, review the endpoint and probe result. Keep the running agent.
- A recipient who wants to stop email from one workspace can open the stop link in an alert, review the workspace and masked address, then confirm privately. Opening it alone makes no change.
- If the assistant cannot connect, check the intended workspace and granted permissions. For throttling or temporary service errors, keep the connection and retry a read later.

For interrupted enrollment, confirm the existing machine and workspace before considering recovery. If a service is already installed, verify its first report without reinstalling. For uncertain health, check collector age and coverage separately from the last host report. See the [example decisions](tests/quality.md).

## Assistant approvals

All seven skills prefer native approval choices. Chat is the fallback only when interactive choices are unavailable. Declining stops the action.

## Choose what to monitor

> Set up monitoring for me using https://pninefive.xyz/get-started.md

The [setup skill](skills/downbad-setup/SKILL.md) asks about missing details. For example, “Monitor my AWS production VM and check my website” means host metrics and availability. It needs the exact target, a verified session on that host and the approved public endpoint. A monitor alone cannot supply server metrics.

1. Choose **Add monitoring**, the intended coverage and **Cloud VM** for AWS, Google Cloud or Azure. Optional provider inventory stays in your browser. Never send credentials or inventory to the assistant. Confirm the actual instance separately.
2. Run approved host setup on the target in an authorized session. For SSH, use a private interactive terminal. Open the displayed link in your own browser, create an account or sign in, check the workspace and host, then choose **Server only** or **Server + public check** if the installer has no preselected endpoint. Leave codes out of chat. Desktop verification normally needs no typed code. No CLI login or MCP grant is required.
3. For **Server + public check**, check the proposed public URL or TCP host and port. If no endpoint was supplied, enter one in the browser. Choose **Connect & monitor**. Once the server reports, pninefive automatically creates a private uptime monitor or reuses a compatible active private check and links it to the server. This requires no further monitor approval. External notifications and public status updates stay separate.
4. Check **Infrastructure** for a fresh sample, the link and a timestamped uptime result. A failed check means the endpoint needs attention. A pending result leaves uptime unknown.

Already reporting? Device uptime is automatic. Open **Infrastructure → your server → Add uptime check** for a public service. Choose **Website uptime** or **Port uptime**. Confirm the endpoint and choose **Create monitor**, or **Link an existing monitor** after checking the ID and existing links. The outgoing IP alone cannot identify the service. A new check uses the server name. Rename it later in Monitors.

If a reporter exists locally but the server is missing, check the original workspace and registration before any retry. Do not create another entry to diagnose a missing one.

## Agent updates

New agent installations from v1.4.0 schedule signed stable updates by default. Windows uses a SYSTEM task separate from its reporting service. macOS uses a per-user LaunchAgent. Linux Docker uses the Docker operator’s user timer or cron. See [host requirements and local opt-out](https://github.com/shady-labs/downbad-agent#agent-updates).

Already connected? Open [Infrastructure](https://pninefive.xyz/app#infrastructure), select the existing machine and open **Agent updates**. On an unmanaged host, run the matching enable command once. It upgrades the agent now, may briefly interrupt reporting and keeps the same machine and history. Do not add a second server.

Turn off **Automatic updates** to keep checks and install manually. A manual apply can run outside your UTC window. After an upgrade, verify the expected version on a fresh report. Ask the [infrastructure skill](skills/downbad-infrastructure/SKILL.md) for help interpreting failures. Installing a skill does not install or update the agent.

## First project

For the [GitHub pilot](skills/downbad-setup/SKILL.md#import-a-deployed-github-service), each teammate connects their own GitHub identity. Check one service at a time. Reuse a deployed route or review a proposed Next.js health route. Wait for deployment and the first reading. On return, resume the service or open its existing monitor. Disconnect leaves monitors and open PRs in place. [Practice the handoff](tests/onboarding.md#github-import).

If GitHub import is unavailable, choose **Monitor a website**. The CLI workflow below is optional.

Use [setup](skills/downbad-setup/SKILL.md) to compare public routes with existing checks. Browser sign-in starts read-only. Review the workspace and every proposed change before enabling monitor writes. Try the [disposable rehearsal](tests/onboarding.md).

## Working on a sprint

Review the [synthetic access walkthrough](tests/access.md) before using a skill with a new client. Each skill includes its own stop conditions.

Ask your agent for the sprint goal and epic summaries. Ask for a breakdown of any epic when you need its tasks. See [team updates](AGENTS.md#team-updates).

[Sprint epics](https://github.com/orgs/shady-labs/projects/1/views/1) · [All issues](https://github.com/orgs/shady-labs/projects/1/views/2)

Choose an epic for a coordinated release or pick an unblocked child issue to contribute independently. Follow the [sprint delivery procedure](AGENTS.md#sprint-delivery) and link your PR to the relevant issues across repositories.

## Continuous integration

[GitHub Actions](.github/workflows/ci.yml) runs on pull requests to master, pushes to master and manual runs. A pinned skills CLI lists the catalog. The validator compares discovery with each skill directory, YAML name, description, heading and README link. Run `npx --yes skills@1.12.2 add . --list > /tmp/downbad-discovery` and `python3 .github/validate.py /tmp/downbad-discovery` with PyYAML installed.

Seven small workflows for coding assistants using [pninefive](https://pninefive.xyz). Each skill works independently. Inspect the files before installing them.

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

Installation provides instructions only. Connect the [read-only MCP service](https://pninefive.xyz/docs#mcp) for investigations or use the [Go CLI](https://github.com/shady-labs/downbad-infra/blob/master/docs/cli.md) for scoped operations. Use one short-lived developer credential for the intended workspace. Keep keys outside chats and project files. Review proposed changes before granting write access. Revoke credentials in [Integrations → Connections](https://pninefive.xyz/app#developers?connections).

[Onboarding](https://pninefive.xyz/get-started.md) · [REST API](https://pninefive.xyz/openapi.json) · [MIT license](LICENSE)
