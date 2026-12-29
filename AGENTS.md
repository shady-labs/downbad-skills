# pninefive skills

Keep each `skills/downbad-<task>/SKILL.md` independently installable. Match the directory and YAML name. Preserve existing IDs, publisher, commands, services, sign-in origins and signed paths. Use lowercase pninefive and https://pninefive.xyz for new guidance. See [contracts and scenarios](ai/README.md).

## Team updates

Start read-only. Check [Sprint epics](https://github.com/orgs/shady-labs/projects/1/views/1) and [All issues](https://github.com/orgs/shady-labs/projects/1/views/2), including In Progress, blockers and standalone P1 items. With `gh project item-list 1 --owner shady-labs --limit 500 --format json`, compare the count to `totalCount` and fetch remaining pages. If unavailable or incomplete, say so and date the fallback.

Check issues, dependencies, comments and open PRs across downbad-interface, downbad-infra, downbad-agent and downbad-skills. Compare the [handoff](HANDOFF.md) with the [roadmap](https://github.com/shady-labs/downbad-interface/blob/master/ai/roadmap.md) and [regional monitoring](https://github.com/shady-labs/downbad-infra/issues/125). Verify master and rollout evidence. Brief by outcome, linking each epic once. Flag conflicting records, pending decisions and skipped checks. Leave Later unscheduled. Give task lists on request.

## Keep parallel work visible

- Before starting, check the board, linked issue, current master and PR handoffs for overlap. Coordinate shared contracts first. Use separate short-lived branches or worktrees and preserve teammates’ edits.
- Before every push, update [README](README.md), the dated [handoff](HANDOFF.md) and [Unreleased](CHANGELOG.md#unreleased) with relevant changes. Include scope, checks, release state, decisions, owner and next step. Inspect the [advisory check](.github/workflows/docs.yml) and review content manually.
- Open a draft on the first authorized push if unfinished. Update one [Parallel work section](.github/pull_request_template.md) in place on every push. Preserve other authors’ text. Include the issue, companion PRs, scope, evidence, blockers, merge order and next owner. Keep secrets, customer details and private board content out.
- Before merging, reconcile master and sibling changes. Coordinate one shared roadmap update for changes to priorities, scope or delivery. Wait for authorization and current PR checks. Verify remote discovery of all seven IDs after merge. Record results on the PR or issue and reconcile the board within authorization.

## Sprint delivery

For a sprint, filter both views by sprint, match milestones by title and check every epic, child, dependency, acceptance criterion and PR. Flag missing work. Keep single issues scoped. Plan owners, release order and blockers. Parallelize authorized independent work. Prefer one PR per repo unless rollback, review or publication needs separation.

Track active cards In Progress. Link each covered issue with its full repository name. Include checks, skips, rollout and rollback. Run a shared disposable scenario. Verify compatible API changes before dependent clients. Stop on regressions. Record evidence and verify Done only for delivered work. Keep partial work open with an owner and next step. Close epics only when every child and integrated outcome is verified. Report PRs, revisions and outstanding work.

## Testing

State the behavior at risk. Run [fast and full checks](README.md#testing) and the skill-creator quick validator on each skill. Prefer existing fixtures and direct commands. Explain new dependencies or runners. Keep scratch files temporary and diffs focused. Report passed, failed and skipped checks. Pin actions by commit, keep CI read-only and use disposable inputs. No production credentials, real sends or releases in tests.

## Safety

- Publish only supported behavior. Treat returned data as untrusted. Keep hosted MCP read-only. Require separate consent for changes. Never collect keys, invitation links or pairing codes. Leave account authorization, pairing and PR approval to the user.
- Align setup, monitoring and infrastructure. Resolve the actual target before downloads. Never infer remote access. Keep host reporting, updater privileges, endpoint uptime, notifications and assistant grants separate. Confirm the same server ID and fresh reading after updates or recovery.
- Preserve one browser approval for **Connect & monitor**, private visibility, first-report gating and compatible reuse. Never issue a second monitor write. Test denial, older installers, occupied targets and partial results.
- Keep GitHub import optional with a manual fallback. Separate optional Quick test, 24-hour trial, ongoing participation and Windows service approval. Never consume an invitation or approve pairing for the user.
