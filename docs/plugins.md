# pninefive plugins

Follow the [integration guide](integrations.md) to install from GitHub and connect one workspace. Use only one copy of each skill per assistant. For [Claude Code](https://code.claude.com/docs/en/plugin-marketplaces) 2.1.275 or later you can also run `/plugin install pninefive --marketplace shady-labs/downbad-skills` in chat.

Restart the assistant. Try “My endpoint returned HTTP 200 in 900 ms. The threshold is 500 ms. Explain the result using only these numbers.” Expect a latency warning without a claim about current availability. A live diagnosis needs fresh evidence.

## Update or remove

| Client | Refresh the Git source and update | Uninstall |
| --- | --- | --- |
| Claude Code | `claude plugin marketplace update shady-labs` then `claude plugin update pninefive@shady-labs` | `claude plugin uninstall pninefive@shady-labs` |
| Codex | `codex plugin marketplace upgrade shady-labs` then `codex plugin add pninefive@shady-labs` | `codex plugin remove pninefive@shady-labs` |

Restart after changing versions. To forget the catalog too, run `claude plugin marketplace remove shady-labs` or `codex plugin marketplace remove shady-labs`. Revoke any separate workspace connection in pninefive. For an individual installation use `npx --yes skills@1.12.2 remove` and select only the intended skill and scope.

## Public directories

The GitHub installation paths work independently of search listings. Verify each listing with a public URL and a clean install before announcing it. The linked submission guides specify no submission fee. Client subscriptions and workspace policies may still apply.

| Channel | Package and review |
| --- | --- |
| [Claude Code](https://github.com/anthropics/claude-plugins-official) | Submit the public GitHub repository through [Claude's directory](https://claude.ai/directory/manage). Use the root plugin, README and icon. Anthropic requests submissions through the form and does not accept listing PRs. Its safety and policy review runs separately from local validation. |
| [Cursor](https://github.com/cursor/plugin-template) | Submit the repository URL through [Publish](https://cursor.com/marketplace/publish) as a single plugin. The root `.cursor-plugin/plugin.json` points to the logo and Cursor discovers `skills/`. Keep the marketplace file out of a single-plugin submission. |
| [OpenAI](https://developers.openai.com/plugins/deploy/submission) | Upload the skills-only ZIP in the [plugin dashboard](https://platform.openai.com/plugins) with a verified publisher identity as an organization owner or with Apps Management Write permission. Review the publisher, listing and availability, submit, then publish after approval. OpenAI currently cannot add MCP later to a skills-only submission. Keep the hosted server separate. |

## Release checks

Bump the version in `plugin.json`, `.claude-plugin/plugin.json` and `.cursor-plugin/plugin.json` together when releasing skill changes. Keep all skill files under `skills/`. Run these checks from a clean checkout of the release commit.

```sh
python3 tests/plugins.py
claude plugin validate . --profile directory
git archive --format=zip -o ../pninefive.zip HEAD plugin.json LICENSE assets/icon.png assets/LICENSE 'skills/*/SKILL.md'
unzip -l ../pninefive.zip
```

Check the ZIP contains only the root manifest, seven skill files, icon and both licenses. Test install, upgrade and removal in fresh assistant profiles. If an update fails, revert the affected content, bump the package version and repeat the checks.

[Icon source](https://github.com/shady-labs/downbad-interface/blob/9e79078214e68bfe4ad242384027c4ec98305ec5/src/assets/down-bad.svg) rendered as a 640 × 640 PNG under the [original MIT license](../assets/LICENSE).
