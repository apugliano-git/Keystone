# Public checkout and integration reproducibility

On 2026-11-29, four anonymous HTTPS clones resolved to the revisions below. The Keystone recording, trace and redelivery case ran directly from the clean public checkout. Repeating the complete live run requires the compatible Ratchet reservation build and migration used with the [local launcher](../../local-live-demo.md).

| Project | Verified public `main` | Scope of successful hosted check |
| --- | --- | --- |
| Keystone | `bf17d865d595782718ddfbee0ca6dc46e7dedd2f` | Showcase and native pilot regression suites. [Checks](https://github.com/apugliano-git/Keystone/actions/runs/46292898391) |
| Cypher | `83b08d89a51d513e84b8279e217d8ae17802604e` | Java verification suite and public evidence privacy check. [Cypher tests](https://github.com/apugliano-git/Cypher-Auth-Service/actions/runs/46221604809) |
| Ratchet | `a22afd883be220e20fff02cc95405fcca578745c` | Maven verification with isolated fixtures. [Verify](https://github.com/apugliano-git/Ratchet-Payments-Engine/actions/runs/46223147199) |
| Nexa | `22702697191d65c0c75b3677fbaa490eed7a16ee` | Finite synthetic Kafka-to-Gold scenario. [Verify Nexa](https://github.com/apugliano-git/Nexa-data-engineering-pipeline/actions/runs/46221068933) |

## Try the public checkout

```sh
git clone https://github.com/apugliano-git/Keystone.git
cd Keystone
git checkout --detach bf17d865d595782718ddfbee0ca6dc46e7dedd2f
```

Open `showcase/dist/index.html` in a browser. Chromium checked the recorded trace and redelivery case at 320, 390 and 1200 CSS pixels, including keyboard navigation, event filtering and video playback readiness. The regression commands below passed 24 Python showcase cases, four JavaScript cases and eight native pilot cases in the same clean clone.

```sh
PYTHONPATH=showcase python3 -B -m unittest discover -s showcase/tests
node showcase/tests/test_live_js.cjs
python3 -B -m unittest discover -s pilot/native
```

## What the public dependency tests cover

- **Cypher** issues RS256 JWTs and exposes its public verification key through JWKS. `JwtContractTest` checks claim and key format behavior, and `AuthIntegrationTest` verifies a real issued token with an independent Spring Security Nimbus consumer fetching JWKS over HTTP. The public audit branch and main have identical tracked trees. [Identity contract](https://github.com/apugliano-git/Cypher-Auth-Service/blob/83b08d89a51d513e84b8279e217d8ae17802604e/docs/security/identity-contract.md) · [HTTP verification test](https://github.com/apugliano-git/Cypher-Auth-Service/blob/83b08d89a51d513e84b8279e217d8ae17802604e/src/test/java/com/augustopugliano/cypher/AuthIntegrationTest.java#L297)
- **Ratchet** uses optimistic locking and retries for inventory contention and records reservation events in a transactional outbox. Public tests cover concurrent reservations, outbox publication and broker failure. The Mercado Pago webhook and reconciliation code are a prototype with local integration tests. Keystone's recorded scenario has zero confirmations and runs without the payment service. [Ratchet implementation and tests](https://github.com/apugliano-git/Ratchet-Payments-Engine/tree/a22afd883be220e20fff02cc95405fcca578745c#start-here)
- **Nexa** retains Kafka records in Bronze, validates and deduplicates events in Silver, and reads committed event-time windows through the Gold SQL report. The independently runnable synthetic check asserts 514 Bronze records, 502 accepted Silver events, two quarantine records and two finalized windows across a checkpoint restart. It uses a synthetic producer. [Nexa verification guide](https://github.com/apugliano-git/Nexa-data-engineering-pipeline/blob/22702697191d65c0c75b3677fbaa490eed7a16ee/docs/running-nexa.md)

## Recorded live run and current gap

The final November run returned `200 → 409 INSUFFICIENT_AVAILABILITY → 403 → 200`, kept three target events through Silver and first observed the matching committed window at 588.10 seconds, at version 21. A later snapshot of that resource records the same rows at version 27. The separate redelivery run retained four Bronze records and three unique Silver events, with two attempts counted in Gold. [Timing samples](../portfolio-qa/evidence/candidate-timing.json) · [Later snapshot](../portfolio-qa/evidence/candidate-gold.json) · [Redelivery snapshot](../portfolio-qa/evidence/redelivery-gold.json)

The verification report identifies the Cypher JAR by SHA-256 `4cbc11c5089406d6634d7d0e3648dcf0e6ab062f48bc40eee55135e50b7618c0` and the Ratchet JAR by SHA-256 `8e2384e915698d1e3c2b8f1cf61d48077138e9262edf303a28b8b71662e8a06f`. The retained local Ratchet JAR matches that fingerprint. The original Cypher JAR could not be located among the local artifacts checked for this review, and a fresh public Cypher build was not compared. [Recorded artifact identities](../portfolio-qa/report.md)

`infra/migrations/reservation.sql` is absent both from public Ratchet `main` and the historical local source base `cb83df26c48c3c155bde620e7a84914abeb60646`. The launcher requires the file before starting any container. Public Ratchet uses Hibernate schema updates and an earlier internal-route security configuration. The local reservation sources pair an explicit schema with validation on startup, internal service-token checks and an issuer validator. The SQL file alone cannot establish parity. [Public Ratchet runtime configuration](https://github.com/apugliano-git/Ratchet-Payments-Engine/blob/a22afd883be220e20fff02cc95405fcca578745c/reservation-service/src/main/resources/application.properties)

All four Nexa modules imported by the Keystone launcher (`bronze_ingest.py`, `silver_ingest.py`, `window_metrics.py` and `gold_report.py`) at public `2270269` match the historical SHA-256 fingerprints. Three of the 18 historical Nexa file hashes differ at that revision, all for test files. The runtime comparison has not been followed by a complete live rerun of the public checkout. [Historical source hashes](../integration/state.json) · [Launcher module list](../../../showcase/live.py)

To close the gap, review and make a compatible Ratchet reservation revision and its migration available through an approved public source. Then build both engines from pinned sources and run the [disposable local lab](../../local-live-demo.md) with the pinned Nexa revision. Record the new JAR and migration hashes, HTTP statuses, three unique event IDs, Gold counts, and elapsed time. This establishes a new reproducible checkpoint whose inputs and observed output can be compared with the recording.
