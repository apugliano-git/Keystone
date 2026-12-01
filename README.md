# Keystone

**[Open Augusto’s portfolio](https://keystone-porftfolio.pages.dev/)** · **[Ver el portfolio en español](https://keystone-porftfolio.pages.dev/es/)**

Keystone follows one reservation from an authenticated HTTP request to a committed streaming metric. Two synthetic users compete for one unit. The system rejects a second reservation when capacity runs out, blocks a non-owner from releasing the hold, and counts the resulting events in an analytics window.

I built the Python integration and the browser walkthrough that connect three of my projects. [Cypher](https://github.com/apugliano-git/Cypher-Auth-Service) issues the test users' JWTs. [Ratchet](https://github.com/apugliano-git/Ratchet-Payments-Engine) enforces capacity and ownership and publishes events. [Nexa](https://github.com/apugliano-git/Nexa-data-engineering-pipeline) validates and deduplicates those events with Spark Structured Streaming and writes Delta Lake metrics.

## See the result

The public portfolio presents the recorded cases as interactive walkthroughs. Start with [the reservation case](https://keystone-porftfolio.pages.dev/trace) or [el caso de reservas en español](https://keystone-porftfolio.pages.dev/es/trace).

[Watch the nine-second recording](showcase/dist/reservation-demo.webm) or follow the [HTTP responses and timing](docs/sprints/portfolio-qa/evidence/candidate-timing.json) and [event IDs, Kafka offsets, and committed window](docs/sprints/portfolio-qa/evidence/candidate-gold.json).

| Operation | Ratchet response | Event |
| --- | --- | --- |
| A reserves the unit | 200 | Hold created |
| B tries to reserve it | 409 | Reservation rejected for insufficient capacity |
| B tries to release A's hold | 403 | No reservation event |
| A releases the hold | 200 | Hold released |

In a redelivery test, Bronze stored **4 records**, Silver kept **3 unique events**, and Gold counted **2 reservation attempts**. In a separate run, the lab first observed the matching committed metric after **9 min 48 s**. [Verification report](docs/sprints/portfolio-qa/report.md) · [GitHub Actions checks](https://github.com/apugliano-git/Keystone/actions/workflows/checks.yml)

## Read the code

The application and its tests live in `showcase/`. The static walkthrough lives in `showcase/dist/` and opens without a build step. The `docs/sprints/` directory holds verification records. The `pilot/` directory holds a separate development experiment documented in [the pilot report](docs/pilot/report.md).

| Start here | What it demonstrates |
| --- | --- |
| [Browser trace](showcase/dist/trace.html) and [event filter](showcase/dist/trace.js) | Inspecting recorded HTTP outcomes, inventory transitions and Kafka events in the browser |
| [Local lab](showcase/live.py) | Disposable service setup, per-user token renewal, and explicit handling of unknown reservation outcomes |
| [Nexa bridge](showcase/nexa_bridge.py) and [metric projection](showcase/metrics.py) | Correlating events to a reservation resource and checking a committed window against accepted events |
| [Regression tests](showcase/tests) | Relay access checks, token expiry, duplicate clicks, and incomplete metric states |

## Run it

[Bilingual release notes](docs/sprints/professional-portfolio/release.md)

From a checkout, open `showcase/dist/index.html` in a browser to explore the recorded reservation trace and the duplicate-event case. To send new requests, start the lab server on your computer. The full lab runs real engines with synthetic data. Reproducing the recorded integration requires the reviewed builds and a Ratchet migration that was local to the run. [Local lab guide](docs/local-live-demo.md)

Run the tests from the repository root with Python 3.12 and Node.js 22. The HTTP tests bind to loopback.

```sh
PYTHONPATH=showcase python3 -B -m unittest discover -s showcase/tests
node showcase/tests/test_live_js.cjs
python3 -B -m unittest discover -s pilot/native
```

[Architecture](docs/architecture.md) · [Development procedure](docs/development.md)

## Author

Augusto Pugliano · Advanced Computer Engineering student at UADE · [LinkedIn](https://www.linkedin.com/in/augusto-pugliano/)

[MIT License](LICENSE)
