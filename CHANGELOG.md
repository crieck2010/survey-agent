# Changelog

All notable changes to `survey-agent` are documented in this file.
Format follows semantic versioning (`MAJOR.MINOR.PATCH`).

## [0.2.0] - 2026-12-20

### Added
- Milestone M2 (`feat/m2-record-research`) built on top of `feat/m1-orchestration-skeleton` (`2bcdb278895fdda06f8f6c9f01b20a3c9025329d`).
- `src/survey_agent/providers.py`: local-first `ModelProvider` abstraction, `OllamaProvider` (digest pinning), `LlamaCppProvider` (GGUF SHA-256 hashing), loopback-only endpoint guard, and `validate_project_cloud_policy()` (`SENSITIVE_SEGREGATED` + `cloud_override_ref` hardening) (Decisions D1, D9; Gate G5).
- `src/survey_agent/tasks.py`: `T1 RecordParse` (citation enforcement, prompt-injection refusal), `T2 RecordCompare` (verbatim numeric copy, zero resolution proposals), `G1` deterministic-core write guard, and `G4` `T6` narrative token-binding check.
- `src/survey_agent/control_reports.py`: Decision D11 OPUS and autonomous base `F4`-`F7` ingest/verify path writing `processed/record_index.json`, `RECORD_CITATION` run-record events, 4-way agreement check, and `UNCHECKED_BASE_COORDINATE` blocking QC flag.
- `src/survey_agent/eval_harness.py`: Section 7.7 / D16 eval runner for `T1` (20 fixtures, separate >= 95% encumbrance recall) and `T2` (15 fixtures).
- CLI subcommands in `src/survey_agent/cli.py`: `survey-agent eval --tasks T1,T2` and `survey-agent ingest-control <job_dir>`.
- Fixtures: 20 `T1` fixtures, 15 `T2` fixtures, `m2_opus_valid/`, `m2_autonomous_base/`, plus gate fixtures `g1_agent_write.json`, `g4_t1_uncited.json`, `g4_t6_unbound_num.json`, `g5_segregated_opt_in.sproj`, and `g5_non_loopback_url.json`.
- Gate and unit tests: `test_g1_deterministic_core.py`, `test_g4_citations.py`, `test_g5_local_first.py`, `test_providers.py`, and `test_m2_eval_and_d11.py`.
- No runtime third-party dependencies added (stdlib-only core).

## [0.1.0] - 2026-12-20

### Added
- Initial repository scaffold for `crieck2010/survey-agent` per Field-to-Finish Technical Guidance v2.0.0 (Milestone M1).
- `README.md` with canonical `Reliance Notice v1, per spec Section 0.5` (Decision D18) and `git config core.hooksPath .githooks` setup instructions (Decision D17).
- `.gitignore` and tracked `.githooks/pre-commit` public-repo leak guard matching client job artifacts at any depth with `tests/` exempted (Decision D17).
- `src/survey_agent/errors.py`: shared fail-closed exception hierarchy (`SurveyError`, `SurveyInputError`, `SurveyCRSError`, `SurveyGateError`, `SurveyComputationError`, `SurveyPolicyError`) and SCREAMING_SNAKE_CASE error/flag code registry (spec Section 5.4).
- `src/survey_agent/units.py`: exact-string linear unit validation and conversion (`ift`, `sft`, `m`) rejecting bare `"ft"` with `UNIT_TAG_REQUIRED` (Decision D5).
- `src/survey_agent/run_record.py`: append-only hash-chained JSONL run record writer, verifier, single-writer OS lock, write-time NFC normalization, `allow_nan=False`, torn-tail archival and `RUN_RESUME` recovery (Decisions D10, D14, D15; spec Section 7.5).
- `src/survey_agent/cli.py`: JSON-to-stdout CLI entry point (`verify-run`, `check-version`) with stderr logging and exit codes `0`/`2`/`3`.
- `src/survey_agent/hooks.py`: non-networked license-check and update-check hook stubs (spec Sections 6.6 and 9.5).
- `build.py`: one-command build readiness check recording the exact CPython `MAJOR.MINOR.PATCH` version (spec Section 9.1 / Gate 7).
- `tests/golden/run_record_canonical_vectors.json`: 14 D14 golden canonicalization test vectors.
- Unit and gate tests: `test_canonical_vectors.py`, `test_run_record.py`, `test_errors_and_units.py`, `test_g7_import_graph.py`, `test_d17_leak_guard.py`.
- `.github/workflows/ci.yml`: automated pytest, G7 import-graph check, and D14 canonical vector verification on Python 3.11 and 3.12.
- No runtime third-party dependencies added (core uses Python standard library only; `pytest` is a dev-only dependency).

## Date and Version History

| Version | Date | Author | Summary of Change |
|---|---|---|---|
| v0.2.0 | 2026-12-20 | Charles Rieck / Gemini | Milestone M2 changelog entry. |
| v0.1.0 | 2026-12-20 | Charles Rieck / Gemini | Initial Milestone M1 changelog entry. |

Survey Suite - Personal, non-NOAA | Scheme: #dbadff
