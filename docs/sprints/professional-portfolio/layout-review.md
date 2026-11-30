# Homepage layout review

Base revision `0ea61afd89748e6790e97f94c0db407e4ad91cfb`.

## Design decisions

The desktop header uses the same gutters and maximum width as the main content. It stays in view when scrolling, with space above anchor targets. The larger Keystone mark and wordmark balance the navigation on the other side. The mobile header scrolls with the page.

The actions sit beneath the location in a panel that stretches to match the desktop introduction. The panel shows the city and country. Secondary actions use a darker surface so they remain distinct from the panel and from the primary action. The three project cards share a grid row and align their source links. Native disclosures can expand in place.

The integration figure uses short stage labels and stronger connectors. Its stepped presentation reads left to right on desktop and top to bottom on narrow screens. The underlying ordered list preserves reading order. The design borrows the sequence cues from the [USWDS step indicator](https://designsystem.digital.gov/components/step-indicator/) and applies the [W3C guidance on unobscured keyboard focus](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html).

The profile uses the résumé and LinkedIn headline supplied by the owner. The interests now give specific examples from that background, and the skills cite work already represented in the cases. The Contact section invites project conversations or collaboration. Location is limited to the City of Buenos Aires, Argentina.

## Verification

- Chromium checked both homepages at 320, 390, 768, 899, 900, 980, 1024 and 1440 CSS pixels. Checked width and gutters, sticky behavior, anchors, visible skip links, button contrast, collapsed card heights, project disclosures and figure order. Reviewed desktop and mobile captures.
- The existing portfolio browser suite passed. Python and JavaScript suites passed 37 tests in total.
- Forward and reverse keyboard navigation kept focus visible at both 900 and 1440 px. An independent review requested GPT-6.2 Sol at medium effort and found no material issues. It verified the bilingual source against the recorded evidence and confirmed that Tab moved an obscured disclosure into view below the sticky header.

## Proposed commit files

- `showcase/dist/index.html`
- `showcase/dist/es/index.html`
- `showcase/dist/style.css`
- `docs/sprints/professional-portfolio/layout-review.md`

The 2026-11-30 implementation candidate has these SHA-256 sums.

```text
cf5b6a108fa594e25f60e177e29f3c1679be8ad5471fac79b3f97a9417df67a2  showcase/dist/index.html
ea9757eb1cb77404518b586f96708f25c3735e0fa394bb83013f9472532892e8  showcase/dist/es/index.html
5c15fc6a951131502e6e61bf6ad88c7b49acb0d759ef97f74374bf05d07aff41  showcase/dist/style.css
```
