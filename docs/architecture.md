# Approved direction — 2026-10-23

Status: the owner deployed the static portfolio to Cloudflare Pages. The local synthetic lab remains disposable. Any subsequent deployment requires the owner’s approval. The native-agent pilot is closed.

The user accepted the completed native-agent pilot and adopted its bounded procedure. Experimentation is closed. Sprint 1's no-payment scenario, existing H5 metrics with a 15-minute finalization wait budget, and small Python driver/existing Nexa runtime are conceptually approved in `sprints/001.md`. The owner subsequently authorized a standalone showcase, a real local Cypher/Ratchet lab and, on 2026-11-27, continuing its integration with the completed Nexa capabilities. Source identities are in `sprints/integration/state.json` and the latest runtime checks are in [the portfolio verification report](sprints/portfolio-qa/report.md); the older gate plan in `sprints/001-readiness.md` remains a historical checklist, not an instruction to block that authorized work. No dispatcher or additional technology is requested.

## Product and users

Keystone is Augusto Pugliano’s professional portfolio. Its central personal project integrates identity, reservations and analytics. Visitors can inspect recorded evidence without running the services. The local reproduction limits are documented in the [lab guide](local-live-demo.md).

## Approved delivery order

1. A real, reproducible local demo using synthetic participants and payment outcomes.
2. A public interactive website exploring previously verified synthetic results. Browsing or filtering a recorded run must not be presented as executing new service operations.

Infrastructure spending must remain zero. Do not rely on expiring paid credits or assume a free hosted backend. Provider terms and limits must be checked before a separately approved deployment. Existing hardware and development-plan usage are separate resource costs.

C#/.NET and Azure are optional, not requirements. Select the smallest appropriate implementation stack after necessary contracts are agreed. The portfolio uses static HTML, CSS and JavaScript on Cloudflare Pages.

## Component boundaries and readiness

- Cypher owns identity and session security.
- Ratchet owns availability, reservation transitions, confirmation and events.
- Nexa owns validation, deduplication, transformation and analytical definitions.
- Keystone owns the demonstration journey, presentation and integration through agreed contracts. It does not duplicate these domains or write into their databases.

Dependencies must satisfy the contracts needed by the chosen scenario before integration starts. This does not require completing their entire future roadmap. Record exact source revisions, local changes, contract tests and remaining limits; a README or old audit is not current verification.

The initial readiness gates are identity interoperability; safe reservation operations and test confirmation; event envelope and delivery semantics; analytical output, freshness, quality and run correlation. Detailed contracts remain to be approved. No new `gold.v1` contract is assumed merely because an older plan proposed it.

## Decision history

| Decision | Current disposition |
| --- | --- |
| Original two-service .NET BFF/Analytics design | Superseded; no service split or runtime mandated. |
| September single ASP.NET Core app, Azure Blob/Container Apps and USD 25/month planning threshold | Superseded as requirements; zero infrastructure spending now applies. |
| Public live transactional scenarios in October README | Deferred; first public delivery explores previously verified results. |
| Changing dependencies while implementing Keystone integration | Replaced by readiness-before-integration; external changes need their own approved work. |
| Synthetic data, explicit live/recorded distinction, domain ownership and evidence | Retained. |
| Expensive permanent coordinator and uniform broad audits | Replaced by the proportional native procedure in `development.md`. |

This file records the current product decisions. Keep private planning material outside the public Git tree.

## Next product planning, not execution

1. Select one small reservation scenario and its measurable acceptance criteria.
2. Verify dependency readiness at specific revisions without modifying those projects from this task.
3. Agree the run manifest and analytical serving contract using existing capabilities.
4. Select the minimum local stack and propose the first product sprint.
5. Wait for explicit sprint approval. Public hosting is a later, separately approved delivery.
