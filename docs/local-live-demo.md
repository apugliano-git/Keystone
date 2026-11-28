# Live local reservations

The recorded Ratchet case stays available as a standalone page. The local lab gives the owner an interactive local trial of the real Cypher and Ratchet services. It is separate from the integrated Nexa sprint and from public hosting.

1. Reuse the existing authentication and reservation contracts in a disposable stack bound to loopback. Use two fresh synthetic Cypher users and a new Ratchet resource with capacity one. Check readiness, pin the tested source identities, and keep runtime data, service secrets and keys out of the web files.
2. Let the operator choose A or B, reserve, attempt release and reset by preparing a fresh resource. Use a narrow local server to hold the demo credentials and relay only the fixed operations. It must not be a generic proxy or expose the internal seed endpoint. Never automatically retry a reservation whose outcome is unknown.
3. Display the real HTTP outcome and resulting reservation state, including 409 for capacity and 403 for an attempt to release someone else's hold. Verify the four-step flow manually before adding a live label or publishing a result. Record provenance and sanitized outcomes. Report outbox delivery only when independently observed.
4. Keep the first trial local. A public live sandbox would need separate approval and a design for isolation, abuse limits and bounded cost. The existing static portfolio can be published separately under its own approval.

## Run locally

The launcher requires Java 21 with keytool, Python 3, Docker, and local images
`postgres:16`, `redis:7`, and `docker.redpanda.com/redpandadata/redpanda:v24.2.7`.
A clean checkout of Keystone is sufficient for the static portfolio. The full lab also requires the reviewed upstream artifacts. Ratchet revision cb83df26 lacks the local reservation migration, and the tested Nexa checkout has local changes. The public repositories alone cannot reproduce this exact integration. See [the source identities](sprints/integration/state.json).

Use executable Spring Boot JARs from the reviewed Cypher and Ratchet sources and
the matching Ratchet reservation migration. It never pulls Docker images.

```sh
python3 -B showcase/live.py \
  --java /path/to/java-21/bin/java \
  --cypher-jar /path/to/cypher.jar \
  --ratchet-jar /path/to/reservation-service.jar \
  --migration /path/to/ratchet/infra/migrations/reservation.sql
```

Open the printed /live.html URL on the same machine. The launcher verifies the real four-step
flow before serving the controls on a fresh resource. Press Ctrl+C to stop the
owned services and containers. Use `--check` for the backend smoke alone. JAR
hashes and HTTP outcomes are printed without tokens. Do not use existing service
credentials, personal data or persistent volumes.

The operator sees actual HTTP outcomes, not a live inventory read or broker
delivery confirmation. The lab does not claim a published event, and Nexa is
not a dependency. Keep the recorded case available independently.

## Verification checkpoint

The disposable run on 2026-11-06 authenticated fresh Cypher users and observed
Ratchet `200 → 409 INSUFFICIENT_AVAILABILITY → 403 → 200` through the same
operations used by the local relay. The relay served all three lab assets with
HTTP 200, rejected a cross-origin POST with 403, and verified reset and the
empty-hold response. A fresh resource was left ready at
`http://127.0.0.1:8766/live.html` while the launcher is running.

- Cypher executable SHA-256: `4cbc11c5089406d6634d7d0e3648dcf0e6ab062f48bc40eee55135e50b7618c0`.
- Ratchet executable SHA-256: `f8cf926beb963f20b3379b220736f73116792490a2010ff9b0e75931b2758e09`.
- Browser rendering and broker delivery were not verified in this run.

## Nexa integration (2026-11-27)

Add `--nexa /absolute/path/to/Nexa` to the launcher command. It mounts that source
read-only and runs its existing Bronze, Silver, window aggregation and Gold SQL
functions in a disposable Spark container. Nexa source/checkpoints/data are not
modified. The pipeline is available on Linux using Docker host networking, with
driver RPC bound to loopback and Spark UI disabled. The local broker's advertised
loopback listener serves both Java and Spark; no shared Docker network is needed.

Spark uses the existing pinned Kafka and Delta packages, downloading into an owned
temporary cache volume. It persists H5's starting boundary before the first target
operation. A "Refresh pipeline" control reads sanitized snapshots through the local
server. It also creates auxiliary resource activity at most once every 30 seconds
for up to 15 minutes while observed. These are real Ratchet requests with normal
timestamps, excluded from target counts. No synthetic future clock closes windows.
A fresh resource restarts that observation period.

Finalization normally requires 5–10+ minutes. An empty or partial result stays
pending. Stale/error states never count as a completed run. The displayed Gold
rows preserve each window, table version, commit time and observation time.
"Finalized" means the committed counts match the accepted events in that snapshot;
it does not prove there are no later events in flight.

Candidate and upstream source hashes, audit state and verification references are
kept under `docs/sprints/integration/`. The November 6 checks above are historical,
not verification of this integration.

The [portfolio verification](sprints/portfolio-qa/report.md) records the subsequent browser, recovery, redelivery and uninterrupted finalization checks.
