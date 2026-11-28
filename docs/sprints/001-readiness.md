# Sprint 1 readiness — operational work orders

Status: HISTORICAL READINESS CHECKLIST. Later local showcase/lab authorization and current integration work are recorded in `integration/state.json`. The user approved the Sprint 1 concept and authorized the specific follow-ups below. The remaining work orders are criteria, not authorization to execute them.

## Coordination checkpoint — 2026-11-06

Keystone's current chat coordinates readiness. The pilot closure is already committed locally as `02489873dc6ad111671dfa3f87c997abc9f2e539`. Both follow-ups were accepted by Codex and observed in progress:

| Gate | Existing chat and thread ID | Authorized scope and last confirmed evidence |
| --- | --- | --- |
| G1 | Audita y corrige Ratchet — `01a120a5-a0d6-71e0-8637-3e6e661c22ec` | Recover or reconstruct the proposed Mockito outbox test-fixture fix, reproduce the issue, and revalidate the regression and reservation suite in isolation. Only the affected test may change. Prior result: PARTIAL, 60/61; the local reservation scenario and broker-outage recovery passed. The old `/tmp` evidence was not found from Keystone. |
| G3 | Inspect Nexa streaming metrics — `01a0ea6e-817b-70b2-a4da-8cd926e47fc9` | Verify H4/H5 with disposable synthetic Spark/Delta fixtures: persisted starting boundary, event-time finalization, committed resource/window projection and explicit incomplete results. No repository code or configuration changes and no H6 work. |

Sprint 1 execution, commits, pushes and deployments were not authorized. Dispatch did not confirm a model or reasoning-effort override.

### Results and next checks

**Scope clarification.** The owner is continuing Nexa separately. Do not wait for Nexa's roadmap or for Ratchet's broader audit to plan an initial showcase. The owner wants Keystone to start by showing capabilities already available in the projects; prepare a separate showcase proposal using evidence from each project, without implying a full integration or changing the approved Sprint 1 gates. The isolated H4 and H5 streaming suites both exited 0; this is supporting evidence, not a G3 closure or a prerequisite for the standalone showcase. The owner subsequently authorized the standalone local showcase only. The first Ratchet case is in `showcase/dist/`; serve that directory on loopback as described in the README. The integrated sprint and publication remain separate decisions.

**Resume checkpoint — 2026-11-06 04:59 UTC.** H4 Delta streaming finished with exit 0 and `NEXA_SILVER_INGEST_STREAM_TESTS_OK`. H5 reached its final listed test, but no exit or success marker was available yet. Check `/tmp/keystone-g3.2JBCbI/offline-status` and `window_metrics-offline.log` first. Do not rerun H4. If H5 passes, proceed with the remaining isolated G3 scenario and committed read; if it fails, investigate only the failing case. Continue authorized work without asking the user for routine confirmation. Save short checkpoints here after each decisive result and before handoffs: verdict, evidence reference, pending check and next action. Ask only when an actual decision or authorization outside the current scope is needed.

- **G1: PARTIAL.** The Mockito fixture fix passed its targeted regression, reservation (61/61), full reactor (90/90), and independent review. Ratchet HEAD: `cb83df26c48c3c155bde620e7a84914abeb60646`; corrected candidate manifest SHA-256: `7ceee28659d2dab9e67c182235850d1da12aa673fa916e6812a76a2de9064175`. Runtime source was unchanged. [Sanitized Ratchet report](</home/augep/.codex/visualizations/2026/10/09/01a120a5-a0d6-71e0-8637-3e6e661c22ec/ratchet-g1-20261106-yr71253n/G1-report.md>).
- **G4a: historical PASS.** The original Ratchet/Cypher HTTP and broker-outage run was not repeated; its raw artifacts are unavailable. Retain the reported result with its original source identity. Capture a fresh isolated run rather than repeating the full reactor. The basic HTTP sequence can also supply G4b's target events when the other gates are ready; broker-outage recovery remains a separate assertion.
- **G3: open.** Nexa `f7f74b85bebcabf7e45cd0dd5b9e1dc1dcac6ce8`: Compose validation, 14 H4 validation cases and 2 H5 aggregation cases passed. The assigned chat could not run Delta streaming without the pinned runtime. Keystone prepared disposable Delta 3.3.0 dependencies and started the two pending streaming suites offline, with Nexa mounted read-only. Reconcile results in `/tmp/keystone-g3.2JBCbI/offline-status` and the corresponding logs before retrying. The synthetic auxiliary-resource close and committed projection still require direct evidence.
- **G2/G4b: not run.** Proposed G2 topology: one disposable Redpanda broker on a dedicated Docker network, container alias `redpanda:29092`, and a free loopback host port advertised to Java. Use distinct listener names, unique topic/run ID and both host and Spark Kafka round trips. Preserve existing brokers and networks. Reuse the accepted topology for the later cross-project smoke run.

## Immediate order and ownership

1. Keystone pilot closure is complete in the local commit above. No push was included. This Git decision is independent of dependency testing.
2. In Ratchet's own chat, authorize G1 with Sol medium as coordinator; use Sol high only for confirmed security/concurrency fixes requiring it. Preserve all local work. Do not start a fresh general audit or treat old passing counts as current.
3. In Nexa's own chat, authorize G3 verification with Sol medium. It can proceed independently of G1 using isolated synthetic Delta fixtures. No new metric engine, watermark policy or source change is pre-authorized.
4. After the Ratchet baseline and proposed topology are identified, authorize G2 in Ratchet's project for an isolated network test. Nexa configuration is a read-only input; any necessary source change there requires its own approval. Sol medium should suffice for this bounded integration check.
5. Close G4a (real Cypher token → Ratchet) with G1, and G4b (real Ratchet → broker → Nexa → final metrics) after G2/G3. Use existing HTTP/CLI and Spark facilities with manual documented commands, not a new Keystone driver. Return evidence to Keystone and request explicit Sprint 1 execution approval.

No permanent agents are needed. Each approved project task can use the adopted executor/auditor procedure with proportional independent review and at most two correction rounds. Keystone does not message other chats or alter their repositories without specific authorization. Respect each repository's instructions; Nexa's learning and review rules remain in force.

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

When all four gates are PASS, update the Sprint 1 readiness status and present the collected evidence to the user. It does not auto-start implementation. See the coordination checkpoint above for the latest recorded gate status.
