# Keystone working instructions

- Read `docs/architecture.md` for approved product scope and `docs/development.md` for the development procedure. Historical plans are not current requirements.
- The native-agent pilot is completed and accepted. The user has authorized the standalone showcase and local synthetic Cypher/Ratchet/Nexa lab. New scope, commits and public deployment require the user's corresponding explicit approval. Propose an explicit commit file list; never use indiscriminate staging.
- Keep infrastructure cost zero. C#/.NET and Azure are not requirements.
- Do not modify Cypher, Ratchet or Nexa, deploy, push or commit without explicit authorization. Preserve pre-existing local work and private ignored documents.
- Use one writer per file set. Freeze a candidate while it is audited. Auditors do not edit implementation files.
- Use the accepted native coordinator/executor/independent-auditor procedure only within an approved execution scope. No new agents or implementation loop are authorized for Sprint 1 planning. Workers must not create further agents.
- Specify model and reasoning effort. Use fresh context for an independent audit. Do not substitute self-review for audit.
- Maximum two automatic correction rounds across interruptions; stop sooner on repeated failure without progress. Record escalation reasons. Do not waive unresolved important findings to declare success.
- Preserve pilot evidence under `docs/pilot/`. Future approved sprints keep their own state/evidence alongside their plan under `docs/sprints/`; do not overwrite the pilot. Do not rely on chat memory or temporary files alone.
- Use the standard library and existing patterns. No dispatcher framework, background service or product scaffold in the pilot.
- Communicate with the user in Spanish; keep code and public documentation in English.
- For frontend work, follow the [design guidelines](docs/design-guidelines.md).
