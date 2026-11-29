# Minimal native-agent procedure

## Responsibilities and permissions

The coordinator plans approved work, selects configuration, freezes candidates and forwards findings. One executor implements and tests. A fresh-context auditor checks requirements, connected code and evidence; it does not edit implementation. These are responsibilities, not permanent background agents.

The user accepted this native procedure after the completed pilot. Use Sol medium for routine coordination, Sol high only for justified complex technical planning, Luna medium for straightforward execution, Sol medium/high for complex execution, Sol medium for functional audit and Sol high for critical audit. Astra remains exceptional and justified. Select the coordinator configuration before its run; do not assume automatic model switching or change global defaults for unrelated projects. Do not build a dispatcher or add permanent agents without a demonstrated need and approval.

Native subagents share the workspace and parent permissions. A no-edit auditor instruction is a procedural boundary, not an enforced read-only sandbox. If enforced local write isolation becomes necessary, separately test a native CLI read-only audit; do not silently claim that isolation here.

No simultaneous writers to the same files. The coordinator owns state and reports, the executor owns the task files, and the auditor returns findings for the coordinator to persist. During audit, task files are frozen. Tests must isolate temporary resources; worktrees alone do not isolate services. Preserve dirty pre-existing trees before choosing any worktree baseline.

## Routing policy

| Model / effort | Observable selection criteria |
| --- | --- |
| GPT-6 Luna / medium | Localized, specified behavior; established pattern; no contract or trust-boundary change. |
| GPT-6.1 Sol / medium | Several dependent components, bounded uncertainty, functional review or integration using known architecture. |
| GPT-6.1 Sol / high | Complex security, concurrency, persistence/recovery or cross-service contract risk. |
| GPT-6 Astra / low initially | Exceptional architecture decision or evidenced unresolved critical technical blockage. Record why before escalation. |

Classify at planning time and persist the reason; file count alone does not determine risk. Reclassify only when new evidence changes the task. Specify both model and effort. In this session explicit overrides require `fork_turns="none"`; full-history forks inherit parent configuration. Report requested settings separately from runtime-confirmed settings when metadata is absent. No automatic fallback to a stronger model on availability or environment errors.

## Review levels

- Localized verification: original finding, reproduction, fix and directly affected regressions. Luna medium is sufficient for low-risk changes; critical areas need stronger judgment.
- Functional audit: complete behavior against requirements, errors, callers and acceptance criteria. Start with Sol medium.
- Broader audit of the affected area: security, shared contracts, concurrency, persistence and recovery changes. Use Sol high when justified. This is not an automatic audit of every repository.

Fix re-reviews close the original findings and inspect new breakage in changed dependencies. Expand only for evidenced new risk. One combined final review of this small pilot includes its active documentation; do not add a nominal reviewer per role or an automatic Astra pass.

## Context and evidence

Give workers the task contract, constraints, relevant paths, candidate/base revision and required checks. Do not copy the entire coordinator conversation. Let them inspect connected code as needed. Return brief structured reports with status, paths, test commands, results, concerns and candidate identity. Keep raw test evidence in files, without secrets.

An audit identity includes SHA-256 per relevant file and base Git revision; HEAD alone is insufficient for uncommitted/new files. Reports and state remain outside that code hash set so recording evidence does not itself change the reviewed code. A changed candidate invalidates the old verdict until the affected change is checked.

## Corrections and recovery

Maximum two automatic correction rounds per task, including resumed sessions. Stop sooner if the same failure recurs without new evidence of progress. A round is a correction dispatch plus its re-review. Escalation needs a documented cause and does not reset counters. Unresolved important findings, product decisions, scope changes, material risks and missing permissions return to the user. Neither a positive executor report nor passing tests alone accepts a delivery.

On interruption: read `docs/pilot/state.json`, the plan and reports; check actual Git/files and agent/process status before resuming. Resume the assigned worker when possible. If its identity is unavailable, create a fresh context with persisted instructions and findings without resetting rounds. Never restart completed work or repeat potentially active writes blindly. Keep an interrupted result marked unverified until checked. Back up these uncommitted files before changing machines; no automatic Git snapshot is claimed.

Wait for completion events or bounded native waits; avoid status polling loops and repeated narration. Forward unchanged findings instead of rewriting them. Human approval remains required before the next product sprint, deployments and scope changes. No dispatcher is implemented in this stage.

## Commit messages

Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) for new commits. Group a single purpose in each commit, write a short imperative subject in English, and add a body when the reason or tradeoff needs context. Examples:

- `docs: clarify the recorded reservation workflow`
- `fix(lab): preserve unknown reservation outcomes`
- `test(metrics): check the finalization timeout`

## Measurement

Record requested model/effort, available runtime metadata, wall time by phase, review count, correction rounds, tests, human interventions, escalation reasons and output/evidence size. Token or plan usage is recorded only when supplied by a trustworthy interface; missing is `null`, not zero. Account windows are shared and rounded: their deltas cannot establish per-task model cost. No API-price conversion or claimed token saving without data.

Judge the complete accepted delivery, including planning, failed attempts, audits and fixes. A future comparison needs similar tasks and equal quality gates; one synthetic pilot cannot demonstrate comparative savings.
