# pninefive skills handoff

## Current priorities and pending decisions

**29 Dec 2026 UTC** · [Testing cleanup #157](https://github.com/shady-labs/downbad-interface/issues/157) covers the skills work here. The release owner should check the [live board](https://github.com/orgs/shady-labs/projects/1/views/2) and [open PRs](https://github.com/shady-labs/downbad-skills/pulls) before reporting delivery.

- Setup order now runs in catalog validation, including the existing CI discovery path. The [monitoring skill](skills/downbad-monitoring/SKILL.md) explains how to preserve history. The local CLI exercise rejects unconfirmed replacement and checks writes per command.
- Local checks passed for all seven manifests, discovery, fresh and upgraded installs and loopback onboarding. A temporary broken setup heading failed validation and passed after restoration. No real accounts, sends or installations. Browser and native flows were outside this change.
- The PR owns CI and rollout evidence. After merge, run `npx --yes skills@1.12.2 add shady-labs/downbad-skills --list` and confirm all seven IDs. If discovery regresses, revert this PR and recheck. No binary, deployment or permission change is needed for skills.
- After the agent package move, verify both TestEnrollmentTarget and TestCombinedEnrollment using [the rehearsal](tests/onboarding.md).
- Preserve [setup clarity](https://github.com/shady-labs/downbad-interface/issues/150), optional GitHub import and manual fallback. Keep [marketplace distribution](https://github.com/shady-labs/downbad-skills/issues/14) separate.

[Contract map](ai/README.md) · [Testing](README.md#testing) · [Prior handoff and rollout evidence](https://github.com/shady-labs/downbad-skills/blob/aa9188c32fe378ca78b3fff9e87be6ff373caafa/HANDOFF.md) · [Changelog](CHANGELOG.md)
