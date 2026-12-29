# pninefive skills handoff

## Setup clarity · 29 Dec 2026 UTC

[Interface #150](https://github.com/shady-labs/downbad-interface/issues/150) · The setup skill now starts with target and coverage. Windows Services shows pninefive Agent. Local metadata checks, discovery and fresh plus upgraded installation passed for all seven skills. CI pending. After merge the release owner should confirm catalog discovery. No distribution listing or permission changes.

## GitHub import pilot · 29 Dec 2026 UTC

[Interface #122](https://github.com/shady-labs/downbad-interface/issues/122) adds optional dashboard guidance to the existing catalog. Release owner checks the compatible API and web release before publishing, then verifies remote discovery of all seven IDs. The [rehearsal](tests/onboarding.md#github-import) covers repeat imports, approval boundaries and manual fallback. Catalog validation and CLI fixtures cannot prove a live GitHub installation or deployment.

Keep the manual URL path while the pilot is disabled. Revert the guidance if labels drift. Leave open customer PRs and running checks untouched. Track live pilot evidence on #122.

## Monitoring polish · 29 Dec 2026 UTC

[Windows setup #63](https://github.com/shady-labs/downbad-interface/issues/63) and [Infrastructure #44](https://github.com/shady-labs/downbad-interface/issues/44) use the existing seven skills. Only the dashboard shows optional adapter slots. Keep browser access user-led, including on older hosts. Release owner verifies discovery after merge and records the interactive Windows handoff separately. See the PR for fixture results. No change to installation IDs, scopes or MCP tools.

## Trial and ongoing invitations · 27 Dec 2026

[Web #132](https://github.com/shady-labs/downbad-interface/issues/132) keeps the 24-hour trial default. The admin offers ongoing hosting at invitation or during an active trial. The host alone approves it and the Windows service. Check the signed probe-v0.3.0 and the [synthetic conversations](tests/quality.md#delhi-pilot). Keep onboarding limited to seven published skills.

Release owner validates the catalog locally and remotely and checks the live labels after the API, Windows release and web deployment. Record results on the PR. A mismatch means stop before installation. Preserve Quick test as a separate option. No live invitation in QA.

## Catalog continuity · 27 Dec 2026

[Skills #37](https://github.com/shady-labs/downbad-skills/issues/37) under [web #125](https://github.com/shady-labs/downbad-interface/issues/125). Includes guided Delhi pairing from #40. Keep the publisher, seven IDs and saved CLI connections. [Evidence, onboarding scenarios and rollback](tests/continuity.md). The setup skill now explains passkey recovery without moving private enrollment links.

Local discovery, all seven metadata checks, fresh and upgraded copies, consent and target rules, CLI loopback rehearsal and public links passed. Synthetic checks do not prove physical prompts or customer login. Before closing, confirm the web, API and signed-agent gates and rerun remote discovery on merged master. Restore the previous source if discovery breaks. Keep [distribution #14](https://github.com/shady-labs/downbad-skills/issues/14) separate.

## Guided host pairing · 27 Dec 2026

[Web #132](https://github.com/shady-labs/downbad-interface/issues/132) keeps seven skill IDs. Only volunteers with a private invite use the guided Windows x64 path. No ID exchange. The host compares the locally displayed code before confirming. See [synthetic cases](tests/quality.md#delhi-pilot).

Check local and remote discovery, all seven validators and web labels. Release after the signed probe-v0.2.0, API and web checks pass. Coordinator owns private consent and cutoff. No live pairing as a deployment check. Fall back to the optional manual guide if unavailable. See PR for final evidence.

## New Delhi pilot · 27 Dec 2026

[Skills #38](https://github.com/shady-labs/downbad-skills/issues/38) under [web #132](https://github.com/shady-labs/downbad-interface/issues/132) keeps seven skill IDs. Setup handles the invited path. Infrastructure and monitoring redirect volunteer requests before any workspace action. [Synthetic conversations](tests/quality.md#delhi-pilot) cover refusal, withdrawal and incomplete evidence.

Seven skill validators, pinned local discovery, catalog and route checks passed. The loopback CLI rehearsal rejected unsupported email locally, recorded a fresh sample, created no duplicate and denied revoked access. These tests do not exercise a live volunteer. CI and remote discovery remain pending.

Release owner should verify the [probe](https://github.com/shady-labs/downbad-agent/issues/50) and [browser controls](https://github.com/shady-labs/downbad-interface/issues/134) before merging, then check remote discovery. Verify the signed Windows x64 release `probe-v0.1.0` before merging guidance. Invitations stay closed until the pilot operator enables them separately. Default to [Quick test](https://pninefive.xyz/delhi) if either is unavailable. No live host enrollment, installer or new skill listing is implied. Revert this guidance independently if controls drift.

## Distribution · 27 Dec 2026

Use the [pninefive setup guide](https://pninefive.xyz/get-started.md) for the current platform download and checksum. Existing CLI sessions and agent enrollments stay on their original trusted host. Keep using the installed skill IDs.

[Rebrand #116](https://github.com/shady-labs/downbad-interface/issues/116) settles the product name. Keep the existing publisher and skill IDs. Validate seven skills, rehearse onboarding and check remote discovery after merge. [Distribution #14](https://github.com/shady-labs/downbad-skills/issues/14) still owns publisher review and directory listings.

## pninefive rollout · 27 Dec 2026

[Epic #116](https://github.com/shady-labs/downbad-interface/issues/116) · Start with [the canonical guide](https://pninefive.xyz/get-started.md). Keep the seven installed skill names and publisher identifiers stable.

Seven quick validators, pinned discovery, catalog checks and the disposable CLI rehearsal passed. Verify remote discovery after merge.

The release owner verifies the API before the web rollout, then the agent source and skills. Track final deployment checks on the epic. Preserve previous hosts, published downloads, updater paths, migration guards and the single scheduler. Revert the affected PR or restore the last working deployment if needed.

## Current priorities and pending decisions

**Workspace audit · 27 Dec 2026 · In review.** Align seven skills with the companion interface and API. Confirm the new labels and recipient actions live before merging these instructions. The owner of this PR should verify remote discovery afterward. The host agent, assistant grants and external monitors remain separate. No CLI write or extra enrollment is needed to add coverage from a reporting server.

- Rehearse duplicate targets, private status previews, opted-out recipients and transient errors using [synthetic cases](tests/quality.md). Never use real mail or a production host for this check.
- Local checks passed for all seven quick validators, pinned skills discovery, catalog validation and the disposable CLI rehearsal against the matching API checkout. The fixture rejected an unsupported email rule locally, saw one fresh sample, kept the repeat plan empty and rejected revoked access. It sent no email.
- Check evidence on this PR and the [live board](https://github.com/orgs/shady-labs/projects/1/views/2) before briefing the team. The older snapshot below is historical.

**Documentation reminder · 26 Dec 2026.** The [PR workflow](.github/workflows/docs.yml) reads changed filenames and addition counts without checking out code. Opening, reopening and new commits trigger it. Editing the handoff in the PR description does not rerun it. Check the latest summary after pushing. An incomplete file list calls for manual review. Verify meaningful edits, per-push freshness and any shared roadmap change during review. See the workflow PR for fixture tests and rollout evidence. No branch rules change.

**Parallel work · 26 Dec 2026.** Read the [open PRs](https://github.com/shady-labs/downbad-skills/pulls) alongside the board for changes since this snapshot. Keep the [PR handoff](.github/pull_request_template.md) current on every push. This docs-only change follows the [coordination rules](AGENTS.md#keep-parallel-work-visible). Check its PR for test and merge evidence. The regional monitoring decision remains open.

**Snapshot · 26 Dec 2026.** Follow [Team updates](AGENTS.md#team-updates) and refresh the [live board](https://github.com/orgs/shady-labs/projects/1/views/2) before briefing a teammate. At review, no cards were In Progress. Older rollout notes below describe their own release dates.

- **Shipped** — Sprint 4.9 linked server and endpoint setup with [agent v1.5.0](https://github.com/shady-labs/downbad-agent/releases/tag/v1.5.0). Sprint 4.10 added verified email alerts, audited admin controls and branded messages ([web](https://github.com/shady-labs/downbad-interface/pull/91), [API](https://github.com/shady-labs/downbad-infra/pull/124), [setup guidance](https://github.com/shady-labs/downbad-skills/pull/30)). Provider acceptance was confirmed. Gmail rendering still needs recipient feedback.
- **P1 decision** — [Explain slow HTTP 200 checks and choose an India probe](https://github.com/shady-labs/downbad-infra/issues/125) was Todo / Later. A US East check took 567 ms against a 500 ms limit. Explain the warning first. Decide whether to trial a hosted Mumbai probe or a team-only Delhi test with the host owner’s permission, who owns it, the budget ceiling and how regional failures affect alerts. No provider, spend or sprint is approved.
- **Next numbered milestone** — Sprint 5 covers [asset inventory and findings](https://github.com/shady-labs/downbad-infra/issues/80) and the [security dashboard](https://github.com/shady-labs/downbad-interface/issues/54). The [roadmap](https://github.com/shady-labs/downbad-interface/blob/master/IDEAS.md#proposed-roadmap) keeps performance work conditional on measurements.
- **In this repo** — Describe only shipped monitoring options. [Public AI distribution](https://github.com/shady-labs/downbad-skills/issues/14) remains deferred until the product name, domain and publisher identity are settled. No marketplace submission is approved.

**Briefing verification** — All seven skill validators, local discovery and the isolated CLI onboarding rehearsal passed locally. Check the docs PR for hosted results. This update requires no release.

## God Mode and alert creation

Publish after the web picker and visit-aware API. Keep all sends and rule changes in the reviewed browser workspace. The recipient confirms privately. The assistant never accepts a verification link or assumes an administrator can verify an address. Recheck the seven skills and the alert scenarios in tests/quality.md. Revert these navigation hints if the dashboard rolls back.

## Sprint 4.10 · Email alerts

Roll out this guidance after the API and signed-in Alerts dashboard. Use [setup](skills/downbad-setup/SKILL.md) for the optional email workflow. The assistant can explain the steps. The user controls verification sends, rule changes and tests. Mailbox holders verify privately. Host enrollment, linking and notification consent remain independent. Keep email history out of the webhook MCP workflow.

Run the [synthetic prompts](tests/quality.md) and [CLI rehearsal](tests/onboarding.md), then verify seven-skill discovery locally and after merge. API and browser tests must use fake delivery. If Brevo is unavailable, leave email unconfigured and preserve existing webhook routing. Revert this guidance if the dashboard contract changes. No CLI or agent release is needed.

## Agent v1.5.0

The [agent release](https://github.com/shady-labs/downbad-agent/releases/tag/v1.5.0) supports one public endpoint in the enrollment process environment. Pull versions and hashes from the live setup guide. A new Windows elevation or older installer may require entering the endpoint in the browser. Keep **Both** selected and deny a mismatch. Publish after the API and web pins are verified. Validate all seven folders, run the CLI loopback rehearsal and confirm remote discovery. If prefill becomes unavailable, retain the user-entered browser flow.

## Sprint 4.9 · One approval for server health and uptime

[Setup](skills/downbad-setup/SKILL.md) handles **Both**. A supported installer can propose the exact public endpoint only for enrollment via `DOWNBAD_MONITOR_TARGET`. Check the [live guide](https://pninefive.xyz/get-started.md) for release support and hashes. An older installer can use the endpoint field in the browser. The user approves the exact workspace, host and check. A first report triggers private creation or reuse and linking. A running service, accepted sample, link and availability result are separate evidence.

Release these instructions last. Verify the deployed API, web approval and published installer support or browser fallback first. Keep the original server during recovery and use **Add uptime coverage** for an existing reporter. Revert only these guidance changes if the behavior becomes unavailable. Avoid stale hashes, duplicate writes, assistant-controlled approval or exposure of private endpoints.

Local verification passed all seven skill validators, catalog discovery, the CLI loopback fixture and the agent target and combined enrollment tests. No customer machine or cloud account was used.

See [test cases](tests/quality.md) and [rehearsal boundaries](tests/onboarding.md). Validate the seven local skills and catalog and repeat discovery against the published repository after merge. The disposable CLI rehearsal exercises the separate project workflow. Browser and agent tests own combined enrollment.

## Sprint 4.8 · Target-aware monitoring

[Setup](skills/downbad-setup/SKILL.md) routes by intended host and coverage. Preserve the private headless flow from [agent #35](https://github.com/shady-labs/downbad-agent/pull/35) and the verified host permissions. The optional source checks add no privileges or binaries. Confirm both sides of a link in a signed-in workspace. Never substitute endpoint uptime for the agent's first report or assume the assistant can access a remote VM.

Publish guidance only after dashboard links, cloud selection and the agent target guide are available. Validate the seven local and remote catalog entries, the [synthetic prompts](tests/quality.md) and the disposable [onboarding fixture](tests/onboarding.md). All seven skill validators and local discovery passed. The v1.1.2 disposable CLI fixture confirmed one new reading, no duplicate on repeat and denial after revocation. No production credentials or cloud changes are needed. Revert these instructions if product labels or permissions regress.

## Agent lifecycle · v1.4.0

Merge only after [API #117](https://github.com/shady-labs/downbad-infra/pull/117), [agent #33](https://github.com/shady-labs/downbad-agent/pull/33), published signed v1.4.0 assets and verified installer pins in both the API and web guide. The gateway must preserve the running version header. Keep release hashes in the live guide. Existing hosts use their own Agent updates command once. Do not rerun enrollment.

Setup now discloses the Windows SYSTEM task, macOS user session and Linux Docker operator requirements. The infrastructure skill distinguishes monitoring, scheduled checks, manual application and rollback. Neither skill grants browser control or assistant access.

Local catalog discovery and both validators passed for all seven skills. The CLI v1.1.2 loopback exercise covered read-only planning, one approved change, a fresh check, a no-op repeat and revoked access. A separate disposable Chrome and API run with simulated reporter requests verified continuity, settings and failure states. It did not execute host installation commands. Use [synthetic prompts](tests/quality.md) to review operator decisions. After merge verify remote discovery and refresh installed skill copies. Revert this guidance first if the product rollout is reversed.

## Sprint 4.7 · Product quality

[Agent reliability](https://github.com/shady-labs/downbad-agent/issues/28) covers machine-only setup and recovery. [Monitoring reliability](https://github.com/shady-labs/downbad-infra/issues/99) explains stale and partial observations. [Customer experience](https://github.com/shady-labs/downbad-interface/issues/72) separates websites, manual status, machines and assistant grants.

The agent v1.3.1 release and API quality contract are verified. Ship after the matching web guide. Use #developers?cli for the CLI installer and #developers?api for keys. Test fixtures use disposable observations only. Local discovery, skill validation and the matching Go CLI rehearsal cover the catalog, a new reading, empty repeat plan and denied access. Remote discovery is a post-merge check. Revert guidance before reverting product links. Refresh installed copies manually. No service, credential or access change accompanies a skill update.

## Sprint 4.6 · Onboarding and product clarity

Ship after /connect, the signed v1.3.0 agent and the matching public guide. The setup skill distinguishes machine monitoring, workspace questions and project changes. Never use existing browser cookies as implicit permission. On fallback the operator enters the code privately. Refresh installed skills after release. Roll back this guidance before reverting web pins.

Run tests/onboarding.py with the API repo’s CLI and validate all seven catalog entries. The CLI fixture checks repeat plans and revocation. Native installs are exercised separately in agent CI.

## Browser enrollment · v1.2.1

Publish after [interface #69](https://github.com/shady-labs/downbad-interface/pull/69) serves the six verified v1.2.1 downloads. The seven skills passed catalog validation and the disposable CLI onboarding exercise passed. The user handles browser approval. On failure read the terminal message locally and check existing installations before retrying. The disposable project onboarding exercise covers creation, no-op reconciliation and revocation. Revert the instructions if reverting the agent pins.

## Assistant approvals

The consent rule travels with each standalone skill. Keep access checks and browser decisions independent. Run the access transcripts and catalog validator before publishing. Refresh installed skills to pick up these instructions. Revert the skill update for rollback. Verify native choices and chat fallback separately in the target client. Automated tests check the instructions, not the rendering in third-party clients.

## Machine setup

Agent v1.2.0 and interface aeed07a are live. Both public origins returned the verified six download pins, machine prompt and healthy application. Verify the command uses enroll and the Windows path requires no policy changes. Keep the [host guide](https://pninefive.xyz/get-started.md) authoritative for platform detection and checksums. Confirm discovery lists seven skills and that downbad-setup routes machines before project login. A disposable browser and API rehearsal covered all three platforms with synthetic reports. No customer installs or keys were used. Revert this guidance before reverting the native guide.

## Sprint 4.5 · project onboarding

Ship after the compatible API, CLI and Developers UI. Validate the seven skills and run the [loopback exercise](tests/onboarding.md) with the matching CLI. The fixture simulates permission decisions. Browser consent and real token revocation are tested separately in the API and web suites. Confirm remote discovery after merge. On regression revert the setup guidance and retain the scoped-key route. Public marketplace work remains deferred.

## Sprint handoff

Sprint 4.4 adds [five synthetic access cases](tests/access.md) to each independent skill. Run discovery and the validator, then check the assistant response against each transcript. Record any failures privately. The CI check covers instruction presence only. No live credentials are needed.

Follow [team updates](AGENTS.md#team-updates). Lead with the goal and one line per epic across repos. Flag decisions and blockers up front. Keep detailed verification and rollout evidence below the summary or in linked PRs.

The pinned CLI found all seven skills. The catalog check and seven individual skill validations passed. No skill content changed. Check the current PR and master runs for final results.

[Sprint epics](https://github.com/orgs/shady-labs/projects/1/views/1) · [All issues](https://github.com/orgs/shady-labs/projects/1/views/2) · [Delivery procedure](AGENTS.md#sprint-delivery)

The roadmap groups existing issues under cross-repository epics. The two performance epics belong to Sprint 5.5. Start with [Sprint 4.4](https://github.com/orgs/shady-labs/projects/1/views/3) for hardening and [Sprint 4.5](https://github.com/orgs/shady-labs/projects/1/views/4) for onboarding. The independent release decision in shady-labs/downbad-infra#25 gates browser authorization. Check live blockers before starting.

At each handoff record the sprint, epics, active PRs and owners, verified revisions, checks run or skipped, remaining dependencies and the next safe release step. This change only documents coordination. No sprint features or releases are included.

Validate every SKILL.md and the seven-skill catalog against the published API and CLI. Exercise changed examples with synthetic data. Verify remote discovery after merge. Publish guidance for new features only once the corresponding product behavior is available.

## GitHub Actions

[GitHub Actions](.github/workflows/ci.yml) runs on pull requests to master, pushes to master and manual runs. All seven skills passed the local skill-creator validator and discovery checks. The Go CLI validated the monitoring YAML offline. Confirm GitHub discovery after merge. Check the current PR and master runs on GitHub. Branch protection remains unchanged.

Seven independently installable Markdown workflows for Sprint 4. Dependencies are the published Go CLI and read-only MCP integration in shady-labs/cockblock-api, plus onboarding and developer settings in shady-labs/cockblock. No runtime service, database or build step belongs here.

All seven skills passed local skill-creator validation. The skills.sh CLI discovered all seven from the local repository. The native CLI accepted the sample monitoring YAML. Publication pending at initial preparation. After the API, web and skills releases, verify `npx skills add shady-labs/downbad-skills --list`, the links in the README and a scoped read-only request. Installation grants no credentials. Document any contract changes alongside the affected skill.
