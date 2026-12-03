---
name: noema-phase-workflow
description: >-
  Guides execution of any Noema roadmap phase from docs/roadmap/steps.md.
  Use when starting, implementing, verifying, or closing a development phase in Noema.
---

# Noema Phase Workflow

Use this procedure for every phase from Phase 01 onward.

## Steps

1. **Read context**: Read `AGENTS.md`, `docs/roadmap/steps.md`, `docs/roadmap/progress.md`, and the architecture/design docs specific to the phase.
2. **Inspect repository**: Check actual files, git status, and existing tests before planning.
3. **Present implementation plan**: Outline the exact tasks from `steps.md`, files to create/modify, and verification commands.
4. **Implement incrementally**: Build thin, verifiable slices matching the feature-first (Flutter) or modular monolith (Python) boundaries.
5. **Run verification gates**:
   - Mobile: `flutter analyze`, `dart format --output=none --set-exit-if-changed .`, `flutter test`
   - Backend/CLI: `uv run ruff check .`, `uv run ruff format --check .`, `uv run pyright`, `uv run pytest`
6. **Fix issues**: Resolve every failing test, analyzer warning, or type error without suppressing checks.
7. **Visual comparison (UI tasks)**: Compare Flutter screens (dark and light modes) against `design/stitch/*/code.html` and `docs/design/stitch-export-audit.md`.
8. **Technical review**: Check `SECURITY.md`, error handling, accessibility (`>= 48dp`, contrast `>= 4.5:1`), and MVP scope boundaries.
9. **Update documentation**: Update relevant docs and `CHANGELOG.md` if architecture, API, or behavior changed.
10. **Update tracking**: Check off verified tasks in `docs/roadmap/steps.md` and update `docs/roadmap/progress.md`.
11. **Propose Git commands**: Provide exact `git status`, `git add`, and conventional `git commit` commands for the user to execute. Never run `git commit` or `git push` autonomously.
