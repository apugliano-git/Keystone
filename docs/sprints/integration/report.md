# Local integration verification

The token-reuse fix was explicitly authorized after the original correction cap.
The local server authenticates each synthetic actor through Cypher, keeps the
access token only in memory, and renews before both elapsed-time and wall-clock
deadlines. Cypher's rate limit was not changed.

Verification:
- 13 regression tests passed, including reuse, renewal, invalid expiry metadata,
  actor-specific tokens through independent review, and suspension/wall-time expiry.
- Real HTTP target flow returned 200, 409 INSUFFICIENT_AVAILABILITY, 403, 200.
- The isolated broker and existing Nexa functions retained three target records in
  Bronze and three accepted events in Silver.
- Committed Gold table version 11 contained one target window: created=1,
  rejected=1, released=1, confirmed=0, expired=0, attempt_count=2.
- Existing Nexa Gold rule reported rejection_rate=0.5 and availability_pressure=false,
  correctly below its minimum of 20 attempts. No clock event was injected.
- Event IDs and Kafka coordinates, window metadata and the report rows are retained
  in [committed-gold.json](evidence/committed-gold.json). Source identity: state.json.

Limits:
The automatic runner stopped on a temporary read error before finalization.
Subsequent inspection verified committed Gold rather than treating the error as
success. The machine's wall clock advanced by several hours during the run.
Consequently the functional result is verified, but the 15-minute wait budget is
not accepted from this run. An uninterrupted timing check remains open.
This is not a load test, a public deployment or a full browser accessibility audit.
The upstream repositories and their personal data/checkpoints were not modified.

To use: start the launcher as described in ../../local-live-demo.md with --nexa.
The new instance begins with a fresh resource; the previous recorded result is
evidence, not the initial state of that fresh session.
