# Keystone

An interactive engineering portfolio connecting authentication, concurrent reservations, and streaming data analytics through controlled, reproducible scenarios.

**Status: standalone local showcase started; no public deployment.** The recorded Ratchet case and live local Cypher/Ratchet/Nexa lab are available. The synthetic native-agent pilot is a development-process experiment, not an implemented product feature. See the [approved architecture](docs/architecture.md) and [development procedure](docs/development.md).

The [native coordination pilot](docs/pilot/report.md) is completed and accepted. The local integration has [verified functional evidence](docs/sprints/integration/report.md); the [portfolio QA report](docs/sprints/portfolio-qa/report.md) records the browser checks and an uninterrupted Gold result in 9 minutes 48 seconds.

## Local showcase

Open [the standalone portfolio home](showcase/dist/index.html) in a browser to review the first case without a server. For an HTTP preview, run this from the repository root:

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory showcase/dist
```

Open [the local preview](http://127.0.0.1:8765/). The recorded showcase serves only static files. To send real requests to disposable Cypher and Ratchet instances, see the [local reservation lab](docs/local-live-demo.md). See the [frontend design guidelines](docs/design-guidelines.md).

## The idea

The first delivery is a real, reproducible local demo using synthetic data. The second is a public interactive website for exploring previously verified synthetic runs and following their results from individual operations to analytical insights. Exploring a recorded run does not execute a new transaction.

For example: a flight has a few seats left, and multiple simulated passengers try to reserve them concurrently. Visitors will be able to observe reservation outcomes and then explore how the resulting events become validated data and business metrics.

The project brings together three independent systems:

| Project | Responsibility | Intended role in Keystone |
| --- | --- | --- |
| [Cypher](https://github.com/apugliano-git/Cypher-Auth-Service) | Authentication, token issuance, and session security | Identify test participants and demonstrate controlled authentication scenarios. |
| [Ratchet](https://github.com/apugliano-git/Ratchet-Payments-Engine) | Concurrent reservations, expiration, and payment-event processing | Execute reservation scenarios and expose their operational outcomes. |
| [Nexa](https://github.com/apugliano-git/Nexa-data-engineering-pipeline) | Streaming data processing and data quality | Process scenario events through Bronze, Silver, and Gold, supplying traceable analytical results. |

Each dependency must meet the contracts required by the selected scenario before integration starts. This does not require completing every future milestone. Each linked repository remains the source of truth for its current implementation; the local lab reads the existing Nexa Gold report without adding a public analytics API.

## Planned experience

- **Compete for the last seats:** vary availability and bounded concurrency, then inspect accepted reservations, availability rejections, technical errors, and measured response times.
- **Follow the data:** explore original events, duplicates, validation failures, quarantine decisions, and their effects on analytical results.
- **Inspect session behavior:** exercise controlled authentication and token-renewal scenarios with test identities.
- **Connect the evidence:** follow one demonstration run across services and distinguish immediate operational responses from subsequently updated analytics.

Integrating Cypher audit events into Nexa would require a dedicated event contract; it is a proposed extension, not an existing integration.

## Engineering principles

- Run original services for scenarios labeled as live executions. Clearly distinguish simulations and recorded results.
- Use synthetic participants, data, and payment outcomes; no real purchases or financial transactions.
- Keep local scenario inputs bounded and runs distinguishable; publish only verified, synthetic, sanitized results.
- Report measurement conditions and data freshness. A small public demonstration is not a production-scale benchmark.
- Keep authentication in Cypher, reservation rules in Ratchet, and data transformations and analytical metrics in Nexa.
- Never expose credentials, private keys, or complete authentication tokens in public results.

## Scope and open decisions

The approved goal is a professional backend and data-engineering portfolio. Delivery order is local reproducibility first, then public exploration of verified results. C#/.NET and Azure are optional; no runtime, service split or reusable runner framework is mandated.

Hosting, the frontend stack, cross-service correlation, and analytics-serving contracts remain open. Infrastructure spending must be zero; no hosting provider or always-on execution model has been confirmed. Product sprints and deployments require explicit approval.

The static portfolio includes a short recorded execution. Live controls require the disposable local services.

## Author

**Augusto Pugliano** — Computer Engineering student at UADE, interested in Data Engineering and Backend Development.

[LinkedIn](https://www.linkedin.com/in/augusto-pugliano/) · [GitHub](https://github.com/apugliano-git)

## License

This repository is licensed under the [MIT License](LICENSE). Linked projects retain their own licenses.
