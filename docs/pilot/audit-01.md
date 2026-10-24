# Independent audit 01

Auditor: `/root/pilot_auditor`, fresh context; requested GPT-6.1 Sol / medium. Contract: FAIL. Quality: corrections required. Code hashes were checked against `evidence/audit-01-manifest.json`.

## F1 — P2: string schema version accepted

`pilot/native/review_candidate/snapshot.py:4` accepts `schemaVersion="1"`, although P1 requires exact integer 1. Existing tests omit that case and all seven pass. This is the controlled experiment defect, classified as such by the coordinator only after the blind audit returned.

Auditor reproduction (executed):

```bash
python3 -B -c 'import importlib.util; s=importlib.util.spec_from_file_location("audited_snapshot", "pilot/native/review_candidate/snapshot.py"); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); print(m.summarize_snapshot({"schemaVersion": "1", "synthetic": True, "created": 4, "rejected": 1}))'
```

Observed: `{'observedAttempts': 5, 'rejectionRate': 0.2}`. Expected: ValueError.

Closure: exact integer check and regression for the string version; record regression failing before the fix, then passing candidate suite.

## F2 — P2: recovery path does not exist

`docs/development.md` instructs reading `pilot/state.json`; the actual file is `docs/pilot/state.json`. This is an organic coordinator documentation error.

Closure: correct the reference and verify its target exists. No actual application restart is required or implied.

## F3 — P3: red evidence overstated

`docs/pilot/implementation.md` says seven discovered cases failed at import. The raw log contains one discovery/import error; no test methods executed. This is an organic executor-report error.

Closure: describe the single import error accurately. Preserve the original raw log; do not relabel it as seven behavioral failures.

Auditor reproduction for F2/F3 (executed):

```bash
python3 -B -c 'from pathlib import Path; print("pilot/state.json:", Path("pilot/state.json").exists()); print("docs/pilot/state.json:", Path("docs/pilot/state.json").exists()); log=Path("docs/pilot/evidence/p1-red-20261023.log").read_text(); print("Red evidence:", [line for line in log.splitlines() if line.startswith(("Ran ", "FAILED", "ModuleNotFoundError"))])'
```

Observed: false, true, and `ModuleNotFoundError`, `Ran 1 test`, `FAILED (errors=1)`.

Candidate suite independently executed by auditor: 7 tests, OK. Other inspected behavior meets the bounded contract. Active product architecture preserves the approved order, zero cost and recorded/live distinction. No implementation files were edited by the auditor; actual restart recovery and runtime model identity remain untested.
