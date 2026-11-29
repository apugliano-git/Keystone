# Local reservation lab

The lab uses disposable services with two synthetic users and one available unit. Cypher authenticates the users. Ratchet decides whether each reservation or release succeeds. The optional Nexa pipeline follows Kafka events into committed analytical windows.

Try the four-step scenario in the browser: A reserves (200), B hits capacity (409), B is denied release (403), and A releases (200). Prepare a fresh resource to repeat the scenario or recover after an unknown outcome.

## Run locally

The launcher requires Java 21 with keytool, Python 3.11 or later, Docker, and local images
`postgres:16`, `redis:7`, and `docker.redpanda.com/redpandadata/redpanda:v24.2.7`.
A clean checkout of Keystone is sufficient for the static portfolio. The full lab also requires compatible upstream builds. The current public Nexa revision matches all four runtime modules imported by Keystone during the recorded run. Repeating that run still requires the compatible Ratchet source and reservation migration that were local to the run. See [the current reproducibility review](sprints/professional-portfolio/reproducibility.md) and [the historical source manifest](sprints/integration/state.json).

Use executable Spring Boot JARs from the reviewed Cypher and Ratchet sources and
the matching Ratchet reservation migration. It never pulls Docker images.

```sh
python3 -B showcase/live.py \
  --java /path/to/java-21/bin/java \
  --cypher-jar /path/to/cypher.jar \
  --ratchet-jar /path/to/reservation-service.jar \
  --migration /path/to/ratchet/infra/migrations/reservation.sql
```

Open the printed `/live.html` URL on the same machine. Choose Español to use `/es/live.html` with the same local relay. The launcher verifies the real four-step
flow before serving the controls on a fresh resource. Press Ctrl+C to stop the
owned services and containers. Use `--check` for the backend smoke alone. JAR
hashes and HTTP outcomes are printed without tokens. Do not use existing service
credentials, personal data or persistent volumes.

The base lab shows service responses. Use the optional Nexa integration to observe broker events and committed metrics.

## Historical verification checkpoint

The disposable run on 2026-11-06 authenticated fresh Cypher users and observed
Ratchet `200 → 409 INSUFFICIENT_AVAILABILITY → 403 → 200` through the same
operations used by the local relay. The relay served all three lab assets with
HTTP 200, rejected a cross-origin POST with 403, and verified reset and the
empty-hold response.

- Cypher executable SHA-256: `4cbc11c5089406d6634d7d0e3648dcf0e6ab062f48bc40eee55135e50b7618c0`.
- Ratchet executable SHA-256: `f8cf926beb963f20b3379b220736f73116792490a2010ff9b0e75931b2758e09`.
- Browser rendering and broker delivery were not verified in this run.

## Nexa integration (2026-11-27)

On Linux, make the image `apache/spark:3.5.8-scala2.12-java17-python3-ubuntu`
available locally and allow Maven package downloads. Add
`--nexa /absolute/path/to/Nexa` to the launcher command. It mounts that source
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

The lab shows an empty resource after Nexa observes it with zero events. Pending
means the committed snapshot is missing or incomplete. The lab reports stale
data, errors and expiry of the observation budget separately. Finalized means
the committed window counts match the observed events and expected outcomes at
that snapshot. The Gold output includes each window, the table version, commit
time and observation time.

Candidate and upstream source hashes, audit state and verification references are
kept under `docs/sprints/integration/`. The November 6 checks above are historical,
not verification of this integration.

The [portfolio verification](sprints/portfolio-qa/report.md) records the subsequent browser, recovery, redelivery and uninterrupted finalization checks.
