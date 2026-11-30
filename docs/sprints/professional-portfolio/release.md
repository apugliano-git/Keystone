# Professional portfolio release notes

## Design and content

The homepage leads with Augusto’s name, degree in progress, interests and contact options. It gives recruiters a direct route to the projects and puts business context before technical depth. Each project explains its problem and approach. A disclosure provides technical decisions and verification links. The integration diagram identifies the local Keystone server as the client that obtains the JWT from Cypher and sends it to Ratchet. The cases connect operational outcomes to the evidence, with access to raw records, the recording and source code.

An ink-blue palette, a serif display face and a consistent left edge distinguish the introduction, section headings and project titles. Spacing and surfaces group content. Rules remain around records and controls. The favicon uses a K formed by connected branches, and each social image uses that mark and localized copy. See the [design plan and references](plan.md).

## Languages and routes

English and Spanish use paired static HTML documents. Relative links work directly from disk. One stylesheet and the same case and lab scripts serve both languages. The case data and evidence remain shared. The language link works without JavaScript. With JavaScript, it carries the current anchor to the equivalent page. Numeric outcomes, event identifiers and raw evidence retain their original form. Translate visible copy in both files of a pair when editing content.

| Page | English | Español |
| --- | --- | --- |
| Home | `/` | `/es/` |
| Reservation trace | `/trace` | `/es/trace` |
| Duplicate event | `/redelivery` | `/es/redelivery` |
| Local lab interface | `/live` | `/es/live` |

