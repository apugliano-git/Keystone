# Mobile header and live lab check

Base revision `786c276ef4500867b524e097e188c74d645a510b`.

On phone-width homepages, Keystone and the language link share the first row. Projects, cases and contact occupy the second row. The profile section is still in the page flow. Desktop navigation uses the existing arrangement. A localized read-only audit requested GPT-6 Luna at medium effort after the initial Sol audit reached its usage limit. It found no material CSS issues.

Chromium checked 320, 360, 390, 430, 560, 739, 740, 1024 and 1440 CSS pixels in both languages. The checks covered overflow, alignment, navigation by keyboard and preserving the Cases anchor when switching languages. The existing browser suite and all 37 Python and JavaScript tests passed.

## Local lab

On November 30, 2026, the disposable launcher started Java 21, Cypher, Ratchet, PostgreSQL, Redis and Redpanda using artifacts already available on the development machine. It checked reserve as A, reserve as B, release as B and release as A. Chromium repeated those actions in the Spanish console against the live local relay. Both runs returned `200 → 409 INSUFFICIENT_AVAILABILITY → 403 → 200` in order. The launcher shut down after the browser check.

Both JAR hashes match the earlier recorded run. The Cypher JAR that the November 29 reproducibility review could not locate was found in a local archive for this check. The same local reservation migration was used. The public website serves the console as a static page. The complete Nexa timing still comes from the earlier [recorded run](../portfolio-qa/report.md#final-candidate). The [clean-checkout limitations](reproducibility.md) still apply.

| Input | SHA-256 |
| --- | --- |
| Cypher JAR | `4cbc11c5089406d6634d7d0e3648dcf0e6ab062f48bc40eee55135e50b7618c0` |
| Ratchet JAR | `8e2384e915698d1e3c2b8f1cf61d48077138e9262edf303a28b8b71662e8a06f` |
| Local Ratchet reservation migration | `396230f02ca99fa3ff313ab465e48be4c33baa7856f8c3c99d7db48aef774ba7` |

## Commit files

- `showcase/dist/style.css`
- `docs/sprints/professional-portfolio/mobile-lab-check.md`

The reviewed stylesheet has SHA-256 `08e8356035427bc0dbedd142d70b7ced27836c5eb4a7e7d867e8d57e9b33c101`.
