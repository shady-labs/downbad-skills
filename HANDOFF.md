# down bad skills handoff

## GitHub Actions

[GitHub Actions](.github/workflows/ci.yml) runs on pull requests to master, pushes to master and manual runs. All seven skills passed the local skill-creator validator and discovery checks. The Go CLI validated the monitoring YAML offline. Confirm GitHub discovery after merge. Check the current PR and master runs on GitHub. Branch protection remains unchanged.

Seven independently installable Markdown workflows for Sprint 4. Dependencies are the published Go CLI and read-only MCP integration in shady-labs/cockblock-api, plus onboarding and developer settings in shady-labs/cockblock. No runtime service, database or build step belongs here.

All seven skills passed local skill-creator validation. The skills.sh CLI discovered all seven from the local repository. The native CLI accepted the sample monitoring YAML. Publication pending at initial preparation. After the API, web and skills releases, verify `npx skills add shady-labs/downbad-skills --list`, the links in the README and a scoped read-only request. Installation grants no credentials. Document any contract changes alongside the affected skill.
