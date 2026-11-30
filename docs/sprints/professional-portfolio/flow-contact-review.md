# Integration and contact review

Base revision `4f98a78a59870719bc21749dd18675672b4b51a9`.

The diagram uses one path through Cypher, Ratchet, Redpanda and Nexa. I reviewed the actual diagrams in [GitHub Actions](https://docs.github.com/en/actions/how-tos/monitor-workflows/use-the-visualization-graph) and [Stripe Connect](https://docs.stripe.com/connect/charges). GitHub’s connector lines show which jobs depend on each other. Stripe’s arrows show how funds move between accounts. Keystone uses its own numbered track and labels each handoff with the token or events that pass between stages. The path turns vertical on narrow screens.

The diagram ends with two attempts, one rejection and one release from the same [recorded Gold snapshot](../portfolio-qa/evidence/candidate-gold.json). The link opens the event section of the recorded reservation case.

The location panel puts all three actions on separate rows. Contact lists the four requested channels. The WhatsApp link opens a draft in the current page language and leaves the send action to the visitor. [WhatsApp click-to-chat documentation](https://faq.whatsapp.com/5913398998672934/?locale=es_LA)

## Verification

- Chromium checked both homepages at 320, 390, 768, 979, 980, 1024 and 1440 CSS pixels. Checked the stacked actions, flow order, source counts, trace link, four contact destinations and decoded WhatsApp drafts. Reviewed desktop and mobile captures.
- The measured contrast was 5.33:1 for the connector line and at least 8.56:1 for the diagram body and contact text on their respective surfaces.
- The existing portfolio browser suite passed. Python and JavaScript suites passed 37 tests in total.
- The independent audit requested GPT-6.2 Sol at medium effort and found no release-blocking issues. It verified both locales against the recorded counts and checked the new contact and evidence links.

## Proposed commit files

- `showcase/dist/index.html`
- `showcase/dist/es/index.html`
- `showcase/dist/style.css`
- `docs/sprints/professional-portfolio/flow-contact-review.md`

```text
1c09c4130aafb67d9ef38af5e31fe343bbd8503190db0095e94a69999a7543a8  showcase/dist/index.html
1b27dec5b972f63f42d25ff217a318505b0b1fa27d20fee81c908c4c9ce055b2  showcase/dist/es/index.html
a2dacd32958c9eeb308e789e4ad57fce0c3f665982950381bf3170a21bd62e4b  showcase/dist/style.css
```
