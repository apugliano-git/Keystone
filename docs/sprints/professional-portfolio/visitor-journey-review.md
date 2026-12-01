# Portfolio visitor journey review

Base revision `6994a8e983f06d974c573512ec19f29365eef820`.

## Decisions

- Keep the existing layout. Put expected graduation and the first-role search in Profile, where hiring readers can find both. Broaden FinTech interests to financial access, digital banking and risk decisions alongside payments and reconciliation.
- Give each project an application, and link Cypher to the identity explanation in the reservation case. The diagram identifies Redpanda as the Kafka-compatible broker for the three personal projects.
- Show stock, holder and outcome before the HTTP evidence in the reservation case. Keep the four native disclosures and recorded events. Move the video directly below the sequence and link to it from the case header. The 9 min 48 s mark is the first observation of the finalized Gold window in the local test. HTTP requests have their own responses and timing. [Recorded timing](../portfolio-qa/evidence/candidate-timing.json)
- Present Bronze, Silver and Gold as three stages with the observed counts of 4 records, 3 unique events and 2 attempts. Label 1 rejection out of 2 attempts (50%) as observed and 1 out of 3 (33.3%) as hypothetical. Only the latter counts the duplicate creation event as an additional attempt. [Recorded redelivery results](../portfolio-qa/evidence/redelivery-gold.json)
- Use setup-guide links from the public cases and explain local execution before the controls on direct lab routes. The launcher and scripts retain their behavior. Both cases and the console link back to profile, projects, cases and contact.
- Put the mobile Profile link next to the introduction, keeping the compact header. Both roots already carry `home-page` on `html`. The `portfolio` class on `body` is independent of the scroll padding. [W3C focus guidance](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html)
- Use the existing [résumé publication instructions](release.md#lab-reproducibility-and-résumé) when an approved PDF is available. The current source has no résumé link.

## Verification

- Both languages and all eight routes were checked at 320, 390, 768, 1024 and 1440 CSS pixels in Chromium. Reviewed desktop and mobile captures of project cards, reservation states, deduplication stages and rejection rates. Checked keyboard navigation, disclosures, video playback, direct bookmarks, anchor visibility and the recorded-to-setup guidance.
- The existing browser suite and all 37 Python and JavaScript tests passed.
- Inspected 125 references to relative assets and anchors. Canonical, hreflang, Open Graph image URLs and README links use `keystone-porftfolio.pages.dev`. Both preview images returned 1200 × 630 PNG files. The host spelled `keystone-portfolio.pages.dev` served a different site. [Portfolio](https://keystone-porftfolio.pages.dev/) · [Portfolio en español](https://keystone-porftfolio.pages.dev/es/)
- Existing evidence and runtime code were unchanged. The [recent real local run](mobile-lab-check.md) and [clean-checkout limitations](reproducibility.md) still apply. The final checks cover the portfolio flow and do not remeasure Nexa's analytics window.
- Independent review requested GPT-6.2 Sol at medium effort. One correction round clarified the lab share metadata, restored the guide-language label and gave the event evidence a full row on narrow screens.

## Commit files

- `README.md`
- `showcase/dist/index.html`
- `showcase/dist/trace.html`
- `showcase/dist/redelivery.html`
- `showcase/dist/live.html`
- `showcase/dist/es/index.html`
- `showcase/dist/es/trace.html`
- `showcase/dist/es/redelivery.html`
- `showcase/dist/es/live.html`
- `showcase/dist/style.css`
- `docs/sprints/professional-portfolio/visitor-journey-review.md`

```text
3d4e433b31591ae97296b98a5fdbaf351bd372dc7e8e706bf8020c4a41085cfc  README.md
45586b3450bb6f93964f3cb80429f3d52a369a6bf10bd2b86b9b4fce76283630  showcase/dist/index.html
4e10fa3283d45cc0a1d94edc1cb445c8dba2d83e7f4ecec443f8712880d6dc27  showcase/dist/trace.html
08da2945ae386f5a18d9b8462e1b1848824a9634f0d53337823330d594198a82  showcase/dist/redelivery.html
eac182565ec07fcd423e3716e21fe7c36611c5c294dff90a6c69508b96ff3474  showcase/dist/live.html
26ca73e813238a42173cc34743e866371fcaf98e8224b99b74be8d989589df48  showcase/dist/es/index.html
7b62a18d94a54e6e401cc5d6e71422be478e4bb23520ca911b4931add8ed585f  showcase/dist/es/trace.html
98953cb64cbba2ce76366267c8bbea7779b28e42a2a770b93c8bc563220c7f0b  showcase/dist/es/redelivery.html
64311abad231d3d1970001b9d02060823175142f98d6da3e69181bc462ebbac5  showcase/dist/es/live.html
9971117d2e72ae6f5bfc4cd07f8578c58d1f2036f95dfb6af39e075e078d8857  showcase/dist/style.css
```

## External links follow-up

Base revision `d2f8fc5d4865e76cf23ede60e3537e590f85db05`. The 44 links to GitHub, LinkedIn and WhatsApp open a new browsing context with `rel="noopener"` and a localized accessible description. Section links, case navigation, language switching and email links retain their existing behavior. The new-tab description follows [W3C technique G201](https://www.w3.org/WAI/WCAG22/Techniques/general/G201).

An independent localized audit requested GPT-6 Luna at medium effort and checked all eight pages and their link destinations. The commit scope consists of the eight localized HTML documents for the homepage, reservation trace, duplicate-event case and lab, plus this note.
