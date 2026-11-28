# Sprint 1 readiness — operational work orders

Status: HISTORICAL READINESS CHECKLIST. Later local showcase/lab authorization and current integration work are recorded in `integration/state.json`. The user approved the Sprint 1 concept and authorized the specific follow-ups below. The remaining work orders are criteria, not authorization to execute them.

## Historical checkpoint

- **G1: partial.** Ratchet's corrected Mockito fixture passed the targeted regression, the reservation suite (61 tests), the full reactor (90 tests), and independent review. Base revision: `cb83df26c48c3c155bde620e7a84914abeb60646`. This checkpoint did not repeat the broker-outage scenario.
- **G3: partial.** Nexa's isolated H4 and H5 Delta streaming suites passed. End-to-end committed Gold was still open at this checkpoint.
- **G4a: historically reported.** The original HTTP and broker-outage run was reported as passing. Raw artifacts are unavailable.
- **G2/G4b: pending at this checkpoint.** See the [integration report](integration/report.md) and [portfolio verification](portfolio-qa/report.md) for later results.

## G1 — Ratchet scenario baseline

Work in `Ratchet-Payments-Engine`. Known inspected starting point: main at `cb83df2`, with 77 modified/untracked status entries on the latest recheck. The number is a snapshot, not a unit of work. Revalidate it; do not reset, stash, discard, overwrite or silently omit changes. This task is about the already-approved local synthetic boundary needed by the chosen scenario, not commercial payments or public deployment.

Need to establish:

- Exact source identity containing the current local JWT, internal auth, seed, hold/release/rejection and outbox fixes. Use a reviewed commit when separately authorized, or a reproducible retained tree manifest; clean HEAD alone does not contain the local fixes.
- Current reactor verification on disposable fixtures, not just the earlier 79-test report: `mvn -B -fae clean verify` in its authorized isolated build environment, preserving existing outputs/work where necessary.
- Actual A/B authorization, TTL and stock rules. A creates, B is rejected with INSUFFICIENT_AVAILABILITY, B cannot release A's hold, A releases, and ephemeral DB assertions show one released hold and restored capacity. Invalid JWT/internal seed access fail. No automatic creation retry.
- Real transactional outbox evidence: committed expected events survive/recover from a bounded broker failure and keep stable event IDs on redelivery. Mocks or a publisher send count are not durable broker proof.

Close with a scenario-specific verdict, actual commands/results and remaining risks. Do not force closure of unrelated payment/provider/notification work merely to satisfy Keystone. Any new real-credential concern returns to the owner without printing or rotating secrets. No commit/push without that project's corresponding explicit authorization.

Keystone receives the revision/tree manifest, schema/configuration contract without values, build/runtime identities, endpoint/status/event contract, test/audit references, known limits and an explicit statement of what is ready. A stale audit table must not substitute for the current disposition.

## G2 — real broker reachability from host and Spark

Lead in Ratchet after G1's candidate topology is fixed; read Nexa's Compose/README without modifying its source. A draft network plan can be prepared independently of G1, but final evidence must use the accepted source/configuration.

Need to demonstrate:

- One disposable broker with a loopback endpoint reachable by host Java and an advertised internal endpoint reachable by Spark containers. Ratchet's normal Compose has dual listeners on its own network; Nexa expects ecosistema-network and redpanda:29092. Ratchet's isolated security demo advertises loopback only and is not a drop-in Spark topology.
- A real Kafka producer/consumer metadata and publish/read round trip from both execution locations, with unique synthetic correlation. DNS lookup, open TCP or rpk cluster info alone is insufficient.
- No existing broker, container, port or volume is replaced. Record owned container/network/volume identities and removal policy; source roots remain read-only where mounted. Keep retained results outside disposable containers.

Keystone receives the concrete host/container address map, listener advertisement, network alias/membership, image digests, exact startup/readiness/cleanup commands, result IDs and a sanitized round-trip report. If source/configuration edits are needed, request approval in the owning project first. No Keystone Compose or launcher is implemented during gate preparation.

## G3 — H5 extraction/readiness in Nexa

