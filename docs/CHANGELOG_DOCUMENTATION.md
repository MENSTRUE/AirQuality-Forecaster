# Documentation change log — 2026-11-29

- Replaced root README with actual API/UI/model information while retaining scientific caveats and numerical evidence.
- Expanded root AGENTS operational rules; component AGENTS added.
- Added docs/id/ and docs/en/ peer technical pages, model card, dataset card, quality gate and recovery runbook.
- Added component README for backend, frontend, models, notebooks, reports, assets and scripts.
- Preserved historical `docs/DATA_PROVENANCE.md`, `docs/DATASET_REGISTRY.md`, source code, binary model, notebook, metrics, license, package lock and screenshots untouched. Historical registry `BLOCKED` reflects an earlier audit stage and must not be taken as latest run status.
- No command in this documentation package automatically commits, pushes or modifies model/data/code. Install script uses backup + merge only for `.md` files.

Open evidence needs: canonical upstream dataset URL/version, exact source archive SHA, tested second backup, frozen 40-char commit SHA, clean environment restore, external site validation and production security controls.
