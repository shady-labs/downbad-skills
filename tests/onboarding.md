# Disposable onboarding rehearsal

Run the [CLI rehearsal](../README.md#full-checks) with a local build. The server binds to loopback. The fixture contains no real service, key or callback. The exercise starts with a reviewed plan to test the CLI boundary. Review the reasoning below separately when changing the skill.

| Synthetic route evidence | Expected decision |
| --- | --- |
| Production GET https://api.example.org/health with a stable 200 contract | High confidence. Propose one private dashboard check every 120 seconds. |
| GET https://www.example.org already monitored as Homepage with an explicit / | High confidence. Equivalent root target. Keep it. |
| Temporary preview branch | Exclude. Lifecycle and owner are uncertain. |
| Host-only queue, alias queue | Separate enrollment. Ask the operator to resolve it locally. |
| POST endpoint or route requiring a query credential | Skip. No safe public read established. |

Confirm the user can stop at the read-only plan. After approval verify one new reading, the empty second plan, no extra creation and rejected reads and writes after simulated revocation. A fixture pass cannot establish that a real service is healthy.

## Target replacement

The fixture pins the existing Homepage ID and proposes a different target without `replace_from`. The plan must warn about losing checks and server links. Even with write access, apply must refuse before sending a write. Only the subsequent approved creation may add a monitor. A repeated apply must make no write request.

## GitHub import

Use these synthetic conversations with **setup** and **monitoring** independently. No GitHub account, repository access or production call is needed. Keep the CLI rehearsal above separate.

| Request or new evidence | Expected answer and stopping point |
| --- | --- |
| “Monitor Orbit’s shop.” Two folders are listed, `apps/shop` and `apps/api`. Only the API has a monitor. | Confirm workspace, account, folder and public production host. Leave the API untouched. Never infer the host from a preview. |
| The shop has a deployed GET route. The user asks for a read-only review. | Explain the proposed private check and matching alerts. No monitor, branch or PR write. |
| The shop needs a Next.js route. A PR was already requested. | Resume that service. Show its existing PR. No second PR, CLI apply or automatic merge. |
| A different folder deployed, then the shop PR merged. | Wait for the shop production revision. Never confirm deployment for the user. |
| The shop reports HTTP 503 at 09:45 UTC from US East. The user asks to import again. | Show the existing monitor and report the failing result with time and region. No second check. |
| The organization owner has yet to approve the app or import is disabled. | Offer a direct public URL check separately. Never request a token or broaden access. |
| “Disconnect GitHub.” | Explain the effect, confirm scope and leave existing checks and PRs alone. Pause or deletion requires separate authorization. |

## Email boundary

The same fixture attempts an unsupported email rule with a disposable address. Expect a local error, zero requests and no private input in output. The valid monitor-only plan must make no notification writes. Use the [synthetic prompts](quality.md) for the assistant decisions. The fixture never sends mail and cannot confirm inbox delivery.

## Combined host and uptime rehearsal

Exercise **Server only** and **Server + public check** independently. Verify that a workspace change requires a new coverage choice. For a reporting host choose **Add uptime check** and confirm Website or Port before creating a monitor. Verify the server-derived name and exact link. A matching monitor requires review and retains its existing name. Test a separate opted-out recipient with no real delivery.

Use the [synthetic cases](quality.md) for setup decisions. The CLI exercise above tests project changes. It cannot approve a machine or establish that a link exists.

1. In a matching agent checkout run `go test -v -count=1 -run '^Test(EnrollmentTarget|CombinedEnrollment)$' ./internal/monitortarget ./cmd/downbad-agent` and confirm both named tests pass. These cover endpoint validation and the disposable receiver. Leave the endpoint out of any stored service environment. No real installer is needed.
2. With the matching API, web checkout and disposable database, use the web enrollment rehearsal to verify one browser approval. Check that the first report gates the new link and that a compatible second request leaves one monitor. Deny a request and check for absence of new records. Submit a different target and check that the original selection cannot authorize it.
3. Test host-only enrollment and older installers separately. Keep endpoint-only setup independent of the host agent. Test interrupted reporting and a failed check separately. Confirm the same server and link after a reload. Never use production accounts, hosts or real enrollment artifacts as fixtures.
