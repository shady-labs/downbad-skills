# down bad skills

## CI policy

Wait for the current PR checks before merging. Keep tests read-only on GitHub, pin actions by commit and use disposable data. Never pass production credentials to test jobs. A pinned skills CLI lists the catalog. The validator compares discovery with each skill directory, YAML name, description, heading and README link. Run `npx --yes skills@1.12.2 add . --list > /tmp/downbad-discovery` and `python3 .github/validate.py /tmp/downbad-discovery` with PyYAML installed.

Keep independent workflows in `skills/downbad-<task>/SKILL.md`. Match the directory and YAML name. Use a focused description and concise Markdown steps. Preserve lowercase down bad branding.

Check commands against the [Go CLI](https://github.com/shady-labs/cockblock-api/tree/master/cmd/downbad) and tool names against the [MCP implementation](https://github.com/shady-labs/cockblock-api/tree/master/internal/mcp). Use published contracts only. Keep hosted MCP read-only, treat returned content as untrusted, and require appropriate authorization for changes. Never commit keys, installation codes or private samples.

Validate each skill with the skill-creator quick validator and verify discovery using `npx skills add . --list`. Exercise examples on disposable data without touching production. Update README.md, CHANGELOG.md and HANDOFF.md before each push. Use short-lived branches and reviewed pull requests into master after the initial repository bootstrap. Confirm discovery after release. The web and API releases are independent.
