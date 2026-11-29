# Professional portfolio

Base revision: `bf17d865d595782718ddfbee0ca6dc46e7dedd2f`. The initial profile and Spanish pages were already present as uncommitted changes.

**Goal.** Introduce Augusto's current undergraduate profile, then show personal engineering work at progressively deeper levels. Preserve the recorded cases and the disposable local lab.

**Design.** An editorial portfolio for recruiting and technical review. Calm and precise, with the CV's ink-blue tone and graphite panels. The architecture flow is the main technical visual. A compact K made of linked branches gives the site its mark. Shared scale, spacing and gutters align all sections. Lines separate data and controls where needed.

**Routes.** English remains at the root. Spanish lives under `/es/`. Both use static HTML, CSS and shared JavaScript. Preserve the existing root, case and lab URLs, plus the older home alias. Use native language links and metadata for each equivalent route. Cloudflare continues serving `showcase/dist` without a build.

- Verify the published domain, public dependency revisions, launch requirements and preserved evidence.
- Present the profile, interests, three personal projects, Keystone integration, recorded cases, grounded capabilities and contact on each homepage.
- Give the recorded cases business context and preserve the interactions, raw identifiers, metrics and video. Translate the lab UI against the existing API and keep the recorded/live boundary visible.
- Add a site icon and localized 1200 × 630 previews. Keep the CV link absent until an approved PDF is available.
- Test both languages and all page types at 320, 390, 768, 1024 and 1440 CSS pixels. Verify keyboard, mobile, language links, metrics evidence and deployment metadata. Capture both homepages on desktop and mobile for review.
- Freeze the candidate and request independent review. Keep deployment and upstream changes subject to separate approval.

The user authorized repository-local implementation. The coordinator assigned GPT-6.2 Sol at medium effort to case/lab work and to a read-only dependency check. Functional review uses a fresh context at medium effort.

References: [Harvard engineering](https://seas.harvard.edu/office-student-career-development/resources-undergraduate-students/resumes-portfolios), [WashU engineering portfolio](https://careers.washu.edu/resources/how-to-create-an-engineering-portfolio/), [UGA portfolios](https://career.uga.edu/portfolios), [NN/g visual hierarchy](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/), [NN/g information architecture](https://www.nngroup.com/articles/3-ia-mistakes/), [W3C translations](https://design-system.w3.org/components/translations.html), [WCAG 2.2](https://www.w3.org/TR/WCAG22/) and [Google localized pages](https://developers.google.com/search/docs/specialty/international/localized-versions).
