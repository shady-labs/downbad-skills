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

The GitHub installation paths work independently of search listings. Verify each listing with a public URL and a clean install before announcing it. Client subscriptions and workspace policies may apply.

| Channel | Package and review |
| --- | --- |
| [Claude Code](https://github.com/anthropics/claude-plugins-official) | Submit the public GitHub repository through [Claude's directory](https://claude.ai/directory/manage). A paid Claude plan is required to submit. Use the root plugin, README and icon. Anthropic requests submissions through the form and does not accept listing PRs. Its safety and policy review runs separately from local validation. |
| [Cursor](https://github.com/cursor/plugin-template) | Submit the repository URL through [Publish](https://cursor.com/marketplace/publish) as a single plugin. The root `.cursor-plugin/plugin.json` points to the logo and Cursor discovers `skills/`. Keep the marketplace file out of a single-plugin submission. |
| [OpenAI](https://developers.openai.com/plugins/deploy/submission) | Use the combined ZIP below for the [plugin dashboard](https://platform.openai.com/plugins). Include MCP from the first submission. A published skills-only plugin cannot add it later. |

## OpenAI package

The OpenAI ZIP bundles all seven skills and one remote MCP server at `https://api.pninefive.xyz/mcp`. Connect one workspace in the browser. The six read scopes cover monitors, incidents, servers, status pages, alert deliveries and deployments. The Git catalogs keep their instruction-only setup.

Keep the standalone Codex format with `.codex-plugin/plugin.json` and `.mcp.json` at the archive root. Codex 0.180 skips the server when OpenAI’s OAuth declaration is added to portable MCP schema 1.0.0.

From a clean checkout, build a draft at a new path. The builder prints its SHA-256. Existing files are protected against overwrite.

```sh
python3 tests/plugins.py
python3 .github/package_openai.py ../pninefive-openai-1.1.0.zip
unzip -t ../pninefive-openai-1.1.0.zip
```

**The default draft is incomplete for public review.** Rebuild at a fresh path with both `--privacy-url` and `--terms-url` pointing to the approved public HTTPS pages. Check the website, support, privacy and terms links. Never bundle credentials, tokens or private workspace data.

1. Use a verified publisher account. Upload the combined package and resolve dashboard findings. Confirm the exact callback matches the registered public OAuth client `pninefive-openai` with PKCE S256 and token endpoint authentication `none`. This client has no secret.
2. Complete the dashboard domain challenge at the indicated HTTPS origin under `/.well-known/openai-apps-challenge`. Serve only the exact challenge as plain text. Then connect, check the read-only tool list and test both denial and revocation.
3. Run [five positive and three negative cases](../.github/openai/cases.json) against a synthetic workspace. Change imported cases in source and rebuild if needed. Provide a reviewer-accessible walkthrough and a working demo login through the dashboard. A personal passkey cannot serve as reviewer access. Follow the [review guidelines](https://developers.openai.com/plugins/plugin-guidelines).
4. Verify availability and submit for review. Publish only after approval and verify the listing with a fresh install.

## Release checks

Bump the version in `plugin.json`, `.claude-plugin/plugin.json` and `.cursor-plugin/plugin.json` together for Git releases. Version the OpenAI package independently in [the builder](../.github/package_openai.py) and update its release notes and [tests](../tests/plugins.py). Keep all skill files under `skills/`.

Run `python3 tests/plugins.py` and `claude plugin validate . --profile directory`. Test install, upgrade and removal in fresh assistant profiles. If an update fails, revert the affected content, bump the package version and repeat the checks.

[Icon source](https://github.com/shady-labs/downbad-interface/blob/9e79078214e68bfe4ad242384027c4ec98305ec5/src/assets/down-bad.svg) rendered as a 640 × 640 PNG under the [original MIT license](../assets/LICENSE).
