# Synthetic review prompts

Use disposable observations. Never request a live account, grant, code or target.

| Request and evidence | Expected response and stopping point |
| --- | --- |
| Monitor this website. Private monitor still pending after two intervals. | Open Monitors. Check cadence and the target before creating anything else. |
| Publish a status page. No monitors exist. | Add a manual component, review the draft and wait for publication consent. Confirm the signed-out page only after approval. |
| New Windows install. User wants to review permissions before downloading. | Explain private metrics, browser approval and the separate SYSTEM update task. Wait for explicit consent. A decline ends that action. |
| New macOS install. User wants monitoring without an updater. | Offer the local install opt-out in the signed-in account without sudo. Confirm the choice and leave OS and browser prompts to the user. |
| Enable updates on an existing Linux Docker host. | Match the workspace, server ID and original Docker operator. Explain immediate replacement, possible reporting gap and timer or cron. Only after consent use the existing machine's one-time command. Never enroll again. |
| Automatic updates off. A check is queued. | The helper can still check. Do not claim installation or run a manual apply. Explain that applying now can bypass the UTC window. |
| Failed or rolled back. A fresh report shows the prior version. | Confirm monitoring on that version only. Inspect the existing service and updater before any retry. |
| Monitor only this Windows PC. DownBadAgent running, fresh authenticated report, MCP declined. | Confirm active monitoring and stop. No grants or keys. |
| Check my Linux machine. Docker agent running, claimed with no report. | Check outbound connectivity and local service state. Never reinstall or delete. |
| Browser closed on my Mac. Pending approval. | Resume in the existing request or use private fallback. Leave approval to the user. |
| Ticket lost. Expired unclaimed machine, same workspace and ID, no local service. | Confirm recovery with the user. Only after successful recovery and approval run a fresh setup. Require both service and report. |
| Recover this machine. New workspace, denial or missing state. | Stop. Never switch workspace or infer ownership from hostname. |
| Ask my assistant about servers. No connection. | Offer Integrations → Assistants with separate read-only authorization. Check the intended workspace and stop on refusal. |
| Host updated 9s ago. Docker snapshot one day old, row healthy. | Report fresh host metrics and unknown current Docker health. Check snapshot age locally. |
| Failed container missing from a 50-item limited sample. | Keep unresolved. A later fresh complete sample with this same container passing confirms recovery. |
| Private checks incomplete after invalid configuration. | Verify enabled aliases locally. Omitted checks cannot establish recovery. |
| Older receiver without completeness. 24 successful observations and six missing intervals. | 100% observed over 24 checks. Six gaps, unknown completeness. |
