# Mobile portfolio and verification

Base revision: 91a76714c0ab23d5b4c6f7a3c38bafeab8c09c5c. The change covers the existing static portfolio and the local lab's presentation. The public cases use the available synthetic evidence without adding a service or changing the engines.

| Finding | Design decision | Reference |
| --- | --- | --- |
| The first mobile action appears below abstract introductory copy. | Name the author, contribution and problem up front. Give the first case a clear action. Lead each case from problem to result and then to code. | [Duke engineering portfolios](https://sites.duke.edu/prattgsps/career-communications-team/me-my-career/your-online-presence/portfolio/), [GitHub portfolio guide](https://docs.github.com/en/account-and-profile/tutorials/using-your-github-profile-to-enhance-your-resume), [GOV.UK content structure](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-structure/) |
| Inline links crowd each other. A linked logo is easy to miss as an exit. | Provide labeled destinations, separate link rows, and a visible link back to the cases from every case. | [GOV.UK back link](https://design-system.service.gov.uk/components/back-link/), [WCAG link purpose](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html) |
| On a phone the four controls sit above the selected result. | Place each result directly under its control. Use native disclosure, visible focus, targets at least 44 pixels tall, and a layout that reflows at 320 CSS pixels. | [WCAG reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow), [WCAG target size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) |
| The trace does not explain where the interaction runs. | Label recorded and live local modes at the point of use. Provide an instant filter over the captured events and show counts and empty results. Preserve event identifiers for verification. | [NN/g usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/), [WCAG search status example](https://www.w3.org/WAI/WCAG22/working-examples/aria-role-status-searchresults/) |
| The web shows one case while the repository has separate redelivery evidence. | Publish a second focused case with the original Bronze, Silver and Gold counts. Link the committed evidence. | [Duke engineering portfolios](https://sites.duke.edu/prattgsps/career-communications-team/me-my-career/your-online-presence/portfolio/) |

The first case uses the final candidate snapshot and the second uses the independent redelivery run. The recording shows the four operations from the redelivery run. The owner deployed the earlier portfolio to Cloudflare Pages. This candidate is ready for verification as static assets before publication. A visitor can search the recorded evidence immediately. Live execution uses the disposable local engines. [Cloudflare pricing](https://developers.cloudflare.com/pages/functions/pricing/)

Use graphite, editorial type, restrained color, and a compact view of the actual HTTP and event results as the visual. The design follows the existing [frontend guidelines](../../design-guidelines.md).

## Verification

Chromium passed at 320, 390 and 1200 CSS pixels. The browser suite checks keyboard disclosure, return navigation, event filters by type, offset and ID, no results, and access to both cases. A separate 320 CSS pixel check confirmed the visible navigation links, actions and disclosure controls measured at least 44 by 44 CSS pixels. The local static HTTP preview played the real recording, rendered both cases with native disclosure when JavaScript was disabled, and sent no engine requests on the public trace. A controlled local metrics response showed counts and expandable JSON, then cleared both after an error. The 24 Python showcase, 4 JavaScript and 8 pilot tests passed.

The independent reviewer used a fresh GPT-6.2 Sol context at medium effort and approved the corrected candidate. One round restored the specific 409 service code, identified synthetic data at both case entrances, and corrected the README source links. The reviewer also confirmed the displayed facts against the two source snapshots. The evidence documents exist at the public GitHub revision, as verified through the repository tree API. Access to the GitHub document viewer returned 503 from the verification environment. The three-engine live run, hosted candidate, physical-device and screen-reader testing remain outside this verification.

For a first-visit check, hand someone a phone with the updated portfolio open. Ask them to find who built the engines, explain why B's release was denied, find the event with offset 4, and return to the case list. Note the first thing they tap and any point where they need help.

## Proposed commit files

- `README.md`
- `docs/sprints/portfolio-qa/evidence/browser.cjs`
- `docs/sprints/portfolio-ux/design.md`
- `showcase/dist/index.html`
- `showcase/dist/keystone-preview.png`
- `showcase/dist/live.html`
- `showcase/dist/live.js`
- `showcase/dist/redelivery.html`
- `showcase/dist/reservation-demo.jpg`
- `showcase/dist/style.css`
- `showcase/dist/trace.html`
- `showcase/dist/trace.js`
- `showcase/tests/test_live_js.cjs`
