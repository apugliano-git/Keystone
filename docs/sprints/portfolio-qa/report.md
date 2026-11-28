# Portfolio verification

The static portfolio opens at `showcase/dist/index.html`. It provides a recorded HTTP trace, a nine-second browser recording, the November Gold evidence, source links and local reproduction instructions. The video shows real responses in the baseline UI. It can be viewed offline.

| Check | Observed result |
| --- | --- |
| Recruiter navigation | The root opens the portfolio. All seven distinct external targets returned HTTP 200 without credentials. Local links and media resolved in an isolated export. |
| Responsive and keyboard | Chromium at 320, 390 and 1200 CSS pixels showed no document overflow on the home, trace and lab. Tab exposed the skip link. Enter selected all four recorded steps and updated their pressed state. The video loaded and the file preview kept service actions disabled. |
| Recorded acceptance run | Real Cypher and Ratchet returned 200, 409 with INSUFFICIENT_AVAILABILITY, 403 and 200. A direct anonymous POST to Ratchet returned 401. |
| Alternate actions | In Chromium, B released before reserving, reserved successfully, repeated the reserve (409), A attempted release (403), and B released (200). Preparing a new resource recovered a usable console. |
| Lost reply | Chromium delivered the request to the relay and dropped the response. The page reported an unknown outcome and disabled reservation until reset. A separate JavaScript regression activated the button twice with an outstanding response and observed one operation request. |
| Service failure | Paused only the test Ratchet JVM during a reservation. The real relay returned an unknown outcome on timeout. Resumed the JVM, prepared a fresh resource and observed 200 for reserve and release. |
| Authentication | Unit tests covered independent actor tokens, renewal, suspension against wall time, invalid expiry metadata and eviction on 401. |
| Static reproduction | An isolated candidate export contained only the identified deliverables. Chromium opened and exercised the portfolio from disk without any service process or build step. |
| Full lab reproduction | Tested local JARs with SHA-256 4cbc11c5089406d6634d7d0e3648dcf0e6ab062f48bc40eee55135e50b7618c0 (Cypher) and 8e2384e915698d1e3c2b8f1cf61d48077138e9262edf303a28b8b71662e8a06f (Ratchet), local migration and local Nexa sources. The required migration is absent at the recorded Ratchet commit and the public default branch returned HTTP 404. A third party cannot reproduce this exact integration from those repositories alone. |

Three suites ran with `PYTHONPATH=showcase python3 -B -m unittest discover -s showcase/tests`, `node showcase/tests/test_live_js.cjs` and `python3 -B -m unittest discover -s pilot/native`. Browser viewport emulation is distinct from physical phone, screen reader and first-time human usability testing. No public deployment or LinkedIn crawler test was performed.

The normal text colors measured at least 7.90:1 against both page and panel backgrounds. The independent auditor ran the static browser checks and both showcase suites, verified the candidate hashes, and returned a scoped pass. No audit correction round was required. The first executor reached its usage limit during implementation. The coordinator assumed sole write ownership before freezing the candidate. No upstream changes, commit, push or deployment took place.

To repeat the Chromium checks, make Playwright and its Chromium executable available, then run `node docs/sprints/portfolio-qa/evidence/browser.cjs` from the repository root. An optional numeric port enables the synthetic live checks on a disposable local lab. Set `CHROMIUM_PATH` when using a separately installed Chromium. The live checks change the target resource. To measure Gold on a fresh idle lab, run `python3 docs/sprints/portfolio-qa/evidence/observe.py PORT OUTPUT.json` and leave the target untouched during the observation.

## Real redelivery and timing

With the original launcher, Chromium executed the four target operations. A single redelivery of the verified creation event to the owned broker increased Bronze to four. Silver retained three unique event IDs. Gold version 31 counted one creation, one rejection, one release and two attempts. The first finalized relay sample arrived at 687.1 seconds monotonic and 690.003 seconds wall time. The recording runner applied an extra two-second clock-agreement assertion that did not pass. Both elapsed times and the independent bridge snapshot are preserved in [redelivery timing](evidence/redelivery-timing.json) and [committed Gold](evidence/redelivery-gold.json). The final candidate has its own uninterrupted timing check.

## Final candidate

A clean candidate export started against the identified local engine artifacts. Its four live operations returned 200, 409, 403 and 200. The first finalized sample arrived at **588.10 seconds** on both monotonic and wall clocks. Gold version 21 contained one creation, one rejection, one release and two reservation attempts. A mobile Chromium page left open on that same resource advanced from pending to finalized and rendered the matching counts without a reload or horizontal overflow. This verifies the 15-minute criterion for this run. [Uninterrupted samples](evidence/candidate-timing.json) · [Bridge evidence](evidence/candidate-gold.json).

The audit covered the 18 files identified in [candidate.json](evidence/candidate.json) before the final timing result was available. Subsequent edits to README and the local guide only link this report and update acceptance status. The browser exercised recovery from a lost reply; an additional repeat including a reload after the loss was blocked by the automatic approval review usage limit.
