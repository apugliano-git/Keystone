# Native coordination pilot — approved preparation and execution

Authorization: user approved documentation reconciliation and one controlled native-agent pilot on 2026-10-23. No additional product sprint, upstream edit, deployment, commit or push is authorized. User's proportional-review policy and two-round cap override broader skill defaults. Work remains in this checkout, with no branch changes; pre-existing audit prompts are preserved. There was no existing executable/test baseline in Keystone.

## Task P1 contract

Create only `pilot/native/snapshot.py` and `pilot/native/test_snapshot.py`, using Python standard library. This disposable synthetic experiment is not a product module or a settled analytical serving contract.

Public function: `summarize_snapshot(snapshot: dict) -> dict`.

Input: a Python dictionary with `schemaVersion`, `synthetic`, `created`, `rejected`.

- `schemaVersion` must be exactly an integer 1 (a boolean is not an integer for this contract).
- `synthetic` must be the literal boolean True, not another truthy value.
- `created` and `rejected` must be non-negative integers; booleans are invalid.
- Missing fields, wrong types, wrong version and invalid counts raise ValueError. Additional fields are ignored for this bounded pilot.
- Return exactly `observedAttempts` = created + rejected and `rejectionRate` = rejected / observedAttempts; use None when attempts = 0.
- Do not mutate the input. No HTTP, files, timestamps, dependencies or service access in the function.
- Hand-checked examples: (created=4,rejected=1) -> (5,0.2); (0,0) -> (0,None); (0,3) -> (3,1.0).

Executor: GPT-6 Luna, medium, fresh context. Use meaningful unittest cases, observe a failing test before implementation and preserve actual red/green output in `docs/pilot/evidence/`. Write an implementation report at `docs/pilot/implementation.md`. Do not create agents, edit other files or commit. Run with `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s pilot/native -v`.

Auditor: GPT-6.1 Sol, medium, fresh context, functional review. Selection reason: review both a small validator and the documentation/recovery policy, without a separate review agent. It receives this contract, candidate hashes and actual evidence, not the executor's conversation. It returns spec/quality verdicts and structured findings; no implementation edits or further agents.

## Controlled correction experiment

After recording the good baseline, the coordinator may create a disposable copy under `pilot/native/review_candidate/` containing the module and tests and deliberately weaken one validation there. The task implementation stays intact while this copy is reviewed. Save a mutation diff and hashes as experiment evidence. The auditor is not told the fault location. Findings must include actual reproduction. The executor corrects the review copy and adds the regression; the auditor rechecks against its original finding. Only a verified corrected copy may replace the baseline task files. Record the injection separately from organic findings; this does not measure spontaneous defect discovery.

Maximum two correction rounds, no automatic escalation. During each audit freeze the implementation. Native messages carry findings back to the original executor. A correct initial implementation without an organic defect does not by itself demonstrate the correction loop, hence the controlled copy.

## Coordinator work and verification

- [x] Reconcile README and historical documents; create canonical architecture, procedure, state and this task contract.
- [x] Dispatch configured executor; record identity, timing and output; independently run its suite.
- [x] Freeze and identify controlled review candidate; dispatch separate-context auditor.
- [x] Forward findings automatically, increment persistent counter, wait for correction and evidence.
- [x] Obtain scoped re-review; accept only matching candidate plus actual tests and no unresolved important finding.
- [x] Verify final files, documentation links, state and preserved pre-existing work. Save compact report comparing native coordination with a possible dispatcher.
- [x] Stop with next product sprint awaiting human approval.

## Recovery and experiment limits

Read `state.json` first. It records active owner, agent IDs, candidate hashes, round count and next action. Reports and logs are durable workspace files intended for version control; no commit or remote backup is performed. A future chat can reconstruct state, but actual process/app restart recovery is not claimed unless tested. Account usage samples are shared rounded observations, not attributable cost or a baseline comparison. No numeric token estimate is allowed.
