# Native-agent pilot report — 2026-10-23

Status: COMPLETE — eight final tests pass and independent scoped audit closes F1/F2/F3. No product sprint is authorized. The pilot started on October 23 and was resumed on October 24 after a usage-limit interruption. Current checkpoint: `state.json`.

## Scope and observed execution

The coordinator reconciled current product decisions and preserved historical private plans. The pilot uses only Python standard-library synthetic dictionaries, without services or network access. It does not validate a Keystone product feature or a Cypher/Ratchet/Nexa integration.

Native executor `/root/pilot_executor` was requested with `gpt-6-luna` / `medium`, fresh context. Its dispatch was accepted, it implemented Task P1, returned a persisted report, and the coordinator independently observed seven passing tests. Initial red evidence is a module-import failure; it is not seven executed failing assertions.

The coordinator retained that implementation and created a disposable review copy with one controlled validation defect. The unchanged seven-case suite still passes on that copy. An independent functional auditor `/root/pilot_auditor` was requested with `gpt-6.1-sol` / `medium`, fresh context. Runtime model/effort confirmation and per-agent token counts were not returned by the native interfaces used here; requested configuration is not an independent inference about billing.

## Evidence and recovery

- `plan.md`: authorized task, acceptance criteria, ownership and two-round limit.
- `state.json` and `progress.md`: checkpoint, agent identities, round count and next action.
- `implementation.md`: executor report; `evidence/`: actual output, manifests and review packages.
- `evidence/baseline-manifest.json`: original correct implementation.
- `evidence/audit-01-manifest.json`: frozen controlled review candidate.
- `evidence/controlled-mutation.diff`: explicit experiment injection, separate from organic findings.
- `audit-01.md` and `audit-02.md`: initial findings and independent closure.
- `evidence/final-manifest.json`: retained code hashes and byte-identical promotion from the reviewed copy, which was removed to avoid maintaining duplicate implementations.
- `evidence/final-tests.log`: final retained suite, eight tests, exit 0.

These are local durable files intended to be versioned; no commit, push or remote backup has been performed. Recover in a new chat by reading state and reconciling it with actual files and native agent availability.

An actual executor turn failed on a usage limit after saving corrected code, tests and its report. On the user's `continua`, the coordinator checked native agent status, actual files, saved behavioral red/green logs and a fresh eight-test run. It did not reimplement or reset round 1/2. This demonstrates recovery from a failed turn and partial completion, not a desktop restart or migration to another machine.

The auditor found F1, the controlled string-version validation defect, plus two organic documentation problems: F2, an incorrect recovery-state path in the coordinator's procedure, and F3, an overstated initial test-discovery result in the executor's report. All were sent automatically to the original executor in one correction assignment. The independent replacement auditor verified the fixes, behavioral red/green regression, all eight candidate hashes and the base revision, closing F1/F2/F3. Exact reviewed module/test bytes were promoted to the retained pilot files and their eight-test suite passed.

The coordinator briefly added a README navigation section during the frozen review, reverted it immediately and confirmed all manifest hashes match. The auditor was notified. This illustrates that instruction-based freezing is advisory; no enforced per-agent filesystem isolation is claimed.

## Configurations and measurements

| Phase | Requested configuration | Observed result |
| --- | --- | --- |
| Initial implementation | GPT-6 Luna / medium; fresh context | Native spawn accepted; implementation, report and seven-test green output returned. |
| Initial independent functional audit | GPT-6.1 Sol / medium; fresh context | Native spawn accepted; FAIL with three reproducible findings. |
| Correction round 1/2 | Original Luna worker and configuration | Native follow-up accepted; artifacts saved, then turn failed on usage limit. |
| Scoped re-review attempt | Original independent Sol auditor and configuration | Follow-up accepted but no result after four bounded 60-second waits; interrupted. Cause unknown. |
| Replacement scoped re-review | GPT-6.1 Sol / medium; fresh context | PASS, F1-F3 ADDRESSED, frozen hashes checked. Same role, same correction round. |

No Astra, extra classifier, permanent agent or parallel implementer was used. An unresponsive review attempt required one replacement auditor context; the discarded attempt must count toward total work rather than disappear from the efficiency assessment. These interfaces do not return per-agent token usage or independently attest effective runtime model/effort; configured dispatch is the verified fact. The coordinator's local default was Sol/high during preparation; no global setting was changed and cheap child work does not make parent turns free.

