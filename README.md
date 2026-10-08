# Keystone

An interactive engineering portfolio connecting authentication, concurrent reservations, and streaming data analytics through controlled, reproducible scenarios.

**Status: design and planning.** This repository does not yet contain a runnable application or a public live demo. The scenarios below describe the intended experience, not implemented features.

## The idea

Keystone is being designed to let visitors configure a scenario, run it against real services using synthetic data, and follow the results from an individual operation to analytical insights.

For example: a flight has a few seats left, and multiple simulated passengers try to reserve them concurrently. Visitors will be able to observe reservation outcomes and then explore how the resulting events become validated data and business metrics.

The project brings together three independent systems:

| Project | Responsibility | Intended role in Keystone |
| --- | --- | --- |
| [Cypher](https://github.com/apugliano-git/Cypher-Auth-Service) | Authentication, token issuance, and session security | Identify test participants and demonstrate controlled authentication scenarios. |
| [Ratchet](https://github.com/apugliano-git/Ratchet-Payments-Engine) | Concurrent reservations, expiration, and payment-event processing | Execute reservation scenarios and expose their operational outcomes. |
| [Nexa](https://github.com/apugliano-git/Nexa-data-engineering-pipeline) | Streaming data processing and data quality | Process scenario events through Bronze, Silver, and Gold, supplying traceable analytical results. |

Keystone's planned integration assumes Nexa's completed Gold capabilities. Each linked repository remains the source of truth for its current implementation.

## Planned experience

- **Compete for the last seats:** vary availability and bounded concurrency, then inspect accepted reservations, availability rejections, technical errors, and measured response times.
- **Follow the data:** explore original events, duplicates, validation failures, quarantine decisions, and their effects on analytical results.
- **Inspect session behavior:** exercise controlled authentication and token-renewal scenarios with test identities.
- **Connect the evidence:** follow one demonstration run across services and distinguish immediate operational responses from subsequently updated analytics.

Integrating Cypher audit events into Nexa would require a dedicated event contract; it is a proposed extension, not an existing integration.

## Engineering principles

- Run original services for scenarios labeled as live executions. Clearly distinguish simulations and recorded results.
- Use synthetic participants, data, and payment outcomes; no real purchases or financial transactions.
- Keep scenario inputs bounded and isolate each run from other visitors.
- Report measurement conditions and data freshness. A small public demonstration is not a production-scale benchmark.
- Keep authentication in Cypher, reservation rules in Ratchet, and data transformations and analytical metrics in Nexa.
- Never expose credentials, private keys, or complete authentication tokens in public results.

## Scope and open decisions

The current direction is a public web experience with both guided scenarios and technical explanations. A reusable scenario runner in C#/.NET is under consideration as a separate component.

Hosting, the frontend stack, cross-service correlation, and analytics-serving contracts are still being evaluated. A zero-cost deployment is a project constraint; no hosting provider or always-on execution model has been confirmed.

Implementation, setup instructions, measurements, and a live demo link will be added as they become available.

## Author

**Augusto Pugliano** — Computer Engineering student at UADE, interested in Data Engineering and Backend Development.

[LinkedIn](https://www.linkedin.com/in/augusto-pugliano/) · [GitHub](https://github.com/apugliano-git)

## License

This repository is licensed under the [MIT License](LICENSE). Linked projects retain their own licenses.
