---
name: downbad-setup
description: Connect an existing project to down bad for the first time, choose public checks, and verify monitoring in the intended workspace.
---

# Set up down bad

1. Check the [onboarding guide](https://cockblock.vercel.app/get-started.md) and inspect the project's deployment configuration, route declarations and existing `downbad.yaml`. Skip secret files. Identify the stable production origin and a lightweight public GET endpoint. Preview URLs and host-only services need different treatment.
2. Run `downbad health` for service readiness. For workspace access use `downbad login` at the user's own terminal, or a previously configured scoped key. Verify the intended slug using `downbad status --json` with monitors:read. Never solicit a key or installer command in chat.
3. If a file is missing, use `downbad init` and replace the example URL. Pin `workspace` to the intended slug. Start with one check at 120s. Keep private checks behind the infrastructure agent. Do not publish the monitor or register alerts unless requested.
4. Run `downbad validate` and `downbad plan --json`. Show the proposed targets, visibility and workspace. Only use `downbad apply --yes` with authorization for the proposed changes and matching write permissions. After a partial error, inspect state before retrying.
5. Check the plan is empty and inspect `downbad monitors list --json`. Distinguish created, waiting for a sample, and operational. Give the owner a [workspace link](https://cockblock.vercel.app/app) and mention any access or coverage still needed.
