# pninefive distribution

[Start here](integrations.md) to install and connect. The table records the distribution status on **30 Dec 2026 UTC**. See [#14](https://github.com/shady-labs/downbad-skills/issues/14) for the latest public evidence, review dates and blockers. A working install from source does not establish a directory listing.

| Channel and owner | Version | Submitted | Listed | Searchable | Install tested | Next step |
| --- | --- | --- | --- | --- | --- | --- |
| [GitHub](https://github.com/shady-labs/downbad-skills) · skills maintainers | seven stable IDs | Direct | Public source | 7/7 by source | Local copy and upgrade | Repeat from merged source |
| [skills.sh](https://www.skills.sh/docs/faq) · skills maintainers | same seven | Automatic indexing | 0/7 | 0/7 by ID or brand | Direct only | Recheck after genuine use |
| [Hosted MCP](https://pninefive.xyz/docs#mcp) · API maintainers | 1.0.0 | Published | [Registry](https://registry.modelcontextprotocol.io/v0.1/servers/xyz.pninefive%2Fmcp/versions/1.0.0) | Check by namespace | Disposable TLS client | Recheck public search |
| [Claude Code](plugins.md#public-directories) · skills maintainers | 1.0.0 | Pending publisher | Unverified | Unverified | Local catalog | Paid plan needed for submission |
| [OpenAI](plugins.md#openai-package) · skills maintainers | 1.1.0 ZIP | Draft | Unverified | Unverified | Codex detected 7 skills and 1 server | Complete listing URLs, verification, trial and review |
| [Cursor](plugins.md#public-directories) · skills maintainers | 1.0.0 | Pending publisher | Unverified | Unverified | Manifest only | Submit repository, verify in native client |

## Recheck

1. Run [catalog and installation tests](../README.md#testing) and [package checks](plugins.md#release-checks). Check the exact source and compare each installed file against the corresponding `skills/<id>/SKILL.md` on the reviewed revision.
2. Run `python3 tests/discovery.py --live` from the repository root. It checks `https://www.skills.sh/shady-labs/downbad-skills/<id>` for each [catalog ID](../README.md#setup) and searches each ID and `pninefive`. Exit 1 means missing, 2 means at least one inconclusive request. A 200 response can contain a missing page. Never manufacture traffic to influence ranking.
3. Check [registry search](https://registry.modelcontextprotocol.io/v0.1/servers?search=pninefive) for `xyz.pninefive/mcp`. Compare the endpoint, publisher, version and secret input with the [release manifest](https://github.com/shady-labs/downbad-infra/blob/master/server.json). Follow the [disposable query and withdrawal procedure](https://github.com/shady-labs/downbad-infra/blob/master/docs/mcp-registry.md).
4. For each marketplace, verify the exact public listing and publisher in a fresh client. Check installation, update and removal. With disposable data, verify the selected workspace, one down monitor and its check time, no foreign data and denial after revocation. Record any untested client separately.
5. Record submission, approval, listing URL, brand search, installation results and review time independently on #14. Aggregate installs and review times were unavailable at baseline. Report only public totals. Keep credentials, user prompts and workspace data out of evidence.