Conceptual decisions are CLOSED: use existing H5, normal event time, up to 15 minutes for target metric finalization and the existing Spark/Delta runtime. Technical verification is OPEN.

Work in Nexa with isolated temporary Delta tables and checkpoints. Do not change current data, checkpoints, watermark, five-minute windowing or live-only policy. Do not build a faster exporter or a new API.

Need to verify existing H4/H5 regression tests from README (validation, duplicates, Delta streaming, saved starting boundary, startup and restart). Show the commands, test counts and actual results on the selected revision. Existing files/test names prove test availability, not that they currently pass.

Using existing read/query facilities, settle and demonstrate the read-only projection of committed `gold/windows`: filter a target resource, preserve each window, read created/rejected/released/confirmed/expired/attempt counts, and retain source/table version and generation/cut time. Exact holder counts are not required because H5's holder estimate is approximate. Empty, unfinalized or mismatched data must remain explicitly incomplete rather than become zero-filled success.

Prove startup ordering: an H4 snapshot exists, H5's next-version boundary is durably recorded, then target events arrive. Later auxiliary-resource events advance normal event time beyond the last target window plus the five-minute delay. Observe final committed output and native query progress; waiting on wall time alone is insufficient. No made-up future timestamps, clock changes or weakened validation. Reuse the same retained checkpoint on restart; no destructive reset.

Keystone receives the exact table/projection schema, read invocation in the existing runtime, accepted source identity, table/version evidence, readiness signal for the starting boundary, timeout/incomplete semantics and a synthetic sample of committed metric rows. This is contract verification, not implementation of Keystone's proposed extraction script. Any required Nexa code change becomes a separately proposed task under its own instructions.

## G4 — smallest real cross-project proof

G4a can run with G1, independently of Nexa: real Cypher registration/login/JWKS and token validation by Ratchet, plus a negative issuer/audience or ownership case. Use fresh keys/secrets and isolated synthetic users. Cypher is inspected at `80a291a` on its audit branch; no Cypher change is assumed or authorized. If incompatibility is found, return it to Cypher's owner with a minimal reproducer.

G4b depends on G1, G2 and G3: execute the selected create/reject/release sequence using existing requests/CLIs, trace event IDs through actual broker records, Bronze topic/partition/offset and unique H4 rows, then verify final H5 target-resource counts 1 created, 1 rejected, 1 released, 0 confirmed, 0 expired and 2 attempts. Auxiliary resources are recorded separately and excluded from target totals. Kafka redeliveries may increase Bronze rows; they must not inflate accepted business counts. Keep windows separate; sum only additive target counts over relevant finalized windows.

This is one bounded contract smoke run, not the implementation of Sprint 1's driver, a benchmark or a new whole-system audit. A small local test job may be needed in an owning project, but requires that project's explicit authorization; do not smuggle code changes through a readiness check. Preserve failure results; timeout is not PASS.

Keystone receives a sanitized trace table, selected committed metrics, UTC timings, actual command exits, all relevant source/configuration identities, an independent functional review and any remaining blocker. No passwords, complete tokens, email identities, holderRef or raw credential responses enter public artifacts.

## Parallelism, human action and release gate

G1 and G3 are independent preparations in different project scopes; G4a fits G1. G2 planning can overlap, but its final test uses G1's accepted topology. G4b waits for all three. Parallel work is optional, not a requirement to start agents; no cross-chat messaging or simultaneous writers are authorized by this document.

The owner must authorize the exact task/environment in each project, decide any scope change or real-credential action, approve any source consolidation commit separately, and finally authorize Sprint 1 implementation. No paid infrastructure, deployment or push is implied.

Before accepting a gate, Keystone records: gate ID; PASS/FAIL/BLOCKED; responsible project; exact revision and dirty-tree/configuration identity; actual commands and fresh results; artifact locations/hashes; contract/schema/statuses; limits/open findings; independent review; and the next action. Do not report merely "ready" or paste a full chat history. A reviewed short report with those references is sufficient; automatic transfer requires explicit authorization to message the project chat.

When all four gates are PASS, update the Sprint 1 readiness status and present the collected evidence to the user. It does not auto-start implementation. See the historical checkpoint above for the latest recorded gate status.
