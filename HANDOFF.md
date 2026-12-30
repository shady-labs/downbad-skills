# pninefive skills handoff

## Current priorities and pending decisions

**30 Dec 2026 UTC** · [First security report #5](https://github.com/shady-labs/downbad-skills/issues/5) extends the existing investigation skill for [automatic website checks](https://github.com/shady-labs/downbad-infra/issues/184). Use a visible report, a redacted excerpt or existing scoped reads. No new tool, permission, package publication or eighth skill.

- Local metadata, plugin tests, discovery, isolated installs and upgrades, and loopback CLI onboarding passed. [Synthetic review](tests/quality.md#first-security-report) covers a healthy site with certificate risk and missing DNS coverage. No live account test. The release owner verifies all seven remote IDs after merge and records results on the PR. Revert the skills PR if discovery or reporting regresses.

**30 Dec 2026 UTC** · [Discovery #14](https://github.com/shady-labs/downbad-skills/issues/14) now has a separate [OpenAI 1.1.0 build](docs/plugins.md#openai-package). Deploy the [OAuth API](https://github.com/shady-labs/downbad-infra/blob/master/docs/openai-oauth.md) first. The Git catalogs stay at 1.0.0. No agent, CLI or web release is needed.

- A clean Codex 0.180 profile detected seven skills and one MCP server from the standalone ZIP. The portable format dropped the server. Keep the archive test and repeat installation after packaging changes.
- Release owner to obtain approved policy URLs, confirm the callback, complete domain verification, test real connection and revocation on a disposable project and supply reviewer access and a walkthrough in the dashboard. No OpenAI submission yet. Keep the epic open for independent marketplace results.

**30 Dec 2026 UTC** · Planned Sprint 5.5 [Linux and Docker detection](https://github.com/shady-labs/downbad-agent/issues/17) in the [shared roadmap](https://github.com/shady-labs/downbad-interface/blob/master/IDEAS.md). [Skills #51](https://github.com/shady-labs/downbad-skills/issues/51) belongs to [private dashboard #54](https://github.com/shady-labs/downbad-interface/issues/54) and waits for [the review screen contract](https://github.com/shady-labs/downbad-interface/issues/26). [Website checks](https://github.com/shady-labs/downbad-infra/issues/184) and [skills #5](https://github.com/shady-labs/downbad-skills/issues/5) proceed separately.

- Skills maintainers should extend the existing investigation workflow using only authorized visible evidence. Explain source, age, gaps and the next verification step. Keep private details out of public drafts and preserve all seven IDs and MCP scopes.
- Planning only. Synthetic walkthroughs, refusal checks and the [pilot review](https://github.com/shady-labs/downbad-infra/issues/201) remain pending. No collector or new assistant access is approved.

**30 Dec 2026 UTC** · [AI discovery #14](https://github.com/shady-labs/downbad-skills/issues/14) covers the [integration guide](docs/integrations.md), [channel status](docs/distribution.md) and [MCP Registry work](https://github.com/shady-labs/downbad-infra/pull/189). Muktanshu owns the frontend. No host or CLI update required.

- Claude Code and Codex installed, upgraded and removed the 1.0.0 plugin in isolated profiles. Cursor passed template validation only. Direct discovery found seven skills. The initial skills.sh check found none indexed.
- Release owner verifies master installs, registry publication and independent directory submissions on #14. Keep it open until public search and clean installs are verified. Use the [release checklist](docs/plugins.md#release-checks) to update or roll back the package. Revoking a workspace connection remains separate.

### Previous work


**29 Dec 2026 UTC** · [Production cleanup #157](https://github.com/shady-labs/downbad-interface/issues/157) covers the skills work here. The release owner should check the [live board](https://github.com/orgs/shady-labs/projects/1/views/2) and [open PRs](https://github.com/shady-labs/downbad-skills/pulls) before reporting delivery.

- [First pass](https://github.com/shady-labs/downbad-skills/pull/46) covered validation and replacement tests. This pass edits all seven installed SKILL.md files. Keep each independently usable. Check access, explicit approval, refusal and private verification in each before changing shared wording.
- Check the [setup guide](skills/downbad-setup/SKILL.md) alongside infrastructure and monitoring. Keep existing hosts out of enrollment, confirm an exact endpoint before linking, and treat GitHub PR review, email and probe consent as separate requests.
- Run [full checks](README.md#full-checks) with the matching Go CLI. Discovery and isolated installation test file delivery. The loopback rehearsal covers CLI behavior. Neither verifies live consent or sends email.
- The PR owns CI and rollout evidence. After merge, run `npx --yes skills@1.12.2 add shady-labs/downbad-skills --list` and confirm all seven IDs. If discovery regresses, revert this PR and recheck. No binary, deployment or permission change is needed for skills.
- After the agent package move, verify both TestEnrollmentTarget and TestCombinedEnrollment using [the rehearsal](tests/onboarding.md).
- Preserve [setup clarity](https://github.com/shady-labs/downbad-interface/issues/150), optional GitHub import and manual fallback. Keep [marketplace distribution](https://github.com/shady-labs/downbad-skills/issues/14) separate.

[Contract map](ai/README.md) · [Testing](README.md#testing) · [Prior handoff and rollout evidence](https://github.com/shady-labs/downbad-skills/blob/aa9188c32fe378ca78b3fff9e87be6ff373caafa/HANDOFF.md) · [Changelog](CHANGELOG.md)