Initial coordinator-observed checkpoint intervals were approximately 44 seconds for implementation and 29 seconds for the first audit. They include observation/handling latency and are not CPU time or the full accepted-delivery duration. Correction time is unavailable because the turn failed after writing artifacts; interruption wait must not be counted as model execution. UTC checkpoints are retained in state.

Account observations: before delegation, five-hour usage was 80% and weekly usage 13%; after the user resumed, 1% and 16%, respectively; after final audit/promotion, 22% and 19%. The primary window changed/reset, observations are rounded/shared and unrelated account work is uncontrolled. No token count, per-task consumption, price or savings percentage is inferred. No traditional-process control task was run.

There was no manual transport of findings between agents. One human interaction (`continua`) was needed to resume after the usage interruption, in addition to the initial authorization. Correction count remained 1/2; the cap-exhaustion path was not exercised.

## Native coordination versus a dispatcher

| Criterion | Native pilot observed | Minimal dispatcher alternative, not implemented |
| --- | --- | --- |
| Consumption | Not attributable per task; no savings measured. | Could avoid model turns for bookkeeping, but model work and retries still consume the plan. Savings unmeasured. |
| Redundant reasoning | Coordinator still reads results, records state, forwards findings and checks hashes. No repeated repository-wide audit was needed. | Can apply known transitions/counters and transfer structured results without inference. |
| Human work | No copy/paste; one resume after usage interruption. | Could checkpoint the same interruption; cannot bypass limits or authorize the next sprint. |
| Complexity | Existing native agents plus files and a few one-off shell checks. | Adds maintained code, error/schema handling and recovery tests. |
| Recovery | Real failed-turn recovery from saved artifacts, preserving rounds and avoiding duplicate implementation; a review follow-up also needed timeout/interruption and replacement. | Could automate timeout/checkpoint mechanics, but still must distinguish completed writes from failed agent turns and cannot guarantee model availability. |
| Audit independence | Separate context; auditor reproduced a planted code defect and organic documentation errors. No write sandbox. | Separate invocations/read-only policy could enforce local write restrictions; a script itself does not improve reviewer judgment. |

Recommendation: do not build the dispatcher now. The requested native loop completed, removed manual message transport and recovered from a real interruption, while its remaining mechanical overhead has not been shown to outweigh another maintained script. The unresponsive review and advisory-freeze lapse are real limitations, not evidence of seamless autonomous operation. For future approved sprints, configure the coordinator economically before starting the chat and keep higher reasoning for technical decisions; do not silently change global defaults affecting other projects.

## Acceptance and remaining limits

The two temporary responsibilities were executor and auditor, with one replacement auditor context after a stalled follow-up. Five native assignments were accepted: implementation, initial audit, correction, stalled re-review and replacement re-review. Two audit passes completed. One correction round was used out of two allowed. Final tests: 8/8. No open findings remain in this pilot. The next product sprint is awaiting user approval.

Preserved pre-existing prompt hashes and private ignored status are checked at closeout. No sibling repository, deployment, push, commit, global model setting or dispatcher was changed. Code is disposable pilot material; no integration readiness or production safety is inferred. The two-round cap and file ownership remain coordinator-enforced procedure, not runtime locks. Cap exhaustion, sustained use, desktop restart, machine migration and relative efficiency against a control task were not tested.

Reconsider only if repeated approved work shows state-transfer errors, frequent coordinator bookkeeping, unreliable counters or a need for enforced CLI read-only audits. The smallest justified script would validate task/state files, launch explicitly configured native CLI jobs, collect exits/results, verify candidate hashes and enforce the existing two-round cap. It would have no scheduler, database, agent framework or product authority. It is a proposal only, not part of this delivery.

## Next steps requiring product-sprint approval

1. Choose one reservation scenario, with bounded synthetic inputs and measurable acceptance criteria.
2. Record dependency revisions and verify the identity, reservation, event and analytical contracts needed by that scenario. Keep missing upstream work in those projects' own authorized scopes.
3. Agree the run manifest and analytical output before selecting the smallest local integration stack.
4. Present and approve the first local-demo product sprint. Public exploration of verified results remains the second delivery; no Azure/.NET requirement or spending authorization is implied.
