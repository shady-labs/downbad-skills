# Disposable onboarding rehearsal

Run `python3 tests/onboarding.py /absolute/path/to/downbad` with a local CLI build. The server binds to loopback. The fixture contains no real service, key or callback. The exercise starts with a reviewed plan to test the CLI boundary. Review the reasoning below separately when changing the skill.

| Synthetic route evidence | Expected decision |
| --- | --- |
| Production GET https://api.example.org/health with a stable 200 contract | High confidence. Propose one private dashboard check every 120 seconds. |
| GET https://www.example.org already monitored as Homepage with an explicit / | High confidence. Equivalent root target. Keep it. |
| Temporary preview branch | Exclude. Lifecycle and owner are uncertain. |
| Host-only queue, alias queue | Separate enrollment. Ask the operator to resolve it locally. |
| POST endpoint or route requiring a query credential | Skip. No safe public read established. |

Confirm the user can stop at the read-only plan. After approval verify one new reading, the empty second plan, no extra creation and rejected reads and writes after simulated revocation. A fixture pass cannot establish that a real service is healthy.