These are the Cloudflare Pages paths. For the cases and lab interface, include the `.html` extension when using a plain local file server. The same lab UI connects to the engines when opened through the Python launcher. The static site lets visitors review the recorded cases without starting any of the engines. [Cloudflare route matching](https://developers.cloudflare.com/pages/configuration/serving-pages/) · [Local lab guide](../../local-live-demo.md)

## Redesign screenshots

Full-page captures of the original redesign at `db64708` at 1440 px desktop and 390 px mobile. Both card images are 1200 × 630 px. [English card](../../../showcase/dist/keystone-preview.png) · [Spanish card](../../../showcase/dist/es/keystone-preview.png) · [Favicon](../../../showcase/dist/favicon.svg)

| Page | English desktop | English mobile | Español desktop | Español mobile |
| --- | --- | --- | --- | --- |
| Home | [Capture](evidence/index-en-desktop.jpg) | [Capture](evidence/index-en-mobile.jpg) | [Capture](evidence/index-es-desktop.jpg) | [Capture](evidence/index-es-mobile.jpg) |
| Reservation | [Capture](evidence/trace-en-desktop.jpg) | [Capture](evidence/trace-en-mobile.jpg) | [Capture](evidence/trace-es-desktop.jpg) | [Capture](evidence/trace-es-mobile.jpg) |
| Duplicate event | [Capture](evidence/redelivery-en-desktop.jpg) | [Capture](evidence/redelivery-en-mobile.jpg) | [Capture](evidence/redelivery-es-desktop.jpg) | [Capture](evidence/redelivery-es-mobile.jpg) |

## Verify locally

Open `showcase/dist/index.html` or serve the same directory from the repository root. Use `http://localhost:8765/` and `http://localhost:8765/es/` for the static preview. The lab console uses a loopback server at `127.0.0.1` with its own API. Browsing that console via a plain server at `127.0.0.1` creates an expected failed capability probe and leaves operations disabled.

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory showcase/dist
```

```sh
PYTHONPATH=showcase python3 -B -m unittest discover -s showcase/tests
node showcase/tests/test_live_js.cjs
python3 -B -m unittest discover -s pilot/native
node docs/sprints/professional-portfolio/evidence/browser.cjs
```

The browser verification uses Playwright and installed Chromium. Set `NODE_PATH` if Playwright is installed outside a Node resolution directory and `CHROMIUM_PATH` if using a managed Chromium binary. Browser dependencies are for verification only.

| Check | Result |
| --- | --- |
| Python and JavaScript | 24 showcase tests, five lab UI tests and eight native pilot tests passed. |
| Chromium | Eight pages at 320, 390, 768, 1024 and 1440 CSS px, for 40 rendered views. Language links and metadata, keyboard disclosures, event filters, video metadata and basic navigation with JavaScript disabled passed. |
| Local HTTP | Eight good route responses, 200% CSS reflow in Chromium, the video played in both trace pages, both preview assets served as PNG and no browser console errors at the static preview origin. |
| Visual and accessibility review | Reviewed desktop and mobile captures. The lowest measured palette text contrast was 8.59:1 and the focus color contrast was at least 10.43:1. Checked the skip link, visible focus and responsive disclosure targets. |
| External links | The GitHub profile and four repository landing pages responded successfully. Linked documents and evidence exist in the public raw endpoints. Some rendered GitHub documents returned 503 from the checking environment. LinkedIn returned 999 to the automated request, so verify the profile in a normal browser. |
| Historical evidence | The prior sprint’s runner, data, video and poster match the base revision. The current verifier reads the existing Gold fixture and lives in this sprint. Verify the [redesign manifest](evidence/candidate.sha256) from a checkout of `db64708`. |

The verification used Chromium on desktop. Direct assistive-technology use, mobile devices and LinkedIn’s in-app browser remain to be checked. The project uses WCAG 2.2 AA as its design reference. [WCAG 2.2](https://www.w3.org/TR/WCAG22/)

A fresh-context audit requested GPT-6.2 Sol at medium reasoning effort. One correction round moved the new runner into this sprint and identified Keystone's local server explicitly in the diagram. The auditor rechecked both findings, the 20 candidate hashes and Chromium. Runtime model telemetry and token counts were unavailable.

## Lab reproducibility and résumé

The static portfolio runs from a clean checkout. The current public Nexa revision matches the four runtime modules used in the historical recording. A compatible Ratchet reservation source and migration are still required to repeat the complete run. The historical Cypher JAR was unavailable for comparison. The public snapshots and a path to a new reproducible run are in the [reproducibility review](reproducibility.md).

Place the approved public PDF at `showcase/dist/augusto-pugliano-cv.pdf`. Review the document’s contact details before publishing. Add an action next to the contact links on both homepages once the file exists. Use **View résumé (PDF)** with `href="augusto-pugliano-cv.pdf"` on the English page and **Ver CV (PDF)** with `href="../augusto-pugliano-cv.pdf"` on the Spanish page. The PDF can be downloaded from the browser’s viewer.

## Deploy after approval

The prepublication check on November 29, 2026 found that the active deployment served the existing portfolio and fell back to its English homepage on Spanish routes. The final editorial check confirmed that `keystone-porftfolio.pages.dev` now serves both localized homepages and both preview PNGs. The successful Cloudflare Pages check for `a09872c2` points to the same project hostname. `keystone-portfolio.pages.dev` serves a Korean-language site titled KeystoneHub. Canonical URLs, alternate languages and social images use the verified portfolio host. [English](https://keystone-porftfolio.pages.dev/) · [Español](https://keystone-porftfolio.pages.dev/es/)

1. With publishing approval, choose the verified Pages project in the Cloudflare account. Confirm it is connected to `apugliano-git/Keystone` and uses `main` for production.
2. Use framework preset **None**, no build command, output directory `showcase/dist`, and a blank root directory (the repository root). The static portfolio needs no environment variables or Pages Functions.
3. With explicit approval, commit the listed files and push to `main` if production auto-deploy is enabled. Review the matching commit and successful deployment in Cloudflare Pages.
4. Open `/` and `/es/` in a private window. Test the language selector, both cases and the video. Confirm the canonical host matches the deployed hostname and each `og:image` responds with `image/png`. Inspect both URLs in LinkedIn Post Inspector before sharing.

This report records the prepublication verification. Check the Cloudflare deployment and the public routes when publishing. [Cloudflare static HTML guide](https://developers.cloudflare.com/pages/framework-guides/deploy-anything/) · [LinkedIn Post Inspector](https://www.linkedin.com/post-inspector/)

## Proposed editorial commit scope

Suggested Conventional Commit `docs(showcase): polish bilingual portfolio copy`. Stage these paths together for the final editorial pass.

```text
README.md
docs/sprints/professional-portfolio/release.md
showcase/dist/index.html
showcase/dist/live.html
showcase/dist/redelivery.html
showcase/dist/trace.html
showcase/dist/es/index.html
showcase/dist/es/live.html
showcase/dist/es/redelivery.html
showcase/dist/es/trace.html
showcase/tests/test_http.py
```

## Historical redesign commit scope

Suggested Conventional Commit `feat(showcase): present a bilingual engineering portfolio`. The explicit scope is listed in the [candidate manifest](evidence/candidate.sha256) plus the documents and captures below.

```text
docs/sprints/professional-portfolio/plan.md
docs/sprints/professional-portfolio/release.md
docs/sprints/professional-portfolio/reproducibility.md
docs/sprints/professional-portfolio/evidence/candidate.sha256
docs/sprints/professional-portfolio/evidence/index-en-desktop.jpg
docs/sprints/professional-portfolio/evidence/index-en-mobile.jpg
docs/sprints/professional-portfolio/evidence/index-es-desktop.jpg
docs/sprints/professional-portfolio/evidence/index-es-mobile.jpg
docs/sprints/professional-portfolio/evidence/redelivery-en-desktop.jpg
docs/sprints/professional-portfolio/evidence/redelivery-en-mobile.jpg
docs/sprints/professional-portfolio/evidence/redelivery-es-desktop.jpg
docs/sprints/professional-portfolio/evidence/redelivery-es-mobile.jpg
docs/sprints/professional-portfolio/evidence/trace-en-desktop.jpg
docs/sprints/professional-portfolio/evidence/trace-en-mobile.jpg
docs/sprints/professional-portfolio/evidence/trace-es-desktop.jpg
docs/sprints/professional-portfolio/evidence/trace-es-mobile.jpg
```
