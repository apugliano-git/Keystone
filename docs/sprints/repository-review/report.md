# Portfolio repository review

Base revision: `9c5537b5c6c45ccb08125ff243308d2f51d12dd0`. The review covers Keystone's public branch and the first impression on the owner's public profile.

A visitor opening Keystone can find the project contribution, recording, HTTP outcomes, event and metrics evidence, code entry points and test commands in the README. The historical readiness checklist retains the gate definitions and summarizes the old checkpoint. Git ignores generated Python files. Machine-specific notes and draft artifacts remain available through local Git exclusions.

The GitHub Actions workflow runs the existing Python, HTTP and JavaScript tests on standard Ubuntu runners. It uses read-only contents access and leaves checkout credential persistence disabled. All 36 tests passed locally. The hosted workflow can be verified after publication.

## Exposure checks

- The remote advertised only the `main` branch and no tags. Gitleaks 8.30.1 scanned its six commits, including the merge, and reported no leaks. A second scan of a clean export with the proposed changes also reported no leaks. A pattern review classified matches in source as generated synthetic credentials and test fixtures.
- Three older commits use non-noreply addresses in their Git metadata. The latest three commits and the current local configuration use GitHub's noreply addresses.
- Two archived pilot logs retain machine-specific paths. The raw pilot evidence and existing Git history were preserved. The active documentation omits workstation paths and private coordination identifiers.
- This finding covers the advertised Git branch and proposed files. GitHub's private security alert dashboard, forks and other repositories were outside the evidence collected.

## Profile follow-through

The public profile currently pins Ratchet, Nexa, Cypher and WEEKSPORT. Pin Keystone first as the connecting case, link it in the profile README and retain the three systems as supporting projects. A suggested GitHub About description is “Backend and data engineering case study tracing authenticated reservations from HTTP through Kafka to Spark and Delta Lake.” Suggested topics are `backend`, `data-engineering`, `event-driven`, `kafka`, `spark` and `delta-lake`. Add the public portfolio URL when available.

## References

- [Emory Career and Professional Development Pathways Center on recruiter-friendly GitHub profiles](https://cdn.uconnectlabs.com/wp-content/uploads/sites/139/2025/07/GitHub-Portfolio-Building-Guide-2.pdf)
- [Duke Pratt Graduate Student Programs and Services on project portfolios](https://sites.duke.edu/prattgsps/career-communications-team/me-my-career/your-online-presence/portfolio/)
- [GitHub on showcasing work and documenting projects and tests](https://docs.github.com/en/account-and-profile/tutorials/using-your-github-profile-to-enhance-your-resume)
- [GitHub on secret scanning](https://docs.github.com/en/code-security/how-tos/secure-your-secrets/detect-secret-leaks/enable-secret-scanning)

## Proposed commit

- `.github/workflows/checks.yml`
- `.gitignore`
- `README.md`
- `docs/architecture.md`
- `docs/sprints/001-readiness.md`
- `docs/sprints/repository-review/candidate.json`
- `docs/sprints/repository-review/report.md`

## Independent check

The independent auditor used a fresh GPT-6.2 Sol context at medium reasoning effort and returned a scoped pass. One correction aligned the README's HTTP and Gold links to the same resource and fixed the historical checkpoint reference. The auditor confirmed the five candidate checksums, relative links and all 36 tests. The hosted workflow and the full service integration were outside this rerun.
